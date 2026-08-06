# Evidência — Caso de Teste 04 (NMTZ-11728)

Gerar SPED Fiscal com notas mistas (com e sem movimentação física) no mesmo período.

**Status: PENDENTE DE CONFIRMAÇÃO.** Este documento registra só a seleção de dados e o
resultado **esperado**, com base na regra de negócio já validada no banco (mesma lógica dos
Casos 01/02). Ainda não existe o arquivo SPED gerado no AT para este período — falta confirmar
os valores de IND_MOV abaixo contra o arquivo real antes de considerar este caso executado.

Banco: `CLIENTE_101161`. Período: 05/2026 (único período com pelo menos 4 notas de cada tipo).

Consulta reaproveitável: [natureza-operacao-vinculo-fisico](../../../knowledge/investigacao/banco_dados/consultas_sql/natureza-operacao-vinculo-fisico.md)

## Query executada (levantamento por período, sem filtro de documento)

```sql
SELECT NF.NUMERO_DOCUMENTO, NF.DATA_EMISSAO, NF.ENTRADA_SAIDA, NO.DESCRICAO AS DESC_NATUREZA,
       EXISTS(
         SELECT 1 FROM VIASOFT.TIPO_MOVIMENTACAO_ESTOQUE TME
         INNER JOIN VIASOFT.TIPO_SALDO_ESTOQUE TSE ON TME.ID_TIPO_SALDO_ESTOQUE = TSE.ID_TIPO_SALDO_ESTOQUE AND TSE.DESCRICAO = 'FÍSICO'
         WHERE TNO.ID_TIPO_NATUREZA_OPERACAO = TME.ID_TIPO_NATUREZA_OPERACAO
       ) AS TEM_VINCULO_FISICO
FROM NOTA_FISCAL NF
JOIN NATUREZA_OPERACAO_FILIAL NAOF ON NAOF.ID_NATUREZA_OPERACAO_FILIAL = NF.ID_NATUREZA_OPERACAO_FILIAL
JOIN NATUREZA_OPERACAO NO ON NO.ID_NATUREZA_OPERACAO = NAOF.ID_NATUREZA_OPERACAO
JOIN VIASOFT.TIPO_NATUREZA_OPERACAO TNO ON TNO.ID_TIPO_NATUREZA_OPERACAO = NO.ID_TIPO_NATUREZA_OPERACAO
WHERE NF.DATA_EMISSAO >= '2026-05-01' AND NF.DATA_EMISSAO < '2026-06-01';
```

## Notas selecionadas e resultado esperado (não confirmado)

| Nº Documento | Emissão | E/S | Natureza de Operação | Vínculo FÍSICO | IND_MOV esperado |
|---|---|---|---|---|---|
| 37 | 07/05/2026 | Entrada | Aquisição Serviços de Terceiros | Não | 1 |
| 41 | 06/05/2026 | Entrada | Aquisição Serviços de Terceiros | Não | 1 |
| 37533 | 02/05/2026 | Entrada | Compra de Combustível | Não | 1 |
| 1 | 18/05/2026 | Saída | Prestação de Serviços - Emissão Própria | Não | 1 |
| 904 | 07/05/2026 | Entrada | Compra de Mercadoria | Sim | 0 |
| 1412 | 04/05/2026 | Saída | Venda de Mercadoria Consumidor Final - NFCe | Sim | 0 |
| 1413 | 04/05/2026 | Saída | Venda de Mercadoria Consumidor Final - NFCe | Sim | 0 |
| 1414 | 04/05/2026 | Saída | Venda de Mercadoria Consumidor Final - NFCe | Sim | 0 |

A nota 904 já foi confirmada com IND_MOV=0 no arquivo SPED real dos Casos 01/02 (ver
[evidencia_caso_01_NMTZ-11728.md](evidencia_caso_01_NMTZ-11728.md)) — as demais (37, 41, 37533,
1, 1412, 1413, 1414) ainda não foram conferidas contra nenhum arquivo gerado.

## Próximo passo

Gerar o SPED Fiscal (05/2026, `CLIENTE_101161`) no AT e atualizar este arquivo com os valores de
IND_MOV realmente gravados nos registros C170 dessas notas, confirmando ou não a tabela acima.
