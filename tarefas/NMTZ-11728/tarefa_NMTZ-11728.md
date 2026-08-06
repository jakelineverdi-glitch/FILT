---
chave: NMTZ-11728
tipo: Bug
area: fiscal
status: EM_ANDAMENTO
extraido_em: 2026-08-06
---

# NMTZ-11728 — Snapshot do Jira

> Gerado por `scripts/criar_pasta_tarefa.py` a partir do `jira_adapter`.
> Isto é um retrato do momento da extração — para o estado atual da
> tarefa, consulte o Jira diretamente. Rode com `--atualizar-jira` para
> regravar este arquivo com um snapshot mais recente.

## summary

FISCAL - Corrigir montagem do indicador de movimentação do registro C170 do SPED FISCAL 

## description

1 - Rotina(s)
1.1 - SPED Fiscal
- Caminho: ERP>>Processos>>Arquivos Digitais>> SPED Fiscal
- Regra de negócio: Esta rotina existe para que o usuário fiscal/contábil possa gerar o arquivo digital da EFD ICMS/IPI (SPED Fiscal), assim atendendo à obrigação acessória de entrega mensal do arquivo às autoridades fiscais.
- Pré-requisitos: Para utilizar esta rotina, é necessário: 
- Notas fiscais de entrada e/ou saída lançadas dentro do período de apuração selecionado;
- Naturezas de Operação cadastradas e vinculadas a um Tipo de Natureza de Operação;
- Como usar: Não se aplica. 
2 - História de usuário 
2.1 - Indicador de movimento (IND_MOV) do registro C170 é gravado com valor invertido 
- Descrição: Quando o usuário gera o arquivo SPED Fiscal (EFD ICMS/IPI) de um período de apuração, o campo IND_MOV do registro C170 é gravado com o valor invertido em relação ao definido no Guia Prático da EFD ICMS/IPI. O leiaute oficial define IND_MOV = 0 para "item com movimentação física de estoque" e IND_MOV = 1 para "item sem movimentação física de estoque". O sistema faz o oposto: grava 1 quando o item tem movimentação física e 0 quando não tem.
- Simulação: 
- No menu Nimitz » Processos » Arquivos Digitais » SPED Fiscal, gerar o arquivo de um período que contenha uma nota fiscal de venda ou compra de mercadoria comum (Natureza de Operação cujo Tipo de Natureza de Operação está vinculado, em Tipo de Movimentação de Estoque, a um Tipo de Saldo de Estoque = "FÍSICO");
- Abrir o arquivo TXT gerado e localizar a linha do registro C170 referente ao item dessa nota;
- Conferir o 9º campo do registro (IND_MOV): ele está gravado como "1", quando o correto seria "0", pois se trata de item com movimentação física de estoque;
- Evidências: 
- Trecho da query responsável pelo cálculo do campo, em sped/src/main/resources/nativeQuery/fiscal/blocoC/getRegistroC170.sql (linhas 9-15):
- IF(EXISTS(SELECT ID_TIPO_NATUREZA_OPERACAO
          FROM VIASOFT.TIPO_MOVIMENTACAO_ESTOQUE TME
                   INNER JOIN VIASOFT.TIPO_SALDO_ESTOQUE TSE ON
               TME.ID_TIPO_SALDO_ESTOQUE = TSE.ID_TIPO_SALDO_ESTOQUE AND
               TSE.DESCRICAO = 'FÍSICO'
          WHERE TNO.ID_TIPO_NATUREZA_OPERACAO = TME.ID_TIPO_NATUREZA_OPERACAO), 1,
   0)                                                      AS movimentacaoFisicaItemProduto,
