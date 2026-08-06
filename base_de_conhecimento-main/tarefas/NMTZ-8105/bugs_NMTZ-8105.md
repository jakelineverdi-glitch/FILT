---
chave: NMTZ-8105
---

# Bugs encontrados — NMTZ-8105

> Registre aqui, em ordem cronológica, os bugs/achados encontrados durante
> a validação desta tarefa. Um `## Bug NN - título` por achado (o índice em
> TAREFAS.md conta esses cabeçalhos), no formato:
>
> ```
> ## Bug 01 - título do bug
>
> **Data encontrada:** AAAA-MM-DD
> **Estágio:** Homologação AT / Homologação Master / Produção
> **O que vai ser feito:** ação/decisão tomada
>
> Descrição do que foi encontrado, passos para reproduzir, e se está
> dentro ou fora do escopo desta tarefa.
>
> ### Observações
> - AAAA-MM-DD (Estágio: ...): reincidência ou atualização — o que mudou.
> ```
>
> Se o mesmo bug voltar a ocorrer (em outro estágio, ou depois de já ter
> sido tratado), não crie um `## Bug` novo — adicione uma linha em
> "Observações" do bug original, com data e estágio.

## Observação (não é bug)

Esta tarefa foi encerrada **sem correção de código**. O comentário e a
revisão de código (`customfield_10051`, ver `jira.md`) confirmam que o
cenário relatado foi reproduzido em ambiente de testes e o comportamento
já está funcionando como esperado — nenhuma ação de código foi necessária.

Os casos de teste em `casos_teste.md` servem como roteiro de
validação/regressão dos critérios de aceite, não como teste de uma
correção.
