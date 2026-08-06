"""Indexador de código-fonte (Source Code Analyzer).

Indexa classes e métodos (assinatura, não corpo) do backend Java e do
frontend Angular/TypeScript, mais as tabelas físicas ligadas a cada serviço:
quem CRIA (migrations SQL), quem É a entidade (JPA @Table) e quem só LÊ/
referencia (queries nativas).

Parsing via tree-sitter (tolerante a erro de sintaxe, sem precisar de
JVM/Node). Requer as dependências tree-sitter, tree-sitter-java e
tree-sitter-typescript instaladas.

A versão original gravava tudo em Postgres (source_classes,
source_methods, source_sql_tables) — removido aqui porque este projeto não
usa banco de dados. O resultado é gravado em JSON dentro de `indices/`.
Reindexação é sempre rebuild completo por serviço, nunca incremental.
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path

import tree_sitter_java as tsjava
import tree_sitter_typescript as tsts
from tree_sitter import Language, Node, Parser

JAVA_LANGUAGE = Language(tsjava.language())
TYPESCRIPT_LANGUAGE = Language(tsts.language_typescript())

_java_parser = Parser(JAVA_LANGUAGE)
_ts_parser = Parser(TYPESCRIPT_LANGUAGE)

INDICES_ROOT = Path(__file__).resolve().parent.parent.parent / "indices"

# Serviços piloto — ajustar conforme os microsserviços reais do projeto.
# "frontend_area" é o nome da pasta correspondente em
# front/.../src/app/{area}; None quando o serviço não tem frontend próprio.
SERVICOS_PILOTO: dict[str, str | None] = {
    "fiscal": "fiscal",
    "contabil": "contabil",
    "sped": None,
    "financeiro": "financeiro",
}

_DIRS_IGNORADOS = {"target", ".git", ".idea", "node_modules", "dist", "generated-sources", "generated-test-sources"}

_JAVA_TIPOS = {
    "class_declaration": "classe",
    "interface_declaration": "interface",
    "enum_declaration": "enum",
    "record_declaration": "record",
}

_TS_DECORATOR_TIPO = {
    "Component": "componente_angular",
    "Injectable": "servico_angular",
    "Directive": "diretiva_angular",
    "Pipe": "pipe_angular",
    "NgModule": "modulo_angular",
}

_SQL_TABELA_REGEX = re.compile(
    r"\b(CREATE(?:\s+OR\s+REPLACE)?\s+TABLE(?:\s+IF\s+NOT\s+EXISTS)?"
    r"|ALTER\s+TABLE(?:\s+IF\s+EXISTS)?"
    r"|DROP\s+TABLE(?:\s+IF\s+EXISTS)?"
    r"|COMMENT\s+ON\s+TABLE)"
    r'\s+"?([a-zA-Z_][a-zA-Z0-9_.]*)"?',
    re.IGNORECASE,
)

_SQL_OPERACAO_PREFIXO = {
    "CREATE": "create",
    "ALTER": "alter",
    "DROP": "drop",
    "COMMENT": "comment",
}

_SQL_REFERENCIA_TABELA_REGEX = re.compile(
    r"\b(?:FROM|JOIN)\s+((?:[a-zA-Z_][a-zA-Z0-9_]*\.)?[a-zA-Z_][a-zA-Z0-9_]*)",
    re.IGNORECASE,
)


@dataclass
class MetodoIndexado:
    nome: str
    assinatura: str
    linha: int


@dataclass
class ClasseIndexada:
    nome: str
    tipo: str
    linguagem: str
    pacote: str | None
    arquivo: str
    metodos: list[MetodoIndexado] = field(default_factory=list)
    tabela_jpa: str | None = None


@dataclass
class TabelaSql:
    tabela: str
    operacao: str
    arquivo_origem: str


@dataclass
class ResultadoIndexacao:
    servico: str
    classes: int
    metodos: int
    tabelas_sql: int


def _texto(node: Node, src: bytes) -> str:
    return src[node.start_byte : node.end_byte].decode("utf-8", errors="replace")


def _normalizar(texto: str) -> str:
    return re.sub(r"\s+", " ", texto).strip()


def _arquivos(raiz: Path, extensao: str) -> list[Path]:
    encontrados = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames if d not in _DIRS_IGNORADOS]
        for nome in filenames:
            if nome.endswith(extensao):
                encontrados.append(Path(dirpath) / nome)
    return encontrados


# --- Java ---------------------------------------------------------------


def _pacote_java(root: Node, src: bytes) -> str | None:
    for filho in root.children:
        if filho.type == "package_declaration":
            for neto in filho.children:
                if neto.type == "scoped_identifier" or neto.type == "identifier":
                    return _texto(neto, src)
    return None


def _assinatura_metodo_java(node: Node, src: bytes) -> str:
    modificadores = next((c for c in node.children if c.type == "modifiers"), None)
    palavras_chave = []
    if modificadores:
        for c in modificadores.children:
            if c.type not in ("marker_annotation", "annotation"):
                palavras_chave.append(_texto(c, src))

    tipo_retorno = node.child_by_field_name("type")
    nome = node.child_by_field_name("name")
    parametros = node.child_by_field_name("parameters")

    partes = list(palavras_chave)
    if tipo_retorno is not None:
        partes.append(_texto(tipo_retorno, src))
    partes.append(_texto(nome, src) + _texto(parametros, src))
    return _normalizar(" ".join(partes))


def _tabela_jpa_classe(node: Node, src: bytes) -> str | None:
    """Nome da tabela em @Table(name="...") nos modificadores de uma
    class_declaration, se houver."""
    modificadores = next((c for c in node.children if c.type == "modifiers"), None)
    if modificadores is None:
        return None
    for anotacao in modificadores.children:
        if anotacao.type != "annotation":
            continue
        nome_anotacao = anotacao.child_by_field_name("name")
        if nome_anotacao is None or _texto(nome_anotacao, src) != "Table":
            continue
        argumentos = anotacao.child_by_field_name("arguments")
        if argumentos is None:
            return None
        for par in argumentos.children:
            if par.type != "element_value_pair":
                continue
            chave = par.child_by_field_name("key")
            valor = par.child_by_field_name("value")
            if chave is not None and valor is not None and _texto(chave, src) == "name":
                return _texto(valor, src).strip('"')
    return None


def _classes_no_arquivo_java(node: Node, src: bytes, pacote: str | None, arquivo: str) -> list[ClasseIndexada]:
    classes: list[ClasseIndexada] = []
    if node.type in _JAVA_TIPOS:
        nome_node = node.child_by_field_name("name")
        corpo = node.child_by_field_name("body")
        metodos: list[MetodoIndexado] = []
        if corpo is not None:
            for filho in corpo.children:
                if filho.type in ("method_declaration", "constructor_declaration"):
                    nome_metodo = filho.child_by_field_name("name")
                    metodos.append(
                        MetodoIndexado(
                            nome=_texto(nome_metodo, src) if nome_metodo else "<init>",
                            assinatura=_assinatura_metodo_java(filho, src),
                            linha=filho.start_point[0] + 1,
                        )
                    )
        classes.append(
            ClasseIndexada(
                nome=_texto(nome_node, src) if nome_node else "?",
                tipo=_JAVA_TIPOS[node.type],
                linguagem="java",
                pacote=pacote,
                arquivo=arquivo,
                metodos=metodos,
                tabela_jpa=_tabela_jpa_classe(node, src),
            )
        )
    for filho in node.children:
        classes.extend(_classes_no_arquivo_java(filho, src, pacote, arquivo))
    return classes


def _parse_arquivo_java(caminho: Path, arquivo_relativo: str) -> list[ClasseIndexada]:
    src = caminho.read_bytes()
    tree = _java_parser.parse(src)
    pacote = _pacote_java(tree.root_node, src)
    return _classes_no_arquivo_java(tree.root_node, src, pacote, arquivo_relativo)


# --- TypeScript / Angular -------------------------------------------------


def _assinatura_metodo_ts(node: Node, src: bytes) -> str:
    corpo = node.child_by_field_name("body")
    fim = corpo.start_byte if corpo is not None else node.end_byte
    return _normalizar(src[node.start_byte : fim].decode("utf-8", errors="replace"))


def _decorator_classe_ts(node: Node, src: bytes) -> str | None:
    """node é o pai do class_declaration; retorna o nome do decorator de
    classe (@Component etc.), se houver."""
    decorator = node.child_by_field_name("decorator")
    if decorator is None:
        return None
    for filho in decorator.children:
        if filho.type == "call_expression":
            funcao = filho.child_by_field_name("function")
            if funcao is not None:
                return _texto(funcao, src)
    return None


def _classes_no_arquivo_ts(node: Node, src: bytes, pai: Node | None, pacote: str, arquivo: str) -> list[ClasseIndexada]:
    classes: list[ClasseIndexada] = []
    if node.type == "class_declaration":
        nome_node = node.child_by_field_name("name")
        corpo = node.child_by_field_name("body")
        decorator_nome = _decorator_classe_ts(pai, src) if pai is not None else None
        tipo = _TS_DECORATOR_TIPO.get(decorator_nome, "classe")
        metodos: list[MetodoIndexado] = []
        if corpo is not None:
            for filho in corpo.children:
                if filho.type == "method_definition":
                    nome_metodo = filho.child_by_field_name("name")
                    metodos.append(
                        MetodoIndexado(
                            nome=_texto(nome_metodo, src) if nome_metodo else "?",
                            assinatura=_assinatura_metodo_ts(filho, src),
                            linha=filho.start_point[0] + 1,
                        )
                    )
        classes.append(
            ClasseIndexada(
                nome=_texto(nome_node, src) if nome_node else "?",
                tipo=tipo,
                linguagem="typescript",
                pacote=pacote,
                arquivo=arquivo,
                metodos=metodos,
            )
        )
    for filho in node.children:
        classes.extend(_classes_no_arquivo_ts(filho, src, node, pacote, arquivo))
    return classes


def _parse_arquivo_ts(caminho: Path, arquivo_relativo: str, pacote: str) -> list[ClasseIndexada]:
    src = caminho.read_bytes()
    tree = _ts_parser.parse(src)
    return _classes_no_arquivo_ts(tree.root_node, src, None, pacote, arquivo_relativo)


# --- SQL (migrations + queries nativas) -------------------------------------


def _tabelas_no_arquivo_sql(caminho: Path) -> list[tuple[str, str]]:
    texto = caminho.read_text(encoding="utf-8", errors="replace")
    resultado = []
    for palavra_chave, tabela in _SQL_TABELA_REGEX.findall(texto):
        prefixo = palavra_chave.strip().split()[0].upper()
        operacao = _SQL_OPERACAO_PREFIXO.get(prefixo, "outro")
        resultado.append((tabela, operacao))
    return resultado


def _tabelas_referenciadas_no_arquivo_sql(caminho: Path) -> set[str]:
    texto = caminho.read_text(encoding="utf-8", errors="replace")
    return {match.split(".")[-1].upper() for match in _SQL_REFERENCIA_TABELA_REGEX.findall(texto)}


# --- Orquestração ----------------------------------------------------------


def indexar_servico(
    servico: str, raiz_backend: Path, raiz_frontend: Path | None
) -> tuple[ResultadoIndexacao, list[ClasseIndexada], list[TabelaSql]]:
    """Indexa um serviço do zero e retorna classes/tabelas encontradas (sem
    gravar nada — quem chama decide onde persistir)."""
    classes: list[ClasseIndexada] = []
    tabelas: list[TabelaSql] = []

    for caminho in _arquivos(raiz_backend, ".java"):
        arquivo_relativo = str(caminho.relative_to(raiz_backend.parent).as_posix())
        for classe in _parse_arquivo_java(caminho, arquivo_relativo):
            classes.append(classe)
            if classe.tabela_jpa is not None:
                tabelas.append(TabelaSql(tabela=classe.tabela_jpa, operacao="entity_jpa", arquivo_origem=classe.arquivo))

    for caminho in _arquivos(raiz_backend, ".sql"):
        arquivo_relativo = str(caminho.relative_to(raiz_backend.parent).as_posix())
        for tabela, operacao in _tabelas_no_arquivo_sql(caminho):
            tabelas.append(TabelaSql(tabela=tabela, operacao=operacao, arquivo_origem=arquivo_relativo))
        for tabela in _tabelas_referenciadas_no_arquivo_sql(caminho):
            tabelas.append(TabelaSql(tabela=tabela, operacao="referencia_query", arquivo_origem=arquivo_relativo))

    if raiz_frontend is not None and raiz_frontend.exists():
        for caminho in _arquivos(raiz_frontend, ".ts"):
            if caminho.name.endswith(".spec.ts"):
                continue
            arquivo_relativo = str(caminho.relative_to(raiz_frontend.parent).as_posix())
            pacote = str(caminho.parent.relative_to(raiz_frontend).as_posix()) or "."
            for classe in _parse_arquivo_ts(caminho, arquivo_relativo, pacote):
                classes.append(classe)

    total_metodos = sum(len(c.metodos) for c in classes)
    resultado = ResultadoIndexacao(servico=servico, classes=len(classes), metodos=total_metodos, tabelas_sql=len(tabelas))
    return resultado, classes, tabelas


def salvar_indice_servico(servico: str, classes: list[ClasseIndexada], tabelas: list[TabelaSql]) -> Path:
    """Grava o índice do serviço em JSON dentro de indices/ (substitui o
    arquivo anterior — reindexação é sempre rebuild completo)."""
    INDICES_ROOT.mkdir(parents=True, exist_ok=True)
    caminho = INDICES_ROOT / f"codigo_fonte_{servico}.json"
    dados = {
        "servico": servico,
        "classes": [asdict(c) for c in classes],
        "tabelas_sql": [asdict(t) for t in tabelas],
    }
    caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
    return caminho


def indexar_pilotos(raiz_codigo: Path) -> list[ResultadoIndexacao]:
    """Indexa os serviços do piloto (SERVICOS_PILOTO) a partir de
    raiz_codigo, gravando o resultado em indices/codigo_fonte_{servico}.json."""
    resultados = []
    for servico, frontend_area in SERVICOS_PILOTO.items():
        raiz_backend = raiz_codigo / servico
        if not raiz_backend.exists():
            raise FileNotFoundError(f"Backend do serviço '{servico}' não encontrado em {raiz_backend}")
        raiz_frontend = None
        if frontend_area is not None:
            raiz_frontend = raiz_codigo / "front" / "packages" / "nimitz" / "src" / "app" / frontend_area
        resultado, classes, tabelas = indexar_servico(servico, raiz_backend, raiz_frontend)
        salvar_indice_servico(servico, classes, tabelas)
        resultados.append(resultado)
    return resultados
