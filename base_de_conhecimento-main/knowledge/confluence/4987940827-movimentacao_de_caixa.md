---
confluence_page_id: 4987940827
confluence_versao: 2
titulo: "Movimentação de Caixa"
status: ativa
sincronizado_em: 2026-08-05T13:28:54
---

# Movimentação de Caixa

Objetivo
A rotina Movimentação de Caixa permite ao usuário realizar operações de entrada e saída de valores no caixa do PDV, de forma controlada e registrada.
As duas principais funcionalidades são:
- Suprimento: registrar a entrada de valores no caixa, normalmente utilizada para abastecer o caixa no início ou durante o expediente.
- Sangria: registrar a retirada de valores do caixa, geralmente para reduzir o montante em espécie e minimizar riscos de segurança.
Essa rotina garante maior controle financeiro, registrando todas as movimentações com informações sobre contas de origem/destino, valores e descrições detalhadas.
O uso adequado desta funcionalidade contribui para uma gestão segura e organizada do fluxo de caixa.
Acesso
ERP » Processos » PDV » Abrir PDV » Movimentação de caixa
Índice
1.0 Pré-requisitos
Possuir permissão de acesso à rotina Movimentação de Caixa, definida no cadastro do Grupo de Usuários, no caminho: ERP » Cadastros » Usuários » Grupo de Usuários. Nesse local, podem ser configuradas todas as permissões de acesso de acordo com o grupo ao qual o usuário pertence.
O PDV e os caixas devem estar previamente configurados em:
ERP » Cadastros » PDV » Caixas e Operadores.
2.0 Utilização da Rotina
Ao acessar a tela Movimentação de Caixa, o usuário encontrará duas abas: Suprimento e Sangria.
Cada aba possui campos específicos, mas a lógica de preenchimento é similar: selecionar contas, informar valores e registrar a descrição da movimentação.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Aba Suprimento
O Suprimento é utilizado para registrar entradas de valores no caixa.
Exemplo: no início do expediente, o gerente coloca R$ 200,00 no caixa para troco.
[conteúdo visual omitido — ver página/tarefa original]
Campos e botões:
- Conta origem: selecione a conta contábil financeiro de onde o valor virá (ex.: conta do cofre da loja).
- Conta destino: selecione a conta caixa que receberá o valor (ex.: “1 - Caixa Geral”).
- Valor da transferência: informe o valor que está sendo colocado no caixa.
- Descrição: campo obrigatório com no mínimo 10 caracteres para detalhar a razão do suprimento (ex.: “Abertura de caixa” ou “Troco adicional”).
Botões:
- Incluir (atalho: Shift + Enter): Registra o suprimento no sistema.
- Cancelar (atalho: Shift + espaço): Cancela a operação antes de ser concluída.
Importante: as contas de origem e destino não podem ser iguais. Caso o usuário selecione a mesma conta para ambos os campos, o sistema exibirá a seguinte mensagem de alerta:
“A origem e o destino da movimentação de caixa não podem ser iguais. Por favor, verifique os dados informados.”
[conteúdo visual omitido — ver página/tarefa original]
2.2 Aba Sangria
A Sangria é utilizada para registrar saídas de valores do caixa.
Exemplo: durante o expediente, o caixa já possui muito dinheiro em espécie e o operador retira R$ 500,00 para guardar no cofre.
[conteúdo visual omitido — ver página/tarefa original]
Campos e botões:
- Conta origem: selecione a conta caixa de onde o valor será retirado (ex.: “1 - Caixa Geral”).
- Conta destino: selecione a conta financeira para onde o valor será transferido (ex.: “Cofre”).
- Valor da transferência: informe o valor retirado do caixa.
- Descrição: campo obrigatório com no mínimo 10 caracteres para registrar a justificativa (ex.: “Retirada de segurança” ou “Encerramento parcial”).
Botões:
- Incluir (atalho: Shift + Enter): Registra a sangria no sistema.
- Cancelar (atalho: Shift + espaço): Cancela a operação antes de ser concluída.
Importante: as contas de origem e destino não podem ser iguais. Caso o usuário selecione a mesma conta para ambos os campos, o sistema exibirá a seguinte mensagem de alerta:
“A origem e o destino da movimentação de caixa não podem ser iguais. Por favor, verifique os dados informados.”
[conteúdo visual omitido — ver página/tarefa original]
- Após concluir o processo de Sangria, o sistema emitirá automaticamente um comprovante impresso, que servirá para registro e controle do caixa pelo operador no momento do fechamento.
[conteúdo visual omitido — ver página/tarefa original]
💡 Dicas Importantes:
- Sempre registre uma descrição clara para cada operação; isso facilita conferências futuras.
- Mantenha o caixa com valores moderados para evitar riscos de segurança.
- Use o suprimento para abastecer o caixa de forma controlada, e a sangria para retirar excedentes ou valores para depósito.
3.0 Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
2508
14/08/2025
Lucas Keoma Pasquali
