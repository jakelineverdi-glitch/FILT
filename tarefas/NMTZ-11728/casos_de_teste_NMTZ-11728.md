---
chave: NMTZ-11728
---

# Casos de teste — NMTZ-11728

Caso de Teste 01 - Gravar IND_MOV = 0 no registro C170 para item com movimentação física de estoque
```
Dado que existe uma nota fiscal de entrada ou saída lançada no período de apuração selecionado
E a Natureza de Operação da nota está vinculada a um Tipo de Movimentação de Estoque cujo Tipo de Saldo de Estoque é "FÍSICO"
Quando o usuário gerar o arquivo SPED Fiscal (EFD ICMS/IPI) pelo caminho ERP » Processos » Arquivos Digitais » SPED Fiscal para o período
Então o registro C170 referente ao item dessa nota deve ser gerado no arquivo
E o campo IND_MOV (9º campo) do registro C170 deve estar gravado com o valor 0
```

**Evidência:** [evidencias_NMTZ-11728/evidencia_caso_01_NMTZ-11728.md](evidencias_NMTZ-11728/evidencia_caso_01_NMTZ-11728.md)

Caso de Teste 02 - Gravar IND_MOV = 1 no registro C170 para item sem movimentação física de estoque
```
Dado que existe uma nota fiscal de entrada ou saída lançada no período de apuração selecionado
E a Natureza de Operação da nota NÃO está vinculada a um Tipo de Movimentação de Estoque cujo Tipo de Saldo de Estoque é "FÍSICO"
Quando o usuário gerar o arquivo SPED Fiscal (EFD ICMS/IPI) para o período
Então o registro C170 referente ao item dessa nota deve ser gerado no arquivo
E o campo IND_MOV (9º campo) do registro C170 deve estar gravado com o valor 1
```

**Evidência:** [evidencias_NMTZ-11728/evidencia_caso_02_NMTZ-11728.md](evidencias_NMTZ-11728/evidencia_caso_02_NMTZ-11728.md)

Caso de Teste 03 - Manter os demais campos do registro C170 inalterados após a correção do IND_MOV
```
Dado que existe uma nota fiscal de entrada ou saída lançada no período de apuração selecionado
Quando o usuário gerar o arquivo SPED Fiscal (EFD ICMS/IPI) para o período
Então o registro C170 referente ao item dessa nota deve ser gerado no arquivo
E todos os demais campos do registro C170 (exceto IND_MOV) devem permanecer com os mesmos valores gravados antes da correção
```

**Evidência:** [evidencias_NMTZ-11728/evidencia_caso_03_NMTZ-11728.md](evidencias_NMTZ-11728/evidencia_caso_03_NMTZ-11728.md)

Caso de Teste 04 - Gerar SPED Fiscal com notas mistas (com e sem movimentação física) no mesmo período
```
Dado que existe, no mesmo período de apuração, uma nota fiscal cuja Natureza de Operação está vinculada a Tipo de Saldo de Estoque "FÍSICO" e outra nota cuja Natureza de Operação não está vinculada
Quando o usuário gerar o arquivo SPED Fiscal (EFD ICMS/IPI) para o período
Então o registro C170 do item com movimentação física deve conter IND_MOV = 0
E o registro C170 do item sem movimentação física deve conter IND_MOV = 1
```

**Evidência (pendente de confirmação — ainda não executado no AT):** [evidencias_NMTZ-11728/evidencia_caso_04_NMTZ-11728.md](evidencias_NMTZ-11728/evidencia_caso_04_NMTZ-11728.md)
