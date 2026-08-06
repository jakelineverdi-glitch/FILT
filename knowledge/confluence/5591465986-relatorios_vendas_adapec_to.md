---
confluence_page_id: 5591465986
confluence_versao: 4
titulo: "Relatórios » Vendas » ADAPEC (TO)"
status: ativa
sincronizado_em: 2026-08-05T13:28:44
---

# Relatórios » Vendas » ADAPEC (TO)

Objetivo
O relatório ADAPEC (TO) permite gerar a lista de movimentações de medicamentos veterinários exigida pela ADAPEC (Agência de Defesa Agropecuária do Tocantins). Ele reúne as notas fiscais de entrada e de saída desses produtos, organizadas por loja, e permite baixar o documento em PDF no padrão do órgão. Assim, a revenda mantém a rastreabilidade das movimentações e fica em conformidade com a legislação estadual.
Acesso
ERP » Relatórios » Vendas » ADAPEC (TO)
Índice
1.0 Pré-requisitos
Para utilizar o relatório é necessário:
- O módulo Relatórios (Vendas) habilitado e o usuário com permissão de acesso ao relatório ADAPEC (TO). Sem a permissão, o menu não aparece.
- Os itens precisam estar cadastrados como medicamento (marcados como medicamento no cadastro do item, em ERP » Cadastros » Itens » Item), pois o relatório considera apenas esses produtos.
- As notas fiscais dos produtos precisam ter lote e fabricante informados, para que essas colunas sejam preenchidas.
- A empresa precisa ter os dados cadastrados (Inscrição Estadual e município). Se quiser que a logo apareça no PDF, ela deve estar cadastrada em Configurações » Documentos Fiscais » DF-e.
2.0 Gerar o relatório
Ao acessar a rotina, a tela mostra a mensagem "Preencha os campos do filtro para gerar o relatório" e um botão Filtrar. No canto superior direito ficam o botão de filtro e o menu de três pontos (que contém a opção Download PDF, disponível somente depois de aplicar os filtros).
Além disso, os dados são agrupados por pessoa e grupo de crédito, e ao expandir cada agrupamento, são exibidas informações adicionais de complemento (endereço) e vendedor associado.
2.1 Filtros
Ao clicar em Filtrar, abre-se o painel lateral de filtros. Os campos são:
Campo
Obrigatório
O que fazer
Empresa
Sim
Lista as empresas ativas do grupo; já vem preenchido com a empresa da filial em que você está. Atalho para Cadastros » Empresas » Grupo Empresarial.
Estabelecimento (filial)
Sim
Seleção múltipla das lojas ativas da empresa escolhida; já vem com a filial atual. Abaixo há o botão Adicionar Todos, que inclui todas as lojas da empresa de uma vez. Atalho para Cadastros » Empresas » Matriz/Filial.
Data inicial
Sim
Data de início do período.
Data final
Sim
Data de fim do período. Não pode ser anterior à data inicial.
Nível de Grupo
Não
Lista suspensa com os níveis de grupo. Atalho para Cadastros » Itens » Níveis de Grupo.
Grupo de Itens
Não
Seleção múltipla; só fica disponível depois de escolher o Nível de Grupo. Atalho para Cadastros » Itens » Grupo.
Item
Não
Seleção múltipla; lista apenas medicamentos. Atalho para Cadastros » Itens » Item.
Marca
Não
Seleção múltipla com as marcas cadastradas. Atalho para Cadastros » Itens » Marca.
Natureza de Operação
Não
Seleção múltipla com as naturezas de operação cadastradas. Atalho para Cadastros » Operações » Natureza de Operação.
Limpar
—
Limpa todos os campos do filtro.
Filtrar
—
Realiza a busca conforme os filtros informados.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Resultado na tela
A visualização dos resultados filtrados deve seguir o seguinte formato:
- Estrutura: A tela apresenta um accordion principal para cada filial selecionada no filtro.
- Sub-accordions: Dentro do accordion principal, há accordions secundários para cada movimentação.
- Grid expandível: Cada accordion exibe um grid com as seguintes informações:
- Razão Social: Nome da pessoa física, jurídica ou propriedade de destino vinculada à movimentação, conforme cadastro do documento fiscal.
- Propriedade: Prioriza o campo Fantasia do cadastro de pessoal; se vazio, exibe o campo Nome.
- Município: Município de destino da movimentação conforme endereço cadastrado.
- UF: Unidade federativa correspondente ao município de destino.
- Nr. I.E.: Número da Inscrição Estadual da pessoa física ou jurídica destino.
- Produto: Descrição do item conforme cadastro de produtos.
- Fabricante: Fabricante vinculado ao lote do produto, conforme cadastro em ERP » Cadastros » Lote.
- Data de Emissão: Data de emissão da nota fiscal que originou a movimentação.
- Nota Fiscal: Número da nota fiscal vinculada.
- TP: Tipo de movimentação, sendo "E" para entrada e "S" para saída.
- Nr. Lote: Número do lote vinculado ao item movimentado. Para múltiplos lotes, gerar linha distinta para cada lote com a quantidade correspondente.
- Dt. Fab.: Data de fabricação do produto conforme cadastro do lote.
- Dt. Venc.: Data de vencimento do produto conforme cadastro do lote.
- Qtde: Quantidade movimentada, refletindo quantidade expedida para saída e recebida para entrada.
Cada loja tem sua própria paginação. Se os filtros não retornarem nada, o sistema mostra a mensagem "Nenhum resultado encontrado para os filtros selecionados".
[conteúdo visual omitido — ver página/tarefa original]
2.3 Download em PDF
Depois de filtrar, use o menu de três pontos → Download PDF para gerar o relatório em PDF, no padrão do órgão. O arquivo traz:
- Cabeçalho: a logo da empresa (se estiver cadastrada em Configurações » Documentos Fiscais » DF-e), o título "Relatório de Movimentação Produto - ADAPEC (TO)", os dados da empresa (Inscrição Estadual e município), o período filtrado, a hora de emissão e a paginação.
- Corpo: as mesmas colunas exibidas na tela.
- Rodapé: a data de emissão, o usuário que gerou e a paginação (Página X de Y).
[conteúdo visual omitido — ver página/tarefa original]
 Versão do sistema documentado
Versão documentado
Data
Autor/Revisor
1.0
28/07/2026
Autor: Toni Roger
