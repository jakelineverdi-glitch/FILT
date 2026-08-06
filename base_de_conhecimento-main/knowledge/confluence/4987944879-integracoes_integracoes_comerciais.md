---
confluence_page_id: 4987944879
confluence_versao: 4
titulo: "Integrações » Integrações Comerciais"
status: ativa
sincronizado_em: 2026-08-06T14:06:43
---

# Integrações » Integrações Comerciais

Objetivo
A rotina Relatórios de Integrações Comerciais tem como objetivo consolidar, validar e auditar as informações relacionadas às integrações que o sistema mantém com diferentes parceiros comerciais, distribuidores e fornecedores. Essa rotina garante que os dados enviados e recebidos nas integrações estejam em conformidade com os registros internos do sistema, além de disponibilizar relatórios de estoque, movimentações e faturamento que podem ser utilizados como ferramenta de auditoria, controle e conferência das operações.
Acesso
Relatórios » Integrações » Integrações Comerciais
Índice
1.0 Pré-requisitos
Para acessar a rotina é necessário:
- Que a integração comercial desejada esteja habilitada no sistema.
- Que a marca e demais parâmetros de integração estejam devidamente configurados em Configurações » Integrações.
2.0 Relatórios de Integração Comercial
Ao acessar a rotina, será exibida a tela principal com uma aba lateral destinada à aplicação de filtros. Ao clicar na tela principal, a aba é recolhida, exibindo uma mensagem solicitando o preenchimento dos filtros para visualização dos dados.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Para reabrir a aba de filtros, utilize o ícone de filtro localizado no canto superior direito da tela ou o botão Filtrar no centro.
2.1 Relatório de Estoque
Para gerar o relatório de estoque, preencha os seguintes campos disponíveis na aba de filtros:
- Empresa: Campo para seleção da empresa.
- Estabelecimento: Campo para seleção de um ou mais estabelecimentos aos quais o relatório se refere.
- Tipo de relatório: Selecione a opção Estoque para habilitar os filtros específicos deste relatório.
- Data inicial: Informe a data inicial do período desejado.
- Data final: Informe a data final do período desejado.
- Nível do grupo: Selecione o nível desejado no cadastro de itens. As opções exibidas são baseadas nos níveis cadastrados: Grupo, Sub-Grupo, Família, Marca e Específico.
- Grupo de itens: Habilitado apenas após a seleção de um ‘Nível do grupo’. Exibe opções de itens acordo com o nível escolhido.
- Local de estoque: Selecione um local de estoque específico.
- Marca: Preenchido conforme seleção do usuário.
- Item: Campo para seleção de um ou mais itens.
- Saldo: Selecione o tipo de saldo a ser considerado no relatório: Positivo, Negativo, Zerado ou Todos.
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os campos desejados, clique no botão ‘Filtrar’ para gerar o relatório.
Para limpar todos os campos, clique em ‘Limpar’.
[conteúdo visual omitido — ver página/tarefa original]
2.1.1 Exibição em tela
Após aplicar os filtros e clicar em ‘Filtrar’, os dados referentes ao estoque físico e estoque disponível dos produtos serão exibidos em tela, agrupados por filial.
[conteúdo visual omitido — ver página/tarefa original]
- Colunas exibidas:
- Item: Exibe os itens conforme os filtros aplicados. O nome do item é clicável e redireciona para o seu cadastro.
- Marca: Exibe a marca conforme configuração da integração e do filtro.
- Unidade: Unidade de medida do item.
- Estoque físico: Quantidade disponível no estoque físico.
- Estoque disponível: Quantidade disponível para uso/venda.
No canto superior direito da tela, há um botão com três pontos. Ao clicar, são exibidas as opções:
- Download PDF
- Download XLSX
- No download terá os seguintes campos:
- Filial – Local ou unidade da empresa onde o produto está.
- CNPJ – Identificação fiscal da filial.
- Código de barras (EAN) – Código único usado para identificar o produto.
- Nome do produto – Descrição do item.
- Unidade – Medida usada (kg, L, un, etc.).
- Marca – Fabricante ou marca do produto.
- Período – Intervalo de datas da consulta.
- Estoque físico – Quantidade real no estoque.
- Estoque disponível – Quantidade que ainda pode ser vendida (físico menos reservas).
[conteúdo visual omitido — ver página/tarefa original]
2.1.2 Relatório estoque PDF
Ao selecionar a opção ‘Download PDF’, o sistema gera automaticamente um arquivo em formato .pdf contendo todas as informações exibidas na tela.
[conteúdo visual omitido — ver página/tarefa original]
2.1.3 Relatório estoque XLSX
Ao selecionar a opção ‘Download XLSX’, o sistema gera automaticamente um arquivo no formato .xlsx (Excel) com todas as informações exibidas na tela.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Relatório de Movimentações
Exibe todas as movimentações realizadas no período, conforme filtros aplicados, agrupadas por filial.
2.2.1 Filtros disponíveis
Preencha os seguintes campos na aba lateral de filtros:
- Empresa: Selecione a empresa desejada.
- Estabelecimento: Selecione um ou mais estabelecimentos.
- Tipo de relatório: Selecione a opção Movimentações.
[conteúdo visual omitido — ver página/tarefa original]
- Data inicial: Informe a data inicial do período desejado.
- Data final: Informe a data final do período desejado.
- CFOP: Opcional. Informe o CFOP para filtrar pelas naturezas de operação desejadas.
- Item: Opcional. Selecione um ou mais itens específicos.
- Marca: Preenchido conforme seleção do usuário.  
Observação: Serão exibidas apenas as notas fiscais que contenham ao menos um item da marca informada no filtro. Dentro dessas notas, somente os itens da marca selecionada serão apresentados.
Clique no botão Filtrar.
2.2.2 Exibição em tela
Os resultados serão apresentados agrupados por filial (nome fantasia). Cada grupo será exibido em um campo, que poderá ser expandido para visualizar os detalhes.
[conteúdo visual omitido — ver página/tarefa original]
Colunas exibidas no agrupamento por filial:
- Série/Número: Série e número da nota fiscal, com link para o cadastro da nota.
- Data emissão: Data de emissão da nota fiscal.
- CFOP: Código fiscal da operação.
- Natureza de operação: Natureza de operação vinculada à nota fiscal.
- Valor total: Valor total da nota fiscal.
[conteúdo visual omitido — ver página/tarefa original]
Ao expandir o campo, serão exibidos os seguintes detalhes de cada item:
- Item: Código e nome do item.
- Unidade de medida: Unidade de medida do item.
- Volume: Volume do item (sem conversão de unidade).
- Valor unitário (R$): Valor unitário dos itens.
- Marca: Marca do item, conforme o filtro informado.
Caso não existam movimentações no período/filtros informados, a tela exibirá a mensagem:
“Nenhuma movimentação encontrada. Utilize o filtro para buscar novos registros.”
2.2.3 Download PDF
No canto superior direito da tela, clique no botão com três pontos e selecione a opção Download PDF.
[conteúdo visual omitido — ver página/tarefa original]
O sistema irá gerar automaticamente o arquivo “Relatório_Movimentacoes_IntegracoesComerciais.pdf”, contendo as seguintes informações:
[conteúdo visual omitido — ver página/tarefa original]
O layout seguirá o padrão visual dos relatórios do sistema.
2.2.4 Download XLSX
Ainda no mesmo menu, selecione a opção Download XLSX.
O sistema irá gerar automaticamente o arquivo “Relatório_Movimentacoes_IntegracoesComerciais.xlsx”, com as seguintes colunas:
[conteúdo visual omitido — ver página/tarefa original]
2.3 Relatório de Faturamento
Destinado ao acompanhamento e auditoria dos dados de faturamento vinculados à integração comercial, permitindo verificar conformidade das notas fiscais enviadas.
2.3.1 Filtros disponíveis
Preencha os seguintes campos na aba lateral de filtros:
- Empresa: Selecione a empresa desejada.
- Estabelecimento: Selecione um ou mais estabelecimentos.
- Tipo de relatório: Selecione a opção Faturamento.
[conteúdo visual omitido — ver página/tarefa original]
- Período (Mês/Ano): Informe o mês e ano de referência.
- Natureza da operação: Opcional. Selecione a natureza da operação fiscal desejada.
- NCM: Opcional. Informe o código NCM dos itens.
- CFOP: Opcional. Informe o código CFOP da operação fiscal.
- Marca: Opcional. Informe a marca dos itens.
Após preencher os filtros, clique no botão Filtrar.
2.3.2 Exibição em tela
Os resultados serão apresentados agrupados por filial (nome fantasia). Cada grupo será exibido em um campo, que poderá ser expandido para visualizar os detalhes.
[conteúdo visual omitido — ver página/tarefa original]
O cabeçalho de cada filial permanecerá fixo ao rolar a tela.
O canto superior direito da tela conterá um menu com três pontos, com as opções de exportação em PDF e XLSX.
Colunas exibidas no agrupamento por filial:
- Período (Mês/Ano): Mês e ano de referência, conforme informado no filtro.
- Natureza da operação: Natureza da operação fiscal conforme o CFOP informado no filtro.
- NCM: Código NCM dos itens.
- CFOP: Código CFOP da operação fiscal.
- Volume: Volume dos itens, sem conversão de unidade.
- Valor total: Valor total de faturamento considerando mês, NCM, CFOP e operação fiscal.
 Caso não existam movimentações no período/filtros informados, a tela exibirá a seguinte mensagem:
