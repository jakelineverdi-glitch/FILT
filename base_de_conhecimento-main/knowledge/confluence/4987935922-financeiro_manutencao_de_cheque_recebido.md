---
confluence_page_id: 4987935922
confluence_versao: 6
titulo: "Financeiro » Manutenção de Cheque Recebido"
status: ativa
sincronizado_em: 2026-08-05T13:27:46
---

# Financeiro » Manutenção de Cheque Recebido

Objetivo
A rotina Manutenção de Cheque Recebido visa permitir que os usuários realizem as alterações necessárias nos cheques recebidos pela empresa, garantindo a integridade do fluxo de caixa e assegurando a rastreabilidade e conformidade das movimentações financeiras.
Por meio desta rotina, é possível registrar e atualizar os diversos eventos que um cheque pode sofrer após o seu lançamento inicial, tais como: depósito em conta, compensação bancária, recebimento em caixa, devolução e transferência para outros destinos. Essas atualizações são essenciais para o sistema refletir corretamente a situação atual de cada cheque, mantendo o controle financeiro, evitando inconsistências contábeis e facilitando a conciliação bancária e auditoria financeira.
Essa rotina também contribui para o correto acompanhamento do ciclo de vida do cheque, desde o seu recebimento até sua baixa final, permitindo decisões mais seguras no controle de recebíveis.
Acesso
Financeiro » Manutenção de Cheque Recebido
Índice
1.0 Pré-requisitos
Para utilizar a rotina de Manutenção de Cheque Recebido eficientemente, é necessário existirem lançamentos financeiros prévios vinculados a cheques recebidos. Esses lançamentos podem ocorrer, por exemplo, por meio do recebimento de valores associados a pedidos de venda, notas fiscais ou lançamentos financeiros avulsos.
A ausência desses vínculos impede a manutenção, uma vez que o sistema precisa identificar o cheque previamente registrado para permitir qualquer tipo de atualização ou movimentação subsequente.
2.0 Manutenção de Cheques Recebidos
Ao acessar a rotina, o sistema apresenta as funcionalidades disponíveis organizadas em três etapas principais: Operação, Seleção de Cheques e Dados. Esse fluxo permite que o usuário execute ou reverta operações relacionadas ao ciclo de vida dos cheques recebidos.
2.0.1 Ações Disponíveis
As ações disponíveis são divididas em duas categorias:
- Fazer: permite registrar as seguintes operações sobre o cheque selecionado:
- Depósito
- Compensação
- Recebimento em caixa
- Devolução
- Transferência
- Desfazer: possibilita reverter operações anteriormente realizadas, desde que respeitadas as regras do sistema. As operações que podem ser desfeitas são:
- Depósito
- Compensação
- Recebimento em caixa
- Devolução
Esse processo garante o controle e a rastreabilidade das movimentações, evitando inconsistências e permitindo a correção de lançamentos, quando necessário.
2.0.2 Regras para Alteração de Cheques Recebidos
Os cheques podem ser alterados, conforme regras específicas no sistema. Veja abaixo as transições permitidas:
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
2.0.3 Situação de Cheques Recebidos
A Situação: Indica o status atual do cheque. As classificações possíveis são:
- Cancelado: Essa situação é atribuída automaticamente quando ocorre a exclusão do lançamento financeiro relacionado ao recebimento do cheque. Assim, o cheque é desconsiderado do controle financeiro e marcado como "Cancelado", indicando que não está mais em circulação.
- Depositado: Indica que o cheque foi enviado para depósito em conta bancária. Nessa situação, o valor ainda não é somado ao saldo da conta, pois existe a possibilidade de o cheque não ser compensado pela instituição bancária.
- Compensado: Quando o banco confirma a existência de saldo e realiza o crédito do valor na conta bancária, o cheque passa para a situação "Compensado", indicando a finalização do processo de recebimento.
- Devolvido: Atribuída quando o cheque depositado não possui saldo suficiente na conta do emitente. Cheques devolvidos devem estar vinculados a um "Motivo da Devolução", previamente cadastrado no sistema. Alguns motivos permitem nova tentativa de compensação; outros bloqueiam definitivamente o cheque.
- Pendente: Atribuída automaticamente aos cheques registrados por meio do Acerto de Duplicatas, Acerto de Notas Fiscais de Saída ou por lançamento manual. Indica que o cheque está registrado, mas ainda não foi encaminhado para depósito, compensação ou qualquer outra movimentação.
- Baixado: Esta situação ocorre quando o cheque recebido é utilizado para quitar um título a pagar, como uma duplicata ou nota de entrada. Ao ser utilizado dessa forma, o cheque não fica mais disponível para movimentações futuras.
- Recebido Caixa: Aplicado quando o cheque é trocado por dinheiro em espécie, sem haver depósito em conta bancária. Exemplo: o cliente retira um cheque e paga o valor correspondente diretamente no caixa da empresa em espécie.
2.1 Executar (“Fazer”)
O primeiro passo consiste em selecionar a operação. As operações de execução permitem registrar ações sobre cheques previamente lançados no sistema, conforme a movimentação financeira ocorrida. 
Ao clicar no botão ‘Próximo’, o sistema avançará para a etapa de seleção de cheques, onde serão exibidos os filtros específicos conforme a operação escolhida.
Os filtros apresentados variam conforme o tipo de operação, respeitando as particularidades de cada processo e garantindo a integridade das informações envolvidas na movimentação dos cheques.
O terceiro e último passo, registra dados da movimentação conforme a operação realizada.
[conteúdo visual omitido — ver página/tarefa original]
2.1.1 Fazer Depósito
Essa operação permite registrar o depósito de um cheque que esteja com situação “Pendente” no sistema. Ao realizar essa ação, o cheque passa a ter a situação “Depositado”, indicando que foi encaminhado para processamento bancário.
Filtros disponíveis:
- Bom Para Inicial *
- Bom Para Final *
- Local do Cheque
- Banco do Cheque
- Número do Cheque
- Valor do Cheque
- Pessoa
- Incluir Cheques sem "Bom Para" (caixa de seleção)
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os critérios desejados, clique no ícone de funil para aplicar os filtros e exibir os cheques elegíveis para depósito. Com a seleção realizada, será possível avançar para a próxima etapa.
Na etapa final, o sistema permitirá informar:
- A data da movimentação, ou seja, em que o depósito foi ou será efetuado
- A conta bancária de destino
- E, opcionalmente, observações complementares sobre o depósito realizado
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.1.2 Fazer Compensação
Essa operação permite registrar a compensação de um cheque que esteja com a situação “Depositado”. Ao realizar essa ação, o cheque passará para o status “Compensado”, indicando que o valor foi efetivamente creditado.
Filtros disponíveis:
- Data de Depósito Inicial *
- Data de Depósito Final *
- Conta Bancária *
- Banco do Cheque
- Número do Cheque
- Valor do Cheque
- Pessoa
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os critérios desejados, clique no ícone de funil para aplicar os filtros e exibir os cheques elegíveis para compensação. Somente cheques com data de depósito igual ou anterior à data atual são listados para compensação. Caso um cheque tenha sido registrado com uma data de depósito futura (pós-datado), ele permanecerá oculto até que a data programada seja atingida. Com a seleção realizada, será possível avançar para a próxima etapa.
Na etapa final, o sistema permitirá informar:
- A data Movimentação, ou seja, em que o cheque foi compensado
- A conta bancária de destino, previamente informada no depósito (campo exibido somente para visualização)
- E, opcionalmente, observações complementares sobre a compensação realizada
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.1.3 Fazer Recebimento em Caixa
Essa operação permite registrar o recebimento em caixa de um cheque com situação “Pendente” ou “Devolvido”. Ao realizar essa ação, o cheque passa a ter o status “Recebido em Caixa”, indicando que foi recebido diretamente no caixa da empresa.
Filtros disponíveis:
- Bom Para Inicial *
- Bom Para Final *
- Local do Cheque
- Banco do Cheque
- Número do Cheque
- Valor do Cheque
- Pessoa
- Incluir Cheques sem "Bom Para" (caixa de seleção)
* Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os critérios desejados, clique no ícone de funil para aplicar os filtros e exibir os cheques elegíveis para recebimento em caixa. Com a seleção realizada, será possível avançar para a próxima etapa.
Na etapa final, o sistema permitirá informar:
- A data movimentação, ou seja, em que o cheque foi recebido em caixa 
- Conta Caixa, correspondente ao caixa ou conta bancária onde o recebimento foi efetuado
- E, opcionalmente, observações complementares sobre o recebimento
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.1.4 Fazer Devolução
Essa operação permite registrar a devolução de um cheque que esteja com a situação “Depositado”.
Filtros disponíveis:
- Data de Depósito Inicial *
- Data de Depósito Final *
- Conta Bancária *
- Banco do Cheque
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
- A conta bancária de destino, previamente informada no depósito (campo exibido somente para visualização)
- Motivo da devolução
- E, opcionalmente, observações complementares sobre a devolução
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.1.5 Fazer Transferência
Essa operação permite registrar a transferência de um cheque, com situação “Pendente” ou “Devolvido”, entre diferentes caixas da própria empresa. Essa funcionalidade é útil para reorganizar cheques fisicamente entre unidades, filiais ou setores que possuam caixas independentes.
Filtros disponíveis:
- Bom Para Inicial *
- Bom Para Final *
- Local do Cheque
- Banco do Cheque
- Número do Cheque
- Valor do Cheque
- Pessoa
- Incluir Cheques sem "Bom Para" (caixa de seleção)
*Campos obrigatórios
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os critérios desejados, clique no ícone de funil para aplicar os filtros e exibir os cheques elegíveis para transferência. Com a seleção realizada, será possível avançar para a próxima etapa.
Na etapa final, o sistema permitirá informar:
- A data movimentação, ou seja, em que o cheque foi transferido
- A conta caixa de destino, correspondente ao caixa que passará a custodiar o cheque
- E, opcionalmente, observações complementares sobre a transferência
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Reversão de Operações ("Desfazer")
O primeiro passo consiste em selecionar a operação. As operações de desfazer permitem registrar ações sobre cheques previamente lançados no sistema, conforme a movimentação financeira ocorrida. 
Ao clicar no botão ‘Próximo’, o sistema avançará para a etapa de seleção de cheques, onde serão exibidos os filtros específicos conforme a operação escolhida.
Os filtros apresentados variam conforme o tipo de operação, respeitando as particularidades de cada processo e garantindo a integridade das informações envolvidas na movimentação dos cheques.
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 Desfazer Depósito
Essa operação permite desfazer o depósito de um cheque que esteja com status “Depositado”, retornando-o para a situação anterior.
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
Após aplicar os filtros, selecione o cheque e avance para a etapa de reversão.
Na etapa final, o sistema permitirá informar:
- A Conta Caixa
- E, opcionalmente, observações complementares 
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Desfazer Compensação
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
- A conta bancária da compensação, previamente informada (campo exibido somente para visualização)
- E, se necessário, observações complementares sobre a operação
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Desfazer Recebimento em Caixa
Essa operação permite desfazer o recebimento em caixa de um cheque que esteja com status “Recebido em Caixa”, retornando-o para a situação anterior.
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
- A conta caixa do recebimento, previamente informada (campo exibido somente para visualização)
- E, se necessário, observações complementares sobre a operação
Essas informações são essenciais para garantir o correto controle e rastreabilidade da movimentação financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.2.4 Desfazer Devolução
Essa operação permite desfazer a devolução de um cheque com status “Devolvido”, retornando-o para a situação anterior.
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
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2307
28/07/2023
Autor: Marianne
2506
23/06/2025
Revisor: Edlaine Jovita
2601
17/01/2026
Revisor: Edlaine Jovita
 
