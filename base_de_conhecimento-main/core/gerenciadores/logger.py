"""Logger de processos (execução).

Log de arquivo por processo, mais um log geral consolidado: cada processo
(Jira, banco, extração de PDF, geração de caso de teste, etc.) grava seu
próprio histórico em `logs/<processo>.log`, e a mesma linha também aparece
em `logs/geral.log` (prefixada com o nome do processo), para conferir tudo
em ordem cronológica num só lugar sem precisar abrir arquivo por arquivo.

`logs/` não é versionado (ver .gitignore) — é histórico de execução local,
não conhecimento.

Ainda NÃO está ligado a nenhum script existente (Jira, banco, extração de
PDF, geração de caso de teste, índices) — é só a infraestrutura, pronta
pra ser adotada processo por processo depois. `confluence_sync.py` já
tinha seu próprio log (`_registrar_log`), escrito antes deste módulo
existir — não foi migrado pra cá ainda.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

LOGS_DIR = Path(__file__).resolve().parent.parent.parent / "logs"

NOME_LOG_GERAL = "geral"


def registrar_log(processo: str, mensagem: str) -> None:
    """Grava uma linha (com timestamp) em logs/<processo>.log e também em
    logs/geral.log, prefixada com o nome do processo."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    agora = datetime.now().isoformat(timespec="seconds")

    with (LOGS_DIR / f"{processo}.log").open("a", encoding="utf-8") as f:
        f.write(f"[{agora}] {mensagem}\n")

    with (LOGS_DIR / f"{NOME_LOG_GERAL}.log").open("a", encoding="utf-8") as f:
        f.write(f"[{agora}] [{processo}] {mensagem}\n")
