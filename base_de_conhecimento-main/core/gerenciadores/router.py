"""Router.

Identifica, de forma determinística (sem chamar o Claude), a etapa de teste
e o contexto de negócio de uma solicitação, a partir de texto ou de campos
já conhecidos (ex: ambiente informado pelo usuário).

Classificação por palavra-chave fixa. A versão original também "aprendia"
com tickets processados, gravando candidatos aprovados em uma tabela do
Postgres — removido aqui porque este projeto não usa banco de dados. Se
essa necessidade aparecer, dá para reimplementar salvando as rotinas
aprovadas em um JSON dentro de `indices/`.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

ETAPAS = ("at", "homologacao_master", "producao")

# Ajustado para as áreas de domínio deste projeto (ver knowledge/dominio/).
CONTEXTO_KEYWORDS = {
    "fiscal": ["nf-e", "nfce", "sped", "icms", "ipi", "pis", "cofins", "ecd", "ecf"],
    "contabil": ["lançamento contábil", "plano de contas", "balancete", "partida dobrada"],
    "financeiro": ["contas a pagar", "contas a receber", "boleto", "conciliação"],
}

MICROSSERVICO_PARA_AREA = {
    "fiscal": "fiscal",
    "sped": "fiscal",
    "contabil": "contabil",
    "financeiro": "financeiro",
}

_CAMINHO_REGEX = re.compile(r"caminho\s*:\s*(.+)", re.IGNORECASE)
_MICROSSERVICO_REGEX = re.compile(r"microsservi[çc]os?", re.IGNORECASE)


@dataclass
class RotaIdentificada:
    etapa: str | None
    contexto: str | None


def identificar_etapa(texto: str) -> str | None:
    texto_lower = texto.lower()
    if "homologacao_master" in texto_lower or "homologação master" in texto_lower:
        return "homologacao_master"
    if "producao" in texto_lower or "produção" in texto_lower:
        return "producao"
    if " at " in f" {texto_lower} " or "ambiente de teste" in texto_lower:
        return "at"
    return None


def identificar_contexto(texto: str) -> str | None:
    texto_lower = texto.lower()
    for contexto, palavras in CONTEXTO_KEYWORDS.items():
        if any(p in texto_lower for p in palavras):
            return contexto
    return None


def rotear(texto: str) -> RotaIdentificada:
    return RotaIdentificada(etapa=identificar_etapa(texto), contexto=identificar_contexto(texto))


def extrair_caminhos(texto: str) -> list[str]:
    """Extrai o texto de cada linha 'Caminho: ...' (formato usado nas
    tarefas do Jira para indicar o menu/rotina do ERP)."""
    caminhos = []
    for linha in texto.split("\n"):
        m = _CAMINHO_REGEX.search(linha)
        if m:
            caminho = m.group(1).strip().rstrip(";.")
            if caminho:
                caminhos.append(caminho)
    return caminhos


def extrair_area_por_microsservico(texto: str) -> str | None:
    """Procura, perto de qualquer menção a 'microsserviço(s)', algum nome
    de microsserviço conhecido — best-effort."""
    linhas = texto.split("\n")
    for i, linha in enumerate(linhas):
        if not _MICROSSERVICO_REGEX.search(linha):
            continue
        trecho = "\n".join(linhas[i : i + 4]).lower()
        for nome_micro, area in MICROSSERVICO_PARA_AREA.items():
            if re.search(rf"\b{nome_micro}\b", trecho):
                return area
    return None


def sugerir_rotinas_do_ticket(campos: dict, origem_ticket: str) -> list[tuple[str, str | None]]:
    """Extrai candidatos de rotina->área de um ticket já buscado.

    Diferente da versão original, não persiste nada (não há fila em banco
    aqui) — só retorna os candidatos (rotina, área) para quem chamar decidir
    o que fazer com eles (ex: registrar manualmente em conhecimento/decisoes)."""
    description = campos.get("description") or ""
    texto_tecnico = "\n".join(
        filter(None, [campos.get("customfield_10059"), campos.get("customfield_10051")])
    )

    area = extrair_area_por_microsservico(texto_tecnico) or extrair_area_por_microsservico(description)
    caminhos = extrair_caminhos(description)

    return [(caminho, area) for caminho in caminhos]