- A condição EXISTS(...) é verdadeira quando o Tipo de Natureza de Operação da nota está vinculado a um Tipo de Saldo de Estoque "FÍSICO" (ou seja, há movimentação física); nesse caso a query devolve 1. Quando não existe esse vínculo (não há movimentação física), devolve 0. Essa é a semântica invertida frente ao IND_MOV oficial do SPED.
3 - Requisitos 
3.1 - Corrigir a atribuição do indicador de movimento (IND_MOV) no registro C170
- Descrição: Neste requisito deve ser corrigido o cálculo do campo IND_MOV do registro C170, invertendo os valores retornados pela condição de existência de vínculo entre o Tipo de Natureza de Operação e o Tipo de Saldo de Estoque "FÍSICO", de forma que o valor gravado siga a semântica oficial do leiaute EFD ICMS/IPI.
- Funcionalidades:
- Quando existir vínculo do Tipo de Natureza de Operação da nota com Tipo de Saldo de Estoque = "FÍSICO" (há movimentação física de estoque), o campo IND_MOV deve ser gravado como 0;
- Quando não existir esse vínculo (não há movimentação física de estoque), o campo IND_MOV deve ser gravado como 1;
- Dependência: Nenhuma.
Corrigir a atribuição do indicador de movimento (IND_MOV) no registro C170
- Ao gerar o SPED Fiscal de um item cuja Natureza de Operação está vinculada a Tipo de Saldo de Estoque "FÍSICO", o registro C170 deve conter IND_MOV = 0;
- Ao gerar o SPED Fiscal de um item cuja Natureza de Operação não está vinculada a Tipo de Saldo de Estoque "FÍSICO", o registro C170 deve conter IND_MOV = 1;
- A alteração não deve impactar os demais campos do registro C170 já existentes;

## customfield_10059

Valor de IND_MOV invertido de 1 para 0;

## customfield_10049

Verificar a geração do registro C170;

## customfield_10050

Cenário 1 – Gerar SPED Fiscal com item cuja Natureza de Operação está vinculada a Tipo de Saldo de Estoque "FÍSICO"
- Dado que o usuário acessa o menu ERP » Processos » Arquivos Digitais » SPED Fiscal
- E existe uma nota fiscal de entrada ou saída lançada no período de apuração selecionado
- E a Natureza de Operação da nota está vinculada a um Tipo de Saldo de Estoque "FÍSICO"
- Quando o usuário gera o arquivo SPED Fiscal (EFD ICMS/IPI) para o período
- Então o registro C170 referente ao item dessa nota é gerado no arquivo
- E o campo IND_MOV do registro C170 é gravado com o valor 0
Resultado Esperado:
O arquivo SPED Fiscal gerado contém o registro C170 do item com IND_MOV = 0 quando a Natureza de Operação está vinculada a Tipo de Saldo de Estoque "FÍSICO".
Cenário 2 – Gerar SPED Fiscal com item cuja Natureza de Operação NÃO está vinculada a Tipo de Saldo de Estoque "FÍSICO"
- Dado que o usuário acessa o menu ERP » Processos » Arquivos Digitais » SPED Fiscal
- E existe uma nota fiscal de entrada ou saída lançada no período de apuração selecionado
- E a Natureza de Operação da nota NÃO está vinculada a um Tipo de Saldo de Estoque "FÍSICO"
- Quando o usuário gera o arquivo SPED Fiscal (EFD ICMS/IPI) para o período
- Então o registro C170 referente ao item dessa nota é gerado no arquivo
- E o campo IND_MOV do registro C170 é gravado com o valor 1
Resultado Esperado:
O arquivo SPED Fiscal gerado contém o registro C170 do item com IND_MOV = 1 quando a Natureza de Operação não está vinculada a Tipo de Saldo de Estoque "FÍSICO".
Cenário 3 – Garantir que demais campos do registro C170 não sejam impactados pela correção do IND_MOV
- Dado que o usuário acessa o menu ERP » Processos » Arquivos Digitais » SPED Fiscal
- E existe uma nota fiscal de entrada ou saída lançada no período de apuração selecionado
- Quando o usuário gera o arquivo SPED Fiscal (EFD ICMS/IPI) para o período
- Então o registro C170 referente ao item dessa nota é gerado no arquivo
- E todos os demais campos do registro C170 permanecem com os valores corretos e não são alterados pela correção do campo IND_MOV
Resultado Esperado:
Os demais campos do registro C170 no arquivo SPED Fiscal permanecem corretos e inalterados após a correção do campo IND_MOV.

## customfield_10051

Basta altera a consulta no microserviço “sped” que já há algum tempo vem trazendo o C170 com o valor invertido.
Estimativa: 1h

## customfield_10082

✅ Aprovado — Revisão de Código | NMTZ-11728 | PRs: #929
O ajuste inverte corretamente a lógica do campo IND_MOV no registro C170 conforme especificação do SPED Fiscal, sem impactos colaterais visíveis.
---
Requisitos e regras de negócio
- Corrigir a atribuição do indicador de movimento (IND_MOV) no registro C170: ✅ Atendido
- → getRegistroC170.sql: invertida a lógica do IF para gravar 0 quando há movimentação física e 1 quando não há, conforme especificação oficial
