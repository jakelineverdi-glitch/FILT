---
confluence_page_id: 4987942836
confluence_versao: 2
titulo: "Estoque» Saldo Operação Fiscal"
status: ativa
sincronizado_em: 2026-08-05T13:28:21
---

# Estoque» Saldo Operação Fiscal

Objetivo
O relatório de Saldo Operação Fiscal visa exibir o saldo de itens e valores de notas fiscais que estão disponíveis para serem referenciados em operações futuras, como devoluções ou notas complementares. A rotina permite acompanhar o quanto de uma nota de origem (como uma venda) já foi utilizado por uma nota de destino (como uma devolução), apresentando o saldo remanescente. Esta ferramenta consolida informações das rotinas de Nota Fiscal e Outras Movimentações, sendo essencial para a gestão e o controle de documentos fiscais referenciados.
Acesso
Relatórios » Financeiro » Saldo Operação Fiscal
Índice
1.0 Pré-requisitos
Para a utilização desta rotina, é necessário ter registros de notas fiscais emitidas com a natureza de operação filtrada no sistema.
2.0 Filtros da Consulta
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Empresa: Selecione a empresa desejada. (Campo obrigatório)
- Estabelecimento: Selecione o estabelecimento desejado. (Campo obrigatório)
- Natureza Operação Origem: Selecione a natureza de operação de origem. (Campo obrigatório)
- Data Emissão Notas Origem: Defina um período inicial e final para a busca das transações.
- Data Emissão Notas Destino: Defina um período inicial e final para a busca das transações.
- Pessoa: Permite selecionar uma pessoa específica para refinar a busca.
- Marca: Permite filtrar os itens por marca.
- Grupo de Itens: Permite filtrar os itens por grupo.
- Item: Permite selecionar um item específico.
- Vendedor: Permite selecionar um vendedor específico.
- Pendentes/Baixadas: Permite filtrar os itens com situação Pendente e Baixado.
- Local de estoque: Permite selecionar o local de estoque.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório
O relatório exibe os resultados da consulta com as seguintes informações, detalhadas por transação e agrupadas por pessoa:
3.1 Detalhamento por Transação
O relatório é agrupado por Pessoa (em formato de acordeão), e dentro de cada pessoa, são exibidas as seguintes colunas:
- Nota Fiscal: Número da nota fiscal. Este campo possui um link que direciona para o detalhamento da nota.
- Emissão: Data de emissão da nota fiscal.
- Item: Descrição do item. Este campo possui um link para o detalhamento do item.
- Quant. Total: Quantidade total do item na nota.
- Valor Total: Valor total do item na nota.
- Quantidade Entregue: Quantidade do item que já foi entregue.
- Valor Rec (R$): Valor recebido.
- Quantidade Pendente: Quantidade do item que ainda está pendente de entrega.
- Valor Pendente: Valor do item que ainda está pendente.
- Natureza Operação: Descrição da natureza da operação fiscal.
[conteúdo visual omitido — ver página/tarefa original]
3.2 Linha de Totais por Pessoa
Ao final de cada agrupamento por pessoa, é apresentada uma linha de totais com as seguintes informações:
- Quantidade: Quantidade total de itens para a pessoa.
- Valor: Valor total dos itens para a pessoa.
- Qtde Rec: Quantidade total recebida.
- Valor Rec: Valor total recebido.
- Qtde Saldo: Quantidade total em saldo.
- Valor Saldo: Valor total em saldo.
[conteúdo visual omitido — ver página/tarefa original]
3.3 Total por Estabelecimento
Ao final do relatório, é apresentada uma linha de resumo por estabelecimento com os seguintes totais:
- Quantidade: Quantidade total de itens no estabelecimento.
- Valor: Valor total dos itens no estabelecimento.
- Qtde Rec: Quantidade total recebida no estabelecimento.
- Valor Rec: Valor total recebido no estabelecimento.
- Qtde Saldo: Quantidade total em saldo no estabelecimento.
- Valor Saldo: Valor total em saldo no estabelecimento
[conteúdo visual omitido — ver página/tarefa original]
4.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2508
11/08/2025
Autor: Edlaine Jovita 
2509
17/09/2025
Revisor: Edlaine Jovita 
