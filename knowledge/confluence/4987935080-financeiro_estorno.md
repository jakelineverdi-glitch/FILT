---
confluence_page_id: 4987935080
confluence_versao: 5
titulo: "Financeiro » Estorno"
status: ativa
sincronizado_em: 2026-08-05T13:27:43
---

# Financeiro » Estorno

Financeiro » Estorno
Objetivo
O objetivo do estorno financeiro na parte de processos do sistema é reverter uma transação financeira realizada anteriormente. Isso pode ocorrer quando há a necessidade de corrigir um lançamento incorreto, cancelar uma operação ou desfazer um pagamento. O estorno financeiro permite que o valor seja devolvido ao cliente ou retornado para a conta de origem, garantindo a correção dos registros financeiros e mantendo a integridade das informações no sistema.
Acesso
Processos » Financeiro » Estorno
Índice
1.0 Pré-requisitos
Para utilização da rotina Estorno, é necessário:
- Possuir usuário com permissão para acessar a rotina;
- Possuir ou duplicatas baixadas no sistema, sejam a receber ou a pagar, ou Cartões recebidos;
2.0 Estorno
Ao acessar a rotina, é aberta automaticamente uma barra lateral referente aos filtros a serem aplicados, neste é possível refinar as buscas pelos títulos a serem estornados. Ao fechar a barra lateral, é possível acioná-la novamente ao clicar sobre o botão de funil ao lado superior direito da tela.
2.1 Filtros
A rotina de estorno permite o uso dos seguintes filtros:
- Tipo de título: Campo de seleção única e obrigatória, podendo ser:
- Duplicata a Receber: Para estornar duplicatas a receber.
- Duplicata a Pagar: Para estornar duplicatas a pagar.
- Cartões: Para estornar baixas de cartões recebidos.
- Se selecionado “Duplicatas a Receber”:
- Estabelecimento: Campo de preenchimento obrigatório para seleção do estabelecimento, com a opção "Adicionar todos" para selecionar todos os estabelecimentos.
- Pessoa: Permite a seleção do cliente.
- Conta bancária/Caixa: Permite a seleção da conta bancária ou caixa onde foi realizado o recebimento.
- Data da Baixa: Campo obrigatório. Informe o período da baixa realizada.
- Número Duplicata: Permite a busca por um número de duplicata específico.
- Se selecionado “Duplicatas a Pagar”:
- Estabelecimento: Campo de preenchimento obrigatório para seleção do estabelecimento, com a opção "Adicionar todos" para selecionar todos os estabelecimentos.
- Pessoa: Permite a seleção do fornecedor.
- Conta bancária/Caixa: Permite a seleção da conta bancária ou caixa onde foi realizado o pagamento.
- Data da Baixa: Campo obrigatório. Informe o período da baixa realizada.
- Número Duplicata: Permite a busca por um número de duplicata específico.
- Se selecionado “Cartões”:
- Estabelecimento: Campo de preenchimento obrigatório para seleção do estabelecimento, com a opção "Adicionar todos" para selecionar todos os estabelecimentos.
- Tipo de cartão: Permite a seleção se “Débito” ou “Crédito”.
- Data do acerto: Campo obrigatório. Informe o período do acerto realizado.
- Administradora: Refere-se à empresa responsável pela operação com o cartão.
- Data de Vencimento: Campo obrigatório. Permite selecionar um período, referente à data prevista para o recebimento do valor da operadora.
- Cartão: Permite selecionar cartões cadastrados no sistema.
- Bandeira: Permite selecionar a bandeira do cartão.
- NSU (Número Sequencial Único): Permite informar o NSU, que é um código exclusivo atribuído à transação, utilizado para rastreamento, estornos e conciliações. Este número identifica de forma única cada operação com cartão.
- Código de Autorização: Permite informar o código de autorização, que é um código único gerado pela operadora do cartão, que comprova a autorização da transação.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.2 Execução do Estorno
Após executar os filtros, são exibidos os seguintes resultados:
2.2.1 Para duplicatas, a receber ou a pagar
- Baixa: Número identificador da baixa realizada;
- Forma de recebimento: A forma de recebimento ou pagamento realizada, sendo: dinheiro, cartão, renegociação, etc;
Renegociação: A duplicata ou parcela renegociada selecionada deve ser estornada (removida do sistema). O estorno deve permite o cancelamento de renegociações agrupadas. A duplicata original, que originou a renegociação, tem seu status revertido para o estado anterior (Pendente ou Vencida, se a data de vencimento já passou). O vínculo de renegociação entre a duplicata original e as parcelas renegociadas é desfeito.
- Data baixa: A data da efetivação de recebimento ou pagamento;
- Valor: Valor baixado;
- Usuário: Usuário que realizou a baixa;
- Ícone de lupa: ao clicar sobre esse ícone são exibidos detalhes da baixa, quais:
- Tipo da Baixa	
- Documento	
- Valor	
- Conta Bancária de Baixa	
- Histórico
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Para Cartões
- Baixa: Número identificador da baixa realizada;
- Tipo: Se crédito ou débito
- Data acerto: A data da transação de acerto;
- Data crédito: A data da crédito do acerto;
- Cartão: Cartão utilizado na transação;
- Administradora: Refere-se à empresa responsável pela operação com o cartão.
- Autorização: Exibe o código de autorização, que é um código único gerado pela operadora do cartão, que comprova a autorização da transação.
- NSU (Número Sequencial Único): Exibe o NSU, que é um código exclusivo atribuído à transação, utilizado para rastreamento, estornos e conciliações. Este número identifica de forma única cada operação com cartão.
- Valor Bruto: Valor bruto da transação de recebimento;
- % Taxa: Percentual da taxa descontada pela administradora de cartão;
- Valor Taxa: Valor da taxa descontada pela administradora de cartão;
- Valor Líquido: Valor já com desconto de taxas;
- Ícone de lupa: ao clicar sobre esse ícone são exibidos detalhes do documento origem, quais:
- Documento Origem 
- Data emissão
- Parcela
- NSU
- Código Autorização
- Vencimento
- Valor bruto
- % Taxa
- Valor Líquido
[conteúdo visual omitido — ver página/tarefa original]
Para efetivar a baixa:
- Marque a caixa de seleção (checkbox) do registro que deseja estornar.
- Confirme a data do estorno.
[conteúdo visual omitido — ver página/tarefa original]
- Verifique se todas as informações estão corretas e clique em SIM para confirmar o estorno.
- O sistema irá processar a reversão da transação e atualizar os registros financeiros.
- Uma mensagem de confirmação será exibida na tela.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Impedimentos de Estorno
Não é possível realizar estornos quando:
- Cheque: Cheque com situação diferente de “pendente”. Se for necessário estornar por erros de lançamento, deve-se desfazer o processo realizado até que o cheque esteja com status “pendente”. Vide Manutenção de Cheque Recebido e/ou Manutenção de Cheque Emitido 
- Cartão: Não é possível realizar um recebimento de duplicata a receber em cartão, caso este tenha o acerto já efetuado, para realizar este processo, deve-se primeiro efetuar o estorno do acerto, conforme descrito no item 2.2.3 deste documento.
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2306
29/06/2023
Autor: Ana Lucia
2508
07/08/2025
Revisor: Tiago Jubelli
2601
17/01/2026
Revisor: Edlaine Jovita