“Nenhuma movimentação encontrada. Utilize o filtro para buscar novos registros.”
2.3.3 Download PDF
No canto superior direito da tela, clique no botão com três pontos e selecione a opção Download PDF.
[conteúdo visual omitido — ver página/tarefa original]
O sistema irá gerar automaticamente o arquivo “Relatório_Faturamento_IntegracoesComerciais.pdf”, contendo as seguintes informações:
[conteúdo visual omitido — ver página/tarefa original]
O layout do relatório PDF seguirá o padrão visual dos relatórios do sistema.
2.3.4 Download XLSX
Ainda no mesmo menu, selecione a opção Download XLSX.
O sistema irá gerar automaticamente o arquivo “Relatório_Faturamento_IntegracoesComerciais.xlsx”, com as seguintes colunas:
[conteúdo visual omitido — ver página/tarefa original]
2.3.5 Filtro por grupo (Movimentações e Faturamento)
Ao escolher o tipo de relatório Movimentações ou Faturamento, o filtro passou a exibir dois campos novos, logo abaixo da "Data final":
- Nível de grupo: lista suspensa, não obrigatório. Mostra os níveis cadastrados em Cadastros » Itens » Níveis de Grupo (com atalho para essa rotina).
- Grupo de itens: seleção múltipla. Só fica disponível depois de escolher um Nível de grupo e, nesse caso, passa a ser obrigatório. Mostra apenas os grupos vinculados ao nível escolhido e ao estabelecimento selecionado no filtro (com atalho para Cadastros » Itens » Grupos).
Ao aplicar, o relatório traz apenas os itens dos grupos escolhidos, funcionando junto com os demais filtros. Os filtros de nível e grupo são mantidos ao alternar entre Movimentações e Faturamento. No cabeçalho do relatório gerado (PDF ou planilha), aparecem as informações de "Nível:" e "Grupo:" quando esses filtros forem usados.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Versão do sistema documentada
Versão
Data
Autor/Revisor
2505
19/05/2025
Autor: Maria Carolina
2509
19/09/2025
Revisor: Maria Carolina
2512
28/07/2026
Toni Roger
