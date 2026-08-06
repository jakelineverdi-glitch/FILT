---
confluence_page_id: 4987935297
confluence_versao: 2
titulo: "Financeiro » Empréstimos"
status: ativa
sincronizado_em: 2026-08-05T13:27:43
---

# Financeiro » Empréstimos

Objetivo
O objetivo da rotina é registrar e acompanhar transações de empréstimos no sistema. Ao cadastrar um empréstimo, centralizamos e organizamos os dados essenciais para o controle financeiro e a tomada de decisões, além de gerar as duplicatas a pagar associadas ao empréstimo.
Acesso
Financeiro » Processos » Empréstimos  
Índice
1.0 Pré-requisitos
- Cadastro prévio de Conta Bancária/Caixa em Cadastros » Financeiro » Conta Bancária/Caixa 
- Cadastro prévio de Conta Contábil em Cadastros » Contábil »Plano de Contas
2.0 Empréstimo
Ao acessar a rotina, é exibida a listagem de empréstimos já cadastrados. É exibida as colunas, quais permitem ordenação:
- Status representado pelas cores:
- Azul: Aberto
- Vermelho: Duplicata(s) Vencida(s)
- Verde: Quitado
- Situação: Situação do empréstimo (ex. Vencida, Pendente, Quitada)
- Documento: Número de documento
- Emissão: Data da emissão do documento de empréstimo
- Vencimento: Data do vencimento da última parcela
- Pessoa: Credor referente ao empréstimo
- Conta Bancária: Conta bancária onde será creditada o empréstimo
- Valor: Valor total do empréstimo
- Saldo a Pagar: Saldo do empréstimo a ser pago 
- Botão de ação (Excluir)
Para visualizar detalhes do empréstimo, clique sobre a linha correspondente e o sistema exibirá os detalhes registrados.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Filtros
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Número documento: Permite a busca pelo número do documento do empréstimo
- Pessoa: Permite a busca pelo credor referente ao empréstimo
- Conta Bancária: Permite a busca pela conta bancária referente ao empréstimo
- Status: Permite refinar a busca por situação
- Data de emissão: Defina um período de emissão inicial e final para a busca das transações
- Data de vencimento: Defina um período de vencimento inicial e final para a busca das transações
- Valor: Permite refinar a busca por um intervalo dos valores do empréstimo
- Saldo a pagar: Permite refinar a busca por um intervalo dos valores em aberto do empréstimo
[conteúdo visual omitido — ver página/tarefa original]
2.2 Cadastrar um novo empréstimo
Para inserir um empréstimo, acesse a rotina e clique no botão “NOVO”. Em seguida, preencha os campos na tela referentes à seção Empréstimo.
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 Seção Empréstimo
Os campos disponíveis para preenchimento são:
- Número do Documento: É um identificador único para cada registro no sistema. Ele será utilizado para rastrear e referenciar o empréstimo em operações como a baixa financeira. Campo obrigatório.
- Conta Bancária/Caixa: Este campo representa a conta disponível no sistema, permitindo o cadastro de informações relacionadas a contas bancárias e caixas.
- Conta Contábil: Permite selecionar um registro contábil usado para classificar, agrupar e acompanhar as transações contábeis de uma empresa. Ele representa uma categoria específica de transações, como receitas, despesas, ativos, passivos, entre outros.
- Pessoa: Permite selecionar o credor referente ao empréstimo
- Complemento: Permite selecionar o complemento, se houver mais de um.
- Data de Emissão: Informe a data em que o empréstimo foi adquirido.
- Valor do Empréstimo: O montante de dinheiro que está sendo emprestado. Este valor é a quantia principal envolvida na operação.
- Provisão de Juros: Permite selecionar:
- Sem provisão de juros: efetua o cálculo automático dos juros e rateia entre as parcelas
- Com provisão de juros: quando selecionado o percentual informado não gera calculo sobre o valor total
- Taxa Mensal de Juros: Preencha o valor percentual aplicado sobre o valor do empréstimo para calcular os juros mensais.
- Quantidade de Parcelas: Preencha o número total de parcelas mensais até a liquidação do empréstimo.
- Carência da Primeira Parcela: Refere-se ao período entre a data de emissão e o início do pagamento das parcelas. Durante esse período, o tomador do empréstimo pode não precisar efetuar nenhum pagamento.
- Dias entre Parcelas: Indica o intervalo de tempo, em dias, entre cada pagamento de parcela. Esse valor pode variar dependendo das políticas da instituição ou dos termos acordados.
- Total a Pagar: Este campo fica indisponível para edição quando selecionado o tipo de provisão de juros “Com Provisão de Juros”. Este campo representa o valor final que o tomador do empréstimo deve liquidar ao término de todas as parcelas. Este valor inclui o principal, os juros e quaisquer taxas adicionais.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Seção Acerto Financeiro
Após preencher os campos, clique em “Gerar”. A seção “Acerto Financeiro” mostrará as duplicatas geradas, com as seguintes colunas:
- Emissão: Corresponde à data de aquisição do empréstimo.
- Duplicata: Exibe as parcelas que serão geradas. Após o salvamento, o número da duplicata e um link para seus detalhes são apresentados.
- Fatura: O número da fatura gerada é exibido após o registro ser salvo.
- Vencimento: Este campo permite a edição da data de vencimento da parcela antes de salvar o registro.
- Valor: Este campo permite a edição do valor da parcela antes de salvar o registro.
Após as alterações, clique no botão “Salvar”.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Lançamento contábil gerado
Para visualizar o lançamento contábil gerado, após salvar ou consultar um registro, clique no botão de três pontos e selecione “Lançamento Contábil Gerado”. Uma nova aba será aberta exibindo o registro.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.0 Excluir um registro de empréstimo
Caso seja necessário remover um registro de empréstimo, localize o empréstimo na tela principal da rotina, ou localize o registro por meio da aplicação de filtros.
- É possível realizar a exclusão, clicando no ícone de lixeira, na listagem principal e confirme a exclusão.
- Ou clique sobre a linha correspondente ao registro. O sistema abrirá a tela de cadastro.
- Há um ícone de opções (três pontos) ao lado superior direito.
- Clique na opção para excluir.
- Confirme a exclusão clicando no botão “Excluir”.
A exclusão de um registro de empréstimo resulta na automática remoção das duplicatas a ele associadas.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.1 Impedimento de exclusões
Não é possível excluir registros de empréstimos que possuam duplicatas com baixas financeiras vinculadas a eles. Para prosseguir com a exclusão, é indispensável estornar as baixas.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Baixa de pagamento de empréstimo
A baixa das parcelas de empréstimos é efetuada por meio da baixa de duplicata a pagar. Para informações detalhadas sobre esse procedimento, consulte a documentação Financeiro » Baixa de Duplicatas.
5.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2307
26/07/2023
Autor: Ana Lucia
2508
29/08/2025
Revisor: Edlaine Jovita
 
