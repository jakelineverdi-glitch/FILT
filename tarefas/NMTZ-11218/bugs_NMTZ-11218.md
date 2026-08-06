---
chave: NMTZ-11218
---

# Bugs encontrados — NMTZ-11218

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

## Bug 01 - Cadastro da Natureza de Operação não grava todos os campos do card Sped Reinf

**Data encontrada:** 2026-08-06
**Estágio:** Homologação AT
**O que vai ser feito:** Reportar a Marlon Fernando Garcia com o achado concreto (ele não conseguiu reproduzir em dev/homologação/produção — ver comentário do Jira de 2026-08-06); aguardar retorno.

Consulta direta ao banco de homologação AT desta tarefa (`CLIENTE_101841`, tabelas
`NATUREZA_OPERACAO` + `CONFIGURACAO_NATUREZA_OPERACAO_LANCAMENTO_FINANCEIRO`, ver
[consulta reaproveitável](../../knowledge/investigacao/banco_dados/consultas_sql/configuracao-reinf-natureza-operacao.md))
confirma que a natureza de operação **"REINF"** (`ID_NATUREZA_OPERACAO=138`,
`TIPO_DOCUMENTO='LANCAMENTO_FINANCEIRO'`) tem registro na tabela de configuração
específica, mas só o campo `FATO_GERADOR` está preenchido (`'PAGAMENTO'`). Os
campos `ID_NATUREZA_RENDIMENTOS` (Natureza de Rendimento Sped Reinf),
`TIPO_ISENCAO` (Tipo de Isenção) e `ID_CODIGO_RECEITA_FEDERAL_IRRF` estão todos
`NULL` — ou seja, parte do card Sped Reinf do cadastro da Natureza de Operação
não está sendo persistida neste ambiente.

Relacionado ao "problema 1" já relatado por Jakeline no comentário da NMTZ-11218
em 2026-08-04 ("Verificar na tela de cadastro da natureza da operação o motivo
de não estar gravando no banco as informações do card Sped Reinf"). Em
2026-08-06 Marlon respondeu que não conseguiu reproduzir em dev, homologação e
produção, e pediu passo a passo exato. Este achado é evidência concreta de que
o problema existe pelo menos neste ambiente (Homologação AT, `CLIENTE_101841`),
mesmo que parcial (só alguns campos ficam nulos, não o registro inteiro).

Dentro do escopo desta tarefa (card R-4010/Natureza de Rendimento Sped Reinf é
requisito 3.2 da NMTZ-11218).

### Observações
