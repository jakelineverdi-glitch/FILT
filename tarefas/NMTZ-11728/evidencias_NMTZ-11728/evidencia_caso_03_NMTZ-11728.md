# Evidência — Caso de Teste 03 (NMTZ-11728)

Manter os demais campos do registro C170 inalterados após a correção do IND_MOV.

Arquivos comparados (mesma empresa/período, 05/2026, campo a campo, todos os 27 registros
C170):

- [evidencia_caso_01_caso_02_NMTZ-11728_sped_pre_correcao.txt](evidencia_caso_01_caso_02_NMTZ-11728_sped_pre_correcao.txt) — antes da correção
- [evidencia_caso_01_caso_02_bug_01_NMTZ-11728_sped_com_movimento_pos_correcao.txt](evidencia_caso_01_caso_02_bug_01_NMTZ-11728_sped_com_movimento_pos_correcao.txt) — depois da correção

Planilha consolidada (mesmos dados, em Excel, com aba de resumo por fórmula):
[evidencia_caso_03_NMTZ-11728_comparacao.xlsx](evidencia_caso_03_NMTZ-11728_comparacao.xlsx)

## Método

Comparação automatizada campo a campo (split por `|`) de cada um dos 27 registros C170 entre
os dois arquivos, usando os nomes de campo do leiaute oficial do registro C170 da EFD
ICMS/IPI (REG, NUM_ITEM, COD_ITEM, DESCR_COMPL, QTD, UNID, VL_ITEM, VL_DESC, IND_MOV,
CST_ICMS, CFOP, COD_NAT, VL_BC_ICMS, ALIQ_ICMS, VL_ICMS, VL_BC_ICMS_ST, ALIQ_ST, VL_ICMS_ST,
IND_APUR, CST_IPI, COD_ENQ, VL_BC_IPI, ALIQ_IPI, VL_IPI, CST_PIS, VL_BC_PIS, ALIQ_PIS(%),
QUANT_BC_PIS, ALIQ_PIS(R$), VL_PIS, CST_COFINS, VL_BC_COFINS, ALIQ_COFINS(%),
QUANT_BC_COFINS, ALIQ_COFINS(R$), VL_COFINS, COD_CTA, VL_ABAT_NAO_TRIB).

## Resumo

| Campo | Divergências encontradas (de 27 registros) |
|---|---|
| IND_MOV (campo 9) | 27 — todos invertidos (esperado, é a correção) |
| Todos os demais 37 campos | **0** |

Confirma que a correção alterou exclusivamente o campo IND_MOV — nenhum outro campo do
registro C170 foi impactado, em nenhum dos 27 registros do arquivo.

## Detalhamento campo a campo (todos os 27 registros)

Total de registros C170 comparados: 27

