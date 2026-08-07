"""Valores reaproveitáveis para extrair manuais SPED/RFB.

Isto NÃO faz parte do motor genérico (`engine.py`) — é um preset de
configuração para a família específica de documentos "Manual de Orientação
do Leiaute" da Receita Federal (ECD, EFD ICMS/IPI, SPED Contribuições
etc.), que seguem o mesmo template de "Bloco X: ..." / "Registro XXXX: ...".

Um extrator de PDF que NÃO seja um manual SPED não precisa importar nada
daqui — só monta sua própria `ConfiguracaoExtracao` em `engine.py` com os
padrões que fizerem sentido pro documento dele.

Uso típico (ver scripts/extrair_ecd.py):

    from core.gerenciadores.extrator_pdf.engine import ConfiguracaoExtracao
    from core.gerenciadores.extrator_pdf import valores_padrao_sped as sped

    CONFIG = ConfiguracaoExtracao(
        ...,
        padrao_grupo=sped.PADRAO_BLOCO,
        padrao_unidade=sped.PADRAO_REGISTRO,
        marcadores_inicio_real=sped.MARCADORES_INICIO_REAL,
        padroes_cabecalho_rodape=sped.PADROES_CABECALHO_RODAPE_RFB,
        rotulo_unidade="Registro",
        rotulo_grupo="Bloco",
        pasta_unidades="04_registros",
    )
"""

from __future__ import annotations

import re

# "Bloco I: Lançamentos Contábeis"
PADRAO_BLOCO = re.compile(
    r"Bloco\s+([0-9A-Z]):\s*(.+)",
    re.IGNORECASE
)

# "Registro I157: Transferência de Saldos..."
PADRAO_REGISTRO = re.compile(
    r"Registro\s+([0-9A-Z]{4}):\s*(.+)",
    re.IGNORECASE
)

# "Capítulo 3 – Blocos e Registros da ECD" (não usado diretamente pelo
# engine hoje, mas reaproveitável se algum manual precisar identificar
# capítulos).
PADRAO_CAPITULO = re.compile(
    r"Capítulo\s+(\d+)\s*[–-]\s*(.+)",
    re.IGNORECASE
)

# O manual cita "Registro XXXX:" em pelo menos três lugares: o sumário geral
# (com pontos de preenchimento, já filtrado por _e_linha_sumario), uma
# listagem por capítulo/bloco (sem pontos) e o início do conteúdo detalhado
# de verdade. Só este último é seguido, em poucas linhas, por um destes
# marcadores.
MARCADORES_INICIO_REAL = [
    r"Nível Hierárquico",
    r"Campo\(s\) chave",
]

# Comuns a qualquer manual de leiaute publicado pela RFB (ECD, EFD ICMS/IPI,
# SPED Contribuições etc. seguem o mesmo template de cabeçalho/rodapé). A
# data de "Atualização" varia por manual/versão — por isso o padrão aceita
# qualquer "mês de ano", em vez de fixar um mês específico.
PADROES_CABECALHO_RODAPE_RFB = [
    re.compile(r"^Anexo ao Ato Declaratório Executivo Cofis"),
    re.compile(r"^Atualização:\s*\w+ de \d{4}\s*$", re.IGNORECASE),
    re.compile(r"^RFB/Subsecretaria de Fiscalização"),
]

# Outra família de publicação da RFB, usada nos "Guias Práticos" (EFD
# ICMS/IPI, EFD Contribuições) em vez do template "Manual de Orientação do
# Leiaute" (ECD). Cabeçalho repetido varia entre um formato em duas linhas
# ("Guia Prático EFD-ICMS/IPI – Versão X" + "Atualização: DD de mês de AAAA")
# e uma linha só ("Guia Prático da EFD Contribuições – Versão X: Atualização
# em DD/MM/AAAA") — os dois padrões cobrem ambos os casos.
PADROES_CABECALHO_RODAPE_GUIA_PRATICO = [
    re.compile(r"^Guia Prático", re.IGNORECASE),
    re.compile(r"^Atualização:?\s*\d", re.IGNORECASE),
]

# Terceira família de publicação da RFB: os "Leiautes dos eventos" da
# EFD-Reinf (e os respectivos Anexos I/II) repetem só o próprio título como
# cabeçalho, sem o "Atualização:"/"RFB/Subsecretaria" da família ECD.
PADROES_CABECALHO_RODAPE_EFD_REINF = [
    re.compile(r"^Leiautes dos eventos da EFD-Reinf", re.IGNORECASE),
    re.compile(r"^Anexo (I|II) dos leiautes da EFD-Reinf", re.IGNORECASE),
]

# "R-1000 - Informações do contribuinte" (evento da EFD-Reinf). Diferente da
# família Bloco/Registro: a EFD-Reinf organiza o leiaute em "eventos"
# identificados por código R-NNNN, sem agrupamento em blocos.
PADRAO_EVENTO_REINF = re.compile(
    r"(R-\d{4})\s*-\s*(.+)",
    re.IGNORECASE
)
