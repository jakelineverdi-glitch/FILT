---
confluence_page_id: 4987943339
confluence_versao: 3
titulo: "Financeiro » Contas Centro de Resultado"
status: ativa
sincronizado_em: 2026-08-05T13:28:39
---

# Financeiro » Contas Centro de Resultado

Objetivo
O relatório de Contas Centro de Resultado tem como objetivo principal fornecer uma visão detalhada das movimentações financeiras associadas a um Centro de Resultado específico no sistema. Esta ferramenta é essencial para a gestão de custos e receitas por áreas, projetos ou departamentos, permitindo uma análise aprofundada da performance de cada centro de resultado. Com ele, é possível identificar os débitos e créditos, acompanhar o histórico das transações e verificar a situação dos lançamentos, contribuindo para um controle financeiro mais preciso e estratégico.
Acesso
Relatórios » Financeiro » Contas Centro de Resultado
Índice
1.0 Pré-requisitos
Para a utilização desta rotina, é necessário ter registros de lançamentos financeiros associados a Centros de Resultado no sistema.
2.0 Filtros da Consulta
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Estabelecimento: Selecione o estabelecimento desejado. (Campo obrigatório)
- Data: Defina um período inicial e final para a busca das transações. (Campo obrigatório)
- Lançamentos: Permite filtrar por tipo de lançamento.(Consistentes, Inconsistentes e Todas)
- Centro de Resultado: Insira o código do Centro de Resultado, se aplicável.
- Descrição Centro de Resultado: Selecione a descrição do Centro de Resultado desejado. (Campo obrigatório)
- Reduzida Analítica: Insira o código reduzido da conta analítica, se aplicável.
- Analítica: Selecione a conta analítica específica que deseja consultar, se aplicável.
- Não exibir lançamentos estornados: Marque esta opção para excluir do relatório os lançamentos que foram estornados no sistema.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório
O relatório exibe os resultados da consulta com as seguintes informações, detalhadas por transação:
Cabeçalho por Centro de Resultado:
- Centro de Resultado: Nome e código do Centro de Resultado que está sendo consultado (ex: Centro de Resultado: 01.01 - Centro de resultado).
Detalhamento por Transação:
As colunas a seguir possuem setas de ordenação (↑↓), permitindo organizar os dados de forma crescente ou decrescente:
- Data: Data em que a transação foi realizada.
- Lançamento: Número do lançamento financeiro.
- Sequência: Número de sequência da transação dentro do lançamento.
- Débito: Código da conta de débito.
- Descrição: Descrição da conta de débito.
- Centro de Resultado Débito: Código do centro de resultado débito.
- Descrição: Descrição da conta de resultado.
- Crédito: Código da conta de crédito.
- Descrição: Descrição da conta de crédito.
- Centro de Resultado Crédito: Código do centro de resultado crédito.
- Descrição: Descrição da conta de crédito.
- Valor: Valor da transação.
- Histórico: Descrição adicional sobre o histórico da transação.
- Situação: Situação do lançamento.
[conteúdo visual omitido — ver página/tarefa original]
Linha de Resumo:
Ao final do relatório, é apresentada uma linha de resumo consolidada do Centro de Resultado consultado, com a observação de que lançamentos inconsistentes não são considerados nos saldos:
- Saldo Inicial: Saldo do Centro de Resultado no início do período selecionado.
- Débitos: Soma total dos valores de débito registrados no Centro de Resultado no período.
- Créditos: Soma total dos valores de crédito registrados no Centro de Resultado no período.
- Saldo Final: Saldo final do Centro de Resultado após todas as movimentações de débito e crédito no período.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2508
05/08/2025
Autor: Edlaine Jovita