### registro 1 — PECAS DE OFICINA

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 1684 | 1684 | SIM |
| 4 | DESCR_COMPL | PECAS DE OFICINA | PECAS DE OFICINA | SIM |
| 5 | QTD | 2 | 2 | SIM |
| 6 | UNID | UN | UN | SIM |
| 7 | VL_ITEM | 1638 | 1638 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 0 | 1 | IND_MOV (esperado) |
| 10 | CST_ICMS | 000 | 000 | SIM |
| 11 | CFOP | 1556 | 1556 | SIM |
| 12 | COD_NAT | 1556 | 1556 | SIM |
| 13 | VL_BC_ICMS | 1638 | 1638 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 196,56 | 196,56 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 2 — PECAS DE OFICINA

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 2 | 2 | SIM |
| 3 | COD_ITEM | 1684 | 1684 | SIM |
| 4 | DESCR_COMPL | PECAS DE OFICINA | PECAS DE OFICINA | SIM |
| 5 | QTD | 1 | 1 | SIM |
| 6 | UNID | UN | UN | SIM |
| 7 | VL_ITEM | 410 | 410 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 0 | 1 | IND_MOV (esperado) |
| 10 | CST_ICMS | 000 | 000 | SIM |
| 11 | CFOP | 1556 | 1556 | SIM |
| 12 | COD_NAT | 1556 | 1556 | SIM |
| 13 | VL_BC_ICMS | 410 | 410 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 49,2 | 49,2 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 3 — SEMENTE DE NABO FORRAGEIRO IPR 116 30KG

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 3445 | 3445 | SIM |
| 4 | DESCR_COMPL | SEMENTE DE NABO FORRAGEIRO IPR 116 30KG | SEMENTE DE NABO FORRAGEIRO IPR 116 30KG | SIM |
| 5 | QTD | 14 | 14 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 2226 | 2226 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1102 | 1102 | SIM |
| 12 | COD_NAT | 1102 | 1102 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 4 — FERT 04 10 10 - SC40KG - FERTICEL

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 4857 | 4857 | SIM |
| 4 | DESCR_COMPL | FERT 04 10 10 - SC40KG - FERTICEL | FERT 04 10 10 - SC40KG - FERTICEL | SIM |
| 5 | QTD | 61 | 61 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 9097,54 | 9097,54 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 5 — FERT 33 00 00 12%S-50KG UREIA PROTEGIDA

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 2 | 2 | SIM |
| 3 | COD_ITEM | 3972 | 3972 | SIM |
| 4 | DESCR_COMPL | FERT 33 00 00 12%S-50KG UREIA PROTEGIDA | FERT 33 00 00 12%S-50KG UREIA PROTEGIDA | SIM |
| 5 | QTD | 55 | 55 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 9130 | 9130 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 6 — FERT 09 21 13 - SC50KG

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 3 | 3 | SIM |
| 3 | COD_ITEM | 5456 | 5456 | SIM |
| 4 | DESCR_COMPL | FERT 09 21 13 - SC50KG | FERT 09 21 13 - SC50KG | SIM |
| 5 | QTD | 60 | 60 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 9675 | 9675 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 7 — FERT 45 00 00-BAG750KG-UNERA UREIA

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 4 | 4 | SIM |
| 3 | COD_ITEM | 4725 | 4725 | SIM |
| 4 | DESCR_COMPL | FERT 45 00 00-BAG750KG-UNERA UREIA | FERT 45 00 00-BAG750KG-UNERA UREIA | SIM |
| 5 | QTD | 1 | 1 | SIM |
| 6 | UNID | BAG | BAG | SIM |
| 7 | VL_ITEM | 3606,9 | 3606,9 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 8 — FERT 04 14 08 - SC50KG

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 5 | 5 | SIM |
| 3 | COD_ITEM | 3970 | 3970 | SIM |
| 4 | DESCR_COMPL | FERT 04 14 08 - SC50KG | FERT 04 14 08 - SC50KG | SIM |
| 5 | QTD | 12 | 12 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 1217,76 | 1217,76 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 9 — HERB. REGLONE BD20 (DIQUAT)

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 3892 | 3892 | SIM |
| 4 | DESCR_COMPL | HERB. REGLONE BD20 (DIQUAT) | HERB. REGLONE BD20 (DIQUAT) | SIM |
| 5 | QTD | 20 | 20 | SIM |
| 6 | UNID | BD | BD | SIM |
| 7 | VL_ITEM | 8302,04 | 8302,04 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 10 — DECTOMAX 50 ML

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 142 | 142 | SIM |
| 4 | DESCR_COMPL | DECTOMAX 50 ML | DECTOMAX 50 ML | SIM |
| 5 | QTD | 3 | 3 | SIM |
| 6 | UNID | FR | FR | SIM |
| 7 | VL_ITEM | 94,74 | 94,74 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 000 | 000 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 94,74 | 94,74 | SIM |
| 14 | ALIQ_ICMS | 4 | 4 | SIM |
| 15 | VL_ICMS | 3,79 | 3,79 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 11 — E.C.P. 10 ML

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 2 | 2 | SIM |
| 3 | COD_ITEM | 143 | 143 | SIM |
| 4 | DESCR_COMPL | E.C.P. 10 ML | E.C.P. 10 ML | SIM |
| 5 | QTD | 1 | 1 | SIM |
| 6 | UNID | FR | FR | SIM |
| 7 | VL_ITEM | 23,99 | 23,99 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 020 | 020 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 9,6 | 9,6 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 1,15 | 1,15 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 12 — MISTURA PARA CALOPSITA PACOTES 500GR

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 3 | 3 | SIM |
| 3 | COD_ITEM | 3593 | 3593 | SIM |
| 4 | DESCR_COMPL | MISTURA PARA CALOPSITA PACOTES 500GR | MISTURA PARA CALOPSITA PACOTES 500GR | SIM |
| 5 | QTD | 20 | 20 | SIM |
| 6 | UNID | UN | UN | SIM |
| 7 | VL_ITEM | 181,6 | 181,6 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 000 | 000 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 181,6 | 181,6 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 21,79 | 21,79 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 50 | 50 | SIM |
| 26 | VL_BC_PIS | 159,81 | 159,81 | SIM |
| 27 | ALIQ_PIS_PCT | 1,65 | 1,65 | SIM |
| 28 | QUANT_BC_PIS | 159,81 | 159,81 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 2,64 | 2,64 | SIM |
| 31 | CST_COFINS | 50 | 50 | SIM |
| 32 | VL_BC_COFINS | 159,81 | 159,81 | SIM |
| 33 | ALIQ_COFINS_PCT | 7,6 | 7,6 | SIM |
| 34 | QUANT_BC_COFINS | 159,81 | 159,81 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 12,15 | 12,15 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 13 — DIFUSOR COALHA CHA BRANCO 100ML

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 4 | 4 | SIM |
| 3 | COD_ITEM | 5579 | 5579 | SIM |
| 4 | DESCR_COMPL | DIFUSOR COALHA CHA BRANCO 100ML | DIFUSOR COALHA CHA BRANCO 100ML | SIM |
| 5 | QTD | 2 | 2 | SIM |
| 6 | UNID | UN | UN | SIM |
| 7 | VL_ITEM | 28,72 | 28,72 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 000 | 000 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 28,72 | 28,72 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 3,45 | 3,45 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 50 | 50 | SIM |
| 26 | VL_BC_PIS | 25,27 | 25,27 | SIM |
| 27 | ALIQ_PIS_PCT | 1,65 | 1,65 | SIM |
| 28 | QUANT_BC_PIS | 25,27 | 25,27 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0,42 | 0,42 | SIM |
| 31 | CST_COFINS | 50 | 50 | SIM |
| 32 | VL_BC_COFINS | 25,27 | 25,27 | SIM |
| 33 | ALIQ_COFINS_PCT | 7,6 | 7,6 | SIM |
| 34 | QUANT_BC_COFINS | 25,27 | 25,27 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 1,92 | 1,92 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 14 — CANIVETE INOX 26301 003 S PONTA

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 5 | 5 | SIM |
| 3 | COD_ITEM | 4366 | 4366 | SIM |
| 4 | DESCR_COMPL | CANIVETE INOX 26301 003 S PONTA | CANIVETE INOX 26301 003 S PONTA | SIM |
| 5 | QTD | 5 | 5 | SIM |
| 6 | UNID | UN | UN | SIM |
| 7 | VL_ITEM | 143,95 | 143,95 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 000 | 000 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 143,95 | 143,95 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 17,27 | 17,27 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 50 | 50 | SIM |
| 26 | VL_BC_PIS | 126,68 | 126,68 | SIM |
| 27 | ALIQ_PIS_PCT | 1,65 | 1,65 | SIM |
| 28 | QUANT_BC_PIS | 126,68 | 126,68 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 2,09 | 2,09 | SIM |
| 31 | CST_COFINS | 50 | 50 | SIM |
| 32 | VL_BC_COFINS | 126,68 | 126,68 | SIM |
| 33 | ALIQ_COFINS_PCT | 7,6 | 7,6 | SIM |
| 34 | QUANT_BC_COFINS | 126,68 | 126,68 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 9,63 | 9,63 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 15 — ADJUVANTE EQUALIZE 1LT

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 5580 | 5580 | SIM |
| 4 | DESCR_COMPL | ADJUVANTE EQUALIZE 1LT | ADJUVANTE EQUALIZE 1LT | SIM |
| 5 | QTD | 30 | 30 | SIM |
| 6 | UNID | LT | LT | SIM |
| 7 | VL_ITEM | 2760 | 2760 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 020 | 020 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 1104 | 1104 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 132,48 | 132,48 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 16 — ADJUVANTE EQUALIZE GL05

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 2 | 2 | SIM |
| 3 | COD_ITEM | 5581 | 5581 | SIM |
| 4 | DESCR_COMPL | ADJUVANTE EQUALIZE GL05 | ADJUVANTE EQUALIZE GL05 | SIM |
| 5 | QTD | 4 | 4 | SIM |
| 6 | UNID | GL | GL | SIM |
| 7 | VL_ITEM | 1800 | 1800 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 020 | 020 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 720 | 720 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 86,4 | 86,4 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 17 — COMBUSTIVEIS E LUBRIFICANTES

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 1648 | 1648 | SIM |
| 4 | DESCR_COMPL | COMBUSTIVEIS E LUBRIFICANTES | COMBUSTIVEIS E LUBRIFICANTES | SIM |
| 5 | QTD | 38,771 | 38,771 | SIM |
| 6 | UNID | LT | LT | SIM |
| 7 | VL_ITEM | 250,07 | 250,07 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 0 | 1 | IND_MOV (esperado) |
| 10 | CST_ICMS | 061 | 061 | SIM |
| 11 | CFOP | 1653 | 1653 | SIM |
| 12 | COD_NAT | 1653 | 1653 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 70 | 70 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 70 | 70 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA | 30103010010 | 30103010010 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 18 — INSET. BIO BALLVERIA KG (BEAUVERIA BASSIANA)

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 4555 | 4555 | SIM |
| 4 | DESCR_COMPL | INSET. BIO BALLVERIA KG (BEAUVERIA BASSIANA) | INSET. BIO BALLVERIA KG (BEAUVERIA BASSIANA) | SIM |
| 5 | QTD | 1 | 1 | SIM |
| 6 | UNID | PC | PC | SIM |
| 7 | VL_ITEM | 202,03 | 202,03 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 6152 | 6152 | SIM |
| 12 | COD_NAT | 6152 | 6152 | SIM |
| 13 | VL_BC_ICMS |  |  | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS |  |  | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS |  |  | SIM |
| 26 | VL_BC_PIS |  |  | SIM |
| 27 | ALIQ_PIS_PCT |  |  | SIM |
| 28 | QUANT_BC_PIS |  |  | SIM |
| 29 | ALIQ_PIS_RS |  |  | SIM |
| 30 | VL_PIS |  |  | SIM |
| 31 | CST_COFINS |  |  | SIM |
| 32 | VL_BC_COFINS |  |  | SIM |
| 33 | ALIQ_COFINS_PCT |  |  | SIM |
| 34 | QUANT_BC_COFINS |  |  | SIM |
| 35 | ALIQ_COFINS_RS |  |  | SIM |
| 36 | VL_COFINS |  |  | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 19 — SUPRA MAXXI MILK TERNEIRA BEZERRA LAMINADA 25KG (C

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 1888 | 1888 | SIM |
| 4 | DESCR_COMPL | SUPRA MAXXI MILK TERNEIRA BEZERRA LAMINADA 25KG (C | SUPRA MAXXI MILK TERNEIRA BEZERRA LAMINADA 25KG (C | SIM |
| 5 | QTD | 30 | 30 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 2255,33 | 2255,33 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 020 | 020 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 902,13 | 902,13 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 108,26 | 108,26 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 50 | 50 | SIM |
| 26 | VL_BC_PIS | 2147,07 | 2147,07 | SIM |
| 27 | ALIQ_PIS_PCT | 1,65 | 1,65 | SIM |
| 28 | QUANT_BC_PIS | 2147,07 | 2147,07 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 35,43 | 35,43 | SIM |
| 31 | CST_COFINS | 50 | 50 | SIM |
| 32 | VL_BC_COFINS | 2147,07 | 2147,07 | SIM |
| 33 | ALIQ_COFINS_PCT | 7,6 | 7,6 | SIM |
| 34 | QUANT_BC_COFINS | 2147,07 | 2147,07 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 163,18 | 163,18 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 20 — SUPRA LACTA TERNEIRA BEZERRA 18% 25KG

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 2 | 2 | SIM |
| 3 | COD_ITEM | 5425 | 5425 | SIM |
| 4 | DESCR_COMPL | SUPRA LACTA TERNEIRA BEZERRA 18% 25KG | SUPRA LACTA TERNEIRA BEZERRA 18% 25KG | SIM |
| 5 | QTD | 30 | 30 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 1723,29 | 1723,29 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 020 | 020 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 689,32 | 689,32 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 82,72 | 82,72 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 50 | 50 | SIM |
| 26 | VL_BC_PIS | 1640,57 | 1640,57 | SIM |
| 27 | ALIQ_PIS_PCT | 1,65 | 1,65 | SIM |
| 28 | QUANT_BC_PIS | 1640,57 | 1640,57 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 27,07 | 27,07 | SIM |
| 31 | CST_COFINS | 50 | 50 | SIM |
| 32 | VL_BC_COFINS | 1640,57 | 1640,57 | SIM |
| 33 | ALIQ_COFINS_PCT | 7,6 | 7,6 | SIM |
| 34 | QUANT_BC_COFINS | 1640,57 | 1640,57 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 124,68 | 124,68 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 21 — SUPRA MAXXIPESO ALTO GRAO 40KG

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 3 | 3 | SIM |
| 3 | COD_ITEM | 5322 | 5322 | SIM |
| 4 | DESCR_COMPL | SUPRA MAXXIPESO ALTO GRAO 40KG | SUPRA MAXXIPESO ALTO GRAO 40KG | SIM |
| 5 | QTD | 350 | 350 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 31418,24 | 31418,24 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 020 | 020 | SIM |
| 11 | CFOP | 2102 | 2102 | SIM |
| 12 | COD_NAT | 2102 | 2102 | SIM |
| 13 | VL_BC_ICMS | 12567,3 | 12567,3 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 1508,08 | 1508,08 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 50 | 50 | SIM |
| 26 | VL_BC_PIS | 29910,16 | 29910,16 | SIM |
| 27 | ALIQ_PIS_PCT | 1,65 | 1,65 | SIM |
| 28 | QUANT_BC_PIS | 29910,16 | 29910,16 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 493,52 | 493,52 | SIM |
| 31 | CST_COFINS | 50 | 50 | SIM |
| 32 | VL_BC_COFINS | 29910,16 | 29910,16 | SIM |
| 33 | ALIQ_COFINS_PCT | 7,6 | 7,6 | SIM |
| 34 | QUANT_BC_COFINS | 29910,16 | 29910,16 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 2273,17 | 2273,17 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 22 — HERB. PREN-D 806 GL5 (2.4D)

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 5445 | 5445 | SIM |
| 4 | DESCR_COMPL | HERB. PREN-D 806 GL5 (2.4D) | HERB. PREN-D 806 GL5 (2.4D) | SIM |
| 5 | QTD | 1 | 1 | SIM |
| 6 | UNID | GL | GL | SIM |
| 7 | VL_ITEM | 96,21 | 96,21 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 23 — HERB. PREN-D 806 GL5 (2.4D)

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 2 | 2 | SIM |
| 3 | COD_ITEM | 5445 | 5445 | SIM |
| 4 | DESCR_COMPL | HERB. PREN-D 806 GL5 (2.4D) | HERB. PREN-D 806 GL5 (2.4D) | SIM |
| 5 | QTD | 3 | 3 | SIM |
| 6 | UNID | GL | GL | SIM |
| 7 | VL_ITEM | 288,62 | 288,62 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 24 — HERB. DUAL GOLD BD20 (S-METOLACLORO)

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 3 | 3 | SIM |
| 3 | COD_ITEM | 4712 | 4712 | SIM |
| 4 | DESCR_COMPL | HERB. DUAL GOLD BD20 (S-METOLACLORO) | HERB. DUAL GOLD BD20 (S-METOLACLORO) | SIM |
| 5 | QTD | 1 | 1 | SIM |
| 6 | UNID | BD | BD | SIM |
| 7 | VL_ITEM | 909,18 | 909,18 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 25 — HERB. CLETODIM 240EC BRILLIANCE BD20 (CLETODIM)

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 4 | 4 | SIM |
| 3 | COD_ITEM | 5577 | 5577 | SIM |
| 4 | DESCR_COMPL | HERB. CLETODIM 240EC BRILLIANCE BD20 (CLETODIM) | HERB. CLETODIM 240EC BRILLIANCE BD20 (CLETODIM) | SIM |
| 5 | QTD | 3 | 3 | SIM |
| 6 | UNID | BD | BD | SIM |
| 7 | VL_ITEM | 1710 | 1710 | SIM |
| 8 | VL_DESC | 0 | 0 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 040 | 040 | SIM |
| 11 | CFOP | 1152 | 1152 | SIM |
| 12 | COD_NAT | 1152 | 1152 | SIM |
| 13 | VL_BC_ICMS | 0 | 0 | SIM |
| 14 | ALIQ_ICMS | 0 | 0 | SIM |
| 15 | VL_ICMS | 0 | 0 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI |  |  | SIM |
| 23 | ALIQ_IPI |  |  | SIM |
| 24 | VL_IPI |  |  | SIM |
| 25 | CST_PIS | 73 | 73 | SIM |
| 26 | VL_BC_PIS | 0 | 0 | SIM |
| 27 | ALIQ_PIS_PCT | 0 | 0 | SIM |
| 28 | QUANT_BC_PIS | 0 | 0 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 0 | 0 | SIM |
| 31 | CST_COFINS | 73 | 73 | SIM |
| 32 | VL_BC_COFINS | 0 | 0 | SIM |
| 33 | ALIQ_COFINS_PCT | 0 | 0 | SIM |
| 34 | QUANT_BC_COFINS | 0 | 0 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 0 | 0 | SIM |
| 37 | COD_CTA |  |  | SIM |
| 38 | VL_ABAT_NAO_TRIB |  |  | SIM |

### registro 26 — RACAO BOLLY PREMIUM CAES AD CARNE E FRANGO 15KG

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 1 | 1 | SIM |
| 3 | COD_ITEM | 5600 | 5600 | SIM |
| 4 | DESCR_COMPL | RACAO BOLLY PREMIUM CAES AD CARNE E FRANGO 15KG | RACAO BOLLY PREMIUM CAES AD CARNE E FRANGO 15KG | SIM |
| 5 | QTD | 5 | 5 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 327,25 | 327,25 | SIM |
| 8 | VL_DESC | 32,72 | 32,72 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 000 | 000 | SIM |
| 11 | CFOP | 1102 | 1102 | SIM |
| 12 | COD_NAT | 1102 | 1102 | SIM |
| 13 | VL_BC_ICMS | 294,53 | 294,53 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 35,34 | 35,34 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 50 | 50 | SIM |
| 26 | VL_BC_PIS | 259,19 | 259,19 | SIM |
| 27 | ALIQ_PIS_PCT | 1,65 | 1,65 | SIM |
| 28 | QUANT_BC_PIS | 259,19 | 259,19 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 4,28 | 4,28 | SIM |
| 31 | CST_COFINS | 50 | 50 | SIM |
| 32 | VL_BC_COFINS | 259,19 | 259,19 | SIM |
| 33 | ALIQ_COFINS_PCT | 7,6 | 7,6 | SIM |
| 34 | QUANT_BC_COFINS | 259,19 | 259,19 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 19,7 | 19,7 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |

### registro 27 — RACAO ECONOMIX CAES CARNE 20KG

| Campo | Nome | Antes (pré-correção) | Depois (pós-correção) | Igual? |
|---|---|---|---|---|
| 1 | REG | C170 | C170 | SIM |
| 2 | NUM_ITEM | 2 | 2 | SIM |
| 3 | COD_ITEM | 5599 | 5599 | SIM |
| 4 | DESCR_COMPL | RACAO ECONOMIX CAES CARNE 20KG | RACAO ECONOMIX CAES CARNE 20KG | SIM |
| 5 | QTD | 10 | 10 | SIM |
| 6 | UNID | SC | SC | SIM |
| 7 | VL_ITEM | 757,9 | 757,9 | SIM |
| 8 | VL_DESC | 137,94 | 137,94 | SIM |
| 9 | IND_MOV | 1 | 0 | IND_MOV (esperado) |
| 10 | CST_ICMS | 000 | 000 | SIM |
| 11 | CFOP | 1102 | 1102 | SIM |
| 12 | COD_NAT | 1102 | 1102 | SIM |
| 13 | VL_BC_ICMS | 619,96 | 619,96 | SIM |
| 14 | ALIQ_ICMS | 12 | 12 | SIM |
| 15 | VL_ICMS | 74,4 | 74,4 | SIM |
| 16 | VL_BC_ICMS_ST | 0 | 0 | SIM |
| 17 | ALIQ_ST | 0 | 0 | SIM |
| 18 | VL_ICMS_ST | 0 | 0 | SIM |
| 19 | IND_APUR | 0 | 0 | SIM |
| 20 | CST_IPI |  |  | SIM |
| 21 | COD_ENQ |  |  | SIM |
| 22 | VL_BC_IPI | 0 | 0 | SIM |
| 23 | ALIQ_IPI | 0 | 0 | SIM |
| 24 | VL_IPI | 0 | 0 | SIM |
| 25 | CST_PIS | 50 | 50 | SIM |
| 26 | VL_BC_PIS | 545,56 | 545,56 | SIM |
| 27 | ALIQ_PIS_PCT | 1,65 | 1,65 | SIM |
| 28 | QUANT_BC_PIS | 545,56 | 545,56 | SIM |
| 29 | ALIQ_PIS_RS | 0 | 0 | SIM |
| 30 | VL_PIS | 9 | 9 | SIM |
| 31 | CST_COFINS | 50 | 50 | SIM |
| 32 | VL_BC_COFINS | 545,56 | 545,56 | SIM |
| 33 | ALIQ_COFINS_PCT | 7,6 | 7,6 | SIM |
| 34 | QUANT_BC_COFINS | 545,56 | 545,56 | SIM |
| 35 | ALIQ_COFINS_RS | 0 | 0 | SIM |
| 36 | VL_COFINS | 41,46 | 41,46 | SIM |
| 37 | COD_CTA | 10103010001 | 10103010001 | SIM |
| 38 | VL_ABAT_NAO_TRIB | 0 | 0 | SIM |
