---
confluence_page_id: 5559975949
confluence_versao: 3
titulo: "Financeiro » Crédito Devolução"
status: ativa
sincronizado_em: 2026-08-05T13:28:40
---

# Financeiro » Crédito Devolução

Objetivo
A rotina Crédito Devolução tem como finalidade fornecer um relatório detalhado dos créditos originados por devoluções, agrupados por pessoa, permitindo ao analista financeiro e de faturamento identificar rapidamente o saldo disponível e a utilização desses créditos por cliente ou fornecedor, bem como por filial. Essa funcionalidade facilita o controle contábil e fiscal e contribui para decisões mais assertivas no processo de contas a pagar e a receber.
Acesso
Relatórios » Financeiro » Crédito Devolução 
Índice
1.0 Pré-requisitos
Para a utilização desta rotina, é necessário ter Notas Fiscais de devolução sejam elas entradas ou saídas.
2.0 Filtros da Consulta
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Empresa: Selecione a empresa desejada. (Campo obrigatório)
- Estabelecimento: Selecione o estabelecimento desejado. (Campo obrigatório)
- Data de Emissão: Informe as datas para definir o período da consulta.
- Data de Vencimento: Informe as datas para definir o período da consulta.
- Data de Pagamento: Informe as datas para definir o período da consulta.
- Documento Origem: Nesse campo é possível informar uma nota fiscal específica para consultar todas as notas que originaram crédito devolução a partir dela.
- Tipo Pessoa: seleção única entre "Cliente" (padrão) e "Fornecedor". 
- Com "Cliente" selecionado, o sistema lista apenas créditos que geraram títulos a receber (devoluções de venda).
- Com "Fornecedor" selecionado, o sistema lista apenas créditos que geraram títulos a pagar (devoluções de compra).
- Status: filtro pelo status do crédito — "Pendente", "Quitado" ou "Todos". Por padrão, vêm selecionados os títulos pendentes.
- Ordenar por: "Pessoa" (padrão, ordem alfabética) ou "Data emissão" (ordem cronológica).
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório
Após aplicar os filtros, o relatório organiza os dados da seguinte forma:
- Os dados são separados em abas ou seções dinâmicas, uma para cada Estabelecimento/Filial selecionado (ex: "Filial 1 - Filt", "Filial 2 - Nimitz").
- A tabela principal de cada aba exibe as colunas:
- Pessoa: nome da pessoa vinculada ao título.
- Documento Origem: série e número da nota fiscal que originou o crédito, com hiperlink direto para o documento.
- Data: data de emissão do crédito.
- Valor Total: valor total do crédito no momento da criação.
- Valor Utilizado: valor já baixado em outras operações.
- Saldo: resultado de Valor Total − Valor Utilizado.
- Os registros são ordenados conforme o filtro "Ordenar por": por Pessoa (alfabética) ou por Data (cronológica).
- No rodapé de cada aba/filial, uma linha fixa "Total Filial" soma os valores de Valor Total, Valor Utilizado e Saldo de todos os registros exibidos naquela filial.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Seção de Resumo por Pessoa
Abaixo da tabela analítica, um quadro expansível chamado "Resumo por pessoa" consolida os saldos por pessoa, somando os valores de todas as filiais filtradas (mesmo que a pessoa tenha registros em mais de uma filial ou mais de um documento):
- Pessoa (exibida em negrito)
- Valor Total
- Valor Utilizado
- Saldo: resultado de Valor Total − Valor Utilizado
Cada pessoa aparece em uma única linha no resumo, mesmo que possua múltiplos documentos ou esteja presente em múltiplas filiais.
[conteúdo visual omitido — ver página/tarefa original]
3.2 Exportação para PDF
Para exportar os dados do relatório, siga os passos abaixo:
- Clique no menu '3 pontos' no canto superior direito da tela
- Clique na opção 'Download PDF'
- O PDF será disponibilizado para armazenamento na máquina, basta salvar onde desejar e abri-lo.
No cabeçalho do relatório são disponibilizados os dados da filial logada e os parâmetros de filtragem para gerar o relatório.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2607
16/07/2026
Autor: Raquel Trombeta
