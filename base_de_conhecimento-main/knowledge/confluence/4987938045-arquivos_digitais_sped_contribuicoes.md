---
confluence_page_id: 4987938045
confluence_versao: 2
titulo: "Arquivos Digitais » SPED Contribuições"
status: ativa
sincronizado_em: 2026-08-05T13:27:54
---

# Arquivos Digitais » SPED Contribuições

Objetivo
A geração do SPED Contribuições visa automatizar a escrituração das contribuições do PIS e da COFINS, reunindo de forma estruturada as informações fiscais e contábeis exigidas pela Receita Federal. Por meio dessa funcionalidade, o sistema organiza os dados provenientes dos lançamentos de documentos fiscais, apurações e demais operações, gerando o arquivo digital no layout estabelecido pelo Fisco. Isso garante maior segurança, agilidade e conformidade legal na entrega da obrigação acessória, reduzindo erros manuais e facilitando a validação e transmissão pelo Programa Validador da Receita Federal (PVA).
Acesso
Processos » Arquivos Digitais » SPED Contribuições
Índice
1.0 Pré-requisitos
Configurações » Fiscal » SPED Contribuições: nessa rotina são definidas as informações necessárias para a correta geração do arquivo do SPED Contribuições, conforme o regime tributário e a atividade econômica da empresa. As configurações envolvem a definição de códigos, parâmetros fiscais e demais dados que garantem o preenchimento adequado dos registros exigidos pela Receita Federal.
2.0 Geração do arquivo
Data Inicial: Refere-se à data de início do período a ser considerado na escrituração do SPED Contribuições. Normalmente, corresponde ao primeiro dia do mês ou do período contábil que está sendo reportado.
Data Final: Indica a data de término do período a ser considerado na escrituração. Geralmente, corresponde ao último dia do mês ou do período contábil.
Tipo de Escrituração: Neste campo, deve-se selecionar o tipo de escrituração a ser realizada:
- Original: utilizada quando a escrituração está sendo transmitida pela primeira vez para o período informado.
- Retificadora: utilizada quando já houve uma transmissão anterior e é necessário realizar correções ou ajustes.
Indicador de Movimento: Indica se houve movimentações de PIS e COFINS no período informado.
- Com Movimento: selecionar quando houver registros de entradas, saídas ou apuração.
- Sem Movimento: selecionar quando não houver movimentação.
Importante: mesmo que não tenha ocorrido movimentação, o envio do SPED Contribuições é obrigatório para algumas empresas.
Indicador de Situação Especial: Utilizado para indicar se a empresa esteve em alguma situação especial durante o período de escrituração. As opções são:
- 0 – Situação Normal: período normal de envio, sendo a data inicial o primeiro dia do mês e final o último dia do período.
- 1 – Abertura: início das atividades da empresa.
- 2 – Cisão Total: quando a empresa se divide e deixa de existir.
- 3 – Cisão Parcial: quando parte da empresa é desmembrada para formar outra.
- 4 – Fusão: junção de duas ou mais empresas para formar uma nova.
- 5 – Incorporação: quando uma empresa é absorvida por outra.
- 6 – Encerramento: término definitivo das atividades da empresa.
Número do Recibo da Retificação: obrigatório somente quando o “Tipo de Escrituração” for Retificadora. Deve-se informar o número do recibo da escrituração original previamente transmitida, para ocorrer relação da retificação com a versão anterior do arquivo.
Após preencher os campos clicar em “GERAR” para realizar o Download do Arquivo.
[conteúdo visual omitido — ver página/tarefa original]
O arquivo será gerado em formato .txt, conforme o layout definido no manual do SPED Contribuições da Receita Federal. Após a geração, clique em “Fazer download” para salvar o arquivo em sua máquina. Esse arquivo pode ser enviado ao contador ou importado diretamente no PVA (Programa Validador e Assinador) da Receita para validação e transmissão.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Blocos do SPED Contribuições
A EFD Contribuições é composta por blocos que organizam as informações em grupos conforme sua finalidade. Em caso de erro durante a geração ou validação do arquivo, este resumo pode ajudar o usuário a identificar em qual parte do sistema buscar os dados relacionados.
Bloco 0 – Abertura, Identificação e Referências: Contém os dados cadastrais da empresa.
Descrição
Registro
Obrigatoriedade
Abertura do Arquivo Digital e Identificação da Pessoa Jurídica
0000
Obrigatório
Abertura do Bloco 0
0001
Obrigatório
Identificação da Sociedade em Conta de Participação - SCP
0035
Obrigatório caso a indicação da pessoa jurídica for: 
- 03 - Pessoa jurídica em geral participante de SCP como sócia ostensiva 
- 04 – Sociedade cooperativa participante de SCP como sócia ostensiva 
- 05 – Sociedade em Conta de Participação - SCP
Dados do Contabilista
0100
Obrigatório caso haja informação a ser prestada
Regimes de Apuração da Contribuição Social e de Apropriação de Crédito
0110
Obrigatório
Tabela de Receita Bruta Mensal para Fins de Rateio de Créditos Comuns
0111
Obrigatório caso código indicador da incidência tributária no período for: 
- 1 – Escrituração de operações com incidência exclusivamente no regime não-cumulativo;
- 3 – Escrituração de operações com incidência nos regimes não-cumulativo e cumulativo.
Identificação de EFD-Contribuições sem dados a Escriturar
0120
Obrigatório caso haja informação a ser prestada
Tabela de Cadastro de Estabelecimento
0140
Obrigatório
Regime de Apuração da Contribuição Previdenciária sobre a Receita Bruta
0145
Obrigatório caso haja informação a ser prestada
Tabela de Cadastro do Participante
0150
Obrigatório caso haja informação a ser prestada
Identificação das Unidades de Medida
0190
Obrigatório caso haja informação a ser prestada
Tabela de Identificação do Item (Produtos e Serviços)
0200
Obrigatório caso haja informação a ser prestada
Alteração do Item
0205
Obrigatório caso haja informação a ser prestada
Código de Produto conforme Tabela ANP (Combustíveis)
0206
Obrigatório caso haja informação a ser prestada
Código de Grupos por Marca Comercial – REFRI (Bebidas Frias)
0208
Obrigatório caso haja informação a ser prestada
Tabela de Natureza da Operação/ Prestação
0400
Obrigatório caso haja informação a ser prestada
Tabela de Informação Complementar do Documento Fiscal
0450
Obrigatório caso haja informação a ser prestada
Plano de Contas Contábeis – Contas Informadas
0500
Obrigatório caso haja informação a ser prestada
Centro de Custos
0600
Obrigatório caso haja informação a ser prestada
Composição das Receitas do Período – Receita Bruta e Demais Receitas
0900
Obrigatório (se a escrituração for transmitida após o prazo regular de entrega)
Encerramento do Bloco 0
0990
Obrigatório
Bloco A – Documentos Fiscais de Serviços (PIS/COFINS): Registra receitas de prestação de serviços.
Descrição
Registro
Obrigatoriedade
Abertura do Bloco A
A001
Obrigatório
Identificação do Estabelecimento
A010
Obrigatório
Documento – Nota Fiscal de Serviço
A100
Obrigatório caso haja informação a ser prestada
Complemento de Documento – Informação Complementar da NF
A110
Obrigatório caso haja informação a ser prestada
Processo Referenciado
A1111
Obrigatório caso haja informação a ser prestada
Informação Complementar – Operações de Importação
A120
Obrigatório caso haja informação a ser prestada
Complemento de Documento – Itens do Documento
A170
Obrigatório se existir registro A100
Encerramento do Bloco A
A990
Obrigatório
Bloco C – Documentos Fiscais de Mercadorias (PIS/COFINS): Abrange notas fiscais de entrada e saída de mercadorias.
Descrição
Registro
Obrigatoriedade
Abertura do Bloco C
C001
Obrigatório
Identificação do Estabelecimento
C010
Obrigatório
Documento - Nota Fiscal (código 01), Nota Fiscal Avulsa (código 1B), Nota Fiscal de Produtor (código 04) e NF-e (código 55)
C100
Obrigatório caso haja informação a ser prestada
Complemento de Documento – Informação Complementar da Nota Fiscal (códigos 01, 1B, 04 e 55)
C110
Obrigatório caso haja informação a ser prestada
Processo Referenciado
C111
Obrigatório caso haja informação a ser prestada
Complemento de Documento – Operações de Importação (código 01)
C120
Obrigatório se existir no mínimo 1 CFOP iniciado em 3
Complemento de Documento – Itens do Documento (códigos 01, 1B, 04 e 55)
C170
Obrigatório se existir registro C100
Registro Analítico do Documento (código 65)
C170
Obrigatório se existir C100 e código do modelo igual a “65”
Consolidação de Notas Fiscais Eletrônicas Emitidas pela Pessoa Jurídica (Código 55) – Operações de Vendas
C180
Obrigatório caso haja informação a ser prestada
Detalhamento da Consolidação - Operações de Vendas - PIS/PASEP
C181
Obrigatório se existir C180
Detalhamento da Consolidação - Operações de Vendas – COFINS
C185
Obrigatório se existir C180
Processo Referenciado
C188
Obrigatório caso haja informação a ser prestada
Consolidação de Notas Fiscais Eletrônicas (Código 55) – Operações de Aquisição com Direito a Crédito, e Operações de Devolução de Compras e Vendas.
C190
Obrigatório caso haja informação a ser prestada
Detalhamento da Consolidação – Operações de Aquisição com Direito a Crédito, e Operações de Devolução de Compras e Vendas – PIS/PASEP
C191
Obrigatório se existir C190
Detalhamento da Consolidação - Operações de Aquisição com Direito a Crédito, e Operações de Devolução de Compras e Vendas – COFINS
C195
Obrigatório se existir C190
Processo Referenciado
C198
Obrigatório caso haja informação a ser prestada
Complemento de Documento – Operações de Importação (código 55)
C199
Obrigatório se existir no mínimo 1 CFOP iniciado em 3 em C191 e C195
Nota Fiscal de Venda a Consumidor (Código 02) - Consolidação de Documentos Emitidos
C380
Obrigatório caso haja informação a ser prestada
Detalhamento da Consolidação – PIS/PASEP
C381
Obrigatório se valor documento maior que 0 no C380
Detalhamento da Consolidação – COFINS
C385
Obrigatório se valor documento maior que 0 no C380
Notas Fiscais de Venda a Consumidor (Códigos 02, 2D, 2E e 59) – Aquisições/Entradas com Crédito
C395
Obrigatório caso haja informação a ser prestada
Itens do Documento (Códigos 02, 2D, 2E e 59) – Aquisições/Entradas com Crédito
C396
Obrigatório de existir C395
Equipamento ECF (códigos 02 e 2D)
C400
Obrigatório caso haja informação a ser prestada
Redução Z (códigos 02 e 2D)
C405
Obrigatório se existir C400
Resumo Diário de Documentos Emitidos por ECF – PIS/PASEP (Códigos 02 e 2D)
C481
Obrigatório caso haja informação a ser prestada
Resumo Diário de Documentos Emitidos por ECF – COFINS (Códigos 02 e 2D)
C485
Obrigatório caso haja informação a ser prestada
Processo Referenciado
C498
Obrigatório caso haja informação a ser prestada
Consolidação de Documentos Emitidos por ECF (Códigos 02, 2D, 59 e 60)
C490
Obrigatório caso haja informação a ser prestada
Detalhamento da Consolidação de Documentos Emitidos por ECF (Códigos 02, 2D, 59 e 60) – PIS/PASEP
C491
Obrigatório caso haja informação a ser prestada
Detalhamento da Consolidação de Documentos Emitidos por ECF (Códigos 02, 2D, 59 e 60) – COFINS
C495
Obrigatório caso haja informação a ser prestada
Processo Referenciado - Documentos Emitidos Por ECF
C499
Obrigatório caso haja informação a ser prestada
Nota Fiscal/Conta de Energia Elétrica (Código 06), Nota Fiscal de Energia Elétrica Eletrônica – NF3e (Código 66), Nota Fiscal/Conta de fornecimento D’água Canalizada (Código 29), Nota Fiscal/Consumo Fornecimento de Gás (Código 28) e NF-e (Código 55) – Documentos de Entrada / Aquisição com Crédito
C500
Obrigatório caso haja informação a ser prestada
Complemento da operação (Códigos 06, 28 e 29) – PIS/PASEP
C501
Obrigatório se existir C500
Complemento da operação (Códigos 06, 28 e 29) – COFINS
C505
Obrigatório se existir C500
Processo Referenciado
C509
Obrigatório caso haja informação a ser prestada
Consolidação Diária de Notas Fiscais/Contas de Energia Elétrica (Código 06), Nota Fiscal/Conta de Fornecimento d´água (Código 29) e Nota Fiscal/Conta de Fornecimento de Gás (Código 28) (Empresas Obrigadas ou Não Obrigadas Ao Convenio ICMS 115/03) - - Documentos de Saídas
C600
Obrigatório caso haja informação a ser prestada
Complemento da Consolidação Diária (Códigos 06, 29 e 28) – Documentos de Saidas - PIS/PASEP
C601
Obrigatório se existir C600
Complemento da Consolidação Diária (Códigos 06, 29 e 28) – Documentos de Saidas – COFINS
C605
Obrigatório se existir C600
Processo Referenciado
C609
Obrigatório caso haja informação a ser prestada
Encerramento do Bloco C
C990
Obrigatório
Bloco D – Documentos de Transporte e Comunicação: Utilizado por empresas de transporte ou telecomunicações para informar documentos de prestação de serviços.
Se for gerado indevidamente, pode ser necessário revisar os cadastros de CFOP e natureza das operações.
Bloco F – Demais Operações e Receitas: Inclui receitas financeiras, variações cambiais, receitas de aluguéis, entre outras que não constam nos documentos fiscais.
Consulte os lançamentos manuais ou financeiros que não geram NF, mas impactam PIS/COFINS.
Bloco M – Créditos de PIS e COFINS: Informações sobre apropriação e controle de créditos. Inclui crédito presumido, crédito sobre insumos, entre outros.
Revise o lançamento de despesas e a parametrização de itens que geram crédito.
Bloco 1 – Complemento da Escrituração: Registra informações adicionais, como processos judiciais, valores retidos, etc.
Verifique se foram cadastradas corretamente as retenções e os dados complementares no sistema.
Bloco 9 – Encerramento: Bloco de encerramento da escrituração e totalização dos registros.
Erros aqui geralmente são consequência de inconsistências em blocos anteriores.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2306
06/06/2023
Autor: Ana Lucia
 
