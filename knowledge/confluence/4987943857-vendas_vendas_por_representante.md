---
confluence_page_id: 4987943857
confluence_versao: 3
titulo: "Vendas » Vendas por Representante"
status: ativa
sincronizado_em: 2026-08-05T13:28:42
---

# Vendas » Vendas por Representante

Objetivo
Esta rotina existe para que gestores possam acompanhar o desempenho de representantes comerciais, visualizando detalhes das vendas realizadas por cada representante, assim como o resumo dos totalizadores dos itens, marcas, grupos e clientes. Permitindo a gestão avaliar o desempenho dos representantes individualmente e por equipe.
Acesso
Relatórios » Vendas » Vendas por Representante
Índice
1.0 Pré-requisitos
É necessário possuir permissão para poder acessar o relatório e possuir registros de venda no sistema.
2.0 Vendas por Representante
Ao acessar a rotina Relatórios » Vendas » Vendas por, o sistema abrirá automaticamente uma tela principal com uma aba lateral à esquerda, onde estão localizados os filtros para geração do relatório. 
[conteúdo visual omitido — ver página/tarefa original]
Para reabrir a aba de filtros, basta clicar no ícone de filtro localizado no canto superior direito da tela.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Relatório de Venda por Representante
2.1.1 Filtro
Para gerar o relatório de vendas por representante, é necessário preencher os campos da aba lateral de filtros conforme descrito abaixo:
- Empresa: Preenchido automaticamente com a empresa à qual o usuário está conectado.
- Estabelecimento: Preenchido automaticamente com o estabelecimento vinculado à sessão ativa.
- Data de Emissão da Nota Fiscal: Preenchido automaticamente com o primeiro e o último dia do mês atual.
- Número do Documento: Permite filtrar pela venda correspondente ao número da nota fiscal. Informar apenas o número, sem a série.
- Grupo de Crédito: Filtra os vendedores pertencentes ao mesmo grupo de crédito.
- Cliente: Filtra as vendas realizadas para um cliente específico.
- Vendedor: Filtra as vendas realizadas por um vendedor específico.
- Natureza da Operação: Filtra os pedidos com a mesma natureza de operação.
- Grupo de Itens: Filtra as vendas cujos itens pertencem ao mesmo grupo.
- Marca: Filtra as vendas cujos itens são da mesma marca.
- Item: Filtra as vendas que contêm o item especificado.
- Safra: Filtra as notas fiscais vinculadas à mesma safra. Notas sem safra não serão consideradas.
[conteúdo visual omitido — ver página/tarefa original]
Opções adicionais (caixas de seleção)
Essas opções permitem incluir resumos adicionais no relatório. Todas são opcionais:
- Gerar Resumo de Itens: Adiciona um resumo com todos os itens incluídos nas vendas.
- Gerar Resumo Marca Itens: Adiciona um resumo agrupando os itens por marca.
- Mostrar Custo: Exibe o custo de cada venda no relatório.
- Gerar Resumo Grupo Itens: Adiciona um resumo agrupando os itens por grupo.
- Gerar Resumo por Cliente: Gera uma seção com o resumo das vendas por cliente.
- Gerar Resumo por Natureza de Operação: Gera um resumo com base na natureza de operação das notas fiscais.
- Considerar devoluções de vendas: Ao marcar essa opção o sistema apresentará todas as devoluções imediatamente abaixo da venda que a originou.
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os campos desejados, clique no botão "Filtrar" para gerar o relatório. 
[conteúdo visual omitido — ver página/tarefa original]
Para limpar todos os campos, clique no botão "Limpar", localizado à esquerda do botão "Filtrar".
2.2 Exibição do relatório em tela
Os representantes são listados em linhas, contendo:
- Nome do representante
- Quantidade total de itens
- Quantidade faturada
- Valor faturado
- Quantidade pendente
- Valor pendente
Quando a opção de exibir devoluções estiver marcada, serão apresentadas duas colunas adicionais: uma com a quantidade devolvida e outra com o valor devolvido. Nessa situação, os totais de faturamento e de quantidade vendida passarão a ser calculados considerando o desconto dos valores e quantidades referentes às devoluções.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Para visualizar os detalhes da venda de cada representante, clique na seta ao lado esquerdo do nome. Ao expandir um representante, serão exibidas as notas fiscais em que ele participou como vendedor, com as seguintes informações:
- Série e número da nota
- Data de emissão
- Cliente
- Quantidade de itens
- Valor faturado
- Quantidade Devolvida
- Valor devolvido
Os valores provenientes de devolução serão exibidos em cor vermelha justamente para destacar e imediatamente abaixo da nota fiscal que originou a devolução.
[conteúdo visual omitido — ver página/tarefa original]
Clicando no botão ‘Expandir Todos', toda listagem de documentos é expandida e são exibidos detalhes de cada operação. Quando estendido, basta clicar em 'Retrair Todos’ para recolher o detalhamento.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Abaixo da listagem de representantes, é exibido um totalizador da filial, somando todos os dados apresentados.
Na parte superior da tela, é possível navegar entre as filiais (quando marcado nos filtro para exibir mais de um estabelecimento).
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 Exibição do relatório com os resumos adicionais (caixas de seleção)
No canto superior direito da tela, clique no ícone de filtro para abrir a aba lateral. As caixas de seleção estão localizadas na parte inferior dessa aba, logo após o campo "Item" e antes do campo "Safra".
- Gerar Resumo de Itens
Cria uma nova listagem abaixo da de representantes, exibindo: nome dos itens, unidade de medida, quantidade total, valor total, quantidade faturada, quantidade pendente e valor pendente.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Gerar Resumo Marca Itens
Similar ao resumo de itens, mas agrupa os dados por marca em vez de item.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Mostrar Custo
Adiciona uma coluna extra nas listagens, exibindo o custo de cada venda.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Gerar Resumo Grupo de Itens
Exibe os mesmos campos das opções anteriores, agrupando por nome do grupo de itens.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Gerar Resumo por Cliente
Adiciona uma nova listagem abaixo da de representantes, com os seguintes dados por cliente: quantidade total de pedidos, valor total dos pedidos, valor faturado, quantidade pendente e valor pendente.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Gerar Resumo por Natureza de Operação
Exibe os dados agrupados por natureza de operação, com os mesmos campos do resumo por cliente.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Considerar devoluções de vendas
São exibidas duas colunas adicionais onde é destacado com um negativo, tanto para quantidade devolvida, quanto para o valor devolvido. Quando essa opção está marcada, os totalizadores de faturamento e quantidades vendidas, passam a desconsiderar automaticamente as devoluções.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.0 Menu “3 pontos”
No canto superior direito da tela, ao lado do ícone de filtro, há um botão com três pontos. Ao clicar nele, serão exibidas opções para download do relatório. Podendo ser baixado em PDF (analítico ou sintético) ou ainda em CSV. 
A impressão dos relatórios ocorre com todos os registros expandidos e quando houver mais de uma filial selecionada, todas as informações são geradas num mesmo relatório, identificando cada uma das filiais e ao final apresentando um totalizador geral da empresa.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão do sistema
Data
Autor/Revisão
0625
13/06/2025
Autor: Arthur Nedochetko dos Santos
0526
27/05/2026
Revisor: Raquel Trombeta
