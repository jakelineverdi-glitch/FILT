---
confluence_page_id: 4987943414
confluence_versao: 2
titulo: "Financeiro » Contas a Receber"
status: ativa
sincronizado_em: 2026-08-05T13:28:40
---

# Financeiro » Contas a Receber

Objetivo
O relatório de Contas a Receber exibe os registros de contas a receber, permitindo ao usuário consultar e analisar detalhadamente os valores que a empresa tem a receber. A rotina foi desenvolvida para oferecer uma visão clara e organizada das obrigações financeiras de terceiros com a sua empresa, auxiliando na gestão e no controle do fluxo de caixa.
Com este relatório, o usuário pode filtrar e agrupar as informações de diferentes maneiras, como por empresa, data de vencimento, e status (por exemplo, pendente, quitado ou vencido). O relatório também permite a exportação dos dados para os formatos PDF e CSV, facilitando a análise e o compartilhamento das informações. Esta ferramenta contribui para uma melhor tomada de decisão financeira, ajudando a identificar os recebimentos futuros e pendentes, a gerenciar cobranças e a otimizar os processos de controle de receita.
Acesso
Relatórios » Financeiro » Contas a Receber
Índice
1.0 Pré-requisitos
Para a utilização desta rotina, é necessário ter registros de contas a receber no sistema.
2.0 Filtros da Consulta
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Empresa: Selecione a empresa desejada. (Campo obrigatório)
- Estabelecimento: Selecione o estabelecimento desejado. (Campo obrigatório)
- Data de Emissão: Informe as datas para definir o período da consulta.
- Data de Vencimento: Informe as datas para definir o período da consulta.
- Data de Pagamento: Informe as datas para definir o período da consulta.
- Status: Selecione uma ou mais situações (ex: Pendente, Quitado, Renegociado e Vencida).
- Situações a Desconsiderar: Selecione uma ou mais situações para desconsiderar no relatório. (Ex. Boleto, cheques devolvidos, bens e ativos, etc.)
- Pessoa Física/ Jurídica: Selecione na lista (Pessoa Física, Jurídica ou Ambas).
- Grupo de Crédito: Selecione na lista os cadastros realizados de Grupo de Crédito.
- Pessoa: Selecione uma pessoa específica na lista.
- Vendedor: Selecione um vendedor na lista.
- Ordenar por: Selecione o critério de ordenação do relatório (Data de Vencimento e Pessoa).
- Checkbox “Mostrar Itens da Nota Fiscal”: Marque para exibir nos resultados os itens da nota fiscal.
- Checkbox “Imprimir Resumo Faixa de Dias”: Ao marcar, o campo de “Data para Cobrança” é obrigatório.
- Percentual de Juros: Permite definir o percentual de juros para refinar as buscas do relatório.
- Percentual de Desconto: Permite definir o percentual de desconto para refinar as buscas do relatório.
- Data para Cobrança: Permite selecionar a data para cobrança.
- Agrupar por: Selecione o critério de agrupamento dos resultados (opções: Data de Vencimento, Pessoa e Complemento).
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório
O relatório apresenta os resultados da consulta, por filial, oferecendo opções de agrupamento para visualização:
- O agrupamento por Data de Vencimento organiza os dados cronologicamente, com a data de vencimento no cabeçalho de cada seção.
- O agrupamento por Pessoa organiza as informações por indivíduo, exibindo o nome da pessoa no cabeçalho de cada grupo.
- O agrupamento por Complemento organiza as informações por complemento, exibindo o nome da pessoa e complemento no cabeçalho de cada grupo.
No conteúdo do relatório é exibido:
- Documento: Documento financeiro, sendo exibido um link que direciona para os detalhes do documento (Ex.duplicatas a pagar)
- Dias Vencidos: Quantidade de dias vencidos
- Valor Duplicata: Valor total da duplicata
- Acréscimo Recebido: Valor de Acréscimos (Juros e/ou multas)
- Desconto Concedido: Descontos somados (Pontualidade/ Antecipação)
- Valor Recebido: Valor recebido do documento financeiro
- Multa+Juros: Valor de Multas e/ou Juros 
- Desconto Pontualidade: Valor de desconto de pontualidade
- Desconto Antecipação: Valor de desconto de antecipação
- Saldo Corrigido: Valor pendente corrigido
- Situação: Quitado, Pendente, Renegociado ou Vencida
Abaixo do “Documento Financeiro” é exibido
- Data Emissão
- Data Vencimento
- Se selecionado a caixa de seleção: “Mostrar Itens da Nota Fiscal”, é exibido:
- Código: Código do item
- Item: Descrição do item
- Quantidade
- Valor Unitário
- Valor Desconto
- Valor Total
- Linha de totais: Apresenta a quantidade total de duplicatas e soma dos valores para a seção.
O relatório também inclui os seguintes totais:
- Total Filial
- Total por forma de pagamento 
- Total geral: A soma total de Valor Duplicata, Acréscimo Recebido, Desconto Concedido, Valor Recebido, Multas + Juros, Desc. Pontualidade, Desc. Antecipação e Saldo Corrigido.
- Total por situação: O valor total para cada uma das situações do documento: Pendente, Renegociado, Quitado e Vencida.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Exportação para PDF E CSV
Para exportar os dados do relatório, siga os passos abaixo:
- Clique no ícone da impressora.
- Escolha o formato desejado entre PDF e CSV.
- O PDF gerado conterá as mesmas informações apresentadas na tela do relatório.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2508
18/08/2025
Autor: Edlaine Jovita
