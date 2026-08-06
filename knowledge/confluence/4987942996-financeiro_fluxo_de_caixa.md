---
confluence_page_id: 4987942996
confluence_versao: 6
titulo: "Financeiro » Fluxo de Caixa"
status: ativa
sincronizado_em: 2026-08-05T13:28:22
---

# Financeiro » Fluxo de Caixa


Objetivo
A rotina Fluxo de Caixa tem como principal objetivo fornecer aos gestores financeiros uma visão completa e precisa das movimentações de entrada e saída de recursos da empresa, comparando o que foi Previsto com o que foi Realizado em um determinado período. Com a possibilidade de gerar relatório em formato XLS, a rotina também apoia na comunicação clara dos dados financeiros com demais áreas da empresa.
Acesso
Relatórios » Financeiro » Fluxo de Caixa
Índice
1.0 Pré-requisitos
A rotina do Fluxo de Caixa apresenta as movimentações financeiras de forma sintética e expandida, permitindo visualizar detalhes de recebimentos e pagamentos. Os dados podem ser filtrados por período ou mês, com seleção obrigatória. Também é possível exportar o relatório gerado em formato XLS. Para utilizar esta rotina, é necessário:
- Possuir um usuário com acesso ao menu citado;
- Ter movimentações financeiras registradas no sistema, como:
- Contas a receber;
- Contas a pagar;
- Acertos financeiros;
- Movimentações pendentes de acerto;
- Baixas parciais;
- Renegociações;
- Estornos.
2.0  Funcionalidade dos campos e botões
Para acessar o relatório de Fluxo de Caixa será necessário aplicar os filtros apropriados. Os filtros disponíveis são:
- Empresa
- Este menu suspenso permite selecionar a empresa para qual o relatório será gerado. Permite selecionar todos os estabelecimentos cadastrados na base, indiferente do grupo empresarial. Dessa forma o usuário consegue uma visão mais ampla ao abranger todas as empresas.
- Estabelecimento
- Este menu suspenso permite selecionar um ou mais estabelecimentos para gerar o relatório, sendo obrigatório para sua geração. Quando mais de um estabelecimento é selecionado, o campo habilita todos os estabelecimentos cadastrados no grupo empresarial.
- Conta Bancária/Caixa
- Este menu suspenso permitindo selecionar uma ou mais contas do tipo portador ou caixa, sendo ele de escolha obrigatória das contas para geração do relatório.
- Tipo de Visualização
- Este filtro permite ao usuário escolher o formato de exibição dos dados financeiros:
- Mensal: Permite visualizar os dados por mês.
- Por Período: Permite selecionar um intervalo de datas específico para visualização do relatório.
- Visualização Mensal
- Permite selecionar um intervalo de meses específico para visualizar os dados do fluxo de caixa.
- Requisitos: Escolha o mês(es) desejado(s) para exibição dos dados.
- Visualização por Período
- Permite selecionar um intervalo de datas para exibição do relatório de fluxo de caixa.
- Requisitos: Defina o início e o fim do período desejado.
- Período
- Campo para seleção de datas ou meses, permitindo que o relatório seja gerado de acordo com o período escolhido.
- Tipo de Campo: Seletor de datas ou meses.
- Formato de Visualização
- Este menu suspenso permite escolher o formato de disposição dos dados no relatório.
- Opções:
- Horizontal: Exibe os dados no formato horizontal, facilitando a leitura de informações ao longo de uma linha.
- Vertical: Exibe os dados no formato vertical, apresentando as informações em uma coluna.
- Incluir Pedidos em Aberto
- Caixa de seleção opcional que permite incluir pedidos ainda não concluídos no relatório de fluxo de caixa.
- Quando marcado, os pedidos em aberto serão incluídos na exibição do relatório.
[conteúdo visual omitido — ver página/tarefa original]
2.0.1 Tipo de Visualização – “Mensal”
- Seleção do Mês:
- Exibe um calendário para que o usuário selecione o mês desejado.
- Critério de Busca:
- Os registros são filtrados com base na data de emissão das movimentações financeiras.
- Formatação dos Campos:
- Todos os campos de data são exibidos no formato MM/AAAA (Ex.: 09/2025).
[conteúdo visual omitido — ver página/tarefa original]
2.0.2 Tipo de Visualização – “Período”
- Seleção do Período:
- Exibe campos para informar a Data Inicial e a Data Final do período desejado.
- O sistema valida que a data inicial não seja posterior à data final.
- Critério de Busca:
- Os registros são filtrados com base na data de emissão ou na data de registro no sistema.
- Somente movimentações dentro do período selecionado serão exibidas.
- Exibição dos Dados:
- O relatório exibe somente os dias com movimentações registradas, evitando a exibição de dias sem dados.
- Formatação dos Campos de Data:
- Todos os campos de data são exibidos no formato DD/MM/AAAA (Ex.: 01/10/2025).
[conteúdo visual omitido — ver página/tarefa original]
3.0 Formatos de visualização do relatório.
Quando o relatório é gerado com o formato de visualização Horizontal, os dados financeiros são dispostos de maneira a facilitar a leitura dos valores em uma linha, permitindo uma visualização clara das movimentações e saldos ao longo do período selecionado.
Ao filtrar mais de um estabelecimento, todos serão exibidos em Abas, cada uma com sua movimentação.
- Campos de Expansão (Receber e Pagar):
- O relatório exibe os seguintes campos de expansão nos grupos Receber e Pagar, conforme as movimentações registradas no período selecionado.
- Saldo Inicial
- Exibe o valor inicial antes das movimentações do período.
- Dinheiro
- Exibe os valores recebidos por Dinheiro durante o período.
- Duplicatas
- Exibe o total das duplicatas a receber ou pagar no período.
- Cheques
- Exibe o valor total das transações realizadas por cheques durante o período.
- Cartões
- Exibe o valor total das transações realizadas via cartões (crédito ou débito).
- Pix
- Exibe os valores recebidos por PIX durante o período.
- Pedidos de Venda
- Exibe o valor dos pedidos de venda em aberto e parcialmente entregues.
- Impostos
- Exibe os valores relacionados a impostos sobre as movimentações realizadas no período.
- Empréstimos
- Exibe o total referente aos empréstimos tomados ou pagos durante o período.
- Adiantamentos
- Exibe o total de adiantamentos pagos ou recebidos no período.
- Outros
- Exibe quaisquer outras movimentações financeiras não categorizadas nos itens anteriores.
- Saldo Final
- Exibe o saldo final após o processamento de todas as movimentações do período.
- Fluxo de Caixa tipo de visualização Mensal:
[conteúdo visual omitido — ver página/tarefa original]
- Fluxo de caixa tipo de visualização período:
[conteúdo visual omitido — ver página/tarefa original]
Quando o relatório é gerado com o formato de visualização Vertical, os dados são dispostos em uma coluna para cada tipo de informação, permitindo uma análise detalhada das movimentações financeiras ao longo do período selecionado.
- Tipo
- Exibe as categorias de movimentação financeira:
- Previsto: Valores previstos de recebimentos e pagamentos.
- Realizado: Valores efetivamente recebidos ou pagos.
- Cada tipo de movimento (Previsto e Realizado) será exibido em uma linha separada.
- Saldo Inicial
- Exibe o saldo inicial no início do período, antes das movimentações financeiras.
- Receber - Total a Receber
- Exibe o total de valores a receber durante o período.
- Dinheiro
- Exibe o valor total recebido em dinheiro.
- Pix
- Exibe o valor total recebido via PIX.
- Duplicata
- Exibe o total das duplicatas a receber.
- Cheque
- Exibe o valor total recebido através de cheques.
- Cartão
- Exibe o valor total recebido por meio de cartões (crédito ou débito).
- Outros
- Exibe valores de outros recebimentos não categorizados nas opções anteriores.
- Pagar - Total a Pagar
- Exibe o total de valores a pagar durante o período.
- Dinheiro
- Exibe o valor total a pagar em dinheiro.
- Pix
- Exibe o valor total a pagar via PIX.
- Duplicata
- Exibe o valor das duplicatas a pagar.
- Cheque
- Exibe o valor total a pagar por meio de cheques.
- Cartão
- Exibe o valor total a pagar por meio de cartões.
- Outros
- Exibe valores de outros pagamentos não categorizados nas opções anteriores.
- Saldo Final
- Exibe o saldo final após todas as movimentações de recebimentos e pagamentos realizadas no período.
- Fluxo de Caixa tipo de visualização Mensal:
[conteúdo visual omitido — ver página/tarefa original]
- Fluxo de Caixa tipo de visualização Período:
[conteúdo visual omitido — ver página/tarefa original]
O relatório de Fluxo de Caixa pode ser exportado para o formato XLS, permitindo que o gestor financeiro manipule os dados conforme necessário para análises adicionais, cálculos ou integração com outras ferramentas de gestão.
- Formato de Exportação:
- O relatório pode ser exportado no formato XLS (planilha do Excel).
- Objetivo: Facilitar a manipulação dos dados financeiros, oferecendo flexibilidade, cálculos adicionais, análise de tendências, etc.
- Manipulação pelo Gestor Financeiro:
- O gestor financeiro poderá:
- Filtrar dados específicos para relatórios personalizados.
- Realizar cálculos manuais ou ajustados conforme necessário.
- Criar gráficos ou apresentações de dados a partir das informações do relatório.
- Comparar períodos ou dados de diferentes estabelecimentos e contas.
- Disponibilidade da Exportação:
- A opção de exportação estará disponível após a geração do relatório, com todos os filtros aplicados.
- Interatividade com a Planilha Exportada:
- Ao exportar para XLS, os dados serão preservados conforme apresentados no relatório, permitindo ao usuário realizar qualquer tipo de análise externa sem perder a integridade das informações originais.
Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
2505
26/05/2025
Tiago Jubelli
2510
01/10/2025
Lucas Keoma Pasquali
2512
29/12/2025
Edlaine Jovita 
