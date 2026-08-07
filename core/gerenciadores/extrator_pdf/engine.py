"""Motor genérico de extração de PDF estruturado em Markdown.

Não assume nada específico de manuais SPED — trabalha com o conceito
genérico de "unidade" (uma seção nomeada e numerada do documento, ex:
"Registro I157", "Artigo 5º", "Cláusula 3.2") agrupada opcionalmente sob um
"grupo" (ex: "Bloco I", "Capítulo 2"). Os padrões que reconhecem essas
unidades/grupos no texto, os rótulos usados no Markdown gerado e o
cabeçalho/rodapé a descartar são todos parte da `ConfiguracaoExtracao` — não
há nada de SPED hardcoded aqui.

Valores prontos para a família de manuais SPED/RFB (padrões de
Bloco/Registro, cabeçalho/rodapé da Receita Federal) ficam em
`valores_padrao_sped.py`, ao lado deste arquivo — reaproveitáveis por
qualquer extrator de manual SPED, mas não obrigatórios para outros PDFs.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError:
    raise SystemExit(
        "PyMuPDF não está instalado.\n"
        "Execute: pip install pymupdf"
    )

from core.gerenciadores.logger import registrar_log

_PROCESSO = "extrator_pdf"


# ============================================================
# CONFIGURAÇÃO POR DOCUMENTO
# ============================================================

@dataclass
class ConfiguracaoExtracao:
    # Onde ler e onde gravar
    pdf_padrao: Path
    knowledge_dir: Path

    # Reconhecimento de estrutura do documento (cada um com 2 grupos de
    # captura: código e descrição). Exemplo SPED em valores_padrao_sped.py.
    padrao_unidade: re.Pattern
    padrao_grupo: re.Pattern | None = None

    # Rótulos usados no Markdown/índice gerados. Para um manual SPED:
    # rotulo_unidade="Registro", rotulo_grupo="Bloco". Para outro tipo de
    # documento, use os termos que fizerem sentido (ex: "Artigo", "Capítulo").
    rotulo_unidade: str = "Unidade"
    rotulo_grupo: str = "Grupo"
    titulo_secao_grupos: str = "Grupos"

    # Nome da subpasta dentro de knowledge_dir onde as unidades são gravadas
    # (ex: "04_registros", seguindo a convenção já usada pela ECD).
    pasta_unidades: str = "unidades"

    # Marcadores que aparecem logo após o início REAL do conteúdo de uma
    # unidade (usados para distinguir o conteúdo de verdade de uma simples
    # referência/listagem em sumário). Lista vazia = não filtra (assume que
    # todo match de padrao_unidade já é o conteúdo real).
    marcadores_inicio_real: list[str] = field(default_factory=list)

    # Cabeçalho/rodapé repetido em toda página, a descartar.
    padroes_cabecalho_rodape: list[re.Pattern] = field(default_factory=list)

    # Frontmatter / metadados do documento fonte
    id_prefixo: str = "documento"
    dominio: list[str] = field(default_factory=list)
    fonte_nome: str = ""
    fonte_versao: str = ""
    fonte_atualizacao: str = ""
    assuntos_extra: list[str] = field(default_factory=list)
    tags_extra: list[str] = field(default_factory=list)

    # Índice
    id_indice: str = "documento-indice"
    titulo_indice: str = "Índice"
    titulo_h1: str = "Documento"
    grupos_descricao: dict[str, str] = field(default_factory=dict)

    # Nome exibido nos prints de execução
    nome_extrator: str = "EXTRATOR DE PDF"

    # Filtro piloto (opcional): processa só essas unidades por padrão, até
    # que --todos seja passado. Ver scripts/extrair_ecd.py.
    unidades_piloto: set[str] | None = None

    # Texto da nota "Regras de validação" gerada em cada unidade. Ex: "da
    # ECD", "do EFD ICMS/IPI". Se None, usa um texto genérico.
    nota_regras_validacao: str | None = None


# ============================================================
# UTILITÁRIOS
# ============================================================

def limpar_texto(texto: str) -> str:
    """Normaliza espaços e quebras de linha."""

    texto = texto.replace("\xa0", " ")

    # Remove espaços repetidos
    texto = re.sub(r"[ \t]+", " ", texto)

    # Remove excesso de linhas vazias
    texto = re.sub(r"\n{3,}", "\n\n", texto)

    return texto.strip()


def slug(texto: str) -> str:
    """Transforma texto em nome de arquivo."""

    texto = texto.lower()

    substituicoes = {
        "á": "a",
        "à": "a",
        "ã": "a",
        "â": "a",
        "é": "e",
        "ê": "e",
        "í": "i",
        "ó": "o",
        "ô": "o",
        "õ": "o",
        "ú": "u",
        "ç": "c",
    }

    for origem, destino in substituicoes.items():
        texto = texto.replace(origem, destino)

    texto = re.sub(r"[^a-z0-9]+", "_", texto)

    return texto.strip("_")


def garantir_pasta(path: Path):
    path.mkdir(parents=True, exist_ok=True)


# ============================================================
# EXTRAÇÃO DO PDF
# ============================================================

def extrair_pdf(pdf_path: Path) -> list[str]:
    """
    Extrai o texto do PDF página por página.

    Retorna uma lista onde cada posição representa uma página.
    """

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF não encontrado: {pdf_path}"
        )

    documento = fitz.open(pdf_path)

    paginas = []

    total_paginas = len(documento)

    for numero, pagina in enumerate(
        documento,
        start=1
    ):

        texto = pagina.get_text("text")

        texto = limpar_texto(texto)

        paginas.append(texto)

        print(
            f"[PDF] Página "
            f"{numero}/{total_paginas} extraída"
        )

    documento.close()

    return paginas


# ============================================================
# SUMÁRIO E CABEÇALHO/RODAPÉ (ruído a descartar)
# ============================================================

# Linhas de sumário/índice de PDF costumam terminar em pontos de
# preenchimento + número de página (".... 42") — comum à maioria dos
# documentos com sumário, não é específico de nenhum tipo de manual.
_PADRAO_SUMARIO = re.compile(r"\.{4,}\s*\d+\s*$")

# O rodapé de página ("...Página 141 de 235") também informa o número de
# página IMPRESSO no documento — diferente do número de página FÍSICO do
# arquivo PDF (que inclui folhas de rosto antes do conteúdo). Capturamos
# esse número antes de descartar a linha como rodapé.
_PADRAO_PAGINA_IMPRESSA = re.compile(r"Página\s+(\d+)\s+de\s+\d+")


def _e_linha_sumario(linha: str) -> bool:
    """Linhas do sumário/índice do PDF: título seguido de pontos de
    preenchimento e o número de página do sumário — não é o corpo real
    da unidade, mesmo quando casa com os padrões de unidade/grupo."""

    return bool(_PADRAO_SUMARIO.search(linha))


def _e_cabecalho_ou_rodape(linha: str, padroes: list[re.Pattern]) -> bool:
    """Cabeçalho/rodapé que se repete em toda página do documento — não é
    conteúdo da unidade."""

    return any(padrao.search(linha) for padrao in padroes)


# ============================================================
# EXTRAÇÃO DAS UNIDADES
# ============================================================

def extrair_unidades(paginas: list[str], config: ConfiguracaoExtracao) -> dict:
    """
    Identifica unidades dentro do documento, usando os padrões da config.

    Retorna:

    {
        "I157": {
            "codigo": "I157",
            "descricao": "...",
            "grupo": "I",
            "pagina_inicio": 140,
            "conteudo": [...]
        }
    }
    """

    unidades: dict = {}

    grupo_atual = None
    unidade_atual = None

    # Mapeia página física do arquivo -> página impressa no rodapé do
    # documento (ver _PADRAO_PAGINA_IMPRESSA).
    pagina_impressa_por_fisica: dict[int, int] = {}

    # Achata (página, linha) para permitir espiar as próximas linhas antes
    # de decidir se um match de padrao_unidade é o início real do conteúdo
    # detalhado ou só uma referência/listagem (ver _inicio_real_unidade).
    linhas_com_pagina: list[tuple[int, str]] = []
    for pagina_numero, pagina in enumerate(paginas, start=1):
        for linha in pagina.splitlines():
            linha_limpa = linha.strip()
            if linha_limpa:
                linhas_com_pagina.append((pagina_numero, linha_limpa))

    marcadores_regex = (
        re.compile("|".join(config.marcadores_inicio_real), re.IGNORECASE)
        if config.marcadores_inicio_real
        else None
    )

    def _inicio_real_unidade(indice: int) -> bool:
        """Sem marcadores configurados, assume que todo match é conteúdo
        real. Com marcadores, só considera início real se um deles aparecer
        nas linhas seguintes (distingue conteúdo de verdade de uma simples
        referência em sumário/listagem — ver docstring de marcadores_inicio_real)."""

        if marcadores_regex is None:
            return True

        for _, linha_seguinte in linhas_com_pagina[indice + 1 : indice + 15]:
            if marcadores_regex.search(linha_seguinte):
                return True
        return False

    for indice, (pagina_numero, linha_limpa) in enumerate(linhas_com_pagina):

        # ------------------------------------------------
        # CABEÇALHO/RODAPÉ (repete em toda página, descartar)
        # ------------------------------------------------

        match_pagina_impressa = _PADRAO_PAGINA_IMPRESSA.search(linha_limpa)
        if match_pagina_impressa:
            pagina_impressa_por_fisica[pagina_numero] = int(match_pagina_impressa.group(1))

        if _e_cabecalho_ou_rodape(linha_limpa, config.padroes_cabecalho_rodape):
            continue

        # ------------------------------------------------
        # GRUPO
        # ------------------------------------------------

        if config.padrao_grupo is not None:
            match_grupo = config.padrao_grupo.search(linha_limpa)
            if match_grupo and not _e_linha_sumario(linha_limpa):
                grupo_atual = match_grupo.group(1).upper()

        # ------------------------------------------------
        # UNIDADE
        # ------------------------------------------------

        match_unidade = config.padrao_unidade.search(linha_limpa)

        if match_unidade:

            if _e_linha_sumario(linha_limpa) or not _inicio_real_unidade(indice):
                # Entrada do sumário ou de uma listagem — ignora, não é o
                # início do conteúdo detalhado.
                continue

            codigo = match_unidade.group(1).upper()
            descricao = match_unidade.group(2).strip()

            if codigo not in unidades:

                # Fallback quando não há grupo_atual detectado ainda: usa a
                # primeira letra do código como grupo — convenção comum em
                # layouts SPED (I157 -> grupo I), mas inofensivo como
                # fallback genérico (só é usado se a linha "Grupo X:" não
                # apareceu antes desta unidade).
                grupo = grupo_atual or (codigo[0] if config.padrao_grupo is not None else None)

                unidades[codigo] = {
                    "codigo": codigo,
                    "descricao": descricao,
                    "grupo": grupo,
                    "pagina_inicio": pagina_numero,
                    "conteudo": [],
                }

                unidade_atual = codigo

            continue

        # ------------------------------------------------
        # CONTEÚDO
        # ------------------------------------------------

        if unidade_atual:
            unidades[unidade_atual]["conteudo"].append(linha_limpa)

    # Troca a página física registrada pela página impressa no rodapé do
    # documento, quando disponível (páginas sem rodapé reconhecido, como
    # folhas de rosto, mantêm a página física como fallback).
    for unidade in unidades.values():
        pagina_fisica = unidade["pagina_inicio"]
        unidade["pagina_inicio"] = pagina_impressa_por_fisica.get(pagina_fisica, pagina_fisica)

    return unidades


# ============================================================
# RECONSTRUÇÃO DE PARÁGRAFOS
# ============================================================

_FIM_DE_FRASE = re.compile(r"[.:;!?]$")


def _reconstruir_paragrafos(linhas: list[str]) -> list[str]:
    """Junta linhas fragmentadas (uma célula de tabela por linha, efeito da
    extração do PyMuPDF) em frases mais completas: linhas que não terminam
    em pontuação de fim de frase são coladas com espaço à linha seguinte."""

    paragrafos = []
    atual = []

    for linha in linhas:
        atual.append(linha)
        if _FIM_DE_FRASE.search(linha):
            paragrafos.append(" ".join(atual))
            atual = []

    if atual:
        paragrafos.append(" ".join(atual))

    return paragrafos


def _remover_paragrafos_duplicados(paragrafos: list[str]) -> list[str]:
    """Remove blocos de texto idênticos que se repetem (efeito comum de
    tabelas cujo cabeçalho é reimpresso ao continuar em outra página)."""

    vistos = set()
    resultado = []

    for paragrafo in paragrafos:
        chave = paragrafo.strip()
        if len(chave) > 30 and chave in vistos:
            continue
        if len(chave) > 30:
            vistos.add(chave)
        resultado.append(paragrafo)

    return resultado


# ============================================================
# GERAÇÃO DO MARKDOWN
# ============================================================

def gerar_markdown_unidade(config: ConfiguracaoExtracao, unidade: dict) -> str:

    codigo = unidade["codigo"]
    descricao = unidade["descricao"]
    grupo = unidade["grupo"]
    pagina = unidade["pagina_inicio"]

    paragrafos = _reconstruir_paragrafos(unidade["conteudo"])
    paragrafos = _remover_paragrafos_duplicados(paragrafos)

    conteudo = "\n\n".join(paragrafos)

    hoje = date.today().isoformat()

    assuntos_lista = list(config.assuntos_extra)
    tags_lista = list(config.tags_extra)
    if grupo is not None:
        assuntos_lista.append(f"{config.rotulo_grupo} {grupo}")
        tags_lista.append(f"{config.rotulo_grupo.lower()}_{grupo.lower()}")
    assuntos_lista.append(f"{config.rotulo_unidade} {codigo}")
    tags_lista.append(f"{config.rotulo_unidade.lower()}_{codigo.lower()}")

    assuntos = "\n".join(f"  - {a}" for a in assuntos_lista)
    tags = "\n".join(f"  - {t}" for t in tags_lista)
    dominio = "\n".join(f"  - {d}" for d in config.dominio)

    nota_regras_validacao = (
        f"> A preencher a partir das regras de validação {config.nota_regras_validacao}."
        if config.nota_regras_validacao
        else "> A preencher a partir das regras de validação."
    )

    texto = f"""---
