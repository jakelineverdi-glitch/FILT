---
confluence_page_id: 4987935853
confluence_versao: 2
titulo: "Financeiro » Cheque Recebido"
status: ativa
sincronizado_em: 2026-08-05T13:27:46
---

# Financeiro » Cheque Recebido

Objetivo
A rotina "Cheque Recebido" tem como objetivo garantir o controle eficiente sobre as transações financeiras realizadas por meio de cheques. Ela auxilia na identificação de inadimplências e permite o acompanhamento completo do status dos cheques recebidos, desde o seu lançamento até a baixa ou devolução. A principal função é centralizar a gestão dos cheques recebidos para facilitar o processo de compensação, depósito e controle financeiro.
Ao acessar a rotina, o usuário consegue visualizar todos os cheques registrados, estes cheques podem ser próprios ou de "terceiros", ou seja, de uma pessoa diferente da que consta na nota ou duplicata. Classificados por suas situações, permitindo uma visão clara sobre o andamento do cheque e suas possíveis manutenções ou encaminhamentos.
Acesso
Processos » Financeiro » Cheque Recebido
Índice
1.0 Pré-requisitos
Para garantir que seja permitido fazer o lançamento de um cheque, seja pela rotina da nota fiscal, lançamentos financeiros ou baixa de duplicatas, é necessário possuir:
- Uma Conta Contábil cadastrada, Rotina Cadastros » Contábil » Plano de Contas, a mesma deve estar com a caixa de seleção “Utiliza no financeiro“ marcada
- E o campo “Tipo de Acerto Financeiro“ esteja “Cheque Recebido”.
2.0 Cheque Recebido
2.1 Visualização de Situação
Ao acessar a rotina de "Cheque Recebido", será apresentada uma tabela com todos os cheques recebidos na empresa, com a possibilidade de reorganização conforme os campos do cabeçalho. São eles: 
- Situação: Indica o status atual do cheque. As classificações possíveis são:
- Cancelado: Essa situação é atribuída automaticamente quando ocorre a exclusão do lançamento financeiro relacionado ao recebimento do cheque. Assim, o cheque é desconsiderado do controle financeiro e marcado como "Cancelado", indicando que não está mais em circulação.
- Depositado: Indica que o cheque foi enviado para depósito em conta bancária. Nessa situação, o valor ainda não é somado ao saldo da conta, pois existe a possibilidade de o cheque não ser compensado pela instituição bancária.
- Compensado: Quando o banco confirma a existência de saldo e realiza o crédito do valor na conta bancária, o cheque passa para a situação "Compensado", indicando a finalização do processo de recebimento.
- Devolvido: Atribuída quando o cheque depositado não possui saldo suficiente na conta do emitente. Cheques devolvidos devem estar vinculados a um "Motivo da Devolução", previamente cadastrado no sistema. Alguns motivos permitem nova tentativa de compensação; outros bloqueiam definitivamente o cheque.
- Pendente: Atribuída automaticamente aos cheques registrados por meio do Acerto de Duplicatas, Acerto de Notas Fiscais de Saída ou por lançamento manual. Indica que o cheque está registrado, mas ainda não foi encaminhado para depósito, compensação ou qualquer outra movimentação.
- Baixado: Esta situação ocorre quando o cheque recebido é utilizado para quitar um título a pagar, como uma duplicata ou nota de entrada. Ao ser utilizado dessa forma, o cheque não fica mais disponível para movimentações futuras.
- Recebido Caixa: Aplicado quando o cheque é trocado por dinheiro em espécie, sem que haja depósito em conta bancária. Exemplo: o cliente retira um cheque e paga o valor correspondente diretamente no caixa da empresa em espécie.
- Banco: Campo indica o banco onde o cheque foi emitido. O banco deve ser buscado por meio das opções apresentadas.
- Agência: Informa o número da agência bancária onde o cheque foi registrado.
- Conta: Detalha o número da conta bancária associada ao cheque.
- Número do Cheque: Número de identificação do cheque. Este número é único para cada cheque e é utilizado para rastreamento.
- Pessoa: Identifica a pessoa ou empresa do cheque recebido.
- Terceiro: Indica se o cheque é de terceiros.
- Bom Para: Este campo informa a data até a qual o cheque pode ser compensado.
- Valor: Informa o valor monetário do cheque. 
[conteúdo visual omitido — ver página/tarefa original]
2.2 Filtros
Ao clicar sobre o ícone de funil, o sistema exibirá uma barra lateral à direita da tela com as opções de filtros disponíveis para o relatório. Esses filtros permitem refinar a visualização dos cheques recebidos com base nos seguintes critérios:
- Cheque de terceiros: Permite filtrar todos os cheques, somente de terceiros ou desconsiderar cheques de terceiros.
- Situação: Permite filtrar os cheques pelas seguintes classificações: Cancelado, Depositado, Compensado, Devolvido, Pendente, Baixado e Recebido em Caixa.
- Pessoa: Emitente ou terceiro responsável do cheque.
- Banco: Permite filtrar o banco onde o cheque foi emitido.
- Conta Bancária/ Caixa: Permite o filtro pela conta bancária, emissora do cheque ou o caixa do recebimento.
- Valor Cheque: Permite o filtro pelo valor monetário do cheque.
- Número do Cheque: Filtra pelo número específico do cheque emitido.
- Data Depósito: Permite selecionar um período entre data inicial e final onde o cheque foi depositado na conta.
- Data Cadastro: Permite selecionar um período entre data inicial e final da data que o cheque foi cadastrado.
- Bom Para: Permite selecionar um período entre data inicial e final da data pré-determinada para desconto do cheque.
- Data de Emissão: Permite selecionar um período entre data inicial e final da emissão do cheque.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Detalhamento do Cheque Recebido
Ao clicar sobre a linha do cheque recebido, o sistema abrirá a tela com detalhes sobre o cheque selecionado. Esta tela apresenta as informações do cheque e seu respectivo histórico.
2.3.1 Cheque Recebido
- Cheque de Terceiros: Indica que o pagamento da Nota Fiscal ou Duplicata foi realizado por meio de um cheque emitido por uma pessoa diferente da envolvida na transação original. Quando essa situação ocorre, a caixa de seleção “Cheque de Terceiros” estará marcada, identificando o cheque como pertencente a um terceiro.
- Banco: Informa o nome do banco emissor do cheque.
- Agência: Exibe o número da agência bancária vinculada ao cheque.
- Conta: Indica o número da conta bancária da qual o cheque foi emitido.
- Número do Cheque: Número único de identificação do cheque, utilizado para controle e rastreabilidade.
- Valor Cheque: Valor monetário informado no cheque.
- Conta Contábil:  Conta contábil associada à transação com o cheque, utilizada para fins de classificação e registro contábil.
- Centro de Resultado: Campo obrigatório que vincula o cheque a um centro de custo ou receita da empresa, possibilitando o controle gerencial.
- Data de Emissão: Data em que o cheque foi emitido.
- Bom Para: Data pré-determinada para desconto do cheque.
- Pessoa: Campo obrigatório para identificação da pessoa associada ao cheque. Pode ser a mesma pessoa da duplicata ou nota fiscal, ou um terceiro (em caso de cheque de terceiros).
- Complemento: Complemento ou endereço secundário vinculado a pessoa.
- Histórico: Demonstra o histórico detalhado do cheque, como a origem (por exemplo, pagamento de duplicata ou nota fiscal de saída).
[conteúdo visual omitido — ver página/tarefa original]
2.3.2 Dados de Depósito
Dados de Depósito tem como principal objetivo registrar as informações relacionadas ao processo de depósito do cheque. Essas informações são fundamentais para controlar quando o cheque foi depositado, se houve devolução ou baixa, e a relação com a conta bancária utilizada. Todos os campos não são editáveis e refletem as informações incluídas na baixa do cheque.
- Conta Bancária: Exibe a conta bancária ou caixa onde o cheque foi depositado o cheque.
- Data de Depósito: Mostra a data em que o cheque foi depositado na conta
- Data de Devolução: Exibe a data em que o cheque foi devolvido pelo banco (se aplicável)
- Data de Baixa: Apresenta a data em que o cheque foi baixado (liquidado ou quitado).
[conteúdo visual omitido — ver página/tarefa original]
2.3.3 Histórico
Este campo exibe o histórico de movimentações do cheque recebido, com os seguintes dados:
- Data e hora do lançamento
- Data do movimento
- Conta bancária ou caixa vinculada
- Cliente relacionado
- Valor do cheque
- Usuário responsável pelo lançamento
- Observações registradas na movimentação, como, por exemplo, a duplicata à qual o cheque está vinculado
[conteúdo visual omitido — ver página/tarefa original]
2.4 Regras para situações dos cheques recebidos
A mudança de situação dos cheques recebidos obedece a regras específicas no sistema. Veja abaixo as transições permitidas:
- Apenas cheques com situação Pendente podem ser alterados para:
- Baixado
- Depositado
- Recebido em Caixa.
- Apenas cheques com situação Depositado podem ser alterados para:
- Compensado
- Devolvido
- Apenas cheques com situação Devolvido podem ser alterados para:
- Depositado
- Recebido em Caixa.
Situações diferentes das listadas não são permitidas, a fim de garantir a integridade do fluxo financeiro e o correto controle dos cheques recebidos.
Para entender o significado de cada situação, consulte o item 2.1 deste manual.
As alterações de situação dos cheques são realizadas na rotina Manutenção Cheque Recebido: Processos» Financeiro» Manutenção de Cheque Recebido
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
Maio de 2023
31/05/2021
Autor: Eduarda
2506
20/06/2025
Revisor: Edlaine Jovita
