---
chave: NMTZ-11728
---

# Bugs encontrados — NMTZ-11728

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

## Bug 01 - Indicador de Movimento "Sem movimento" não suprime os registros de dados dos blocos

**Data encontrada:** 2026-08-06
**Estágio:** Homologação AT
**O que vai ser feito:** fora do escopo desta tarefa — tratado em outra tarefa (confirmado com o analista)

Ao gerar o SPED Fiscal (ERP » Processos » Arquivos Digitais » SPED Fiscal) com o parâmetro
"Indicador de Movimento" = 1 - Sem movimento, o sistema grava corretamente `1` nos indicadores
de movimento dos blocos (`0001`, `C001`, `1001`, `9001`), mas continua gerando dentro desses
blocos todos os registros de notas fiscais do período (C100, C170, C190), com os mesmos dados
e as mesmas contagens no Bloco 9 (`9900`) de um arquivo gerado como "Com movimento".

Comparação feita entre dois arquivos gerados para a mesma empresa/período
(19599290000160, 05/2026): a única diferença entre a versão "Com movimento" e a versão "Sem
movimento" são os 4 campos de indicador citados acima — nenhum registro C100/C170/C190 foi
suprimido.

Segundo o leiaute da EFD ICMS/IPI, quando o indicador de movimento de um bloco é `1` (sem
dados), não deveria haver nenhum registro de dados dentro dele.

**Fora do escopo desta tarefa** (NMTZ-11728 trata só da inversão do campo IND_MOV do registro
C170). Verificado internamente com o analista, que confirmou que será tratado em outra tarefa.

**Evidência:** [evidencias_NMTZ-11728/evidencia_bug_01_NMTZ-11728.md](evidencias_NMTZ-11728/evidencia_bug_01_NMTZ-11728.md)
