"""Confluence Sync.

Orquestra a sincronização da documentação do Confluence com a pasta local
knowledge/confluence/: `verificar_atualizacoes()` só confere metadado (versão) de
cada página, sem baixar conteúdo — leve, pode rodar a qualquer momento.
`sincronizar_paginas()` baixa e grava só o que for confirmado.

Log de cada execução em logs/confluence_sync.log (via
core/gerenciadores/logger.py, pasta não versionada).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

import yaml

from core.pontes.confluence_adapter import (
    buscar_metadado_pagina,
    buscar_pagina,
    listar_ids_descendentes,
)
from core.gerenciadores.logger import registrar_log

PROJETO_ROOT = Path(__file__).resolve().parent.parent.parent
CONFLUENCE_DIR = PROJETO_ROOT / "knowledge" / "confluence"

_PROCESSO = "confluence_sync"

_PADRAO_FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)

_SUBSTITUICOES_SLUG = {
    "á": "a", "à": "a", "ã": "a", "â": "a",
    "é": "e", "ê": "e",
    "í": "i",
    "ó": "o", "ô": "o", "õ": "o",
    "ú": "u",
    "ç": "c",
}


def _slug(texto: str) -> str:
    texto = texto.lower()
    for origem, destino in _SUBSTITUICOES_SLUG.items():
        texto = texto.replace(origem, destino)
    texto = re.sub(r"[^a-z0-9]+", "_", texto)
    return texto.strip("_")


def _caminho_arquivo(page_id: str, titulo: str) -> Path:
    return CONFLUENCE_DIR / f"{page_id}-{_slug(titulo)}.md"


@dataclass
class ItemVerificacao:
    page_id: str
    titulo: str
    situacao: str  # "nova", "atualizada", "sem_mudanca" ou "erro"
    caminho_local: Path | None


def _ler_frontmatter(arquivo: Path) -> dict:
    texto = arquivo.read_text(encoding="utf-8")
    match = _PADRAO_FRONTMATTER.match(texto)
    if not match:
        return {}
    return yaml.safe_load(match.group(1)) or {}


def _localizar_arquivo_local(page_id: str) -> Path | None:
    """Procura um arquivo local já existente para esse page_id (nome do
    arquivo começa com "{page_id}-")."""
    if not CONFLUENCE_DIR.exists():
        return None
    encontrados = list(CONFLUENCE_DIR.glob(f"{page_id}-*.md"))
    return encontrados[0] if encontrados else None


def verificar_atualizacoes(page_id_raiz: str) -> list[ItemVerificacao]:
    """Confere só o metadado (versão) de cada página — raiz + todas as
    descendentes — contra o que já existe localmente. Não baixa conteúdo."""
    ids = [page_id_raiz, *listar_ids_descendentes(page_id_raiz)]

    itens: list[ItemVerificacao] = []
    erros = 0

    for page_id in ids:
        try:
            metadado = buscar_metadado_pagina(page_id)
        except Exception as erro:  # noqa: BLE001 — falha de rede/API numa página não pode derrubar as outras
            print(f"[confluence_sync] AVISO: {page_id} falhou na verificação ({erro}) — pulando, tente de novo depois")
            registrar_log(_PROCESSO, f"ERRO ao verificar {page_id}: {erro}")
            itens.append(ItemVerificacao(page_id, f"(erro ao verificar: {page_id})", "erro", None))
            erros += 1
            continue

        arquivo_local = _localizar_arquivo_local(page_id)

        if arquivo_local is None:
            itens.append(ItemVerificacao(page_id, metadado["titulo"], "nova", None))
            continue

        frontmatter = _ler_frontmatter(arquivo_local)
        versao_local = frontmatter.get("confluence_versao")

        if versao_local is None or int(versao_local) < metadado["versao"]:
            itens.append(ItemVerificacao(page_id, metadado["titulo"], "atualizada", arquivo_local))
        else:
            itens.append(ItemVerificacao(page_id, metadado["titulo"], "sem_mudanca", arquivo_local))

    pendentes = sum(1 for i in itens if i.situacao not in ("sem_mudanca", "erro"))
    registrar_log(
        _PROCESSO,
        f"Verificação: {len(ids)} página(s) checada(s), {pendentes} com pendência, {erros} com erro.",
    )

    return itens


def sincronizar_paginas(itens: list[ItemVerificacao]) -> int:
    """Baixa e grava só os itens 'nova'/'atualizada' (itens com erro na
    verificação são pulados aqui também — tente rodar de novo depois).
    Retorna quantas páginas foram gravadas. Uma falha ao baixar uma página
    não interrompe as demais."""
    pendentes = [i for i in itens if i.situacao in ("nova", "atualizada")]

    CONFLUENCE_DIR.mkdir(parents=True, exist_ok=True)

    total_gravado = 0
    erros = 0

    for item in pendentes:
        try:
            pagina = buscar_pagina(item.page_id, forcar_atualizacao=True)
        except Exception as erro:  # noqa: BLE001 — falha numa página não pode travar a sincronização inteira
            print(f"[confluence_sync] AVISO: {item.page_id} falhou ao sincronizar ({erro}) — pulando, tente de novo depois")
            registrar_log(_PROCESSO, f"ERRO ao sincronizar {item.page_id}: {erro}")
            erros += 1
            continue

        arquivo_novo = _caminho_arquivo(pagina.id, pagina.titulo)

        # Se o título mudou, o nome do arquivo muda também — remove o antigo.
        if item.caminho_local and item.caminho_local != arquivo_novo and item.caminho_local.exists():
            item.caminho_local.unlink()

        agora = datetime.now().isoformat(timespec="seconds")

        texto = f"""---
confluence_page_id: {pagina.id}
confluence_versao: {pagina.versao}
titulo: "{pagina.titulo}"
status: ativa
sincronizado_em: {agora}
---

# {pagina.titulo}

{pagina.conteudo}
"""
        arquivo_novo.write_text(texto, encoding="utf-8")
        total_gravado += 1

    registrar_log(_PROCESSO, f"Sincronização: {total_gravado} página(s) atualizada(s)/criada(s), {erros} com erro.")

    return total_gravado


def marcar_paginas_removidas(ids_atuais: set[str]) -> int:
    """Marca (não apaga) arquivos locais cujo page_id não apareceu na
    listagem atual — provável página removida/movida do Confluence."""
    if not CONFLUENCE_DIR.exists():
        return 0

    total = 0

    for arquivo in CONFLUENCE_DIR.glob("*.md"):
        if arquivo.name in ("indice.md", "README.md", "rotinas.md"):
            continue

        page_id = arquivo.name.split("-", 1)[0]
        if page_id in ids_atuais:
            continue

        frontmatter = _ler_frontmatter(arquivo)
        if frontmatter.get("status") == "possivelmente_removida":
            continue

        texto = arquivo.read_text(encoding="utf-8")
        texto = texto.replace("status: ativa", "status: possivelmente_removida", 1)
        arquivo.write_text(texto, encoding="utf-8")
        total += 1

    if total:
        registrar_log(_PROCESSO, f"{total} página(s) marcada(s) como possivelmente removida(s).")

    return total
