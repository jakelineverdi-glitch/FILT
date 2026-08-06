"""Gera knowledge/confluence/rotinas.md — índice de rotinas do sistema,
organizado por caminho de menu, a partir dos títulos das páginas do
Confluence já sincronizadas (a maioria segue o padrão "A » B » C").

Agrupa pelo primeiro segmento do título (ex: "Cadastros", "Processos").
Páginas cujo título não segue esse padrão entram numa seção à parte.

Uso:
    python scripts/gerar_indice_rotinas.py
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import yaml  # noqa: E402

from core.gerenciadores.logger import registrar_log  # noqa: E402

PROJETO_ROOT = Path(__file__).resolve().parent.parent
CONFLUENCE_DIR = PROJETO_ROOT / "knowledge" / "confluence"
ROTINAS_PATH = CONFLUENCE_DIR / "rotinas.md"

# Ver core/pontes/database_helper.py para o motivo: no Windows, sys.stdout
# cai pro codepage cp1252 quando não é console interativo, corrompendo
# mensagens de log acentuadas mesmo vindo corretas.
if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

_PROCESSO = "indice_rotinas"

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

    grupos: dict[str, list[tuple[str, str]]] = defaultdict(list)
    sem_padrao: list[tuple[str, str]] = []

    for arquivo in sorted(CONFLUENCE_DIR.glob("*.md")):
        if arquivo.name in ("indice.md", "README.md", "rotinas.md"):
            continue

        frontmatter = _ler_frontmatter(arquivo)
        titulo = frontmatter.get("titulo")
        if not titulo:
            continue

        if "»" in titulo:
            grupo = titulo.split("»")[0].strip()
            grupos[grupo].append((titulo, arquivo.name))
        else:
            sem_padrao.append((titulo, arquivo.name))

    if not grupos and not sem_padrao:
        print("[AVISO] Nenhuma página sincronizada encontrada em knowledge/confluence/.")
        return

    linhas = [
        "# Índice de Rotinas do Sistema",
        "",
        'Índice gerado automaticamente por `scripts/gerar_indice_rotinas.py`, '
        'a partir dos títulos das páginas do Confluence já sincronizadas '
        '(padrão "A » B » C"). Não editar manualmente.',
        "",
    ]

    for grupo in sorted(grupos):
        linhas.append(f"## {grupo}")
        linhas.append("")
        for titulo, nome_arquivo in sorted(grupos[grupo]):
            linhas.append(f"- [{titulo}]({nome_arquivo})")
        linhas.append("")

    if sem_padrao:
        linhas.append("## Sem caminho identificado")
        linhas.append("")
        for titulo, nome_arquivo in sorted(sem_padrao):
            linhas.append(f"- [{titulo}]({nome_arquivo})")
        linhas.append("")

    ROTINAS_PATH.write_text("\n".join(linhas), encoding="utf-8")

    total = sum(len(v) for v in grupos.values()) + len(sem_padrao)
    print(f"[OK] Índice de rotinas gerado: {ROTINAS_PATH}")
    print(f"  Rotinas encontradas: {total} ({len(grupos)} grupo(s), {len(sem_padrao)} sem padrão)")

    registrar_log(_PROCESSO, f"rotinas.md gerado: {total} rotina(s), {len(grupos)} grupo(s)")


if __name__ == "__main__":
    gerar_indice()
