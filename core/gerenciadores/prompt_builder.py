"""Prompt Builder.

Seleciona só os módulos de prompts/ necessários para o caso em questão e
monta o prompt final, combinando com o contexto já recuperado (dado do
Jira, trechos de conhecimento, exemplos) — não envia tudo sempre.

Não chama o Claude. Só monta o texto. Sem dependência de banco de dados.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

PROMPTS_ROOT = Path(__file__).resolve().parent.parent.parent / "prompts"

# Ajustado para as áreas de domínio deste projeto (ver knowledge/dominio/).
AREAS_VALIDAS = {"fiscal", "contabil", "financeiro", "sped"}


@dataclass
class ContextoPrompt:
    jira_campos: dict[str, str] | None = None
    trechos_conhecimento: list[str] = field(default_factory=list)
    exemplos: list[str] = field(default_factory=list)


def selecionar_modulos(
    area: str | None = None,
    tem_jira: bool = False,
    tem_sql: bool = False,
    gerar_bdd: bool = False,
) -> list[str]:
    """Decide, de forma determinística, quais módulos de prompts/ entram."""
    modulos = ["base", "seguranca", "cache"]
    if tem_jira:
        modulos.append("jira")
    if tem_sql:
        modulos.append("sql")
    if gerar_bdd:
        modulos.append("bdd")
    if area and area in AREAS_VALIDAS:
        modulos.append(area)
    return modulos


def _ler_modulo(nome: str) -> str:
    caminho = PROMPTS_ROOT / f"{nome}.md"
    return caminho.read_text(encoding="utf-8")


def montar_prompt(modulos: list[str], contexto: ContextoPrompt | None = None) -> str:
    contexto = contexto or ContextoPrompt()

    partes = [_ler_modulo(m) for m in modulos]

    if contexto.jira_campos:
        secao_jira = "\n\n".join(f"### {campo}\n\n{valor}" for campo, valor in contexto.jira_campos.items())
        partes.append(f"# Contexto da Tarefa (Jira)\n\n{secao_jira}")

    if contexto.trechos_conhecimento:
        secao_conhecimento = "\n\n---\n\n".join(contexto.trechos_conhecimento)
        partes.append(f"# Conhecimento Relevante\n\n{secao_conhecimento}")

    if contexto.exemplos:
        secao_exemplos = "\n\n---\n\n".join(contexto.exemplos)
        partes.append(f"# Exemplos\n\n{secao_exemplos}")

    return "\n\n---\n\n".join(partes)
