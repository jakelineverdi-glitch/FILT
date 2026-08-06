---
confluence_page_id: 4987942625
confluence_versao: 3
titulo: "Estoque » Movimentação Lote"
status: ativa
sincronizado_em: 2026-08-05T13:28:20
---

# Estoque » Movimentação Lote

Objetivos
A rotina de Relatório de Movimentação de Lote tem como objetivo permitir o acompanhamento detalhado das entradas, saídas, transferências e saldos de produtos controlados por lote no sistema. Essa funcionalidade é fundamental para garantir rastreabilidade, controle de validade, identificação de origem e destino dos lotes movimentados, atendendo tanto a exigências operacionais quanto a requisitos legais, fiscais e sanitários.
Acesso
Relatórios » Estoque » Movimentação Lote
Índice
1.0 Pré-requisitos
Para que a rotina funcione corretamente e os dados sejam exibidos de forma completa, os seguintes pré-requisitos devem ser atendidos:
- Produtos com controle de lote habilitado: os itens devem estar cadastrados com controle de lote do tipo geral ou semente, conforme o tipo de rastreabilidade exigido.
- Movimentações registradas por lote: devem existir movimentações (entradas, saídas, transferências, pedidos de venda) que referenciem lotes previamente cadastrados no sistema.
- Locais de estoque configurados: os locais de estoque envolvidos nas movimentações devem estar ativos, corretamente cadastrados e vinculados aos estabelecimentos.
- Permissão de acesso à rotina: o usuário deve possuir acesso ao módulo de relatórios de estoque.
2.0 Movimentação de Lote
Ao acessar a rotina, será exibida automaticamente a aba lateral de filtros. Nela, o usuário pode informar os parâmetros desejados para refinar a consulta:
- Empresa: Campo do tipo lista suspensa que permite ao usuário selecionar a empresa desejada para filtrar as movimentações. Este campo não é obrigatório e possui link de direcionamento para a rotina ERP » Cadastros » Empresas » Grupo Empresarial, facilitando a consulta e manutenção dos dados empresariais.
- Estabelecimento: Campo do tipo seleção múltipla que permite escolher um ou mais estabelecimentos para filtrar as movimentações. Este campo é obrigatório e possui link de direcionamento para a rotina ERP » Cadastros » Empresas » Matriz/Filial, garantindo que o usuário selecione as unidades corretas para análise.
- Nível do Grupo: permite selecionar o nível hierárquico de agrupamento (grupo, subgrupo, etc.).
- Grupo: campo habilitado conforme o nível selecionado.
- Item: seleção dos produtos desejados.
- Princípio Ativo: filtro por princípio ativo vinculado ao item (utilizado em defensivos). Só é exibido quando a empresa possui o módulo Receituário Agronômico habilitado.
- Tipo do Lote: permite filtrar entre lotes do tipo geral ou semente.
- Origem do Lote: filtro por origem do lote (própria, terceiro ou consignado).
- Lote: seleção direta de um lote específico.
- Data de Fabricação: período da data de fabricação do lote.
- Data de Validade: período da data de validade do lote.
- Fabricante: marca associada ao item.
- Listar Somente Lotes com Saldo: quando marcado, exibe apenas lotes que ainda possuem saldo em estoque.
- Exibir Notas que Movimentaram Lotes: quando marcado, exibe também as notas fiscais responsáveis pelas movimentações de cada lote.
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os campos desejados, clique no botão ‘Filtrar’ para exibir os dados na tela. O sistema apresentará uma lista agrupada por item, com os respectivos lotes vinculados.
Informações exibidas por lote:
- Lote: código ou nome do lote.
- Validade: data de validade informada no cadastro do lote.
- Fabricante: marca do produto.
- Saldo: quantidade disponível do lote, com a unidade de medida correspondente.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Exibição de Notas que Movimentaram Lotes
Quando o parâmetro ‘Exibir Notas que Movimentaram Lotes’ estiver habilitado, a expansão da linha de um lote exibirá as notas fiscais relacionadas às movimentações:
- Série/Número: identificação da nota ou pedido.
- Data de Emissão: data da operação.
- Cliente: nome do cliente vinculado à operação.
- Endereço: endereço do cliente.
- Operação: tipo de operação que gerou a movimentação (entrada, saída, transferência, etc.).
- Quantidade: quantidade movimentada do lote na operação.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Impressão dos Relatórios
A rotina permite a exportação dos dados consultados em dois formatos:
- PDF: relatório formatado para impressão.
- Excel (.CSV): relatório em formato tabular para análise em planilhas.
Para gerar o arquivo, clique no ícone de três pontos no canto superior direito da tela e selecione o formato desejado:
- Relatório de movimentação de lote em PDF
- Relatório de movimentação de lote em Excel (CSV)
[conteúdo visual omitido — ver página/tarefa original]
Os arquivos gerados contêm todas as informações exibidas na tela, respeitando os filtros e agrupamentos aplicados. Esse recurso é útil para conferências manuais, auditorias e exportações externas.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2506
23/06/2025
Autor: Maria Carolina
