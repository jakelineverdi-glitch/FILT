"""Extrai registros da EFD Contribuições (SPED PIS/Cofins/CPRB) do PDF do
Guia Prático oficial e gera arquivos Markdown em
knowledge/dominio/sped/efd_contribuicoes/.

Reaproveita o extrator de PDF (core/gerenciadores/extrator_pdf/) e os
padrões da família SPED/RFB (valores_padrao_sped) — mesmo "Bloco X:"/
"Registro XXXX:" da ECD, com o cabeçalho/rodapé do template "Guia Prático"
(PADROES_CABECALHO_RODAPE_GUIA_PRATICO), igual ao usado pelo EFD ICMS/IPI.

Valores de versão/atualização e a lista de blocos conferidos contra
fonte/efd_contribuicoes/manual_efd_contribuicoes.pdf (Guia Prático da EFD
Contribuições — Versão 1.35, Atualização em 18/06/2021).

Assim como no EFD ICMS/IPI, marcadores_inicio_real fica vazio: o Guia
Prático intercala texto legal/explicativo entre o título "Registro XXXX:" e
a tabela de campos, então o marcador "Nível Hierárquico" da ECD nem sempre
cai dentro da janela de busca. Sem marcador, todo match é aceito; o risco de
falso positivo (menção a um registro dentro de uma frase do changelog, no
fim do documento) é coberto pela regra de "primeira ocorrência ganha" do
motor — a definição real (Capítulo II, Seção 3) sempre aparece antes do
changelog.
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
    / "efd_contribuicoes"
    / "manual_efd_contribuicoes.pdf"
)

KNOWLEDGE_DIR = (
    PROJETO_ROOT
    / "knowledge"
    / "dominio"
    / "sped"
    / "efd_contribuicoes"
)

# Mesmo princípio do extrair_ecd.py: validar um registro piloto antes de
# processar o manual inteiro.
REGISTROS_PILOTO = None  # ex: {"0000", "M200"}

CONFIG = ConfiguracaoExtracao(
    pdf_padrao=DEFAULT_PDF,
    knowledge_dir=KNOWLEDGE_DIR,
    padrao_grupo=sped.PADRAO_BLOCO,
    padrao_unidade=sped.PADRAO_REGISTRO,
    marcadores_inicio_real=[],
    padroes_cabecalho_rodape=sped.PADROES_CABECALHO_RODAPE_GUIA_PRATICO,
    rotulo_unidade="Registro",
    rotulo_grupo="Bloco",
    titulo_secao_grupos="Blocos",
    pasta_unidades="04_registros",
    id_prefixo="efd_contribuicoes",
    dominio=["sped", "efd_contribuicoes"],
    fonte_nome=(
        "Guia Prático de Orientação do Leiaute e da Escrituração Fiscal "
        "Digital da Contribuição para o PIS/PASEP, da COFINS e da "
        "Contribuição Previdenciária sobre a Receita Bruta (CPRB) "
        "- EFD Contribuições"
    ),
    fonte_versao="1.35",
    fonte_atualizacao="18 de junho de 2021",
    assuntos_extra=["EFD Contribuições", "SPED PIS/Cofins", "CPRB"],
    tags_extra=["efd_contribuicoes", "sped_pis_cofins", "cprb"],
    id_indice="efd-contribuicoes-indice",
    titulo_indice="Índice da EFD Contribuições",
    titulo_h1="EFD Contribuições — PIS/Cofins/CPRB",
    # Blocos da EFD Contribuições (conferidos contra o sumário do manual).
    grupos_descricao={
        "0": "Abertura, Identificação e Referências",
        "A": "Documentos Fiscais - Serviços (Sujeitos ao ISS)",
        "C": "Documentos Fiscais I - Mercadorias (ICMS/IPI)",
        "D": "Documentos Fiscais II - Serviços (ICMS)",
        "F": "Demais Documentos e Operações",
        "I": (
            "Operações das Instituições Financeiras, Seguradoras, "
            "Entidades de Previdência Privada, Operadoras de Planos de "
            "Assistência à Saúde e Demais Pessoas Jurídicas Referidas nos "
            "§§ 6º, 8º e 9º do art. 3º da Lei nº 9.718/98"
        ),
        "M": "Apuração da Contribuição e Crédito de PIS/PASEP e da COFINS",
        "P": "Apuração da Contribuição Previdenciária sobre a Receita Bruta",
        "1": (
            "Complemento da Escrituração - Controle de Saldos de "
            "Créditos e de Retenções, Operações Extemporâneas e Outras "
            "Informações"
        ),
        "9": "Controle e Encerramento do Arquivo Digital",
    },
    nome_extrator="EXTRATOR DA EFD CONTRIBUIÇÕES",
    unidades_piloto=REGISTROS_PILOTO,
    nota_regras_validacao="da EFD Contribuições",
)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description=(
            "Extrai registros do Guia Prático "
            "da EFD Contribuições e gera arquivos Markdown."
        )
    )

    parser.add_argument(
        "pdf",
        nargs="?",
        default=str(DEFAULT_PDF),
        help="Caminho do PDF da EFD Contribuições."
    )

    parser.add_argument(
        "--todos",
        action="store_true",
        help="Processa todos os registros do manual, em vez de só o piloto."
    )

    args = parser.parse_args()

    executar(CONFIG, Path(args.pdf), todos=args.todos)
