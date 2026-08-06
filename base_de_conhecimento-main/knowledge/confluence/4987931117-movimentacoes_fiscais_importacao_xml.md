---
confluence_page_id: 4987931117
confluence_versao: 6
titulo: "Movimentações Fiscais » Importação XML"
status: ativa
sincronizado_em: 2026-08-05T13:27:33
---

# Movimentações Fiscais » Importação XML

Objetivo
Automatizar o processo de entrada de notas fiscais eletrônicas no sistema. Ao importar o XML da nota fiscal, o sistema irá aplicar as configurações de tributação e forma de pagamento definidas previamente, além de relacionar os CFOPs e CSTs correspondentes. Isso agiliza o processo de lançamento das notas fiscais, evitando erro e reduzindo o tempo gasto na digitação manual das informações.
Acesso
Processos » Movimentações Fiscais » Importação XML 
Índice
1.0 Pré-requisitos
Configurações » Documentos Fiscais » Importação XML: Nessa configuração é possível definir se a tributação do ICMS, IBS e CBS será tomada a partir do XML ou se o sistema deverá olhar para a tributação cadastrada para a operação utilizada na importação do XML. Também é possível deixar algumas configurações prévias para agilizar a importação. Para saber mais, basta acessar .
2.0 Descrição do Processo
Para realizar a importação de um XML, o usuário pode acessar a rotina Processos » Movimentações Fiscais » Importar XML ou deverá acessar a rotina ou selecionar a NF-e na rotina Processos » Movimentações Fiscais » Manifestação NF-e, clicando no ícone Importar NF-e que vai levar até a rotina já na etapa 2 Motivo da Compra.
Em seguida, devera adicionar o XML a ser importado, essa será a primeira etapa da importação:
[conteúdo visual omitido — ver página/tarefa original]
Natureza de Operação: Refere-se ao tipo de atividade ou transação realizada, alguns exemplos de naturezas de operação comuns incluem venda de mercadorias, prestação de serviços, importação/exportação de produtos, aluguel de bens, transporte de cargas, entre outros.
Na segunda etapa, deverá selecionar a natureza de operação da nota fiscal, que representa a finalidade ou o propósito de uma determinada transação comercial, como a compra, venda, devolução, remessa, entre outros.  
[conteúdo visual omitido — ver página/tarefa original]
Fornecedor: Refere-se à empresa ou entidade responsável por fornecer bens, ou serviços para outra empresa.
Complemento: Contém detalhes como informações bancárias, dados adicionais do fornecedor, informações de contato, observações ou quaisquer outros dados relevantes para a operação comercial.
Na terceira etapa, deverá ser cadastrado ou selecionado o fornecedor e o complemento do fornecedor.
[conteúdo visual omitido — ver página/tarefa original]
Na quarta etapa, será realizado a seleção dos itens no sistema conforme os itens destacados na nota fiscal.
[conteúdo visual omitido — ver página/tarefa original]
Nesta etapa é possível clicar no botão e selecionar os pedidos de compra que originaram a entrada da nota fiscal.
[conteúdo visual omitido — ver página/tarefa original]
E no botão Dados do Lote é possível vincular o lote de cada item destacado na nota. 
Na quinta etapa, serão validados os impostos dos itens importados, podendo ser alterados ou não. Se nas configurações de importação de XML estiver marcado para buscar a tributação do ICMS do XML, então ICMS, IBS e CBS serão pegos conforme o XML, caso contrário, o tratamento para ICMS será através a tributação cadastrada para a entrada e do IBS e CBS o sistema vai buscar de cada item.
Para PIS e COFINS, o sistema sempre olhará para a tributação cadastrada para a operação de entrada.
[conteúdo visual omitido — ver página/tarefa original]
Na sexta e última etapa será mostrado em tela a aba financeira que se refere a forma de pagamento da nota fiscal. Em seguida deve-se clicar em  “Finalizar” para ser direcionado a tela de nota fiscal.
[conteúdo visual omitido — ver página/tarefa original]
Por fim, basta clicar no botão “Salvar”.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2306
30/06/2023
Autor: Ana Lucia.
0725
18/07/2025
Revisor: João V Noal
0526
28/05/2026
Revisor: Raquel Trombeta
