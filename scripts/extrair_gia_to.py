"""Gera o conhecimento da GIAM (GIA-TO) em Markdown a partir dos dados já
extraídos manualmente do PDF fonte/gia_to/leiaute_giam_10.0.pdf.

Não usa o motor genérico de extração (core/gerenciadores/extrator_pdf/):
o leiaute da GIAM é uma sequência de tabelas de campo por posição fixa
("Segmento X"), sem blocos/parágrafos de texto corrido — o PyMuPDF quebra
os títulos de segmento em uma palavra por linha quando eles ficam colados
a uma tabela (comum neste documento), o que torna o casamento de regex
linha-a-linha do motor genérico pouco confiável aqui. Os dados abaixo foram
transcritos à mão, direto do PDF (23 páginas, documento pequeno).

Roda uma vez, gera os arquivos e não precisa ser executado de novo a menos
que o layout da GIAM mude de versão.
"""

from pathlib import Path
from datetime import date

PROJETO_ROOT = Path(__file__).resolve().parent.parent
DEST = PROJETO_ROOT / "knowledge" / "dominio" / "fiscal" / "gia_to" / "03_segmentos"
HOJE = date.today().isoformat()

FONTE_NOME = "Leiaute Arquivo Texto GIAM Eletrônica"
FONTE_VERSAO = "10.0"
FONTE_ATUALIZACAO = "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"

