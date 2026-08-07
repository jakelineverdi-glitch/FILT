"""Extrai eventos da EFD-Reinf do PDF do leiaute oficial e gera arquivos
Markdown em knowledge/dominio/sped/efd_reinf/02_eventos/.

Reaproveita o extrator de PDF (core/gerenciadores/extrator_pdf/), mas NÃO
usa os padrões de Bloco/Registro da família ECD/EFD ICMS-IPI/EFD
Contribuições — a EFD-Reinf organiza o leiaute em "eventos" (R-1000, R-2010,
..., R-9015), sem agrupamento em blocos. Usa padrao_unidade=PADRAO_EVENTO_REINF
e padrao_grupo=None.

Cada evento tem 3 seções no PDF ("<título>", "Resumo dos registros",
"Detalhamento dos registros") que repetem o mesmo código R-NNNN — a regra de
"primeira ocorrência ganha" do motor faz as 3 seções caírem no mesmo
arquivo Markdown (comportamento desejado).

Valores de versão/atualização conferidos contra
fonte/efd-reinf/Leiautes da EFD-Reinf versão 2.1.2b.pdf (Versão 2.1.2b,
Outubro de 2025, Anexo ao Ato Declaratório Executivo Cofis nº 23/2023).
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
    / "efd-reinf"
    / "Leiautes da EFD-Reinf versão 2.1.2b.pdf"
)

KNOWLEDGE_DIR = (
    PROJETO_ROOT
    / "knowledge"
    / "dominio"
    / "sped"
    / "efd_reinf"
)

# Mesmo princípio do extrair_ecd.py: validar um evento piloto antes de
# processar o manual inteiro.
EVENTOS_PILOTO = None

CONFIG = ConfiguracaoExtracao(
    pdf_padrao=DEFAULT_PDF,
    knowledge_dir=KNOWLEDGE_DIR,
    padrao_grupo=None,
    padrao_unidade=sped.PADRAO_EVENTO_REINF,
    marcadores_inicio_real=[],
    padroes_cabecalho_rodape=sped.PADROES_CABECALHO_RODAPE_EFD_REINF,
    rotulo_unidade="Evento",
    rotulo_grupo="Série",
    titulo_secao_grupos="Séries",
    pasta_unidades="02_eventos",
    id_prefixo="efd_reinf",
    dominio=["sped", "efd_reinf"],
    fonte_nome="Leiautes dos eventos da EFD-Reinf",
    fonte_versao="2.1.2b",
    fonte_atualizacao="outubro de 2025",
    assuntos_extra=["EFD-Reinf", "Retenções", "SPED Reinf"],
    tags_extra=["efd_reinf", "sped_reinf"],
    id_indice="efd-reinf-indice",
    titulo_indice="Índice da EFD-Reinf",
    titulo_h1="EFD-Reinf — Retenções e Outras Informações Fiscais",
    grupos_descricao={},
    nome_extrator="EXTRATOR DA EFD-REINF",
    unidades_piloto=EVENTOS_PILOTO,
    nota_regras_validacao="da EFD-Reinf (ver também knowledge/dominio/sped/efd_reinf/regras_validacao.md)",
)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description=(
            "Extrai eventos do leiaute "
            "da EFD-Reinf e gera arquivos Markdown."
        )
    )

    parser.add_argument(
        "pdf",
        nargs="?",
        default=str(DEFAULT_PDF),
        help="Caminho do PDF do leiaute da EFD-Reinf."
    )

    parser.add_argument(
        "--todos",
        action="store_true",
        help="Processa todos os eventos do manual, em vez de só o piloto."
    )

    args = parser.parse_args()

    executar(CONFIG, Path(args.pdf), todos=args.todos)
