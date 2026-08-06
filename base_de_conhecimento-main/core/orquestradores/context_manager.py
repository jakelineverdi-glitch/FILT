"""Context Manager.

Agrega o resultado das pontes (Jira, roteamento, conhecimento local) num
único contexto pronto para o Prompt Builder consumir.

A versão original buscava trechos de conhecimento relevantes via busca
vetorial (embeddings + Postgres/pgvector) — removido aqui porque este
projeto não usa banco de dados. `trechos_conhecimento` é preenchido a partir
das rotinas sugeridas do ticket, resolvidas contra o conteúdo do Confluence
já sincronizado localmente (ver `core/pontes/knowledge_index.py`).
"""

from __future__ import annotations

from dataclasses import dataclass

from core.pontes.jira_adapter import IssueJira, buscar_issue
from core.pontes.knowledge_index import buscar_conteudo_rotinas
from core.gerenciadores.router import identificar_contexto, sugerir_rotinas_do_ticket


@dataclass
class ContextoTarefa:
    issue: IssueJira
    area: str | None
    trechos_conhecimento: list[str]
    rotinas_sugeridas: list[tuple[str, str | None]]


def montar_contexto(chave_jira: str) -> ContextoTarefa:
    issue = buscar_issue(chave_jira)
    rotinas_sugeridas = sugerir_rotinas_do_ticket(issue.campos, chave_jira)

    texto_busca = " ".join(
        parte
        for parte in (issue.campos.get("summary"), issue.campos.get("description"))
        if parte
    )

    area = identificar_contexto(texto_busca)

    trechos = buscar_conteudo_rotinas(rotinas_sugeridas)

    return ContextoTarefa(
        issue=issue, area=area, trechos_conhecimento=trechos, rotinas_sugeridas=rotinas_sugeridas
    )
