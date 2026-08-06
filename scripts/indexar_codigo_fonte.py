"""Indexa o código-fonte do ERP (Source Code Analyzer).

Piloto: fiscal, contabil, sped, financeiro (ver
core/gerenciadores/source_analyzer.py, SERVICOS_PILOTO). Lê SOURCE_CODE_PATH
do .env; espera encontrar uma subpasta "nimitz" com um diretório por
microsserviço (ex: SOURCE_CODE_PATH/nimitz/fiscal) — se SOURCE_CODE_PATH já
apontar direto para essa estrutura (sem a subpasta "nimitz"), também
funciona.

O resultado é gravado em indices/codigo_fonte_{servico}.json (sem banco de
dados).

Uso:
    python scripts/indexar_codigo_fonte.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

from core.gerenciadores.source_analyzer import indexar_pilotos  # noqa: E402


def _localizar_raiz_codigo() -> Path:
    base = os.environ.get("SOURCE_CODE_PATH")
    if not base:
        print("SOURCE_CODE_PATH não configurado no .env.")
        sys.exit(1)
    base_path = Path(base)
    if (base_path / "nimitz").exists():
        return base_path / "nimitz"
    return base_path


def main() -> None:
    raiz_codigo = _localizar_raiz_codigo()
    if not raiz_codigo.exists():
        print(f"Caminho do código-fonte não encontrado: {raiz_codigo}")
        sys.exit(1)

    print(f"Indexando a partir de {raiz_codigo}...\n")
    for resultado in indexar_pilotos(raiz_codigo):
        print(
            f"{resultado.servico}: {resultado.classes} classes, "
            f"{resultado.metodos} métodos, {resultado.tabelas_sql} tabelas SQL"
        )


if __name__ == "__main__":
    main()
