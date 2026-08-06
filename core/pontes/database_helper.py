"""Database Helper.

Ponte com o banco MySQL de homologação do ERP Filt (somente leitura). Ver
docs de integração e `.env.example` (ERP_DB_*).

Duas formas de uso, decididas com o usuário:

1. `sugerir_query()` — o caminho padrão. Monta/retorna uma query para o
   usuário revisar e rodar ele mesmo. Não toca no banco.
2. `executar_query_homologacao()` — só quando o usuário pede explicitamente
   para o Claude rodar a consulta. Sempre contra o banco de HOMOLOGAÇÃO,
   nunca produção, e sempre bloqueando qualquer coisa que não seja SELECT.

TODO (registrado a pedido do usuário, não esquecer): ainda não existe um
dicionário de tabelas/colunas do ERP. Em outro momento será preciso acessar
o banco de homologação e extrair esse schema (tabelas de lançamento
contábil, notas fiscais, etc.) para que `sugerir_query()` deixe de ser
genérica e passe a apontar tabelas/colunas reais.
"""

from __future__ import annotations

import os
import re
import sys
from dataclasses import dataclass

import pymysql
import pymysql.cursors
from dotenv import load_dotenv
from pathlib import Path

from core.gerenciadores.logger import registrar_log

load_dotenv(Path(__file__).resolve().parent.parent.parent / ".env")

# No Windows, quando o stdout não é um console interativo (ex.: rodando
# `python -c ...` via Bash tool), o Python cai pro codepage ANSI (cp1252) em
# vez de UTF-8. A conexão MySQL já é utf8mb4 por padrão do pymysql e as
# colunas do ERP (ex.: NATUREZA_OPERACAO.DESCRICAO) já são utf8mb3 válido —
# os dados chegam corretos do banco. O mojibake ("AQUISI��O") observado ao
# investigar a NMTZ-11728 acontece só na hora de *imprimir* o resultado:
# cp1252 reencoda "Ç"/"Ã" como 1 byte cada, e quem lê a saída (assumindo
# UTF-8) decodifica cada um desses bytes como um caractere inválido. Forçar
# utf-8 aqui resolve na origem, sem precisar tocar na conexão com o banco.
if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

_PROCESSO = "database_helper"

# Só SELECT. Bloqueia qualquer palavra-chave de escrita/DDL, mesmo dentro de
# CTEs ou subqueries — validação simples por regex, não é um parser SQL.
_PALAVRAS_BLOQUEADAS = re.compile(
    r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE|CREATE|REPLACE|GRANT|REVOKE|"
    r"MERGE|CALL|EXEC|EXECUTE)\b",
    re.IGNORECASE,
)


class ConsultaNaoPermitida(Exception):
    """Levantada quando o SQL pedido não é um SELECT seguro para homologação."""


@dataclass
class ResultadoConsulta:
    colunas: list[str]
    linhas: list[dict]
    total: int


def _validar_apenas_select(sql: str) -> None:
    sql_limpo = sql.strip().rstrip(";")

    if not sql_limpo:
        raise ConsultaNaoPermitida("Query vazia.")

    if not re.match(r"^\s*(SELECT|WITH)\b", sql_limpo, re.IGNORECASE):
        raise ConsultaNaoPermitida(
            "Só é permitido executar SELECT (ou WITH ... SELECT) contra o banco de homologação."
        )

    if _PALAVRAS_BLOQUEADAS.search(sql_limpo):
        raise ConsultaNaoPermitida(
            "A query contém uma palavra-chave de escrita/DDL — bloqueada por segurança "
            "(o banco de homologação só deve ser lido, nunca alterado)."
        )

    if ";" in sql_limpo:
        raise ConsultaNaoPermitida(
            "Múltiplos statements não são permitidos (';' encontrado no meio da query)."
        )


def _conectar():
    return pymysql.connect(
        host=os.environ["ERP_DB_HOST"],
        port=int(os.environ.get("ERP_DB_PORT", 3306)),
        user=os.environ["ERP_DB_USER"],
        password=os.environ["ERP_DB_PASSWORD"],
        database=os.environ["ERP_DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=10,
    )


def sugerir_query(objetivo: str) -> str:
    """Retorna uma query sugerida (texto) para o usuário revisar e rodar.

    Caminho padrão de uso: não executa nada, só monta a sugestão. Sem
    dicionário de schema ainda (ver TODO no topo do arquivo), a sugestão
    parte do texto do objetivo e de convenções genéricas de ERP — deve ser
    revisada pelo usuário antes de rodar.
    """
    registrar_log(_PROCESSO, f"Sugestão de query gerada para: {objetivo}")
    return (
        f"-- Sugestão de consulta para: {objetivo}\n"
        f"-- ATENÇÃO: schema do ERP ainda não foi mapeado neste projeto.\n"
        f"-- Ajuste nomes de tabela/coluna antes de executar.\n"
        f"SELECT *\n"
        f"FROM <tabela_a_definir>\n"
        f"WHERE <condicao_a_definir>;"
    )


def executar_query_homologacao(sql: str, limite: int = 200) -> ResultadoConsulta:
    """Executa um SELECT no banco de homologação do ERP.

    Só deve ser chamada quando o usuário pedir explicitamente para rodar a
    consulta (não é o comportamento padrão — ver `sugerir_query`).
    """
    try:
        _validar_apenas_select(sql)
    except ConsultaNaoPermitida as erro:
        registrar_log(_PROCESSO, f"Consulta bloqueada: {erro}")
        raise

    sql_com_limite = sql.strip().rstrip(";")
    if re.search(r"\bLIMIT\b", sql_com_limite, re.IGNORECASE) is None:
        sql_com_limite = f"{sql_com_limite} LIMIT {limite}"

    conexao = _conectar()
    try:
        with conexao.cursor() as cursor:
            cursor.execute(sql_com_limite)
            linhas = cursor.fetchall()
            colunas = [desc[0] for desc in cursor.description] if cursor.description else []
    finally:
        conexao.close()

    registrar_log(_PROCESSO, f"Query executada em homologação: {len(linhas)} linha(s) retornada(s)")

    return ResultadoConsulta(colunas=colunas, linhas=linhas, total=len(linhas))
