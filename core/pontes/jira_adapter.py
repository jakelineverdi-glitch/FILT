"""Jira Adapter.

Busca issues do Jira Cloud diretamente pela API REST — determinístico, sem
depender de banco de dados. Ajustado a partir da versão original: a chamada
que registrava a busca em Postgres (`registrar_tarefa`) foi removida, já que
este projeto não usa banco de dados.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv

from core.pontes.adf_utils import adf_para_texto
from core.pontes.cache_manager import CacheManager
from core.gerenciadores.logger import registrar_log

_PROCESSO = "jira_adapter"

load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env")

CAMPOS = [
    "summary",
    "description",
    "comment",
    "customfield_10068",
    "customfield_10059",
    "customfield_10049",
    "customfield_10050",
    "customfield_10051",
    "customfield_10082",
]

TIPOS_VALIDADOS = {"Melhoria", "Bug"}

# Metadados padrão do Jira Cloud que nunca ajudam a gerar caso de teste — usados
# só no fallback fields=*all (tipos fora de TIPOS_VALIDADOS), quando não dá pra
# prever de antemão quais customfields desconhecidos importam (por isso denylist,
# não allowlist: o objetivo é capturar customfield_XXXXX novos, não um conjunto
# fixo).
CAMPOS_IGNORADOS_NO_FALLBACK = {
    "project", "issuetype", "status", "resolution", "priority",
    "reporter", "creator", "assignee", "assigneeType",
    "avatarUrls", "iconUrl", "self", "id", "key",
    "workratio", "watches", "votes", "subtasks", "issuelinks",
    "security", "aggregateprogress", "progress", "timetracking",
    "worklog", "attachment", "thumbnail",
    "lastViewed", "statuscategorychangedate",
    "created", "updated",
}


@dataclass
class IssueJira:
    chave: str
    tipo: str | None
    updated: str | None
    campos: dict[str, str]


def _renderizar_valor(valor: Any) -> str | None:
    if valor is None:
        return None
    if isinstance(valor, str):
        return valor if valor.strip() else None
    if isinstance(valor, (int, float, bool)):
        return str(valor)
    if isinstance(valor, dict):
        if valor.get("type") == "doc":
            texto = adf_para_texto(valor)
            return texto if texto.strip() else None
        if "comments" in valor:
            renderizados = [_renderizar_valor(c.get("body")) for c in valor.get("comments", [])]
            renderizados = [r for r in renderizados if r]
            return "\n---\n".join(renderizados) if renderizados else None
        if "displayName" in valor:
            return valor["displayName"]
        if "value" in valor and "id" in valor:
            return valor["value"]
        if "name" in valor and "id" in valor:
            return valor["name"]
        return None
    if isinstance(valor, list):
        if not valor:
            return None
        renderizados = [_renderizar_valor(v) for v in valor]
        renderizados = [r for r in renderizados if r]
        if not renderizados:
            return None
        return ", ".join(renderizados) if all("\n" not in r for r in renderizados) else "\n---\n".join(renderizados)
    return None


def _url_base() -> str:
    return os.environ["JIRA_BASE_URL"].rstrip("/")


def _auth() -> tuple[str, str]:
    return (os.environ["JIRA_EMAIL"], os.environ["JIRA_API_TOKEN"])


def _buscar_campo_updated(chave: str) -> str | None:
    resp = requests.get(
        f"{_url_base()}/rest/api/3/issue/{chave}",
        params={"fields": "updated"},
        auth=_auth(),
        headers={"Accept": "application/json"},
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json().get("fields", {}).get("updated")


def _buscar_issue_completa(chave: str) -> dict:
    resp = requests.get(
        f"{_url_base()}/rest/api/3/issue/{chave}",
        params={"fields": ",".join(CAMPOS + ["issuetype", "updated"])},
        auth=_auth(),
        headers={"Accept": "application/json"},
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()


def _buscar_issue_todos_campos(chave: str) -> dict:
    """Fallback para tipos de issue fora de TIPOS_VALIDADOS — busca todos os
    campos (fields=*all) em vez dos CAMPOS fixos, para não arriscar um furo de
    cobertura silencioso em tipos ainda não mapeados."""
    resp = requests.get(
        f"{_url_base()}/rest/api/3/issue/{chave}",
        params={"fields": "*all"},
        auth=_auth(),
        headers={"Accept": "application/json"},
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()


def _renderizar_campos_todos(fields: dict) -> dict[str, str]:
    campos_renderizados: dict[str, str] = {}
    for chave_campo, valor_bruto in fields.items():
        if chave_campo in CAMPOS_IGNORADOS_NO_FALLBACK:
            continue
        valor = _renderizar_valor(valor_bruto)
        if valor:
            campos_renderizados[chave_campo] = valor
    return campos_renderizados


def buscar_issue(chave: str, forcar_atualizacao: bool = False) -> IssueJira:
    cache = CacheManager()

    if not forcar_atualizacao and cache.has("jira", chave):
        cacheado = cache.get("jira", chave)
        updated_atual = _buscar_campo_updated(chave)
        if updated_atual == cacheado["updated"]:
            print(f"[jira_adapter] {chave}: cache hit (updated não mudou)")
            registrar_log(_PROCESSO, f"{chave}: cache hit (updated não mudou)")
            return IssueJira(**cacheado)
        print(f"[jira_adapter] {chave}: cache desatualizado (updated mudou), buscando de novo")
        registrar_log(_PROCESSO, f"{chave}: cache desatualizado, buscando de novo")

    print(f"[jira_adapter] {chave}: buscando via API")
    dado = _buscar_issue_completa(chave)
    fields = dado.get("fields", {})

    tipo = (fields.get("issuetype") or {}).get("name")
    if tipo and tipo not in TIPOS_VALIDADOS:
        print(
            f"[jira_adapter] AVISO: tipo de issue '{tipo}' não é Melhoria/Bug — "
            "mapeamento de campos fixo não validado para esse tipo, buscando "
            "todos os campos (fields=*all) para não arriscar furo de cobertura"
        )
        registrar_log(_PROCESSO, f"{chave}: tipo '{tipo}' não validado, buscando fields=*all")
        dado_completo = _buscar_issue_todos_campos(chave)
        fields = dado_completo.get("fields", {})
        campos_renderizados = _renderizar_campos_todos(fields)
    else:
        campos_renderizados = {}
        for campo in CAMPOS:
            valor = _renderizar_valor(fields.get(campo))
            if valor:
                campos_renderizados[campo] = valor

    issue = IssueJira(
        chave=dado["key"],
        tipo=tipo,
        updated=fields.get("updated"),
        campos=campos_renderizados,
    )

    cache.set("jira", chave, asdict(issue))

    registrar_log(_PROCESSO, f"{chave}: buscado via API (tipo={tipo}, {len(campos_renderizados)} campo(s))")

    return issue
