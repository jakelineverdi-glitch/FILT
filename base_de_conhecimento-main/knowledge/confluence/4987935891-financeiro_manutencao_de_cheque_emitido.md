---
confluence_page_id: 4987935891
confluence_versao: 2
titulo: "Financeiro » Manutenção de Cheque Emitido"
status: ativa
sincronizado_em: 2026-08-05T13:27:46
---

# Financeiro » Manutenção de Cheque Emitido

Objetivo
A rotina Manutenção de Cheque Emitido visa permitir que os usuários realizem as alterações necessárias nos cheques emitidos pela empresa, garantindo a integridade do fluxo de caixa e assegurando a rastreabilidade e conformidade das movimentações financeiras.
Por meio desta rotina, é possível registrar e atualizar os diversos eventos que um cheque pode sofrer após o seu lançamento inicial, tais como: compensação bancária, pagamento em caixa e devolução para outros destinos. Essas atualizações são essenciais para o sistema refletir corretamente a situação atual de cada cheque, mantendo o controle financeiro, evitando inconsistências contábeis e facilitando a conciliação bancária e auditoria financeira.
Essa rotina também contribui para o correto acompanhamento do ciclo de vida do cheque, desde o seu repasse até sua baixa final, permitindo decisões mais seguras no controle de pagamento.
Acesso
Processos» Financeiro » Manutenção de Cheque Emitido
Índice
---
1.0 Pré-requisitos
Para utilizar a rotina de Manutenção de Cheque Emitido eficientemente, é necessário existirem lançamentos financeiros prévios vinculados a cheques emitidos. Esses lançamentos podem ocorrer, por exemplo, por meio do pagamento de valores associados a pedidos de compra, notas fiscais ou lançamentos financeiros avulsos.
A ausência desses vínculos impede a manutenção, uma vez que o sistema precisa identificar o cheque previamente registrado para permitir qualquer tipo de atualização ou movimentação subsequente.
2.0 Manutenção de Cheques Emitidos
Ao acessar a rotina, o sistema apresenta as funcionalidades disponíveis organizadas em três etapas principais: Operação, Seleção de Cheques e Dados. Esse fluxo permite que o usuário execute ou reverta operações relacionadas ao ciclo de vida dos cheques emitidos.
2.0.1 Ações Disponíveis
As ações disponíveis são divididas em duas ações: Fazer e Desfazer, as quais permitem registrar as seguintes operações sobre o cheque selecionado:
- Compensação
- Pagamento em caixa
- Devolução
Esse processo garante o controle e a rastreabilidade das movimentações, evitando inconsistências e permitindo a correção de lançamentos, quando necessário.
2.0.2 Regras para Alteração de Cheques Emitidos
Os cheques podem ser alterados, conforme regras específicas no sistema. Veja abaixo as transições permitidas:
- Apenas cheques com situação Pendente podem ser alterados para Repassado.
- Apenas cheques com situação Repassado podem ser alterados para:
- Quitado em Caixa
- Devolvido
- Compensado
- Apenas cheques com situação Devolvido podem ser alterados para:
- Compensado
- Quitado em Caixa
2.0.3 Situação de Cheques Emitidos
A Situação: Indica o status atual do cheque. As classificações possíveis são:
- Pendente: Atribuída automaticamente ao cheque registrado manualmente por meio de um lançamento financeiro.
- Repassado: Quando um cheque é utilizado em um Acerto a Pagar, ele assume a situação de "Repassado" até ser enviado ao banco e, posteriormente, compensado.
- Compensado: Após o pagamento do cheque pelo banco, ele é considerado "Compensado". O usuário deve informar a data da compensação, e o sistema realizará a baixa do valor na conta bancária correspondente.
- Quitado em Caixa: Utilizada quando o cheque emitido é trocado por dinheiro diretamente, sem depósito em conta bancária. Exemplo: um fornecedor devolve o cheque e o troca por dinheiro em espécie.
- Devolvido: Caso o cheque não tenha saldo suficiente no momento da compensação pelo banco, sua situação será alterada para "Devolvido". Cheques devolvidos devem ser vinculados a um Motivo da Devolução, previamente cadastrado no sistema. Alguns motivos permitem uma nova tentativa de compensação; outros bloqueiam definitivamente o cheque.
- Cancelado: Esta situação é atribuída automaticamente quando ocorre a exclusão de um lançamento financeiro vinculado a um pagamento realizado por cheque. Ao cancelar o lançamento, o cheque emitido tem sua situação alterada para “Cancelado”, sinalizando que não está mais em circulação nem vinculado a nenhuma movimentação ativa.
2.1 Executar (“Fazer”)
O primeiro passo consiste em selecionar a operação. As operações de execução permitem registrar ações sobre cheques previamente lançados no sistema, conforme a movimentação financeira ocorrida. 
Ao clicar no botão ‘Próximo’, o sistema avançará para a etapa de seleção de cheques, onde serão exibidos os filtros específicos conforme a operação escolhida.
Os filtros apresentados variam conforme o tipo de operação, respeitando as particularidades de cada processo e garantindo a integridade das informações envolvidas na movimentação dos cheques.
O terceiro e último passo, registra dados da movimentação conforme a operação realizada.
[conteúdo visual omitido — ver página/tarefa original]
2.1.1 Fazer Compensação
Essa operação permite registrar a compensação de um cheque. Ao realizar essa ação, o cheque passará para o status “Compensado”, indicando que o valor foi efetivamente creditado.
Filtros disponíveis:
- Bom para Inicial *
- Bom para Final *
- Conta Bancária *
- Número do Cheque
- Valor do Cheque
- Pessoa
- Incluir Cheques sem "Bom Para" (caixa de seleção)
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os critérios desejados, clique no ícone de funil para aplicar os filtros e exibir os cheques elegíveis para compensação. Com a seleção realizada, será possível avançar para a próxima etapa.
Na etapa final, o sistema permitirá informar:
- A data movimentação, ou seja, em que o cheque foi compensado
- A conta bancária (campo exibido somente para visualização)
- E, opcionalmente, observações complementares sobre a compensação realizada
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.1.2 Fazer Pagamento em Caixa
Essa operação permite registrar o pagamento em caixa de um cheque com situação “Repassado” ou “Devolvido”. Ao realizar essa ação, o cheque passa a ter o status “Quitado em Caixa”, indicando que foi pago diretamente no caixa da empresa, sem passar por compensação bancária.
Filtros disponíveis:
- Bom Para Inicial *
- Bom Para Final *
- Conta Bancária *
- Número do Cheque
- Valor do Cheque
- Pessoa
- Incluir Cheques sem "Bom Para" (caixa de seleção)
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os critérios desejados, clique no ícone de funil para aplicar os filtros e exibir os cheques elegíveis para pagamento em caixa. Com a seleção realizada, será possível avançar para a próxima etapa.
Na etapa final, o sistema permitirá informar:
- A data movimentação, ou seja, em que o cheque foi quitado em caixa 
- A Conta Caixa, que corresponde onde o pagamento foi efetuado
- E, opcionalmente, observações complementares sobre o pagamento
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.1.3 Fazer Devolução
Essa operação permite registrar a devolução de um cheque que esteja com a situação “Repassado”.
Filtros disponíveis:
- Bom para Inicial *
- Bom para Final *
- Conta Bancária *
- Número do Cheque
- Valor do Cheque
- Pessoa
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os critérios desejados, clique no ícone de funil para aplicar os filtros e exibir os cheques elegíveis para devolução. Com a seleção realizada, será possível avançar para a próxima etapa.
Na etapa final, o sistema permitirá informar:
- A data movimentação, ou seja, em que o cheque foi devolvido
- A conta bancária (campo exibido somente para visualização)
- Motivo da devolução
- E, opcionalmente, observações complementares sobre a devolução
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Reversão de Operações ("Desfazer")
O primeiro passo consiste em selecionar a operação. As operações de desfazer permitem registrar ações sobre cheques previamente lançados no sistema, conforme a movimentação financeira ocorrida. 
Ao clicar no botão ‘Próximo’, o sistema avançará para a etapa de seleção de cheques, onde serão exibidos os filtros específicos conforme a operação escolhida.
Os filtros apresentados variam conforme o tipo de operação, respeitando as particularidades de cada processo e garantindo a integridade das informações envolvidas na movimentação dos cheques.
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 Desfazer Compensação
Essa operação permite desfazer a compensação de um cheque com status “Compensado”, retornando-o para a situação anterior.
Filtros disponíveis:
- Compensação Inicial *
- Compensação Final *
- Conta Bancária *
- Número do Cheque
- Valor do Cheque
- Pessoa
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após aplicar os filtros, selecione o cheque desejado e avance para a próxima etapa.
Na etapa final, o sistema permitirá informar:
- A conta bancária (campo exibido somente para visualização)
- E, se necessário, observações complementares sobre a operação
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Desfazer Pagamento em Caixa
Essa operação permite desfazer o pagamento em caixa de um cheque que esteja com status “Quitado em Caixa”, retornando-o para a situação anterior.
Filtros disponíveis:
- Data Pagamento Inicial *
- Data Pagamento Final *
- Conta Caixa *
- Número do Cheque
- Valor do Cheque
- Pessoa
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após aplicar os filtros, selecione o cheque e prossiga para a reversão.
Na etapa final, o sistema permitirá informar:
- A conta bancária do pagamento (campo exibido somente para visualização)
- E, se necessário, observações complementares sobre a operação
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Desfazer Devolução
Essa operação permite desfazer a devolução de um cheque com status “Devolvido”, retornando-o para a situação “Repassado”.
Filtros disponíveis:
- Devolução Inicial *
- Devolução Final *
- Conta Bancária *
- Número do Cheque
- Valor do Cheque
- Pessoa
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após aplicar os filtros, selecione o cheque a ser revertido e avance para a etapa de confirmação.
Na etapa final, o sistema permitirá informar:
- Conta bancária anteriormente utilizada no depósito (somente visualização)
- E, se necessário, observações complementares sobre a operação
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
---
3.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2506
23/06/2025
Autor: Edlaine 