# (codigo, descricao, pagina, campos, observacoes_gerais)
# campos: lista de (campo, descricao, tamanho, pos_inicial, pos_final, formato, observacoes)
SEGMENTOS = [
    ("A", "Informações Econômico-Fiscais / Identificação do Contribuinte / Apuração do Imposto", 3, [
        ("A1", "Segmento", "1", "1", "1", "A", "=A"),
        ("A2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("A3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("A4", "Retificação", "2", "19", "20", "N", ""),
        ("A5", "Atividade Econômica Principal", "7", "21", "27", "N", ""),
        ("A6", "Tipo de estabelecimento", "1", "28", "28", "A", "U=Único, M=Matriz, F=Filial"),
        ("A7", "Portador de TARE", "1", "29", "29", "A", "S=Sim / N=Não"),
        ("A8", "Tipo de Escrituração", "1", "30", "30", "A", "F=Fiscal, C=Contábil"),
        ("A9", "Saldo Inicial de Caixa", "14", "31", "44", "N", ""),
        ("A10", "Saldo Final de caixa", "14", "45", "58", "N", ""),
        ("A11", "Usuário de ECF", "1", "59", "59", "A", "S=Sim / N=Não"),
        ("A12", "CPF declarante", "11", "60", "70", "N", ""),
        ("A13", "Nome declarante", "50", "71", "120", "A", ""),
        ("A14", "Nº CRC Contabilista", "10", "121", "130", "N", ""),
        ("A15", "UF CRC Contabilista", "2", "131", "132", "A", ""),
        ("A16", "Nome Contabilista", "50", "133", "182", "A", ""),
        ("A17", "Telefone Contabilista", "20", "183", "202", "A", ""),
        ("A18", "Saída/prestações com Débito do Imposto", "14", "203", "216", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("A19", "Outros Débitos", "14", "217", "230", "N", "Preencher com zero quando o período de referência for posterior a 08/2012"),
        ("A20", "Estorno de Créditos (incluir os créditos transferidos)", "14", "231", "244", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("A21", "Entradas/aquisições com Crédito do Imposto", "14", "245", "258", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("A22", "Outros Créditos (incluir os Créditos Recebidos por Transferência)", "14", "259", "272", "N", "Preencher com zero"),
        ("A23", "Estornos de Débito", "14", "273", "286", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("A24", "Saldo Credor do Período Anterior", "14", "287", "300", "N", "Preencher com zero"),
        ("A25", "Deduções", "14", "301", "314", "N", "Preencher com zero"),
        ("A26", "Diferencial de Alíquota a recolher", "14", "315", "328", "N", "Preencher com zero"),
        ("A27", "Valor dos Produtos", "14", "329", "342", "N", ""),
        ("A28", "Base de Cálculo", "14", "343", "356", "N", ""),
        ("A29", "ICMS Substituição Tributária", "14", "357", "370", "N", ""),
        ("A30", "Crédito de ICMS", "14", "371", "384", "N", ""),
        ("A31", "Outros Créditos", "14", "385", "398", "N", ""),
        ("A32", "Número do TARE", "20", "399", "418", "A", "Informar caso possua TARE"),
        ("A33", "Versão do Arquivo", "5", "419", "423", "", "=10.00"),
        ("A34", "Data Vencimento do TARE", "8", "424", "431", "DATA", "DDMMAAAA — informar caso possua TARE"),
        ("A35", "Diferencial de Alíquota do Período", "14", "432", "445", "N", "Preencher com zero"),
        ("A36", "Diferencial de Alíquota a Recolher Transportado do Período Anterior", "14", "446", "459", "N", "Preencher com zero"),
        ("A37", "Tipo de Encerrante considerado na Escrituração de LMC", "1", "460", "460", "A", "Mecânico=M ou Eletrônico=E — obrigatório só para CNAE 4731-8/00"),
        ("A38", "Observações sobre os Encerrantes informados no segmento G", "255", "461", "715", "A", ""),
        ("A39", "Complementação de Alíquota do Período", "14", "716", "729", "N", "Preencher com zero"),
        ("A40", "Diferencial de Alíquota Consumidor Final (Saídas) do Período", "14", "730", "743", "N", "Preencher com zero"),
        ("A41", "Houve Mudança de Domicílio", "1", "744", "744", "A", "S=Sim, N=Não"),
        ("A42", "Município Anterior", "7", "745", "751", "N", "Código IBGE — informar caso possua mudança de domicílio"),
        ("A43", "Data Inicial da Cidade Atual", "8", "752", "759", "DATA", "DDMMAAAA — informar caso possua mudança de domicílio"),
        ("A44", "Data Final da Cidade Atual", "8", "760", "767", "DATA", "DDMMAAAA — informar caso possua mudança de domicílio"),
        ("A45", "Data Inicial da Cidade Anterior", "8", "768", "775", "DATA", "DDMMAAAA — informar caso possua mudança de domicílio"),
        ("A46", "Data Final da Cidade Anterior", "8", "776", "783", "DATA", "DDMMAAAA — informar caso possua mudança de domicílio"),
    ], "Segmento âncora da declaração: identificação do contribuinte, apuração do imposto e informações adicionais (TARE, mudança de domicílio)."),

    ("B", "Entradas e Saídas de Mercadorias, Bens e/ou Serviços no Estabelecimento do Contribuinte", 6, [
        ("B1", "Segmento", "1", "1", "1", "A", "=B"),
        ("B2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("B3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("B4", "Retificação", "2", "19", "20", "N", ""),
        ("B5", "Indica se Entrada ou Saída", "1", "21", "21", "N", "Entrada=0 / Saída=1"),
        ("B6", "Código Fiscal de Operações e de Prestações", "4", "22", "25", "N", "Anexo XXVI do Regulamento do ICMS — Decreto 2.912/2006"),
        ("B7", "Base de Cálculo", "14", "26", "39", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("B8", "Isentas / Não Tributadas", "14", "40", "53", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("B9", "Outras", "14", "54", "67", "N", ""),
        ("B10", "Substituição Tributária", "14", "68", "81", "N", ""),
        ("B11", "Valor Contábil", "14", "82", "95", "N", ""),
        ("B12", "Crédito do Imposto (Entrada) ou Débito do Imposto (Saída)", "14", "96", "109", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("B13", "Domicílio Fiscal", "1", "110", "110", "A", "A=Atual, B=Anterior"),
    ], "Totais de entradas e saídas por CFOP."),

    ("C", "Demonstrativo do Estoque", 7, [
        ("C1", "Segmento", "1", "1", "1", "A", "=C"),
        ("C2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("C3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("C4", "Retificação", "2", "19", "20", "N", ""),
        ("C5", "Tributadas (Estoque Inicial)", "14", "21", "34", "N", ""),
        ("C6", "Isentas e/ou Tributadas (Estoque Inicial)", "14", "35", "48", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("C7", "Outras (Estoque Inicial)", "14", "49", "62", "N", ""),
        ("C8", "Substituição Tributária (Estoque Inicial)", "14", "63", "76", "N", ""),
        ("C9", "Valor Total (Estoque Inicial)", "14", "77", "90", "", "= C5+C6+C7+C8"),
        ("C10", "Tributadas (Estoque Final)", "14", "91", "104", "N", ""),
        ("C11", "Isentas e/ou Tributadas (Estoque Final)", "14", "105", "118", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("C12", "Outras (Estoque Final)", "14", "119", "132", "N", ""),
        ("C13", "Substituição Tributária (Estoque Final)", "14", "133", "146", "N", ""),
        ("C14", "Valor Total (Estoque Final)", "14", "147", "160", "", "= C10+C11+C12+C13"),
    ], "Estoque inicial e final do período por natureza de tributação."),

    ("D", "Detalhamento das Entradas/Saídas de Mercadorias e/ou Aquisições/Prestações de Serviços por Unidade da Federação", 8, [
        ("D1", "Segmento", "1", "1", "1", "A", "=D"),
        ("D2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("D3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("D4", "Retificação", "2", "19", "20", "N", ""),
        ("D5", "Indica se Entrada ou Saída", "1", "21", "21", "N", "Entrada=0 / Saída=1"),
        ("D6", "Código da UF", "2", "22", "23", "N", "Verificar Tabela UF (item 3.4.1)"),
        ("D7", "Base de Cálculo Entrada ou Base de Cálculo Contribuinte Saída", "14", "24", "37", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("D8", "Base de Cálculo Não Contribuinte Saída", "14", "38", "51", "N", "Em caso de Entrada deve ser igual a zero; não preencher caso Simples Nacional"),
        ("D9", "Isentas/Não Tributadas", "14", "52", "65", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("D10", "Outras", "14", "66", "79", "N", ""),
        ("D11", "Substituição Tributária", "14", "80", "93", "N", ""),
        ("D12", "Valor Contábil Entrada ou Valor Contábil Contribuinte Saída", "14", "94", "107", "N", ""),
        ("D13", "Valor Contábil Não Contribuinte Saída", "14", "108", "121", "N", "Em caso de Entrada deve ser igual a zero"),
        ("D14", "Crédito do Imposto Entrada ou Débito do Imposto Contribuinte Saída", "14", "122", "135", "N", "Não preencher caso contribuinte seja optante pelo Simples Nacional"),
        ("D15", "Débito do Imposto Não Contribuinte Saída", "14", "136", "149", "N", "Em caso de entrada deve ser igual a zero; não preencher caso Simples Nacional"),
        ("D16", "Domicílio Fiscal", "1", "150", "150", "A", "A=Atual, B=Anterior"),
    ], "Mesmas informações do Segmento B, mas quebradas por UF de origem/destino. A Tabela UF (3.4.1) também vale para os campos I8, P6 e Q6."),

    ("E", "Demonstrativo do ICMS a Recolher", 10, [
        ("E1", "Segmento", "1", "1", "1", "A", "=E"),
        ("E2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("E3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("E4", "Retificação", "2", "19", "20", "N", ""),
        ("E5", "Tipo de ICMS", "1", "21", "21", "A",
         "Normal=N, Diferencial de Alíquota (Entradas)=D, Substituição Tributária=S, "
         "Complementação de Alíquota=C, Diferencial de Alíquota (Saídas)=F, Fundo Combate a Pobreza=P"),
        ("E6", "Data de vencimento", "8", "22", "29", "DATA", "DDMMAAAA — Simples Nacional não preenche se E5=N"),
        ("E7", "Valor do ICMS a Recolher", "14", "30", "43", "N", "Simples Nacional não preenche se E5=N"),
    ], "Um registro E por tipo de ICMS apurado (campo E5 é a chave de negócio dentro do período)."),

    ("G", "Informações dos Encerrantes das Bombas de Combustíveis", 10, [
        ("G1", "Segmento", "1", "1", "1", "A", "=G"),
        ("G2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("G3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("G4", "Retificação", "2", "19", "20", "N", ""),
        ("G5", "Número de Série da Bomba", "20", "21", "40", "", ""),
        ("G6", "Número do Bico", "2", "41", "42", "N", ""),
        ("G7", "Código do Produto", "10", "43", "52", "", "Verificar Tabela de Produtos (3.6.1)"),
        ("G8", "Encerrante Inicial", "10", "53", "62", "", "Desconsiderar as casas decimais"),
        ("G9", "Encerrante Final", "10", "63", "72", "", "Desconsiderar as casas decimais"),
        ("G10", "Volume Comercializado Sem Intervenção", "10", "73", "82", "", "Desconsiderar as casas decimais"),
        ("G11", "Volume Comercializado Com Intervenção", "10", "83", "92", "", "Desconsiderar as casas decimais"),
    ], "Obrigatório só para contribuintes CNAE 4731-8/00 (Comércio Varejista de Combustíveis para Veículos Automotores). "
       "Tabela de Produtos (campo G7): 0000000001=Gasolina Automotiva, 0000000002=Álcool Carburante Hidratado, 0000000003=Óleo Diesel."),

    ("H", "Estoque Físico do Fechamento do Último Dia do Mês", 11, [
        ("H1", "Segmento", "1", "1", "1", "A", "=H"),
        ("H2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("H3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("H4", "Retificação", "2", "19", "20", "N", ""),
        ("H5", "Número do Tanque de Combustível", "4", "21", "24", "N", ""),
        ("H6", "Código do Produto Armazenado no Tanque", "10", "25", "34", "N", ""),
        ("H7", "Quantidade", "10", "35", "44", "N", "Desconsiderar as casas decimais"),
    ], "Obrigatório só para contribuintes CNAE 4731-8/00."),

    ("I", "Informações da Aquisição de Álcool", 12, [
        ("I1", "Segmento", "1", "1", "1", "A", "=I"),
        ("I2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("I3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("I4", "Retificação", "2", "19", "20", "N", ""),
        ("I5", "Número da Nota Fiscal", "10", "21", "30", "N", ""),
        ("I6", "Data de Emissão da Nota", "8", "31", "38", "DATA", "DDMMAAAA"),
        ("I7", "CNPJ do Remetente", "14", "39", "52", "N", ""),
        ("I8", "UF de Origem", "2", "53", "54", "N", "Verificar Tabela UF (3.4.1), mesma codificação do Segmento D"),
        ("I9", "Valor Unitário", "14", "55", "68", "N", "Quatro casas decimais"),
        ("I10", "Quantidade", "10", "69", "78", "N", ""),
    ], "Obrigatório só para contribuintes CNAE 4731-8/00."),

    ("J", "Informações sobre TARE", 12, [
        ("J1", "Segmento", "1", "1", "1", "A", "=J"),
        ("J2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("J3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("J4", "Retificação", "2", "19", "20", "N", ""),
        ("J5", "Número do TARE", "20", "21", "40", "N", ""),
        ("J6", "Data de Vencimento do TARE", "8", "41", "48", "DATA", "DDMMAAAA"),
    ], ""),

    ("K", "Especificação de Outros Créditos (campo 6.2.1)", 13, [
        ("K1", "Segmento", "1", "1", "1", "A", "=K"),
        ("K2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("K3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("K4", "Retificação", "2", "19", "20", "N", ""),
        ("K5", "Código da Base Legal", "2", "21", "22", "N", "Verificar Tabela de Código de Base Legal p/ Outros Créditos (3.10.1)"),
        ("K6", "Valor do Crédito", "14", "23", "36", "N", ""),
    ], "Tabela de Base Legal (3.10.1) tem ~50 códigos específicos de leis estaduais do TO, além de 98 (Portaria SEFAZ 916/2005 — saldo <R$50) e 99 (Outras)."),

    ("L", "Especificação das Deduções (campo 7.2.1)", 15, [
        ("L1", "Segmento", "1", "1", "1", "A", "=L"),
        ("L2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("L3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("L4", "Retificação", "2", "19", "20", "N", ""),
        ("L5", "Código da Base Legal", "2", "21", "22", "N", "Verificar Tabela de Código de Base Legal p/ Deduções (3.11.1)"),
        ("L6", "ICMS Devido", "14", "23", "36", "N", "Preencher se L5 = 01 ou 02"),
        ("L7", "Média do ICMS", "14", "37", "50", "N", "Preencher se L5 = 01 ou 02"),
        ("L8", "Valor da Dedução", "14", "51", "64", "N", ""),
    ], "Tabela de Base Legal (3.11.1): 01/02 = Lei 1.355/02 art.9º I; 03 a 06 = leis específicas; 99 = Outras."),

    ("M", "Saídas e/ou Prestações e Entradas e/ou Aquisições do Estabelecimento do Contribuinte por Município de Origem (campo 15)", 16, [
        ("M1", "Segmento", "1", "1", "1", "A", "=M"),
        ("M2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("M3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("M4", "Retificação", "2", "19", "20", "N", ""),
        ("M5", "Município de Origem", "14", "21", "34", "N", "Código IBGE"),
        ("M6", "Domicílio Fiscal", "1", "35", "35", "A", "A=Atual, B=Anterior"),
        ("M7", "Saídas e/ou Prestações", "14", "36", "49", "N", "CFOP válidos: tabela 3.12.1 (faixa 5.xxx)"),
        ("M8", "Entradas e/ou Aquisições", "14", "50", "63", "N", "CFOP válidos: tabela 3.12.2 (faixas 1.xxx/2.xxx/3.xxx)"),
    ], "Preenchimento obrigatório só para contribuintes com inscrição estadual centralizada e para as atividades econômicas do item 15 do Manual GIAM. "
       "As tabelas 3.12.1/3.12.2 listam os CFOPs válidos de saída e de entrada por município de origem — conferir contra as tabelas oficiais de CFOP do ERP em caso de divergência."),

    ("N", "Relação de Mercadorias e/ou Produtos Adquiridos de Outros Municípios Tocantinenses com Diferimento do ICMS — Total das Notas Fiscais por Inscrição Estadual (campo 16)", 17, [
        ("N1", "Segmento", "1", "1", "1", "A", "=N"),
        ("N2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("N3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("N4", "Retificação", "2", "19", "20", "N", ""),
        ("N5", "Identificação da Empresa", "9", "21", "29", "N", "Inscrição no CCI-TO do remetente"),
        ("N6", "Domicílio Fiscal", "1", "30", "31", "A", "A=Atual, B=Anterior"),
        ("N7", "Município", "7", "32", "38", "N", "Código IBGE"),
        ("N8", "Valor Total das Notas Fiscais informadas para a inscrição do campo N5", "14", "39", "52", "N", ""),
    ], "Um registro N por remetente (Inscrição N5); o somatório dos O8 (Segmento O) para o mesmo remetente deve ser igual ao N8 (regra de consistência entre segmentos)."),

    ("O", "Relação de Mercadorias e/ou Produtos Adquiridos de Outros Municípios Tocantinenses com Diferimento do ICMS — Notas Fiscais por Inscrição Estadual (campo 16)", 18, [
        ("O1", "Segmento", "1", "1", "1", "A", "=O"),
        ("O2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("O3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("O4", "Retificação", "2", "19", "20", "N", ""),
        ("O5", "Identificação da Empresa", "9", "21", "29", "A", "Inscrição no CCI-TO do remetente"),
        ("O6", "Domicílio Fiscal", "1", "30", "31", "A", "A=Atual, B=Anterior"),
        ("O7", "Número da Nota", "7", "32", "38", "N", ""),
        ("O8", "Valor da Nota", "14", "39", "52", "N", "Somatório por N5 deve ser igual ao N8 (regra de consistência)"),
    ], "Detalhe nota a nota do Segmento N. Regra de validação cruzada: Σ(O8 | mesma Inscrição) = N8."),

    ("P", "Especificação do Diferencial de Alíquotas por UF (campo 7.6.1)", 19, [
        ("P1", "Segmento", "1", "1", "1", "A", "=P"),
        ("P2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("P3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("P4", "Retificação", "2", "19", "20", "N", ""),
        ("P5", "Domicílio Fiscal", "1", "21", "21", "A", "A=Atual, B=Anterior"),
        ("P6", "Código da UF", "2", "22", "23", "A", "Verificar Tabela UF (3.4.1)"),
        ("P7", "Valor Contábil", "14", "24", "37", "N", ""),
        ("P8", "Base de Cálculo", "14", "38", "51", "N", ""),
        ("P9", "Diferencial de Alíquota", "14", "52", "65", "N", ""),
        ("P10", "Alíquota", "4", "66", "69", "N", "Sem vírgula (ex: 1200 = 12,00%) — Tabela de Alíquotas 3.15.1 traz alíquota interna/interestadual por UF; campo novo na versão 10.0"),
    ], "Campo P10 é novidade da versão 10.0 (ver seção 2 — atualização 9.6 → 10.0)."),

    ("Q", "Especificação da Complementação de Alíquotas por UF (campo 7.9.1)", 20, [
        ("Q1", "Segmento", "1", "1", "1", "A", "=Q"),
        ("Q2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("Q3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("Q4", "Retificação", "2", "19", "20", "N", ""),
        ("Q5", "Domicílio Fiscal", "1", "21", "21", "A", "A=Atual, B=Anterior"),
        ("Q6", "Código da UF", "2", "22", "23", "A", "Verificar Tabela UF (3.4.1)"),
        ("Q7", "Valor Contábil", "14", "24", "37", "N", ""),
        ("Q8", "Base de Cálculo", "14", "38", "51", "N", ""),
        ("Q9", "Complementação de Alíquota", "14", "52", "65", "N", ""),
        ("Q10", "Alíquota", "4", "66", "69", "N", "Sem vírgula — Tabela de Alíquotas 3.15.1; campo novo na versão 10.0"),
    ], "Preenchimento exclusivo de contribuintes optantes pelo Simples Nacional. Campo Q10 é novidade da versão 10.0."),

    ("R", "Especificação dos Outros Débitos (campo 5.2.1)", 21, [
        ("R1", "Segmento", "1", "1", "1", "A", "=K (sic — mesmo valor de exemplo do PDF fonte, mas o segmento real é R)"),
        ("R2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("R3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("R4", "Retificação", "2", "19", "20", "N", ""),
        ("R5", "Código da Base Legal", "2", "21", "22", "N", "Verificar Tabela de Código de Base Legal p/ Outros Débitos (3.17.1)"),
        ("R6", "Valor do Débito", "14", "23", "36", "N", ""),
    ], "Tabela de Base Legal (3.17.1): 01 a 06 = dispositivos legais específicos; 98 = Portaria SEFAZ 916/2005 (débito transportado do período anterior, <R$50); 99 = Outros."),

    ("S", "Especificação do Diferencial de Alíquotas Consumidor Final (Saídas) por UF (campo 7.13.1)", 21, [
        ("S1", "Segmento", "1", "1", "1", "A", "=P (sic — mesmo valor de exemplo do PDF fonte, mas o segmento real é S)"),
        ("S2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("S3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("S4", "Retificação", "2", "19", "20", "N", ""),
        ("S5", "Domicílio Fiscal", "1", "21", "21", "A", "A=Atual, B=Anterior"),
        ("S6", "Código da UF", "2", "22", "23", "A", "Verificar Tabela UF (3.4.1)"),
        ("S7", "Valor Contábil", "14", "24", "37", "N", ""),
        ("S8", "Base de Cálculo", "14", "38", "51", "N", ""),
        ("S9", "Diferencial de Alíquota", "14", "52", "65", "N", ""),
        ("S10", "Alíquota Consumidor", "4", "66", "69", "N", "Sem vírgula — Tabela de Alíquotas 3.18.1 (alíquota interna do consumidor final por UF)"),
        ("S11", "Origem", "14", "70", "83", "N", ""),
        ("S12", "Destino", "14", "84", "97", "N", ""),
    ], "Segmento inteiramente novo na versão 10.0 (não existia na 9.6) — ver seção 2, item 2.1.9. "
       "As observações de S1 e R1 no PDF fonte trazem '=K' e '=P' respectivamente, aparentemente reaproveitadas por engano de outro segmento na publicação oficial; "
       "sinalizar para o usuário se isso gerar dúvida ao validar o preenchimento real (campo Segmento deve conter o próprio código do segmento, R e S, não K/P)."),

    ("Z", "Indica o Final da Declaração", 23, [
        ("Z1", "Segmento", "1", "1", "1", "A", "=Z"),
        ("Z2", "Inscrição Estadual", "9", "2", "10", "N", ""),
        ("Z3", "Período de Referência", "6", "13", "18", "N", "MMAAAA"),
        ("Z4", "Retificação", "2", "19", "20", "N", ""),
        ("Z5", "Total de Registros da declaração", "3", "21", "23", "N", "Não incluindo o segmento Z"),
    ], "Último registro do arquivo — fecha a declaração e totaliza os registros (exceto ele mesmo)."),
]


def montar_tabela_campos(campos):
    linhas = [
        "| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |",
        "|---|---|---|---|---|---|---|",
    ]
    for campo, descricao, tamanho, pos_ini, pos_fim, formato, obs in campos:
        linhas.append(
            f"| {campo} | {descricao} | {tamanho} | {pos_ini} | {pos_fim} | {formato} | {obs} |"
        )
    return "\n".join(linhas)


def gerar_markdown_segmento(codigo, descricao, pagina, campos, observacoes_gerais):
    tabela = montar_tabela_campos(campos)

    obs_secao = f"\n\n{observacoes_gerais}" if observacoes_gerais else ""

    return f"""---
id: gia_to-segmento-{codigo.lower()}
titulo: "Segmento {codigo} — {descricao}"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento {codigo}

tags:
  - gia_to
  - giam
  - icms
  - segmento_{codigo.lower()}

fonte:
  tipo: documento_oficial
  nome: "{FONTE_NOME}"
  versao: "{FONTE_VERSAO}"
  atualizacao: "{FONTE_ATUALIZACAO}"
  pagina_inicio: {pagina}

criado_em: {HOJE}
atualizado_em: {HOJE}
---

# Segmento {codigo}

## Descrição

{descricao}

## Campos

{tabela}{obs_secao}

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
"""


def gerar_indice():
    linhas = [
        "---",
        "id: gia-to-indice",
        "titulo: \"Índice da GIA-TO (GIAM) - Leiaute 10.0\"",
        "tipo: DOCUMENTACAO",
        "status: APROVADO",
        "",
        "dominio:",
        "  - fiscal",
        "  - gia_to",
        "",
        "fonte:",
        "  tipo: documento_oficial",
        f'  nome: "{FONTE_NOME}"',
        f'  versao: "{FONTE_VERSAO}"',
        f'  atualizacao: "{FONTE_ATUALIZACAO}"',
        "",
        f"criado_em: {HOJE}",
        f"atualizado_em: {HOJE}",
        "---",
        "",
        "# GIA-TO (GIAM) — Leiaute 10.0",
        "",
        (
            "GIA-M — Guia de Informação e Apuração Mensal do ICMS do estado do "
            "Tocantins. Diferente dos manuais SPED (ECD, EFD ICMS/IPI, EFD "
            "Contribuições, que usam Bloco/Registro), a GIAM é um arquivo texto de "
            "posição fixa organizado em **Segmentos** (A a Z), sem blocos."
        ),
        "",
        "## Segmentos disponíveis",
        "",
    ]

    for codigo, descricao, _pagina, _campos, _obs in SEGMENTOS:
        caminho = f"03_segmentos/segmento_{codigo.lower()}.md"
        linhas.append(f"- [Segmento {codigo}]({caminho}) — {descricao}")

    return "\n".join(linhas) + "\n"


def main():
    DEST.mkdir(parents=True, exist_ok=True)

    for codigo, descricao, pagina, campos, observacoes_gerais in SEGMENTOS:
        conteudo = gerar_markdown_segmento(codigo, descricao, pagina, campos, observacoes_gerais)
        caminho = DEST / f"segmento_{codigo.lower()}.md"
        caminho.write_text(conteudo, encoding="utf-8")
        print(f"[OK] Segmento {codigo} -> {caminho}")

    indice_path = DEST.parent / "indice.md"
    indice_path.write_text(gerar_indice(), encoding="utf-8")
    print(f"[OK] Índice -> {indice_path}")


if __name__ == "__main__":
    main()
