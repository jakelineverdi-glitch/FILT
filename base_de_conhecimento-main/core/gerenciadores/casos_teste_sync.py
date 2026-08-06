"""Casos de Teste Sync.

Compara os casos de teste registrados em tarefas/<CHAVE>/casos_de_teste_<CHAVE>.md
com o campo "Casos de testes" (customfield_10050) da tarefa no Jira — a analista
edita/adiciona casos direto lá, e este módulo detecta se os dois lados estão
sincronizados (mesmo número, título e passos Gherkin) ou se algo mudou, sem
precisar comparar manualmente caso por caso.

Casa os casos por número primeiro; se um número só existir de um lado, tenta achar
o par pelo título mais parecido do outro lado (mesma métrica de similaridade usada
em core/gerenciadores/test_validator.py) antes de considerar "novo"/"removido" de
verdade — cobre o caso de a analista inserir/remover um caso no meio, deslocando a
numeração dos seguintes.

Nunca apaga um caso que só exista no projeto — só marca (mesmo princípio do
`core/orquestradores/confluence_sync.py::marcar_paginas_removidas`), porque pode
ter evidência de execução já vinculada a ele.

O campo `customfield_10050` também pode conter, depois do bloco Gherkin de cada
caso, dados de apoio que a analista colou no Jira (tabela de notas/documentos
usados no teste, resultado observado, imagem) — não fazem parte da convenção
Gherkin-only de `casos_de_teste_<CHAVE>.md`, então não são copiados
automaticamente; só ficam sinalizados no relatório para revisão manual.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from core.gerenciadores.logger import registrar_log
from core.gerenciadores.test_validator import _similaridade
from core.pontes.jira_adapter import buscar_issue

PROJETO_ROOT = Path(__file__).resolve().parent.parent.parent
TAREFAS_DIR = PROJETO_ROOT / "tarefas"

_PROCESSO = "casos_teste_sync"

_CAMPO_JIRA = "customfield_10050"

# Abaixo disso, dois títulos são tratados como casos genuinamente diferentes
# (não uma renumeração do mesmo caso) — limiar mais permissivo que o de
# duplicação em test_validator.py (0.6) porque aqui comparamos só o título,
# não título+passos.
_LIMIAR_MATCH_TITULO = 0.4

# Tolera uma anotação parenétical opcional entre o número e o título (ex.:
# "Caso de Teste 04 (opcional, não exigido pelas fontes oficiais) - ..."),
# e captura tudo depois do bloco Gherkin até o próximo caso (ou fim do
# texto) como "extra" — evidência, tabela de dados, resultado esperado etc.
_PADRAO_CASO = re.compile(
    r"^Caso de Teste (?P<numero>\d{2})(?P<anotacao>\s*\(.*?\))?\s*-\s*(?P<titulo>.+?)\n"
    r"```\n(?P<passos>.*?)\n```"
    r"(?P<extra>.*?)"
    r"(?=\nCaso de Teste \d{2}|\Z)",
    re.MULTILINE | re.DOTALL,
)

_PADRAO_FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)

SITUACOES_COM_MUDANCA = ("conteudo_mudou", "anotacao_diferente", "novo_no_jira", "removido_do_jira")


@dataclass
class Caso:
    numero: str
    anotacao: str
    titulo: str
    passos: str
    extra: str


@dataclass
class ParComparado:
    situacao: str  # "sem_mudanca" | "conteudo_mudou" | "anotacao_diferente" | "novo_no_jira" | "removido_do_jira"
    numero_projeto: str | None
    numero_jira: str | None
    titulo: str
    caso_projeto: Caso | None
    caso_jira: Caso | None
    detalhe: str = ""


@dataclass
class ResultadoComparacao:
    chave: str
    cabecalho: str
    rodape: str
    pares: list[ParComparado] = field(default_factory=list)


def _extrair_casos(texto: str) -> list[Caso]:
    return [
        Caso(
            numero=m.group("numero"),
            anotacao=(m.group("anotacao") or "").strip(),
            titulo=m.group("titulo").strip(),
            passos=m.group("passos"),
            extra=m.group("extra").strip("\n"),
        )
        for m in _PADRAO_CASO.finditer(texto)
    ]


def _normalizar_passos(passos: str) -> str:
    linhas = [linha.strip() for linha in passos.strip().splitlines() if linha.strip()]
    return "\n".join(linhas)


def _arquivo_casos(chave: str) -> Path:
    return TAREFAS_DIR / chave / f"casos_de_teste_{chave}.md"


def _dividir_cabecalho_rodape(texto: str) -> tuple[str, str]:
    """Separa o que vem ANTES do primeiro 'Caso de Teste NN' (frontmatter +
    título da seção) do que vem DEPOIS do último bloco Gherkin — preservado
    tal como está, só os casos em si são recompostos."""
    primeiro = re.search(r"^Caso de Teste \d{2}", texto, re.MULTILINE)
    cabecalho = texto[: primeiro.start()] if primeiro else texto

    casos = _extrair_casos(texto)
    if not casos:
        return cabecalho, ""

    ultimo_fim = 0
    for m in _PADRAO_CASO.finditer(texto):
        ultimo_fim = m.end()
    rodape = texto[ultimo_fim:]
    return cabecalho, rodape


def _ler_casos_projeto(chave: str) -> tuple[str, str, list[Caso]]:
    texto = _arquivo_casos(chave).read_text(encoding="utf-8")
    cabecalho, rodape = _dividir_cabecalho_rodape(texto)
    return cabecalho, rodape, _extrair_casos(texto)


def _buscar_casos_jira(chave: str) -> list[Caso]:
    issue = buscar_issue(chave, forcar_atualizacao=True)
    texto = issue.campos.get(_CAMPO_JIRA, "")
    return _extrair_casos(texto)


def _comparar_par(caso_projeto: Caso, caso_jira: Caso, renumerado: bool = False) -> ParComparado:
    passos_iguais = _normalizar_passos(caso_projeto.passos) == _normalizar_passos(caso_jira.passos)
    titulo_igual = caso_projeto.titulo.strip() == caso_jira.titulo.strip()
    anotacao_igual = caso_projeto.anotacao.strip() == caso_jira.anotacao.strip()

    detalhes = []
    if renumerado:
        detalhes.append(f"casado por título — projeto usa {caso_projeto.numero}, Jira agora usa {caso_jira.numero}")
    if not titulo_igual:
        detalhes.append("título mudou")
    if not anotacao_igual:
        detalhes.append("anotação do título mudou (ex.: marcação de opcional)")
    if caso_jira.extra:
        detalhes.append(
            "Jira tem conteúdo adicional após o Gherkin (tabela de dados/resultado "
            "esperado/imagem) não copiado automaticamente — revisar manualmente"
        )
    if not passos_iguais and caso_projeto.extra:
        detalhes.append("passos mudaram — evidência já vinculada a este caso pode estar desatualizada")

    if not passos_iguais:
        situacao = "conteudo_mudou"
    elif not titulo_igual or not anotacao_igual:
        situacao = "anotacao_diferente"
    else:
        situacao = "sem_mudanca"

    return ParComparado(
        situacao=situacao,
        numero_projeto=caso_projeto.numero,
        numero_jira=caso_jira.numero,
        titulo=caso_jira.titulo,
        caso_projeto=caso_projeto,
        caso_jira=caso_jira,
        detalhe="; ".join(detalhes),
    )


def comparar(chave: str) -> ResultadoComparacao:
    cabecalho, rodape, casos_projeto = _ler_casos_projeto(chave)
    casos_jira = _buscar_casos_jira(chave)

    projeto_por_numero = {c.numero: c for c in casos_projeto}
    jira_por_numero = {c.numero: c for c in casos_jira}

    pares: list[ParComparado] = []
    projeto_usados: set[str] = set()
    jira_usados: set[str] = set()

    # Mesmo número nos dois lados não é garantia de ser o mesmo caso — pode
    # ser um caso novo no Jira reaproveitando por coincidência o número de um
    # caso antigo que saiu (ex.: caso 03 removido e um caso 03 novo,
    # completamente diferente, entrando no lugar). Só aceita o pareamento
    # direto por número se título OU passos ainda tiverem alguma
    # semelhança — senão, devolve os dois pro pool de "restantes" pra serem
    # tratados como novo/removido (ou casados por título com outro número).
    for numero in sorted(set(projeto_por_numero) & set(jira_por_numero)):
        caso_proj, caso_jira = projeto_por_numero[numero], jira_por_numero[numero]
        parecido = max(
            _similaridade(caso_proj.titulo, caso_jira.titulo),
            _similaridade(caso_proj.passos, caso_jira.passos),
        )
        if parecido >= _LIMIAR_MATCH_TITULO:
            pares.append(_comparar_par(caso_proj, caso_jira))
            projeto_usados.add(numero)
            jira_usados.add(numero)

    restantes_projeto = [c for c in casos_projeto if c.numero not in projeto_usados]
    restantes_jira = [c for c in casos_jira if c.numero not in jira_usados]

    for caso_jira in list(restantes_jira):
        melhor: Caso | None = None
        melhor_score = 0.0
        for caso_proj in restantes_projeto:
            score = _similaridade(caso_jira.titulo, caso_proj.titulo)
            if score > melhor_score:
                melhor_score = score
                melhor = caso_proj
        if melhor is not None and melhor_score >= _LIMIAR_MATCH_TITULO:
            pares.append(_comparar_par(melhor, caso_jira, renumerado=True))
            restantes_projeto.remove(melhor)
            restantes_jira.remove(caso_jira)

    for caso_proj in restantes_projeto:
        pares.append(
            ParComparado(
                situacao="removido_do_jira",
                numero_projeto=caso_proj.numero,
                numero_jira=None,
                titulo=caso_proj.titulo,
                caso_projeto=caso_proj,
                caso_jira=None,
            )
        )

    for caso_jira in restantes_jira:
        pares.append(
            ParComparado(
                situacao="novo_no_jira",
                numero_projeto=None,
                numero_jira=caso_jira.numero,
                titulo=caso_jira.titulo,
                caso_projeto=None,
                caso_jira=caso_jira,
            )
        )

    def _chave_ordenacao(par: ParComparado) -> str:
        return par.numero_projeto or par.numero_jira or "99"

    pares.sort(key=_chave_ordenacao)

    registrar_log(
        _PROCESSO,
        f"{chave}: {len(casos_projeto)} caso(s) no projeto, {len(casos_jira)} no Jira — "
        + ", ".join(
            f"{sum(1 for p in pares if p.situacao == s)} {s}"
            for s in ("sem_mudanca", "conteudo_mudou", "anotacao_diferente", "novo_no_jira", "removido_do_jira")
        ),
    )

    return ResultadoComparacao(chave=chave, cabecalho=cabecalho, rodape=rodape, pares=pares)


def gerar_relatorio(resultado: ResultadoComparacao) -> str:
    linhas = [f"# Comparação Jira x projeto — {resultado.chave}", ""]

    rotulos = {
        "sem_mudanca": "Sem mudança",
        "conteudo_mudou": "Conteúdo mudou",
        "anotacao_diferente": "Só título/anotação mudou",
        "novo_no_jira": "Novo no Jira (sem caso correspondente no projeto)",
        "removido_do_jira": "Só no projeto (sem cenário correspondente no Jira agora)",
    }

    for situacao in ("conteudo_mudou", "anotacao_diferente", "novo_no_jira", "removido_do_jira", "sem_mudanca"):
        do_grupo = [p for p in resultado.pares if p.situacao == situacao]
        if not do_grupo:
            continue
        linhas.append(f"## {rotulos[situacao]} ({len(do_grupo)})")
        linhas.append("")
        for par in do_grupo:
            numero = par.numero_projeto or par.numero_jira
            linhas.append(f"- Caso {numero} — {par.titulo}")
            if par.detalhe:
                linhas.append(f"  - {par.detalhe}")
        linhas.append("")

    return "\n".join(linhas).rstrip() + "\n"


def _formatar_bloco(numero: str, anotacao: str, titulo: str, passos: str, extra: str, aviso: str = "") -> str:
    bloco = ""
    if aviso:
        bloco += f"> {aviso}\n\n"
    anotacao_fmt = f" {anotacao.strip()}" if anotacao and not anotacao.startswith(" ") else anotacao
    bloco += f"Caso de Teste {numero}{anotacao_fmt} - {titulo}\n```\n{passos.strip()}\n```\n"
    if extra:
        bloco += f"\n{extra.strip()}\n"
    return bloco


def aplicar_atualizacao(resultado: ResultadoComparacao) -> str:
    """Monta o novo conteúdo de casos_de_teste_<CHAVE>.md a partir da
    comparação: casos que mudaram/sem mudança usam número e evidência do
    projeto (estáveis, ligados aos arquivos de evidência já numerados) com
    título/passos atualizados a partir do Jira; casos novos no Jira entram
    ao final com número sequencial novo; casos que não existem mais no Jira
    são mantidos, só marcados para revisão — nunca apagados."""
    agora = datetime.now().strftime("%Y-%m-%d")
    blocos: list[tuple[str, str]] = []  # (numero_para_ordenar, texto_do_bloco)

    numeros_usados = {
        int(p.numero_projeto) for p in resultado.pares if p.numero_projeto and p.numero_projeto.isdigit()
    }
    proximo_numero = max(numeros_usados, default=0) + 1

    for par in resultado.pares:
        if par.situacao == "removido_do_jira":
            c = par.caso_projeto
            assert c is not None
            aviso = f"⚠️ Não encontrado mais no Jira em {agora} — revisar se este caso ainda é válido."
            blocos.append((c.numero, _formatar_bloco(c.numero, c.anotacao, c.titulo, c.passos, c.extra, aviso)))
            continue

        if par.situacao == "novo_no_jira":
            c = par.caso_jira
            assert c is not None
            numero = f"{proximo_numero:02d}"
            proximo_numero += 1
            blocos.append((numero, _formatar_bloco(numero, c.anotacao, c.titulo, c.passos, "")))
            continue

        # sem_mudanca | conteudo_mudou | anotacao_diferente: mantém número e
        # evidência do projeto, conteúdo (título/anotação/passos) vem do Jira.
        c_proj, c_jira = par.caso_projeto, par.caso_jira
        assert c_proj is not None and c_jira is not None
        aviso = ""
        if par.situacao == "conteudo_mudou" and c_proj.extra:
            aviso = "⚠️ Passos atualizados a partir do Jira — confira se a evidência abaixo ainda é válida."
        blocos.append(
            (c_proj.numero, _formatar_bloco(c_proj.numero, c_jira.anotacao, c_jira.titulo, c_jira.passos, c_proj.extra, aviso))
        )

    blocos.sort(key=lambda item: item[0])

    corpo = "\n".join(bloco for _, bloco in blocos)
    return resultado.cabecalho.rstrip("\n") + "\n\n" + corpo.rstrip("\n") + "\n" + resultado.rodape


def sincronizar(chave: str, aplicar: bool = True) -> tuple[ResultadoComparacao, str]:
    """Compara e, se `aplicar`, já regrava casos_de_teste_<CHAVE>.md. Sempre
    retorna o relatório em texto (mesmo com aplicar=False, para revisão antes
    de decidir)."""
    resultado = comparar(chave)
    relatorio = gerar_relatorio(resultado)

    houve_mudanca = any(p.situacao != "sem_mudanca" for p in resultado.pares)

    if aplicar and houve_mudanca:
        novo_texto = aplicar_atualizacao(resultado)
        _arquivo_casos(chave).write_text(novo_texto, encoding="utf-8")
        registrar_log(_PROCESSO, f"{chave}: casos_de_teste_{chave}.md atualizado.")

    return resultado, relatorio
