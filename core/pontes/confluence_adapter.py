"""Confluence Adapter.

Busca páginas do Confluence Cloud diretamente pela API REST — mesmo
princípio do jira_adapter.py: determinístico, sem custo de LLM na busca,
cache em arquivo. Usa a mesma conta/token do Jira (JIRA_EMAIL,
JIRA_API_TOKEN), já que Confluence Cloud roda no mesmo site Atlassian,
só com o prefixo /wiki na URL.
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import requests
from dotenv import load_dotenv

from core.pontes.adf_utils import adf_para_texto
from core.pontes.cache_manager import CacheManager
from core.gerenciadores.logger import registrar_log

load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env")

_PROCESSO = "confluence_adapter"

# Uma sincronização real chama a API centenas de vezes seguidas (uma por
# página) — uma única falha de rede transitória (timeout, conexão)
# derrubando tudo é inaceitável. Retry com espera crescente (1s, 2s) antes
# de desistir de verdade.
_MAX_TENTATIVAS = 3
_TIMEOUT_SEGUNDOS = 20


@dataclass
class PaginaConfluence:
    id: str
    titulo: str
    versao: int
    conteudo: str


def _url_base() -> str:
    return os.environ["JIRA_BASE_URL"].rstrip("/") + "/wiki"


def _auth() -> tuple[str, str]:
    return (os.environ["JIRA_EMAIL"], os.environ["JIRA_API_TOKEN"])


def _get_com_retry(url: str, **kwargs) -> requests.Response:
    """GET com retry para erros de rede transitórios (timeout, conexão) —
    não repete em caso de erro HTTP de verdade (404, 401 etc.), só em falha
    de rede/timeout."""
    ultimo_erro: Exception | None = None

    for tentativa in range(1, _MAX_TENTATIVAS + 1):
        try:
            resp = requests.get(url, timeout=_TIMEOUT_SEGUNDOS, **kwargs)
            resp.raise_for_status()
            return resp
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as erro:
            ultimo_erro = erro
            if tentativa < _MAX_TENTATIVAS:
                espera = 2 ** (tentativa - 1)
                print(f"[confluence_adapter] falha de rede ({erro.__class__.__name__}), tentativa {tentativa}/{_MAX_TENTATIVAS}, retry em {espera}s")
                registrar_log(_PROCESSO, f"Falha de rede em {url} (tentativa {tentativa}/{_MAX_TENTATIVAS}): {erro}")
                time.sleep(espera)

    registrar_log(_PROCESSO, f"Falha definitiva após {_MAX_TENTATIVAS} tentativas em {url}: {ultimo_erro}")
    raise ultimo_erro


def buscar_metadado_pagina(page_id: str) -> dict:
    """Busca só id/título/versão — sem conteúdo, usado na checagem de
    atualização (mais leve que buscar_pagina). Sem o parâmetro
    body-format, a API já não inclui o corpo da página na resposta."""
    resp = _get_com_retry(
        f"{_url_base()}/api/v2/pages/{page_id}",
        auth=_auth(),
        headers={"Accept": "application/json"},
    )
    dado = resp.json()
    return {
        "id": dado["id"],
        "titulo": dado["title"],
        "versao": dado["version"]["number"],
    }


def _buscar_pagina_completa(page_id: str) -> dict:
    resp = _get_com_retry(
        f"{_url_base()}/api/v2/pages/{page_id}",
        params={"body-format": "ATLAS_DOC_FORMAT"},
        auth=_auth(),
        headers={"Accept": "application/json"},
    )
    return resp.json()


def buscar_pagina(page_id: str, forcar_atualizacao: bool = False) -> PaginaConfluence:
    cache = CacheManager()

    if not forcar_atualizacao and cache.has("confluence", page_id):
        cacheado = cache.get("confluence", page_id)
        metadado_atual = buscar_metadado_pagina(page_id)
        if metadado_atual["versao"] == cacheado["versao"]:
            print(f"[confluence_adapter] {page_id}: cache hit (versão não mudou)")
            return PaginaConfluence(**cacheado)
        print(f"[confluence_adapter] {page_id}: cache desatualizado (versão mudou), buscando de novo")

    print(f"[confluence_adapter] {page_id}: buscando via API")
    dado = _buscar_pagina_completa(page_id)

    corpo_bruto = dado.get("body", {}).get("atlas_doc_format", {}).get("value")
    conteudo = adf_para_texto(json.loads(corpo_bruto)) if corpo_bruto else ""

    pagina = PaginaConfluence(
        id=dado["id"],
        titulo=dado["title"],
        versao=dado["version"]["number"],
        conteudo=conteudo,
    )

    cache.set("confluence", page_id, asdict(pagina))

    return pagina


def _proximo_cursor(link_next: str | None) -> str | None:
    if not link_next:
        return None
    query = parse_qs(urlparse(link_next).query)
    valores = query.get("cursor")
    return valores[0] if valores else None


def listar_ids_filhas_diretas(page_id: str) -> list[str]:
    """Lista os IDs das páginas filhas DIRETAS de page_id (um nível),
    paginando via cursor até esgotar."""
    ids: list[str] = []
    cursor: str | None = None

    while True:
        params: dict[str, str | int] = {"limit": 50}
        if cursor:
            params["cursor"] = cursor

        resp = _get_com_retry(
            f"{_url_base()}/api/v2/pages/{page_id}/children",
            params=params,
            auth=_auth(),
            headers={"Accept": "application/json"},
        )
        dado = resp.json()

        ids.extend(filha["id"] for filha in dado.get("results", []))

        cursor = _proximo_cursor(dado.get("_links", {}).get("next"))
        if not cursor:
            break

    return ids


def listar_ids_descendentes(page_id_raiz: str) -> list[str]:
    """Lista, recursivamente, os IDs de TODAS as páginas descendentes de
    page_id_raiz (a raiz em si não entra na lista)."""
    descendentes: list[str] = []
    pendentes = [page_id_raiz]

    while pendentes:
        atual = pendentes.pop(0)
        filhas = listar_ids_filhas_diretas(atual)
        descendentes.extend(filhas)
        pendentes.extend(filhas)

    return descendentes
