---
confluence_page_id: 4987943291
confluence_versao: 2
titulo: "Financeiro » Contas Analíticas"
status: ativa
sincronizado_em: 2026-08-05T13:28:24
---

# Financeiro » Contas Analíticas

Objetivo
O relatório de Contas Analíticas tem como objetivo principal fornecer uma visão detalhada das movimentações financeiras de uma conta analítica específica no sistema. Esta ferramenta é essencial para o controle e a análise de saldos e transações de contas que requerem um acompanhamento mais granular, como impostos a recuperar (ex: ICMS a Recuperar), adiantamentos, ou outras contas de detalhe. Com ele, é possível verificar o fluxo de débitos e créditos, identificar a origem e o destino dos lançamentos, e garantir a precisão dos registros contábeis para fins de conciliação e auditoria.
Acesso
Relatórios » Financeiro » Contas Analíticas
Índice
1.0 Pré-requisitos
Para a utilização desta rotina, é necessário ter registros de lançamentos financeiros associados a contas analíticas no sistema.
2.0 Filtros da Consulta
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Estabelecimento: Selecione o estabelecimento desejado. (Campo obrigatório)
- Data: Defina um período inicial e final para a busca das transações. (Campo obrigatório)
- Lançamentos: Permite filtrar por tipo de lançamento. (Consistentes, Inconsistentes e Todos)
- Cod. Reduzido: Insira o código reduzido da conta.
- Analítica: Selecione a conta analítica específica que deseja consultar. (Campo obrigatório)
- Checkbox “Não exibir lançamentos estornados”: Marque esta opção para excluir do relatório os lançamentos que foram estornados no sistema.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório
O relatório exibe os resultados da consulta com as seguintes informações, detalhadas por transação:
Cabeçalho por Conta Analítica:
- Conta Analítica: Nome e código da conta analítica que está sendo consultada.
As colunas a seguir possuem setas de ordenação (↑↓), permitindo organizar os dados de forma crescente ou decrescente:
Detalhamento por Transação:
- Data: Data em que a transação foi realizada.
- Lançamento: Número do lançamento financeiro.
- Sequência: Número de sequência da transação dentro do lançamento.
- Contra-Partida: Identificação da conta de contrapartida do lançamento.
- Descrição: Descrição da conta analítica.
- Centro de Resultado: Centro de resultado associado à transação, se aplicável.
- Descrição: Descrição do centro de resultado.
- Valor: Valor da transação.
- Tipo: Indica o tipo de lançamento (ex: D para Débito, C para Crédito).
- Histórico: Descrição adicional sobre o histórico da transação.
- Situação: Situação do lançamento.
[conteúdo visual omitido — ver página/tarefa original]
Linha de Resumo:
Ao final do relatório, é apresentada uma linha de resumo consolidada da conta analítica consultada, com a observação de que lançamentos inconsistentes não são considerados nos saldos:
- Saldo Inicial: Saldo da conta analítica no início do período selecionado.
- Débitos: Soma total dos valores de débito registrados na conta analítica no período.
- Créditos: Soma total dos valores de crédito registrados na conta analítica no período.
- Saldo Final: Saldo final da conta analítica após todas as movimentações de débito e crédito no período.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2508
05/08/2025
Autor: Edlaine Jovita
