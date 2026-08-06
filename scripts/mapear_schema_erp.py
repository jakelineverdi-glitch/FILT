"""Mapeia o schema real do banco MySQL do ERP (homologação) para as tabelas
relevantes de fiscal/contábil/financeiro/SPED, gerando
knowledge/investigacao/banco_dados/schema/*.md.

Só leitura via information_schema — nunca dado de negócio, só estrutura
(tabelas, colunas, tipos, comentários, chaves estrangeiras). O servidor tem
~189 bancos `CLIENTE_<numero>` (um por cliente do ERP) com o mesmo schema
replicado — o mapeamento usa um deles como referência (ver `--banco`).

Uso:
    python scripts/mapear_schema_erp.py [--banco CLIENTE_100731]
"""

from __future__ import annotations

import argparse
import os
import sys
from collections import OrderedDict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pymysql  # noqa: E402
import pymysql.cursors  # noqa: E402
from dotenv import load_dotenv  # noqa: E402

from core.gerenciadores.logger import registrar_log  # noqa: E402

PROJETO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = PROJETO_ROOT / "knowledge" / "investigacao" / "banco_dados" / "schema"

load_dotenv(PROJETO_ROOT / ".env")

# Ver core/pontes/database_helper.py para o motivo: no Windows, sys.stdout
# cai pro codepage cp1252 quando não é console interativo, corrompendo
# comentários de tabela/coluna acentuados mesmo vindo corretos do banco.
if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

_PROCESSO = "mapear_schema_erp"

# Tenant real com dados (CLIENTE_0 é o banco-modelo, vazio) usado só como
# referência de estrutura — o schema é replicado entre os bancos CLIENTE_*.
BANCO_PADRAO = "CLIENTE_100731"

GRUPOS: "OrderedDict[str, tuple[str, list[str]]]" = OrderedDict(
    [
        (
            "fiscal",
            (
                "Fiscal — Notas Fiscais e Tributação",
                [
                    "NOTA_FISCAL",
                    "NOTA_FISCAL_ITEM",
                    "NOTA_FISCAL_ITEM_IMPOSTO",
                    "NOTA_FISCAL_ELETRONICA",
                    "NOTA_FISCAL_REFERENCIA",
                    "TRIBUTACAO_DETALHE",
                    "CONTROLE_EMISSAO_NOTA_FISCAL_PROPRIA",
                ],
            ),
        ),
        (
            "contabil",
            (
                "Contábil — Lançamentos e Saldos",
                [
                    "LANCAMENTO",
                    "LANCAMENTO_DETALHE",
                    "LANCAMENTO_AUXILIAR_DETALHE",
                    "SALDO_DIA_ANALITICA",
                    "SALDO_MES_ANALITICA",
                    "RATEIO",
                    "RATEIO_DETALHE",
                ],
            ),
        ),
        (
            "financeiro",
            (
                "Financeiro — Contas a Pagar/Receber",
                [
                    "DOCUMENTO_FINANCEIRO",
                    "DOCUMENTO_FINANCEIRO_BAIXA",
                    "DOCUMENTO_FINANCEIRO_BAIXA_ACERTO",
                    "DOCUMENTO_FINANCEIRO_LANCAMENTO_DETALHE",
                    "RECIBO",
                    "NOTA_FISCAL_DOCUMENTO_FINANCEIRO",
                ],
            ),
        ),
        (
            "sped",
            (
                "SPED — Ajustes de Apuração",
                [
                    "AJUSTE_APURACAO_ICMS",
                    "AJUSTE_APURACAO_IPI",
                    "AJUSTE_APURACAO_PIS_PASEP",
                    "AJUSTE_APURACAO_COFINS",
                ],
            ),
        ),
        (
            "cadastros_apoio",
            (
                "Cadastros de Apoio",
                ["PESSOA", "ITEM"],
            ),
        ),
    ]
)


def _conectar():
    return pymysql.connect(
        host=os.environ["ERP_DB_HOST"],
        port=int(os.environ.get("ERP_DB_PORT", 3306)),
        user=os.environ["ERP_DB_USER"],
        password=os.environ["ERP_DB_PASSWORD"],
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=15,
    )


