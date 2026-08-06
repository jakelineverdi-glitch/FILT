---
confluence_page_id: 4987944651
confluence_versao: 6
titulo: "Cereais » Contratos emitidos"
status: ativa
sincronizado_em: 2026-08-05T13:28:44
---

# Cereais » Contratos emitidos

Objetivo
 O objetivo do relatório Contratos Emitidos é apresentar de forma clara e estruturada todos os contratos de compra e venda gerados pela empresa em um determinado período, permitindo o acompanhamento das negociações realizadas, seus valores, volumes contratados, status, prazos e partes envolvidas. Esse relatório tem como finalidade apoiar a gestão comercial e fiscal, garantindo controle, transparência e rastreabilidade sobre os contratos emitidos.
Acesso
Relatório » Contrato » Contratos emitidos
Índice
1.0 Pré-requisitos
Para utilizar esta rotina, é necessário que já exista ao menos um contrato emitido no sistema, que pode ser realizada na rotina Processos » Cereais » Contrato.
2.0 Filtros da Consulta
[conteúdo visual omitido — ver página/tarefa original]
Para que o relatório retorne dados, é necessário realizar a filtragem inicial com os seguintes campos:
- Empresa: Permite selecionar a empresa para a qual o relatório será gerado. Caso o usuário tenha acesso a várias empresas, esse campo define o escopo principal da busca.
- Estabelecimento: Determina a filial/unidade responsável pela emissão dos contratos. O relatório exibirá apenas os contratos vinculados ao estabelecimento selecionado.
- Contratante/Contratada: Define a pessoa envolvida no contrato — podendo ser produtor, cliente, cerealista ou fornecedor.
- Complemento: Permite filtrar os contratos pelo complemento vinculado à pessoa selecionada no campo Contratante/Contratada. A lista de opções exibe apenas os complementos válidos para a pessoa informada. Quando não preenchido, o relatório exibe contratos de todos os complementos da pessoa.
- Itens: Permite filtrar os contratos pelo produto (ex.: soja, milho, trigo etc.), facilitando a análise específica por tipo de grão negociado.
- Safras: Filtra os contratos pela safra agrícola (ex.: Safra 2024/2025).
- Data Emissão Inicial / Final: Define o período de emissão dos contratos que serão listados.
- Configuração de Contrato: Permite selecionar contratos de acordo com sua configuração — exemplo: compra, venda, exportação ou armazenagem.
- Status: Filtra os contratos conforme seu status atual:
- Aberto
- Cancelado
- Concluído
- Inativado
- Renegociado
- Contrato: Permite selecionar um contrato específico da empresa. Este campo lista os contratos do campo Número do Contrato na Empresa usados em processos » cereais » contrato.
- Contrato de Terceiros: Permite selecionar um contrato de terceiros. Lista os contratos do campo Número do Contrato de Terceiros usados em processos » cereais » contrato.
- Botões:
- Filtrar: aplica os critérios selecionados e exibe os contratos correspondentes.
- Limpar: remove todos os filtros aplicados, retornando à configuração padrão da tela.
3.0 Relatório
Após aplicar os filtros, o relatório exibe as informações contratuais correspondentes.
Ao realizar o filtro o usuário terá as seguintes informações retornadas:
[conteúdo visual omitido — ver página/tarefa original]
3.1 - Contratos Emitidos
- Cliente: Identificação da parte contratante (pessoa física ou jurídica) que firmou o contrato com a empresa.
- Contrato: Mostra o número identificador do contrato emitido no sistema. Esse número é único e serve para rastrear o vínculo entre as operações (notas, pesagens e entregas).
- Item: Produto ou bem que está sendo negociado no contrato (ex: soja, milho, trigo).
- Safra: Identifica o período agrícola ao qual o contrato pertence, facilitando o acompanhamento por ano-safra (ex.: Safra 2024/2025).
- Quantidade: Quantidade total do item contratado, conforme estabelecido no contrato.
- Valor: Exibe o valor total negociado no contrato.
- Saldo quantidade: Indica quanto ainda resta a ser entregue (em quilos). Quando o saldo está “0,000 KG”, significa que o contrato foi totalmente baixado.
- Saldo valor: Mostra o valor financeiro ainda pendente no contrato.
3.2 - Detalhamento do Contrato (Linha Expandida)
- Filial: Unidade ou estabelecimento da empresa responsável pela emissão ou execução do contrato.
- Data pagamento: Indica a data prevista para o pagamento ou a liquidação financeira da operação vinculada àquele contrato.
- Nota: Mostra o número da nota fiscal vinculada ao contrato. O número é um link — clicando nele, o usuário pode abrir a nota diretamente.
- Quantidade: Quantidade movimentada na nota vinculada ao contrato (ex.: 47.500,000 KG).
- Qtd. saldo: Quantidade que ainda resta no contrato após a nota ser lançada.
- Valor unitário: Preço unitário do item contratado.
- Valor total: Valor monetário total referente à quantidade faturada/entregue.
- Valor saldo: Valor financeiro que ainda resta no contrato após a movimentação. “R$ 0,00” indica que o contrato foi quitado.
3.3 Exportação de Dados para PDF e CSV
Ao acessar os “3 pontinhos” ainda é possível exportar as informações do relatório em CSV ou PDF.
[conteúdo visual omitido — ver página/tarefa original]
3.3.1 Exportar PDF Analítico
O relatório PDF analítico é uma versão detalhada do relatório do sistema, gerada em formato PDF, que apresenta todas as informações contratuais, operacionais ou financeiras de forma estruturada, organizada e pronta para auditoria ou compartilhamento. No contexto de contratos cerealistas, o relatório analítico inclui cada detalhe relevante — cliente, item, safra, quantidade, valores, saldo, notas vinculadas, filiais, datas e condições — permitindo uma leitura completa do histórico e da situação de cada contrato.
[conteúdo visual omitido — ver página/tarefa original]
3.3.2 - Exportar PDF Sintético
O relatório PDF sintético é uma versão resumida do relatório do sistema, que apresenta apenas as informações principais de cada registro — sem detalhar todas as movimentações, notas ou eventos vinculados. Ele fornece uma visão consolidada e executiva, ideal para análise rápida de resultados, acompanhamento de volumes e comparação entre contratos, clientes ou períodos.
[conteúdo visual omitido — ver página/tarefa original]
3.3.3 - Exportar CVS analítico
O relatório CSV analítico é uma versão exportável do relatório do sistema em formato CSV (Comma-Separated Values), ou seja, um arquivo de dados estruturados que pode ser aberto em planilhas como Excel, Google Sheets ou Power BI. Diferente do PDF, o CSV não é um documento fixo, e sim uma base de dados completa contendo todas as informações detalhadas — linha a linha — sobre contratos, notas, quantidades, valores, saldos e classificações.
[conteúdo visual omitido — ver página/tarefa original]
3.3.4 - Exportação CSV Sintético
O relatório CSV sintético é uma versão resumida e consolidada do relatório exportado em formato CSV, contendo apenas os principais indicadores e totais de cada registro — sem detalhar todas as movimentações ou vínculos do contrato. Ele fornece uma visão gerencial e resumida dos dados, permitindo análises rápidas em planilhas e dashboards.
[conteúdo visual omitido — ver página/tarefa original]
3.4 Apresentação dos Contratos
3.4.1 Contratos por Valor Fixo
Descrição: Contratos firmados com valor unitário fixo passam a ser destacados no relatório, com apresentação clara das informações financeiras e de quantidade.
Funcionalidades:
- Exibir Valor total do contrato (Ex.: R$ 100.000,00);
- Exibir Quantidade contratada (Ex.: 50.000,000 KG);
- Mostrar saldo de quantidade e saldo de valor com base nas notas lançadas;
- Em cada nota fiscal vinculada, exibir:
- Quantidade individual;
- Valor unitário fixo do contrato (Ex.: R$ 2,00000);
- Valor total calculado com base no valor fixo;
- Atualizar automaticamente valores pagos e saldos conforme as notas baixam o contrato;
- Remover o valor unitário dos totalizadores.
3.4.2 Contratos por Cotação
Descrição: Contratos com valores baseados em cotação diária serão apresentados de forma diferenciada, pois o valor varia conforme o dia da operação.
Funcionalidades:
- Exibir valor do contrato apenas como referência (Ex.: R$ 25.000,00);
- Exibir Quantidade contratada (Ex.: 10.000,000 KG);
- Exibir apenas saldo de quantidade restante;
- Ocultar ou exibir como R$ 0,00 o saldo de valor;
- Em cada nota fiscal vinculada, exibir:
- Quantidade individual;
- Valor unitário real da operação (cotação do dia);
- Valor total calculado conforme a cotação do dia;
- Adicionar tooltip explicativo no campo “Valor”:
“Este valor representa a cotação registrada no momento da criação do contrato. Não interfere no cálculo dos valores realizados.”
4.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
 2308
 25/05/2023
Autor: Krupczak
 2507
 08/08/2025
Autor: Igor José
10/03/2026
Autor: Eduardo Krause
 
