"""Extrai registros do EFD ICMS/IPI (SPED Fiscal) do PDF do Guia Prático
oficial e gera arquivos Markdown em knowledge/dominio/sped/efd_icms_ipi/.

Reaproveita o extrator de PDF (core/gerenciadores/extrator_pdf/) e os
padrões da família SPED/RFB (valores_padrao_sped) — mesmo "Bloco X:"/
"Registro XXXX:" da ECD, mas com o cabeçalho/rodapé do template "Guia
Prático" (PADROES_CABECALHO_RODAPE_GUIA_PRATICO), diferente do "Manual de
Orientação do Leiaute" usado pela ECD.

Valores de versão/atualização e a lista de blocos conferidos contra
fonte/efd_icms_ipi/manual_efd_icms_ipi.pdf (Guia Prático EFD-ICMS/IPI —
Versão 3.2.3, Atualização: 06 de maio de 2026).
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
REGISTROS_PILOTO = None

CONFIG = ConfiguracaoExtracao(
    pdf_padrao=DEFAULT_PDF,
    knowledge_dir=KNOWLEDGE_DIR,
    padrao_grupo=sped.PADRAO_BLOCO,
    padrao_unidade=sped.PADRAO_REGISTRO,
    # O Guia Prático do EFD ICMS/IPI (diferente do manual da ECD) intercala
    # muito texto legal/explicativo entre o título "Registro XXXX:" e a
    # tabela de campos — os marcadores da ECD ("Nível Hierárquico") ficam
    # fora da janela de busca. Sem marcador, todo match é aceito como início
    # real; o risco de falso positivo (ex: "no registro C100: ..." dentro de
    # uma frase do changelog no fim do documento) é coberto pela regra de
    # "primeira ocorrência ganha" do motor — a definição real (Capítulo III)
    # sempre aparece antes do changelog no documento.
    marcadores_inicio_real=[],
    padroes_cabecalho_rodape=sped.PADROES_CABECALHO_RODAPE_GUIA_PRATICO,
    rotulo_unidade="Registro",
    rotulo_grupo="Bloco",
    titulo_secao_grupos="Blocos",
    pasta_unidades="04_registros",
    id_prefixo="efd_icms_ipi",
    dominio=["sped", "efd_icms_ipi"],
    fonte_nome="Guia Prático da Escrituração Fiscal Digital - EFD ICMS/IPI",
    fonte_versao="3.2.3",
    fonte_atualizacao="06 de maio de 2026",
    assuntos_extra=["EFD ICMS/IPI", "SPED Fiscal"],
    tags_extra=["efd_icms_ipi", "sped_fiscal"],
    id_indice="efd-icms-ipi-indice",
    titulo_indice="Índice do EFD ICMS/IPI",
    titulo_h1="EFD ICMS/IPI — SPED Fiscal",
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
