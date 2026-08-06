---
confluence_page_id: 4987935657
confluence_versao: 2
titulo: "Financeiro » Cartões a Receber"
status: ativa
sincronizado_em: 2026-08-05T13:27:45
---

# Financeiro » Cartões a Receber

Objetivo
A rotina Cartões a Receber permite o controle e o acompanhamento das transações financeiras realizadas por meio de cartões de crédito ou débito. Seu principal objetivo é garantir que todas as vendas efetuadas por cartão sejam devidamente registradas, conciliadas e monitoradas até o efetivo recebimento dos valores.
Acesso
Financeiro » Cartões a Receber
Índice
1.0 Pré-requisitos
Para utilizar a rotina de Cartões A Receber eficientemente, algumas configurações são obrigatórias:
- Cadastros » Financeiro » Cartão: Cadastro prévio do cartão na rotina.
- Cadastros » Contábil » Plano de Contas: para ser possível receber valores advindos de cartão a receber, é necessário que uma conta contábil de recebimento previamente cadastradas no plano de contas da empresa com a marcação em checkbox: “Utiliza no Financeiro” e “Tipo Acerto Financeiro”: Cartão Recebimento.
- Lançamentos de pagamentos prévios com recebimento do tipo “Cartão”.
2.0 Cartões a Receber
2.1 Visualização de Transações
Ao acessar a rotina, será exibida uma listagem de todos os lançamentos realizados com cartões. A visualização pode ser personalizada por meio da reorganização dos campos da tabela ou pela aplicação de filtros. Os principais campos disponíveis na listagem são:
- Status: Situação atual do recebível, indicada por uma cor no início da linha e complementada por um tooltip ao passar o cursor. As cores representam:
- 🔵 Azul: Pendente
- 🟢 Verde: Quitado
- 🔴 Vermelho: Vencida ou Cancelada
Essa sinalização visual permite a rápida identificação do status de cada lançamento na listagem.
- Lançamento Cartão: Número do lançamento associado à venda com cartão.
- Cartão: Cartão utilizado na transação.
- Administradora: Empresa responsável pela operação com o cartão.
- Tipo Cartão: Crédito ou Débito.
- Emissão: Data da emissão do documento/lançamento.
- Vencimento: Data prevista para recebimento do valor da operadora.
- Valor Bruto:  Corresponde ao valor total da venda realizada com cartão, antes de quaisquer descontos, taxas ou ajustes aplicados pela administradora.
- Valor Líquido: Indica o valor efetivamente a receber, já descontadas as taxas administrativas, antecipações ou outras retenções aplicadas pela operadora de cartão.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Filtros
Ao clicar sobre o ícone de funil, o sistema exibirá uma barra lateral à direita da tela com as opções de filtros disponíveis para o relatório. Esses filtros permitem refinar a visualização dos lançamentos com cartões a receber com base nos seguintes critérios:
- Código: Permite filtrar pelo número identificador do lançamento financeiro.
- Lançamento Cartão: Filtra os lançamentos pelo número associado à transação do cartão.
- Pessoa: Permite selecionar a administradora do cartão responsável pelo pagamento.
- Tipo de Cartão: Permite a filtragem por tipo de transação, sendo possível escolher entre Crédito ou Débito.
- Administradora: Filtra os lançamentos por administradora de cartão previamente cadastrada no sistema.
- Cartão: Permite refinar a busca com base no cartão utilizado na transação.
- Bandeira: Permite filtrar pela bandeira do cartão (Visa, MasterCard, Elo, etc.).
- NSU: Número Sequencial Único, funciona como uma identidade da transação, permitindo o controle e conciliação de vendas. Pode ser utilizado para localizar uma transação específica.
- Código de Autorização: Código único gerado pela operadora do cartão que comprova a autorização da transação. Essencial para acompanhamento e conciliação financeira.
- Status: Permite filtrar os lançamentos pelas situações Pendente, Quitado, Cancelado ou Vencida, conforme indicadas por cores na listagem.
- Data de Emissão: Permite selecionar um intervalo de datas para filtrar pela data de emissão do documento fiscal vinculado à transação.
- Data de Vencimento: Permite selecionar um período entre data inicial e final referente ao vencimento do valor a receber.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Detalhamento da Transação
Ao clicar sobre uma linha da listagem, o sistema exibirá o detalhamento completo do lançamento com as seguintes seções:
2.3.1 Cartões a receber
- Centro de Resultado: Indica o centro de custo ou receita vinculado ao lançamento, permitindo o controle gerencial das movimentações financeiras.
- Data de Emissão: Corresponde à data em que o lançamento foi registrado no sistema.
- Data de Vencimento: Representa a data prevista para o recebimento do valor da operadora de cartão.
- Pessoa: Exibe o nome da administradora responsável pelo repasse do valor da transação.
- Complemento: Complemento da administradora cadastrado em Cadastros» Pessoas» Pessoa 
- Lançamento Cartão: Número do documento gerado para o lançamento da transação com cartão.
- Parcelamento: Indica a qual parcela do total da venda com cartão aquele lançamento se refere.
- Fatura: Número do documento vinculado à fatura da administradora referente ao lançamento.
2.3.2 Cartão
- Cartão: Exibe o nome do cartão cadastrado no sistema, utilizado no momento da venda. Esse cartão está vinculado a uma administradora previamente cadastrada.
- Bandeira: Informa a bandeira do cartão, como Visa, MasterCard, Elo, entre outras. Essa informação é importante para fins de conciliação e aplicação de regras específicas de taxas por bandeira.
- Tipo: Indica se a transação foi realizada com cartão de crédito ou cartão de débito, permitindo o tratamento adequado nas conciliações financeiras.
- Autorização: Código de autorização da venda com cartão, gerado no momento da transação. Funciona como comprovante de que a operação foi aprovada.
- NSU (Número Sequencial Único): Código exclusivo atribuído à transação, utilizado para rastreamento, estornos e conciliações. Esse número identifica de forma única cada operação com cartão, sendo essencial para o relacionamento com a administradora.
- Data de Crédito: Refere-se à data do crédito do valor líquido da transação na conta da empresa. Esse campo retorna a informação, caso o recebimento já tenha ocorrido.
2.3.3 Valores
- % Taxa: Percentual de taxa administrativa aplicada pela operadora do cartão sobre o valor bruto da venda. Esse percentual pode variar conforme a bandeira, tipo de cartão ou política contratada.
- Valor da Taxa: Valor em reais correspondente ao percentual de taxa cobrado. Esse valor é subtraído do valor bruto para cálculo do valor líquido.
- Valor de Acréscimo: Caso tenha sido aplicado algum acréscimo sobre o valor original da venda (como juros ou ajuste manual), ele será exibido neste campo.
- Valor de Desconto: Informa o valor de qualquer desconto aplicado sobre o valor bruto, seja por antecipação ou outro ajuste financeiro.
- Valor Bruto: Representa o valor total da venda com cartão, antes da aplicação de taxas, descontos ou acréscimos.
- Valor Líquido: Corresponde ao valor final que será efetivamente recebido pela empresa, já considerando taxas, acréscimos e descontos.
- Valor da Fatura: Exibe o valor total da transação agrupado pela administradora de cartão, independentemente do número de parcelas. Por exemplo, em uma venda parcelada em duas vezes de R$ 100,00, este campo apresentará R$ 200,00 como valor total da fatura, refletindo o montante integral da operação originalmente registrada.
[conteúdo visual omitido — ver página/tarefa original]
2.3.4 Dados Bancários e Contábeis
Esta seção apresenta as informações financeiras relacionadas ao recebimento da transação com cartão, contemplando dados bancários e contábeis que permitem o controle e a rastreabilidade do lançamento no sistema:
- Conta Bancária / Caixa: Informa a conta bancária ou o caixa onde o valor do cartão será creditado. Esse dado é essencial para conciliação bancária e acompanhamento do fluxo de caixa.
- Conta Contábil: Indica a conta contábil vinculada ao lançamento, utilizada para fins de classificação contábil e geração de lançamentos no módulo contábil.
- Histórico: Campo descritivo que apresenta o histórico do lançamento, geralmente contendo informações sobre o documento financeiro de origem (como nota fiscal, duplicata ou pedido de venda), facilitando a identificação e o rastreamento da transação.
2.3.5 Histórico de Baixas
Este campo exibe o histórico de baixas do cartão selecionado, com os seguintes dados:
- Data da baixa
- Acréscimo
- Desconto
- Saldo baixado
- Valor baixado
- Usuário responsável pelo lançamento
- Data de estorno (se for o caso)
- Usuário de estorno (se for o caso)
Ao acionar o botão > o card apresenta detalhes como:
- Tipo de baixa
- Valor
- Conta bancária e caixa
- Histórico
[conteúdo visual omitido — ver página/tarefa original]
2.3.6 Acesso a Outras Rotinas
Pelo menu de três pontos disponível, o usuário pode:
- Visualizar o lançamento contábil gerado (acesso direto à rotina de Lançamentos Contábeis);
- Verificar o documento de origem da transação;
- Ao clicar sobre o número de documento no pop up aberto pelo botão “Documento de Origem”, o sistema redireciona diretamente ao lançamento.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
 Julho/2023
28/07/2023
Autor: Marianne
2505
01/07/2025
Revisor: Edlaine Jovita 
 
