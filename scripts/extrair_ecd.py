"""Extrai registros da ECD (Escrituração Contábil Digital) do PDF do manual
de orientação e gera arquivos Markdown em knowledge/dominio/sped/ecd/.

Motor de extração compartilhado em core/gerenciadores/extrator_pdf/,
reaproveitado por outros scripts extrair_*.py, de manuais SPED ou não. Os
padrões de reconhecimento "Bloco X:"/"Registro XXXX:" usados aqui vêm de
core/gerenciadores/extrator_pdf/valores_padrao_sped.py.
"""

from pathlib import Path
import argparse
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.gerenciadores.extrator_pdf.engine import ConfiguracaoExtracao, executar  # noqa: E402
from core.gerenciadores.extrator_pdf import valores_padrao_sped as sped  # noqa: E402

PROJETO_ROOT = Path(__file__).resolve().parent.parent

DEFAULT_PDF = (
    PROJETO_ROOT
    / "fonte"
    / "ecd"
    / "manual_ecd_leiaute_9.pdf"
)

KNOWLEDGE_DIR = (
    PROJETO_ROOT
    / "knowledge"
    / "dominio"
    / "sped"
    / "ecd"
)

# Primeiro ciclo do projeto (ver CONTEXTO_PROJETO.md): validar só o I157
# antes de processar o manual inteiro. Passe --todos para desativar o filtro.
# REGISTROS_PILOTO = {"I157"}

CONFIG = ConfiguracaoExtracao(
    pdf_padrao=DEFAULT_PDF,
    knowledge_dir=KNOWLEDGE_DIR,
    padrao_grupo=sped.PADRAO_BLOCO,
    padrao_unidade=sped.PADRAO_REGISTRO,
    marcadores_inicio_real=sped.MARCADORES_INICIO_REAL,
    padroes_cabecalho_rodape=sped.PADROES_CABECALHO_RODAPE_RFB,
    rotulo_unidade="Registro",
    rotulo_grupo="Bloco",
    titulo_secao_grupos="Blocos",
    pasta_unidades="04_registros",
    id_prefixo="ecd",
    dominio=["sped", "ecd"],
    fonte_nome="Manual de Orientação do Leiaute 9 da ECD",
    fonte_versao="Leiaute 9",
    fonte_atualizacao="janeiro de 2026",
    assuntos_extra=["ECD", "Leiaute 9"],
    tags_extra=["ecd", "leiaute_9"],
    id_indice="ecd-indice",
    titulo_indice="Índice da ECD - Leiaute 9",
    titulo_h1="ECD — Leiaute 9",
    grupos_descricao={
        "0": "Abertura, Identificação e Referências",
        "C": "Informações Recuperadas da Escrituração Contábil Anterior",
        "I": "Lançamentos Contábeis",
        "J": "Demonstrações Contábeis",
        "K": "Conglomerados Econômicos",
        "9": "Controle e Encerramento do Arquivo Digital",
    },
    nome_extrator="EXTRATOR DA ECD",
    unidades_piloto=None,  # {"I157"} — ver comentário acima
    nota_regras_validacao="da ECD",
)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description=(
            "Extrai registros do Manual "
            "da ECD e gera arquivos Markdown."
        )
    )

    parser.add_argument(
        "pdf",
        nargs="?",
        default=str(DEFAULT_PDF),
        help="Caminho do PDF da ECD."
    )

    parser.add_argument(
        "--todos",
        action="store_true",
        help="Processa todos os registros do manual, em vez de só o piloto (I157)."
    )

    args = parser.parse_args()

    executar(CONFIG, Path(args.pdf), todos=args.todos)
