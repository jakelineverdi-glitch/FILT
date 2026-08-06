"""Gera knowledge/confluence/indice.md a partir das páginas já
sincronizadas em knowledge/confluence/*.md — lista título, status e link
para cada uma.

Uso:
    python scripts/gerar_indice_confluence.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import yaml  # noqa: E402

from core.gerenciadores.logger import registrar_log  # noqa: E402

PROJETO_ROOT = Path(__file__).resolve().parent.parent
CONFLUENCE_DIR = PROJETO_ROOT / "knowledge" / "confluence"
INDICE_PATH = CONFLUENCE_DIR / "indice.md"

# Ver core/pontes/database_helper.py para o motivo: no Windows, sys.stdout
# cai pro codepage cp1252 quando não é console interativo, corrompendo
# mensagens de log acentuadas mesmo vindo corretas.
if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

_PROCESSO = "indice_confluence"

_PADRAO_FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def _ler_frontmatter(caminho: Path) -> dict:
    texto = caminho.read_text(encoding="utf-8")
    match = _PADRAO_FRONTMATTER.match(texto)
    if not match:
        return {}
    return yaml.safe_load(match.group(1)) or {}


def gerar_indice() -> None:
    if not CONFLUENCE_DIR.exists():
        print(f"[AVISO] Pasta não encontrada: {CONFLUENCE_DIR}")
        return

    paginas = []

    for arquivo in sorted(CONFLUENCE_DIR.glob("*.md")):
        if arquivo.name in ("indice.md", "README.md", "rotinas.md"):
            continue

        frontmatter = _ler_frontmatter(arquivo)
        titulo = frontmatter.get("titulo", arquivo.stem)
        status = frontmatter.get("status", "-")
        page_id = frontmatter.get("confluence_page_id", "-")

        paginas.append((titulo, status, page_id, arquivo.name))

    if not paginas:
        print("[AVISO] Nenhuma página sincronizada encontrada em knowledge/confluence/.")
        return

    linhas = [
        "# Índice — Documentação do Confluence",
        "",
        "Índice gerado automaticamente por `scripts/gerar_indice_confluence.py`. "
        "Não editar manualmente.",
        "",
        "| Título | Status | ID | Arquivo |",
        "|---|---|---|---|",
    ]

    for titulo, status, page_id, nome_arquivo in sorted(paginas):
        linhas.append(f"| [{titulo}]({nome_arquivo}) | {status} | {page_id} | {nome_arquivo} |")

    linhas.append("")

    INDICE_PATH.write_text("\n".join(linhas), encoding="utf-8")

    print(f"[OK] Índice gerado: {INDICE_PATH}")
    print(f"  Páginas encontradas: {len(paginas)}")

    registrar_log(_PROCESSO, f"knowledge/confluence/indice.md gerado: {len(paginas)} página(s)")


if __name__ == "__main__":
    gerar_indice()