def _buscar_tabela(conn, banco: str, tabela: str) -> dict | None:
    with conn.cursor() as cur:
        cur.execute(
            "SELECT TABLE_ROWS, TABLE_COMMENT FROM information_schema.tables "
            "WHERE table_schema=%s AND table_name=%s",
            (banco, tabela),
        )
        meta = cur.fetchone()
    if meta is None:
        return None

    with conn.cursor() as cur:
        cur.execute(
            "SELECT COLUMN_NAME, COLUMN_TYPE, IS_NULLABLE, COLUMN_KEY, COLUMN_COMMENT "
            "FROM information_schema.columns WHERE table_schema=%s AND table_name=%s "
            "ORDER BY ORDINAL_POSITION",
            (banco, tabela),
        )
        colunas = cur.fetchall()

    with conn.cursor() as cur:
        cur.execute(
            "SELECT COLUMN_NAME, REFERENCED_TABLE_NAME, REFERENCED_COLUMN_NAME "
            "FROM information_schema.key_column_usage "
            "WHERE table_schema=%s AND table_name=%s AND referenced_table_name IS NOT NULL",
            (banco, tabela),
        )
        fks = cur.fetchall()

    return {"linhas": meta["TABLE_ROWS"], "comentario": meta["TABLE_COMMENT"], "colunas": colunas, "fks": fks}


def _tabela_markdown(nome: str, dado: dict) -> list[str]:
    linhas = [f"## {nome}", ""]
    if dado["comentario"]:
        linhas.append(dado["comentario"].strip())
        linhas.append("")

    total_linhas = dado["linhas"] or 0
    linhas.append(f"Linhas (estimativa): {total_linhas:,}".replace(",", "."))
    linhas.append("")
    linhas.append("| Coluna | Tipo | Nulo? | Chave | Comentário |")
    linhas.append("|---|---|---|---|---|")
    for col in dado["colunas"]:
        chave = col["COLUMN_KEY"] or ""
        comentario = (col["COLUMN_COMMENT"] or "").replace("\n", " ").replace("|", "\\|")
        linhas.append(
            f"| `{col['COLUMN_NAME']}` | {col['COLUMN_TYPE']} | {col['IS_NULLABLE']} | {chave} | {comentario} |"
        )
    linhas.append("")

    if dado["fks"]:
        linhas.append("**Chaves estrangeiras:**")
        linhas.append("")
        for fk in dado["fks"]:
            linhas.append(
                f"- `{fk['COLUMN_NAME']}` → `{fk['REFERENCED_TABLE_NAME']}.{fk['REFERENCED_COLUMN_NAME']}`"
            )
        linhas.append("")

    return linhas


def mapear_schema(banco: str = BANCO_PADRAO) -> None:
    SCHEMA_DIR.mkdir(parents=True, exist_ok=True)
    conn = _conectar()

    indice_linhas = [
        "# Índice — Schema do Banco ERP (Homologação)",
        "",
        "Índice gerado automaticamente por `scripts/mapear_schema_erp.py`, a "
        f"partir do banco `{banco}` (tenant real usado só como referência de "
        "estrutura — o schema é replicado entre os ~189 bancos "
        "`CLIENTE_<numero>` do servidor). Não editar manualmente — rode o "
        "script de novo para atualizar.",
        "",
        "Ver `knowledge/investigacao/banco_dados/README.md` para como o "
        "servidor está organizado e como consultar "
        "(`core/pontes/database_helper.py`).",
        "",
    ]

    total_tabelas = 0
    total_nao_encontradas = 0

    for arquivo_nome, (titulo, tabelas) in GRUPOS.items():
        linhas = [f"# {titulo}", "", f"Schema extraído do banco `{banco}`.", ""]
        encontradas = 0
        for tabela in tabelas:
            dado = _buscar_tabela(conn, banco, tabela)
            if dado is None:
                print(f"[AVISO] Tabela não encontrada: {tabela}")
                total_nao_encontradas += 1
                continue
            linhas.extend(_tabela_markdown(tabela, dado))
            encontradas += 1
        total_tabelas += encontradas

        caminho_arquivo = SCHEMA_DIR / f"{arquivo_nome}.md"
        caminho_arquivo.write_text("\n".join(linhas), encoding="utf-8")
        indice_linhas.append(f"- [{titulo}]({arquivo_nome}.md) — {encontradas} tabela(s)")

    conn.close()

    (SCHEMA_DIR / "indice.md").write_text("\n".join(indice_linhas) + "\n", encoding="utf-8")

    print(f"[OK] Schema mapeado: {total_tabelas} tabela(s) em {len(GRUPOS)} arquivo(s) -> {SCHEMA_DIR}")
    if total_nao_encontradas:
        print(f"[AVISO] {total_nao_encontradas} tabela(s) não encontrada(s) no banco {banco}")

    registrar_log(_PROCESSO, f"schema mapeado: {total_tabelas} tabela(s), banco={banco}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--banco", default=BANCO_PADRAO, help="Banco CLIENTE_<numero> usado como referência de schema")
    args = parser.parse_args()
    mapear_schema(args.banco)
