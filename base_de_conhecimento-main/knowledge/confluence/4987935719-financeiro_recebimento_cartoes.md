---
confluence_page_id: 4987935719
confluence_versao: 2
titulo: "Financeiro » Recebimento Cartões"
status: ativa
sincronizado_em: 2026-08-05T13:27:45
---

# Financeiro » Recebimento Cartões

Objetivo
A rotina de Recebimento de Cartões visa registrar o recebimento das transações financeiras efetuadas por meio de cartões de crédito e débito, garantindo que os pagamentos sejam processados de forma eficiente, segura e transparente. Ela integra o processo de gestão financeira, assegurando o registro preciso das transações, o monitoramento adequado dos valores a serem recebidos e a confirmação do crédito devido à empresa. O principal objetivo dessa rotina é garantir que todos os recebimentos realizados por cartão sejam devidamente processados e registrados, promovendo a conformidade e a segurança no fluxo de caixa da organização.
Acesso
Financeiro » Recebimento Cartões
Índice
1.0 Pré-requisitos
Para utilizar a rotina de Recebimento de Cartões eficientemente, algumas configurações são obrigatórias:
- Cadastros » Financeiro » Cartão: Cadastro prévio do cartão na rotina.
- Cadastros » Contábil » Plano de Contas: para ser possível receber valores advindos de cartão a receber, é necessário que uma conta contábil de recebimento previamente cadastradas no plano de contas da empresa com a marcação em checkbox: “Utiliza no Financeiro” e “Tipo Acerto Financeiro”: Cartão Recebimento.
- Lançamentos de pagamentos prévios com recebimento do tipo “Cartão”.
2.0 Recebimento de Cartões
2.1 Tela inicial
Ao acessar a rotina de recebimento de cartões, a tela inicial será exibida com informações detalhadas sobre a gestão dos cartões a receber. A principal finalidade dessa tela é oferecer uma visão clara e completa do status dos lançamentos realizados com cartões, facilitando o acompanhamento das transações.
[conteúdo visual omitido — ver página/tarefa original]
2.1.1 Seleção de Período
No campo “Valores do Período”, é possível selecionar o intervalo de tempo desejado para exibir os resultados. Essa funcionalidade permite que o usuário veja os dados em um período específico.
2.1.2 Gráficos Interativos
2.1.2.1 Gráfico “Total por Operadora”
Este gráfico exibe os valores totais a serem recebidos por cada operadora de cartões. Ao clicar no ícone de tabela, será apresentado um detalhamento com as seguintes informações:
- Operadora
- Quantidade de Transações
- Valor Total
Além disso, serão exibidos os totais de quantidade e valor. Para voltar ao gráfico, basta clicar no ícone de gráfico, que substitui o ícone de tabela.
2.1.2.2 Gráfico “Total por Bandeira”
Similar ao gráfico anterior, esse exibe os valores totais a serem recebidos por bandeira de cartão. Ao clicar no ícone de tabela, será mostrado um detalhamento com as seguintes informações:
- Bandeira
- Quantidade de Transações
- Valor Total
Novamente, os totais de quantidade e valor serão apresentados. Para retornar ao gráfico, clique no ícone de gráfico, que substituirá o ícone de tabela.
2.1.2.3 Gráfico “Total por Administradora”
Este gráfico apresenta os valores totais a serem recebidos por administradora de cartão. O detalhamento é exibido ao clicar no ícone de tabela, com os seguintes campos:
- Administradora
- Quantidade de Transações
- Valor Total
Assim como nos outros gráficos, os totais de quantidade e valor serão exibidos. Para voltar ao gráfico, basta clicar novamente no ícone de gráfico.
2.2 Acertar Cartões
Ao clicar no botão “Acertar Cartões”, localizado no canto superior direito da tela, ou ao clicar sobre o ícone de funil, o sistema exibirá uma barra lateral à direita com as opções de filtros disponíveis. Esses filtros permitem refinar a visualização dos lançamentos a serem baixados, facilitando a busca pelos registros desejados.
2.2.1 Filtros
Os filtros oferecidos permitem que refine a visualização dos lançamentos de cartões a receber com base nos seguintes critérios:
- Administradora: Campo obrigatório. Refere-se à empresa responsável pela operação com o cartão.
- Data de Vencimento: Campo obrigatório. Permite selecionar um período, referente à data prevista para o recebimento do valor da operadora.
- Cartões: Exibe os resultados de cartões que podem ser selecionados para a baixa.
- Data da Baixa: Campo obrigatório. Refere-se à data em que o sistema deve registrar a baixa do recebimento do cartão.
Esses filtros possibilitam uma visualização mais específica, facilitando o processo de conciliação dos lançamentos a serem baixados.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Seleção de pagamentos
Após aplicar os filtros, o sistema exibirá os cartões que atendem aos critérios selecionados. É possível realizar a seleção de cartões individualmente, clicando na caixa de seleção ao lado de cada resultado, ou selecionar todos os resultados de uma vez.
Os campos apresentados na exibição dos cartões são:
- Código
- Descrição
- Bandeira
- Tipo
Essa funcionalidade permite uma seleção prática e rápida dos cartões a serem baixados, segundo os critérios definidos.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Baixa 
Após selecionar os registros e aplicar os filtros, o sistema exibirá os cartões que podem ser baixados. É possível selecionar individualmente os cartões a serem baixados ou marcar todos de uma vez.
Nos resultados exibidos, o sistema detalha as seguintes informações para cada cartão:
- Cartão: Bandeira do cartão.
- Tipo de Cartão: Indica se o pagamento foi feito com débito ou crédito.
- Data da Venda: Refere-se à data em que a venda foi realizada.
- Documento de Origem: Apresenta um link. Ao clicar nele, o sistema abre uma nova aba com o detalhamento do documento que originou este recebimento (nota fiscal, lançamento financeiro, duplicata, etc.).
- NSU (Número Sequencial Único): Código exclusivo atribuído à transação, utilizado para rastreamento, estornos e conciliações. Este número identifica de forma única cada operação com cartão.
- Código de Autorização: Código único gerado pela operadora do cartão, que comprova a autorização da transação. Essencial para o acompanhamento e conciliação financeira.
- Data de Vencimento: Data prevista para o recebimento do valor pela operadora de cartão.
- Parcela: Indica a parcela referente ao registro.
- Valor Bruto: Valor total da venda com cartão, antes da aplicação de taxas, descontos ou acréscimos.
- % Taxa: Percentual de taxa administrativa aplicada pela operadora do cartão sobre o valor bruto da venda. Esse percentual pode variar conforme a bandeira, tipo de cartão ou política contratada.
- Valor Líquido: Valor final que será efetivamente recebido pela empresa, já considerando taxas, acréscimos e descontos.
- Desconto: Campo editável, onde o valor informado será abatido do valor líquido a receber.
- Acréscimo: Campo editável, onde o valor informado será acrescido ao valor líquido a receber.
2.2.3.1 Resumo e Rateios
Na parte inferior da tela, o sistema apresenta um resumo das informações dos documentos filtrados e selecionados, além de um campo para aplicação de rateios:
- Documentos Filtrados: Exibe a quantidade total de registros retornados, o total de valor bruto e o total de valor líquido.
- Documentos Selecionados: Exibe a quantidade total de registros selecionados, o total de valor bruto e o total de valor líquido.
- Aplicar Rateios: Apresenta um campo digitável onde você pode aplicar rateios entre os documentos selecionados. Também há dois botões: um para aplicar o rateio e outro para limpar as informações preenchidas.
[conteúdo visual omitido — ver página/tarefa original]
Após selecionar os registros desejados para a baixa e aplicar as devidas alterações, se aplicável, (como descontos ou acréscimos), basta clicar no botão “Baixar” e confirmar a ação.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Com a baixa realizada, o status do cartão será alterado de “Pendente” para “Quitado”. O status atualizado pode ser verificado na rotina:  
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
 2307
28/07/2023
Autor: Marianne
2507
04/07/2023
Revisor: Edlaine Jovita
 