id: {config.id_prefixo}-{codigo.lower()}
titulo: "{descricao}"
tipo: DOCUMENTACAO
status: PENDENTE

dominio:
{dominio}

assuntos:
{assuntos}

tags:
{tags}

fonte:
  tipo: documento_oficial
  nome: "{config.fonte_nome}"
  versao: "{config.fonte_versao}"
  atualizacao: "{config.fonte_atualizacao}"
  pagina_inicio: {pagina}

criado_em: {hoje}
atualizado_em: {hoje}
---

# {config.rotulo_unidade} {codigo}

## Descrição

{descricao}

## Documentação oficial

{conteudo}

## Regras de validação

{nota_regras_validacao}

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
"""

    return texto


# ============================================================
# GERAÇÃO DO ÍNDICE
# ============================================================

def gerar_indice(config: ConfiguracaoExtracao, unidades: dict) -> str:

    hoje = date.today().isoformat()

    linhas = [
        "---",
        f"id: {config.id_indice}",
        f"titulo: {config.titulo_indice}",
        "tipo: DOCUMENTACAO",
        "status: APROVADO",
        "",
        "dominio:",
        *[f"  - {d}" for d in config.dominio],
        "",
        "fonte:",
        "  tipo: documento_oficial",
        f'  nome: "{config.fonte_nome}"',
        f'  versao: "{config.fonte_versao}"',
        f'  atualizacao: "{config.fonte_atualizacao}"',
        "",
        f"criado_em: {hoje}",
        f"atualizado_em: {hoje}",
        "---",
        "",
        f"# {config.titulo_h1}",
        "",
        f"## {config.rotulo_unidade}s disponíveis",
        "",
    ]

    for codigo in sorted(unidades):

        unidade = unidades[codigo]

        if config.padrao_grupo is not None:
            grupo = unidade["grupo"] or "desconhecido"
            caminho = (
                f"{config.pasta_unidades}/"
                f"{config.rotulo_grupo.lower()}_{grupo.lower()}/"
                f"{codigo.lower()}.md"
            )
        else:
            caminho = f"{config.pasta_unidades}/{codigo.lower()}.md"

        linhas.append(
            f"- [{codigo}]({caminho}) — "
            f"{unidade['descricao']}"
        )

    if config.grupos_descricao:
        linhas.extend(["", f"## {config.titulo_secao_grupos}", ""])
        for letra, descricao_grupo in config.grupos_descricao.items():
            linhas.append(f"- {config.rotulo_grupo} {letra} — {descricao_grupo}")

    linhas.extend([
        "",
        "## Fonte",
        "",
        f"{config.fonte_nome}.",
        f"Atualização: {config.fonte_atualizacao}.",
        "",
    ])

    return "\n".join(linhas)


# ============================================================
# EXECUÇÃO
# ============================================================

def executar(config: ConfiguracaoExtracao, pdf_path: Path, todos: bool = False) -> None:

    print()
    print("=" * 70)
    print(config.nome_extrator)
    print(config.fonte_nome)
    print("=" * 70)
    print()

    garantir_pasta(config.knowledge_dir)

    registrar_log(_PROCESSO, f"{config.nome_extrator}: iniciado ({pdf_path.name})")

    # --------------------------------------------------------
    # 1. EXTRAIR PDF
    # --------------------------------------------------------

    print("[1/4] Extraindo PDF...")
    print()

    paginas = extrair_pdf(pdf_path)

    # --------------------------------------------------------
    # 2. IDENTIFICAR UNIDADES
    # --------------------------------------------------------

    print()
    print("[2/4] Identificando unidades...")
    print()

    unidades = extrair_unidades(paginas, config)

    print()
    print(f"Unidades identificadas no PDF: {len(unidades)}")

    if not todos and config.unidades_piloto:
        unidades = {
            codigo: unidade
            for codigo, unidade in unidades.items()
            if codigo in config.unidades_piloto
        }
        print(
            f"Filtrando para a(s) unidade(s) piloto {sorted(config.unidades_piloto)}: "
            f"{len(unidades)} encontrada(s). Use --todos para processar o documento inteiro."
        )

    # --------------------------------------------------------
    # 3. GERAR MARKDOWN
    # --------------------------------------------------------

    print()
    print("[3/4] Gerando arquivos Markdown...")
    print()

    total = 0

    for codigo, unidade in unidades.items():

        if config.padrao_grupo is not None:
            grupo = unidade["grupo"] or "desconhecido"
            pasta = config.knowledge_dir / config.pasta_unidades / f"{config.rotulo_grupo.lower()}_{grupo.lower()}"
        else:
            pasta = config.knowledge_dir / config.pasta_unidades

        garantir_pasta(pasta)

        arquivo = pasta / f"{codigo.lower()}.md"

        conteudo = gerar_markdown_unidade(config, unidade)

        arquivo.write_text(conteudo, encoding="utf-8")

        total += 1

        print(f"[OK] {codigo} -> {arquivo}")

    # --------------------------------------------------------
    # 4. GERAR ÍNDICE
    # --------------------------------------------------------

    print()
    print("[4/4] Gerando índice...")
    print()

    indice = gerar_indice(config, unidades)

    indice_path = config.knowledge_dir / "indice.md"

    indice_path.write_text(indice, encoding="utf-8")

    # --------------------------------------------------------
    # FINAL
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("EXTRAÇÃO CONCLUÍDA")
    print("=" * 70)
    print()
    print(f"Unidades geradas: {total}")
    print(f"Índice: {indice_path}")
    print()

    registrar_log(_PROCESSO, f"{config.nome_extrator}: concluído, {total} unidade(s) geradas")
