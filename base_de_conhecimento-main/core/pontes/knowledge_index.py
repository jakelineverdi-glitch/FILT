"""Knowledge Index.

Resolve os candidatos de rotina (`caminho`, ex: "ERP » Fiscal » Base de Cálculo")
já extraídos de uma tarefa do Jira (ver `router.sugerir_rotinas_do_ticket`) para o
conteúdo já sincronizado localmente em `knowledge/confluence/` — sem chamada de
API, sem LLM, mesmo princípio determinístico dos outros módulos em `core/pontes/`.

Usa `knowledge/confluence/rotinas.md` (índice título -> arquivo, gerado por
`scripts/gerar_indice_rotinas.py`) como fonte de verdade do matching.
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

from core.gerenciadores.logger import registrar_log

_PROCESSO = "knowledge_index"

CONFLUENCE_ROOT = Path(__file__).resolve().parent.parent.parent / "knowledge" / "confluence"

_RE_ITEM_INDICE = re.compile(r"^-\s*\[(?P<titulo>.+?)\]\((?P<arquivo>.+?\.md)\)\s*$")

_indice_cache: list[tuple[str, str]] | None = None


def _normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", texto.lower()).strip()


def _carregar_indice_rotinas() -> list[tuple[str, str]]:
    """Retorna [(titulo 'A » B » C', arquivo relativo), ...], lido de
    rotinas.md. Cacheado em memória — o índice só muda quando o script de
    sincronização do Confluence roda, não durante a execução do pipeline."""
    global _indice_cache
    if _indice_cache is not None:
        return _indice_cache

    caminho_indice = CONFLUENCE_ROOT / "rotinas.md"
    if not caminho_indice.exists():
        _indice_cache = []
        return _indice_cache

    resultado = []
    for linha in caminho_indice.read_text(encoding="utf-8").split("\n"):
        m = _RE_ITEM_INDICE.match(linha.strip())
        if m:
            resultado.append((m.group("titulo").strip(), m.group("arquivo").strip()))

    _indice_cache = resultado
    return resultado


def _resolver_arquivo_local(caminho: str, indice: list[tuple[str, str]]) -> str | None:
    """Matching em 3 camadas (exato -> normalizado -> parcial). Ambiguidade
    (mais de um candidato no nível parcial) não decide sozinha — prefere não
    incluir nada a arriscar puxar conteúdo da rotina errada."""
    caminho_norm = _normalizar(caminho)

    for titulo, arquivo in indice:
        if titulo == caminho:
            return arquivo

    for titulo, arquivo in indice:
        if _normalizar(titulo) == caminho_norm:
            return arquivo

    segmentos = [s.strip() for s in caminho_norm.split("»") if s.strip()]
    candidatos = []
    for titulo, arquivo in indice:
        titulo_norm = _normalizar(titulo)
        if caminho_norm in titulo_norm or titulo_norm in caminho_norm:
            candidatos.append(arquivo)
        elif segmentos and all(seg in titulo_norm for seg in segmentos):
            candidatos.append(arquivo)

    if len(candidatos) == 1:
        return candidatos[0]
    if len(candidatos) > 1:
        registrar_log(_PROCESSO, f"'{caminho}': match ambíguo ({len(candidatos)} candidatos), nenhum usado")
    return None


def buscar_conteudo_rotinas(rotinas_sugeridas: list[tuple[str, str | None]]) -> list[str]:
    """Para cada (caminho, area) já extraído do ticket, resolve o arquivo local
    correspondente em knowledge/confluence/ e retorna o conteúdo. Sem match ->
    não inventa, só loga. Deduplica por arquivo (dois caminhos podem apontar
    para a mesma página)."""
    indice = _carregar_indice_rotinas()
    trechos: list[str] = []
    vistos: set[str] = set()

    for caminho, _area in rotinas_sugeridas:
        arquivo = _resolver_arquivo_local(caminho, indice)
        if arquivo is None:
            registrar_log(_PROCESSO, f"'{caminho}': nenhum arquivo local correspondente encontrado")
            continue
        if arquivo in vistos:
            continue
        vistos.add(arquivo)

        conteudo_path = CONFLUENCE_ROOT / arquivo
        if not conteudo_path.exists():
            registrar_log(_PROCESSO, f"'{caminho}' -> '{arquivo}': arquivo indexado mas não encontrado em disco")
            continue

        trechos.append(conteudo_path.read_text(encoding="utf-8"))

    return trechos
