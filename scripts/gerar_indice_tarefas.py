"""Gera TAREFAS.md na raiz, um índice de todas as pastas em tarefas/,
listando chave, área, status e quantidade de bugs encontrados — para achar
rapidamente uma tarefa já verificada antes, sem abrir pasta por pasta.

Lê o frontmatter de tarefas/<CHAVE>/tarefa_<CHAVE>.md (chave, tipo, area,
status) e conta "## Bug NN" em tarefas/<CHAVE>/bugs_<CHAVE>.md.

Uso:
    python scripts/gerar_indice_tarefas.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import yaml  # noqa: E402

from core.gerenciadores.logger import registrar_log  # noqa: E402

PROJETO_ROOT = Path(__file__).resolve().parent.parent
TAREFAS_DIR = PROJETO_ROOT / "tarefas"
INDICE_PATH = PROJETO_ROOT / "TAREFAS.md"

# Ver core/pontes/database_helper.py para o motivo: no Windows, sys.stdout
# cai pro codepage cp1252 quando não é console interativo, corrompendo
# mensagens de log acentuadas mesmo vindo corretas.
if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

_PROCESSO = "indice_tarefas"

_PADRAO_FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
_PADRAO_BUG = re.compile(r"^## Bug \d+", re.MULTILINE)


def _ler_frontmatter(caminho: Path) -> dict:
    texto = caminho.read_text(encoding="utf-8")
    match = _PADRAO_FRONTMATTER.match(texto)
    if not match:
        return {}
    return yaml.safe_load(match.group(1)) or {}


def _contar_bugs(pasta_tarefa: Path, chave: str) -> int:
    arquivo_bugs = pasta_tarefa / f"bugs_{chave}.md"
    if not arquivo_bugs.exists():
        return 0
    texto = arquivo_bugs.read_text(encoding="utf-8")
    return len(_PADRAO_BUG.findall(texto))


def gerar_indice() -> None:
    if not TAREFAS_DIR.exists():
        print(f"[AVISO] Pasta não encontrada: {TAREFAS_DIR}")
        return

    linhas_tabela = []

    for pasta_tarefa in sorted(TAREFAS_DIR.glob("*/")):
        if not pasta_tarefa.is_dir():
            continue

        chave = pasta_tarefa.name
        arquivo_tarefa = pasta_tarefa / f"tarefa_{chave}.md"

        if not arquivo_tarefa.exists():
            linhas_tabela.append((chave, "-", "-", "-", 0))
            continue

        frontmatter = _ler_frontmatter(arquivo_tarefa)
        area = frontmatter.get("area", "-")
        status = frontmatter.get("status", "-")
        tipo = frontmatter.get("tipo", "-")
        bugs = _contar_bugs(pasta_tarefa, chave)

        linhas_tabela.append((chave, tipo, area, status, bugs))

    if not linhas_tabela:
        print("[AVISO] Nenhuma tarefa encontrada em tarefas/.")
        return

    linhas = [
        "# Índice de Tarefas Verificadas",
        "",
        "Índice gerado automaticamente por `scripts/gerar_indice_tarefas.py`. "
        "Não editar manualmente.",
        "",
        "| Chave | Tipo | Área | Status | Bugs encontrados |",
        "|---|---|---|---|---|",
    ]

    for chave, tipo, area, status, bugs in linhas_tabela:
        caminho = f"tarefas/{chave}/"
        linhas.append(f"| [{chave}]({caminho}) | {tipo} | {area} | {status} | {bugs} |")

    linhas.append("")

    INDICE_PATH.write_text("\n".join(linhas), encoding="utf-8")

    print(f"[OK] Índice gerado: {INDICE_PATH}")
    print(f"  Tarefas encontradas: {len(linhas_tabela)}")

    registrar_log(_PROCESSO, f"TAREFAS.md gerado: {len(linhas_tabela)} tarefa(s)")


if __name__ == "__main__":
    gerar_indice()
