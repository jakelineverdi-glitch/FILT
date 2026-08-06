---
confluence_page_id: 4987932568
confluence_versao: 2
titulo: "Vendas » Consulta Preço/Estoque"
status: ativa
sincronizado_em: 2026-08-05T13:27:35
---

# Vendas » Consulta Preço/Estoque

Objetivo
A rotina de Consulta de Preço/Estoque tem como objetivo permitir que os usuários consultem, de forma ágil e centralizada, as informações de preço de venda e saldo em estoque dos itens cadastrados no sistema. Essa funcionalidade é essencial para apoiar processos de vendas, compras, negociações comerciais, controle de estoque e atendimento ao cliente, proporcionando maior assertividade nas decisões operacionais.
Acesso
Processos » Vendas » Consulta Preço/ Estoque
Índice
1.0 Pré-requisitos
Para que a rotina possa ser utilizada da melhor forma possível, é indicado algumas configurações:
- Itens cadastrados: é necessário que existam itens previamente cadastrados no sistema com seus respectivos dados de preço e estoque.
- Tabela de preço configurada: os itens devem estar vinculados a uma ou mais tabelas de preço ativas para que os valores possam ser consultados corretamente.
- Configuração de local de estoque (se aplicável): se o sistema utilizar múltiplos locais de estoque, eles devem estar devidamente configurados e vinculados aos itens.
- Parâmetros de preço cadastrados: para consultas com variáveis comerciais (como forma de pagamento ou quantidade), os parâmetros precisam estar definidos.
2.0 Consulta Preço/Estoque
Ao acessar a rotina, é exibida uma aba lateral de filtros onde é necessário selecionar um item pelo nome ou através do código de barras.
[conteúdo visual omitido — ver página/tarefa original]
Após selecionar o item, clique no botão ‘Filtrar’:
[conteúdo visual omitido — ver página/tarefa original]
Será então exibido a tela da consulta de preço/estoque por item. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção Saldos
Apresenta os saldos do item, distribuídos por filial e por grupo empresarial. São exibidos os seguintes tipos de saldo:
- Estoque Físico
- Estoque Disponível
- A Receber
- A Entregar
Os valores são totalizados por grupo e exibem a situação atualizada dos estoques.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Seção Estoque em Filiais
Este card mostra a quantidade do item selecionado em cada filial. Para cada filial, você pode ver o estoque detalhado por local, incluindo as seguintes informações:
- Filial
- Estoque Físico
- Estoque Disponível
- A Receber
- A Entregar
Este card só será exibido se houver filiais cadastradas.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Seção Locais de Estoque
Exibe detalhadamente os locais de estoque onde o item está armazenado, com os respectivos saldos por local. 
Essa informação é útil para identificar onde o produto está fisicamente disponível dentro da empresa.
[conteúdo visual omitido — ver página/tarefa original]
6.0 Seção Parâmetros de Preço
Esta seção permite simular diferentes condições comerciais aplicáveis ao item selecionado. Os campos disponíveis são:
- Parâmetro de Preço: selecionar o parâmetro de precificação desejado;
- Pessoa: cliente vinculado ao parâmetro de preço;
- Complemento: preenchido automaticamente com o complemento da pessoa selecionada;
- Forma de Pagamento: selecionar a forma de pagamento vinculada;
- Forma de Parcelamento: selecionar a forma de parcelamento associada;
- Data de Pagamento: definir a data de pagamento simulada;
- Quantidade: informar a quantidade a ser utilizada na simulação de cálculo de preço.
Após preencher os dados, clique em ‘Filtrar’ para gerar os resultados da consulta.
[conteúdo visual omitido — ver página/tarefa original]
6.1 Seção Valores
Exibe os valores do item de acordo com os parâmetros informados:
- Preço de Venda: valor padrão da tabela de preço;
- Preço Corrigido: valor ajustado conforme a quantidade inserida ou condições comerciais;
- Início da Vigência: data inicial de validade da tabela de preço;
- Fim da Vigência: data final de validade da tabela;
- Data Base: data de criação ou atualização do parâmetro de preço.
[conteúdo visual omitido — ver página/tarefa original]
7.0 Seção Itens Similares
Caso o item possua outros produtos cadastrados como similares, estes serão exibidos automaticamente nesta seção. 
Os itens similares são definidos no cadastro principal do item e servem como alternativa de venda ou substituição comercial.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2306
07/06/2023
Autor: Ana Lucia
2506
20/06/2025
Revisor: Maria Carolina
2508
06/08/2025
Revisor: Edlaine Jovita
 
