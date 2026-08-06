---
confluence_page_id: 4987942939
confluence_versao: 4
titulo: "Financeiro » Resultado Gerencial"
status: ativa
sincronizado_em: 2026-08-05T13:28:22
---

# Financeiro » Resultado Gerencial


Objetivo:
O relatório “Resultado Gerencial” é um documento financeiro que tem como objetivo apresentar os resultados do período selecionado, com base nos lançamentos que possuem acerto financeiro “Pagos”. Ele separa as informações em entradas e saídas, detalhando os resultados por conta contábil e conta bancária.
Acesso:
Relatórios  » Financeiro » Resultado Gerencial
Índice:
- 1.0 Pré-Requisitos
- 2.0 Funcionalidade dos campos e botões
- 3.0 Resultado sintético e analítico
- 4.0 Versão do sistema documentado
1.0 Pré-requisitos:
O relatório abrange os resultados financeiros efetivos do período, ou seja, aqueles lançamentos que apresentam acertos financeiros com baixa registrada. Para a exibição, serão consideradas a conta contábil configurada ou selecionada no momento da baixa. O relatório inclui os seguintes tipos de lançamentos:
- Nota fiscal: Ao emitir uma nota fiscal de entrada ou saída pelo caminho (Processos » Movimentações Fiscais » Nota Fiscal) com acerto financeiro, o relatório de Resultado Gerencial listará as informações nas contas contábeis configuradas em: Configurações » Contábil » Contabilização.
- Lançamentos Financeiros: Ao realizar um lançamento financeiro pelo caminho (Processos » Financeiro » Lançamentos Financeiros) com acerto financeiro, o relatório de Resultado Gerencial listará as informações de acordo com a conta contábil selecionada no momento do lançamento, considerando apenas os acertos baixa realizada. Por outro lado, lançamentos financeiros realizados como  duplicatas “A Receber” ou “A Pagar” não serão incluídos no relatório, uma vez que seu objetivo é exibir apenas os acertos financeiros efetivamente realizados e baixados.
- Conhecimento de transporte (CTe):  Ao realizar um lançamento de CTe pelo caminho (Processos » Conhecimento de Transportes) com acerto financeiro, o relatório de Resultado Gerencial listará as informações de acordo com as contas contábeis configuradas em: Configurações » Contábil » Contabilização. Seja uma configuração realizada pela operação fiscal ou genérica, através do card frete.
- Adiantamentos pagos a fornecedores ou recebidos de clientes agora aparecem no relatório, na data em que o pagamento ou o recebimento realmente aconteceu — e não na data em que o adiantamento é utilizado. O adiantamento recebido de cliente entra como entrada; o adiantamento pago a fornecedor entra como saída. Adiantamentos pagos por PIX ou por cartão (com parcelas) também aparecem, cada parcela na data do seu acerto.
- Documento quitado com adiantamento: quando uma nota fiscal, duplicata ou pedido de venda é quitado usando um adiantamento, apenas o adiantamento aparece no relatório. O documento pago com o adiantamento não é exibido, evitando que o mesmo valor apareça duas vezes. Se o acerto tiver várias formas de pagamento, apenas a parte paga com adiantamento deixa de aparecer; as demais continuam normalmente.
- Adiantamentos estornados: quando o adiantamento tem a baixa cancelada (estornada) e a opção de exibir estornos está ativa, ele aparece em duas linhas — a original (entrada) e uma linha começando com "Estorno:" (saída). As duas se anulam, sem impactar o saldo.
- Transferências entre contas e movimentações bancárias manuais: as transferências entre contas e as movimentações manuais (ajustes, tarifas) feitas em Processos » Financeiro » Gestão Caixa e Bancos passaram a aparecer no relatório, identificadas como entrada ou saída conforme o lançamento. Numa transferência entre duas contas da mesma empresa, o valor que sai de uma conta e entra na outra se anula no resultado consolidado (impacto zero); ao filtrar por uma conta específica, aparece apenas o lançamento daquela conta. Se uma movimentação manual for excluída na Gestão Caixa e Bancos, ela desaparece do relatório na próxima consulta.
2.0 Funcionalidade dos campos e botões:
Para acessar o relatório de Resultado Gerencial, será necessário aplicar os filtros apropriados. Os filtros disponíveis são:
- Empresa: obrigatório, será necessário selecionar a(s) empresa(s) para exibição no relatório.
- Estabelecimento: obrigatório, será necessário selecionar o(s) estabelecimento(s) para exibição no relatório.
- Período: obrigatório, campo para selecionar a data de início e fim das informações. 
Os valores do relatório são ordenados por data.
- Tipo conta contábil: obrigatório, campo para selecionar se o resultado irá exibir os resultados de forma sintética ou analítica.
- Conta contábil: Opcional, do tipo drop-down, este campo respeita o  campo “Tipo de conta contábil”. Para o relatório serão consideradas as contas contábeis de origem do lançamento.
- Conta bancária/Caixa: Opcional, do tipo drop-down, pode ser selecionada uma ou mais contas do tipo portador ou caixa. Desta forma o relatório será separado por conta bancária.
- Agrupamento sem separação por conta bancária: Checkbox opcional, serve para exibir os resultados no relatório de forma geral, sem separação por conta bancária. 
- Não exibir lançamentos estornados: Por padrão, quando há estornos no período filtrado, o relatório exibe tanto a baixa quanto o registro de estorno. No entanto, caso o usuário prefira não visualizar essas informações, basta marcar a opção "Não exibir lançamentos estornados" no checkbox. Ao selecionar essa opção, os estornos e os lançamentos relacionados a eles serão ocultados no relatório.
- Botão limpar: Botão de ação para limpar os campos do formulário.
- Botão filtrar: Botão de ação para retorna a listagem conforme informações preenchidas no campos dos filtros.
- Botão imprimir: Gera um PDF do relatório, conforme resultados filtrados.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Resultado do relatório - Sintético e Analítico:
- Sintético: Ao realizar o filtro selecionando no campo “Tipo conta contábil” a opção Sintético. Será Apresentada as informações organizadas por conta contábil sintética, de acordo com o plano de contas da empresa. Por exemplo, se a empresa teve R$ 5.800,00 em saídas relacionadas à conta contábil "DESPESAS COM VEÍCULOS", esse valor será exibido apenas na linha correspondente à conta, sem a necessidade de detalhamento dos lançamentos realizados no período.
[conteúdo visual omitido — ver página/tarefa original]
Analítica: Apresenta as informações organizadas por conta contábil analítica, conforme o plano de  contas da empresa. No caso de a empresa ter R$ 5.800,00 em saídas relacionadas à conta "DESPESAS COM VEÍCULOS", esse valor será exibido de forma detalhada, listando cada um dos lançamentos no período.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2412
04/11/2024
Autor:  Rodrigo Rosa de Oliveira
2501
14/01/2025
Autor:  Rodrigo Rosa de Oliveira
2502
28/07/2026
Toni Roger
