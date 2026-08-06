"""Extrai registros do EFD ICMS/IPI (SPED Fiscal) do PDF do manual de
orientação e gera arquivos Markdown em knowledge/dominio/sped/efd_icms_ipi/.

Exemplo de como reaproveitar o extrator de PDF
(core/gerenciadores/extrator_pdf/) para um manual SPED diferente da ECD,
reutilizando os padrões prontos da família SPED/RFB (valores_padrao_sped).
Ajuste os valores de CONFIG abaixo conforme o manual real (blocos, versão,
data de atualização) antes de usar — os valores aqui são um ponto de
partida, não foram conferidos contra o PDF oficial.

Para um PDF que NÃO seja um manual SPED (não usa "Bloco X:"/"Registro
XXXX:"), não importe valores_padrao_sped — monte os próprios padrões de
`padrao_unidade`/`padrao_grupo` direto na ConfiguracaoExtracao.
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
    / "efd_icms_ipi"
    / "manual_efd_icms_ipi.pdf"
)

KNOWLEDGE_DIR = (
    PROJETO_ROOT
    / "knowledge"
    / "dominio"
    / "sped"
    / "efd_icms_ipi"
)

# Mesmo princípio do extrair_ecd.py: validar um registro piloto antes de
# processar o manual inteiro. Ajuste o código do registro piloto conforme a
# necessidade, ou deixe None para já processar tudo.
REGISTROS_PILOTO = None  # ex: {"C100"}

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
    id_prefixo="efd_icms_ipi",
    dominio=["sped", "efd_icms_ipi"],
    fonte_nome="Guia Prático da Escrituração Fiscal Digital - EFD ICMS/IPI",
    fonte_versao="a definir",  # confirmar a versão exata no PDF antes de usar
    fonte_atualizacao="a definir",  # confirmar a data de atualização no PDF
    assuntos_extra=["EFD ICMS/IPI", "SPED Fiscal"],
    tags_extra=["efd_icms_ipi", "sped_fiscal"],
    id_indice="efd-icms-ipi-indice",
    titulo_indice="Índice do EFD ICMS/IPI",
    titulo_h1="EFD ICMS/IPI — SPED Fiscal",
    # Blocos do EFD ICMS/IPI (conferir contra o manual antes de usar de
    # verdade — layout é diferente do da ECD).
    grupos_descricao={
        "0": "Abertura, Identificação e Referências",
        "B": "Escrituração do ISS (Livro de Apuração do ISS)",
        "C": "Documentos Fiscais I — Mercadorias (ICMS/IPI)",
        "D": "Documentos Fiscais II — Serviços (ICMS)",
        "E": "Apuração do ICMS e do IPI",
        "G": "Controle do Crédito de ICMS do Ativo Permanente (CIAP)",
        "H": "Inventário Físico",
        "K": "Controle da Produção e do Estoque",
        "1": "Outras Informações",
        "9": "Controle e Encerramento do Arquivo Digital",
    },
    nome_extrator="EXTRATOR DO EFD ICMS/IPI",
    unidades_piloto=REGISTROS_PILOTO,
    nota_regras_validacao="do EFD ICMS/IPI",
)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description=(
            "Extrai registros do Manual "
            "do EFD ICMS/IPI e gera arquivos Markdown."
        )
    )

    parser.add_argument(
        "pdf",
        nargs="?",
        default=str(DEFAULT_PDF),
        help="Caminho do PDF do EFD ICMS/IPI."
    )

    parser.add_argument(
        "--todos",
        action="store_true",
        help="Processa todos os registros do manual, em vez de só o piloto."
    )

    args = parser.parse_args()

    executar(CONFIG, Path(args.pdf), todos=args.todos)
