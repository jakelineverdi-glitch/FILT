# Evidência — Caso de Teste 02 (NMTZ-11728)

Gravar IND_MOV = 1 no registro C170 para item sem movimentação física de estoque.

Banco: `CLIENTE_101161`.

Consulta reaproveitável: [natureza-operacao-vinculo-fisico](../../../knowledge/investigacao/banco_dados/consultas_sql/natureza-operacao-vinculo-fisico.md)

Arquivo SPED gerado (pós-correção, com movimento) usado para conferir os valores de IND_MOV
citados abaixo: [evidencia_caso_01_caso_02_bug_01_NMTZ-11728_sped_com_movimento_pos_correcao.txt](evidencia_caso_01_caso_02_bug_01_NMTZ-11728_sped_com_movimento_pos_correcao.txt)

## Query executada

```sql
SELECT NF.NUMERO_DOCUMENTO, NF.DATA_EMISSAO, NF.ENTRADA_SAIDA, NAOF.ID_NATUREZA_OPERACAO,
       NO.DESCRICAO AS DESC_NATUREZA, NO.ID_TIPO_NATUREZA_OPERACAO,
       TNO.DESCRICAO AS DESC_TIPO_NATUREZA,
       EXISTS(
         SELECT 1 FROM VIASOFT.TIPO_MOVIMENTACAO_ESTOQUE TME
         INNER JOIN VIASOFT.TIPO_SALDO_ESTOQUE TSE ON TME.ID_TIPO_SALDO_ESTOQUE = TSE.ID_TIPO_SALDO_ESTOQUE AND TSE.DESCRICAO = 'FÍSICO'
         WHERE TNO.ID_TIPO_NATUREZA_OPERACAO = TME.ID_TIPO_NATUREZA_OPERACAO
       ) AS TEM_VINCULO_FISICO
FROM NOTA_FISCAL NF
JOIN NATUREZA_OPERACAO_FILIAL NAOF ON NAOF.ID_NATUREZA_OPERACAO_FILIAL = NF.ID_NATUREZA_OPERACAO_FILIAL
JOIN NATUREZA_OPERACAO NO ON NO.ID_NATUREZA_OPERACAO = NAOF.ID_NATUREZA_OPERACAO
JOIN VIASOFT.TIPO_NATUREZA_OPERACAO TNO ON TNO.ID_TIPO_NATUREZA_OPERACAO = NO.ID_TIPO_NATUREZA_OPERACAO
WHERE NF.NUMERO_DOCUMENTO IN (87278,176309)
  AND NF.DATA_EMISSAO BETWEEN '2026-04-01' AND '2026-05-31';
```

## Resultado

| NUM_DOC | Natureza de Operação | Tipo de Natureza | Vínculo FÍSICO |
|---|---|---|---|
| 87278 | Compra de Material de Uso e Consumo | Não Movimenta Estoque - Entrada | 0 |
| 176309 | Compra de Combustível | Não Movimenta Estoque - Entrada | 0 |

Todas essas notas aparecem no arquivo SPED gerado (pós-correção) com IND_MOV = 1 no registro
C170 — confirma o Caso de Teste 02.

## Comparação antes x depois da correção

[evidencia_caso_01_caso_02_NMTZ-11728_sped_pre_correcao.txt](evidencia_caso_01_caso_02_NMTZ-11728_sped_pre_correcao.txt) — mesma empresa/período, gerado numa versão
anterior à implementação. Nele, as mesmas notas listadas acima aparecem com IND_MOV = 0
(invertido), confirmando que a correção alterou exatamente o comportamento esperado.
