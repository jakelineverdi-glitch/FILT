"""Compara os casos de teste do campo "Casos de testes" (customfield_10050)
da tarefa no Jira com o que está registrado em
tarefas/<CHAVE>/casos_de_teste_<CHAVE>.md, e mostra um relatório do que
mudou (conteúdo, título, casos novos ou que não existem mais no Jira).

Por padrão já regrava casos_de_teste_<CHAVE>.md com o que vier do Jira
(preservando número e evidência de cada caso já existente) — use
--dry-run para só ver o relatório, sem gravar nada.

Uso:
    python scripts/validar_casos_de_teste.py NMTZ-11728
    python scripts/validar_casos_de_teste.py NMTZ-11728 --dry-run
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.gerenciadores.casos_teste_sync import sincronizar  # noqa: E402

# Ver core/pontes/database_helper.py para o motivo: no Windows, sys.stdout
# cai pro codepage cp1252 quando não é console interativo, corrompendo
# texto acentuado do relatório mesmo vindo correto do Jira.
if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chave", help="Chave da tarefa no Jira (ex: NMTZ-11728)")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Só mostra o relatório, não regrava casos_de_teste_<CHAVE>.md",
    )
    args = parser.parse_args()

    arquivo_casos = Path(__file__).resolve().parent.parent / "tarefas" / args.chave / f"casos_de_teste_{args.chave}.md"
    if not arquivo_casos.exists():
        print(f"[ERRO] {arquivo_casos} não existe — rode primeiro criar_pasta_tarefa.py {args.chave}")
        raise SystemExit(1)

    resultado, relatorio = sincronizar(args.chave, aplicar=not args.dry_run)

    print(relatorio)

    if args.dry_run:
        print("[DRY-RUN] Nenhum arquivo foi gravado.")
    elif any(p.situacao != "sem_mudanca" for p in resultado.pares):
        print(f"[OK] {arquivo_casos} atualizado.")
    else:
        print("[OK] Nenhuma mudança detectada — arquivo não precisou ser regravado.")


if __name__ == "__main__":
    main()
