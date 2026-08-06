---
confluence_page_id: 4987935781
confluence_versao: 2
titulo: "Financeiro » Cheque Emitido"
status: ativa
sincronizado_em: 2026-08-05T13:27:45
---

# Financeiro » Cheque Emitido

Objetivo
A rotina de “Cheque Emitido” visa permitir o acompanhamento e o gerenciamento de todos os cheques emitidos pela empresa, oferecendo uma visão detalhada de sua destinação, situação atual e dados financeiros associados. A única alteração permitida nesta tela é a edição da data do cheque pré-datado — os demais campos são exclusivamente de consulta.
Acesso
Processos » Financeiro » Cheque Emitido
Índice
 
1.0 Pré-requisitos
Para utilizar a rotina de cheque emitido eficientemente, algumas configurações prévias são obrigatórias:
- Cadastro » Financeiro » Conta Bancária / Caixa: Para a emissão de cheques, é necessário que a conta do banco emissor esteja previamente cadastrada e com a opção 'Emite Cheque' selecionada no cadastro.
- Cadastro » Contábil» Plano de Contas: Para a emissão de cheques, é necessário existir uma conta contábil do tipo 'Cheque', com a opção 'Utiliza no Financeiro' marcada e o tipo de acerto financeiro definido como 'Cheques Emitidos'.
2.0 Cheque emitido
2.1 Visualização de Situação
Ao acessar a rotina, serão exibidos os cheques emitidos pela empresa, com a possibilidade de reorganização conforme os campos do cabeçalho. São eles: 
- Situação: Indica o status atual do cheque. As classificações possíveis são:
- Pendente: Atribuída automaticamente ao cheque registrado manualmente por meio de um lançamento financeiro.
- Repassado: Quando um cheque é utilizado em um Acerto a Pagar, ele assume a situação de "Repassado" até ser enviado ao banco e, posteriormente, compensado.
- Compensado:  Após o pagamento do cheque pelo banco, ele é considerado "Compensado". O usuário deve informar a data da compensação, e o sistema realizará a baixa do valor na conta bancária correspondente.
- Quitado em Caixa: Utilizada quando o cheque emitido é trocado por dinheiro diretamente, sem depósito em conta bancária. Exemplo: um fornecedor devolve o cheque e o troca por dinheiro em espécie.
- Devolvido: Caso o cheque não tenha saldo suficiente no momento da compensação pelo banco, sua situação será alterada para "Devolvido". Cheques devolvidos devem ser vinculados a um Motivo da Devolução, previamente cadastrado no sistema. Alguns motivos permitem uma nova tentativa de compensação; outros bloqueiam definitivamente o cheque.
- Cancelado: Esta situação é atribuída automaticamente quando ocorre a exclusão de um lançamento financeiro vinculado a um pagamento realizado por cheque. Ao cancelar o lançamento, o cheque emitido tem sua situação alterada para Cancelado, sinalizando que não está mais em circulação nem vinculado a nenhuma movimentação ativa.
- Conta Bancária: Exibe a conta bancária emissora do cheque.
- Cheque: Informa o número do cheque emitido.
- Pessoa: Identifica a pessoa ou empresa para quem o cheque foi pago ou repassado.
- Bom Para: Indica a data pré-determinada para o desconto do cheque (para casos de cheques pré-datados).
- Valor: Apresenta o valor total do cheque emitido.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Filtros do Relatório
Ao clicar sobre o ícone de funil, o sistema exibirá uma barra lateral à direita da tela com as opções de filtros disponíveis para o relatório. Esses filtros permitem refinar a visualização dos cheques emitidos com base nos seguintes critérios:
- Situação: Permite filtrar os cheques pelas seguintes classificações: Cancelado, Compensado, Devolvido, Pendente, Quitado em Caixa e Repassado.
- Número do Cheque: Filtra pelo número específico do cheque emitido.
- Conta Bancária: Refere-se à conta bancária emissora do cheque.
- Pessoa: Filtra pelo beneficiário do cheque.
- Data de Emissão: Permite selecionar um período entre data inicial e final da  emissão do cheque.
- Bom Para: Permite selecionar um período entre data inicial e final da data pré-determinada para desconto do cheque.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Detalhamento do cheque emitido
Ao clicar sobre a linha do cheque emitido, o sistema abrirá a tela com detalhes sobre o cheque selecionado. Esta tela apresenta as informações do cheque emitido e seu respectivo histórico.
2.3.1 Cheque emitido
- Histórico: Exibe informações sobre o pagamento vinculado ao cheque.
- Conta Contábil: Indica a conta contábil à qual o pagamento do cheque está vinculado.
- Centro de Resultado: Informa o centro de resultado associado ao pagamento.
- Data de Emissão: Mostra a data em que o cheque foi emitido.
[conteúdo visual omitido — ver página/tarefa original]
2.3.2 Histórico
Este campo exibe o histórico de movimentações do cheque emitido, com os seguintes dados:
- Data e hora do lançamento
- Data do movimento
- Conta bancária ou caixa vinculada
- Cliente relacionado
- Valor do cheque
- Usuário responsável pelo lançamento
- Observações registradas na movimentação, como, por exemplo, a duplicata à qual o cheque está vinculado
[conteúdo visual omitido — ver página/tarefa original]
2.4 Regras para situações dos cheques emitidos
A mudança de situação dos cheques emitidos obedece a regras específicas no sistema. Veja abaixo as transições permitidas:
- Apenas cheques com situação Pendente podem ser alterados para Repassado.
- Apenas cheques com situação Repassado podem ser alterados para:
- Quitado em Caixa
- Devolvido
- Compensado
- Apenas cheques com situação Devolvido podem ser alterados para:
- Compensado
- Quitado em Caixa
Situações diferentes das listadas não são permitidas, a fim de garantir a integridade do fluxo financeiro e o correto controle dos cheques emitidos.
Para entender o significado de cada situação, consulte o item 2.1 deste manual.
As alterações de situação dos cheques são realizadas na rotina Manutenção Cheque Emitido: Processos» Financeiro» Manutenção de Cheque Emitido
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
Maio de 2023
31/05/2021
Autor: Eduarda
2506
18/06/2025
Revisor: Edlaine Jovita
 
