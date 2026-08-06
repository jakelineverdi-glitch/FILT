---
confluence_page_id: 4987943315
confluence_versao: 2
titulo: "Financeiro » Contas Sintéticas"
status: ativa
sincronizado_em: 2026-08-05T13:28:24
---

# Financeiro » Contas Sintéticas

Objetivo
O relatório de Contas Sintéticas tem como objetivo principal fornecer uma visão consolidada e resumida das movimentações financeiras de uma conta contábil de nível superior (sintética) no sistema. Esta ferramenta é essencial para a análise gerencial e o acompanhamento do desempenho financeiro em um nível mais abrangente, agrupando as informações das contas analíticas relacionadas. Com ele, é possível obter uma visão geral dos débitos e créditos, saldos e históricos de transações, facilitando a tomada de decisões estratégicas e a elaboração de relatórios financeiros.
Acesso
Relatórios » Financeiro » Contas Sintéticas 
Índice
1.0 Pré-requisitos
Para a utilização desta rotina, é necessário ter registros de lançamentos financeiros associados a contas sintéticas (e suas respectivas contas analíticas) no sistema.
2.0 Filtros da Consulta
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Estabelecimento: Selecione o estabelecimento desejado. (Campo obrigatório)
- Data: Defina um período inicial e final para a busca das transações. (Campo obrigatório)
- Lançamentos: Permite filtrar por tipo de lançamento. (Consistentes, Inconsistentes e Todos)
- Cod. Reduzido: Insira o código reduzido da conta.
- Sintético: Selecione a conta sintética específica que deseja consultar. (Campo obrigatório)
- Checkbox “Não exibir lançamentos estornados”: Marque esta opção para excluir do relatório os lançamentos que foram estornados no sistema.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório
O relatório exibe os resultados da consulta com as seguintes informações, detalhadas por transação:
Cabeçalho por Conta Sintética:
- Conta Sintética: Nome e código da conta sintética que está sendo consultada (ex: CAIXA GERAL).
Detalhamento por Transação:
As colunas a seguir possuem setas de ordenação (↑↓), permitindo organizar os dados de forma crescente ou decrescente:
- Data: Data em que a transação foi realizada.
- Lançamento: Número do lançamento financeiro.
- Sequência: Número de sequência da transação dentro do lançamento.
- Débito: Código da conta de débito.
- Descrição: Descrição da conta de débito.
- Crédito: Código da conta de crédito.
- Descrição: Descrição da conta de crédito.
- Valor: Valor da transação.
- Histórico: Descrição adicional sobre o histórico da transação (ex: Ref. NF de Saída Nº...).
- Situação: Situação do lançamento (ex: Consistente).
[conteúdo visual omitido — ver página/tarefa original]
Linha de Resumo:
Ao final do relatório, é apresentada uma linha de resumo consolidada da conta sintética consultada, com a observação de que lançamentos inconsistentes não são considerados nos saldos:
- Saldo Inicial: Saldo da conta sintética no início do período selecionado.
- Débitos: Soma total dos valores de débito registrados na conta sintética no período.
- Créditos: Soma total dos valores de crédito registrados na conta sintética no período.
- Saldo Final: Saldo final da conta sintética após todas as movimentações de débito e crédito no período.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2508
05/08/2025
Autor: Edlaine Jovita
