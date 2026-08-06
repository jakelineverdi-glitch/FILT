---
id: natureza-operacao-vinculo-fisico
titulo: Verificar se a Natureza de Operação de uma nota fiscal tem vínculo com Tipo de Saldo de Estoque "FÍSICO"
dominio:
  - fiscal
  - sped
criado_em: 2026-08-06
validado_em: 2026-08-06
---

# Vínculo da Natureza de Operação com Tipo de Saldo de Estoque "FÍSICO"

## Objetivo

Dada uma nota fiscal (por número de documento e data de emissão), identificar sua Natureza
de Operação e confirmar se o Tipo de Natureza de Operação associado está vinculado, via Tipo
de Movimentação de Estoque, a um Tipo de Saldo de Estoque = "FÍSICO". É essa condição que
determina o valor correto do campo IND_MOV do registro C170 do SPED Fiscal (EFD ICMS/IPI) —
usada para validar a correção da tarefa NMTZ-11728.

## Query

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
WHERE NF.NUMERO_DOCUMENTO IN (<lista_de_numeros_documento>)
  AND NF.DATA_EMISSAO BETWEEN '<data_inicio>' AND '<data_fim>';
```

## Parâmetros

- `<lista_de_numeros_documento>`: números de documento (NUMERO_DOCUMENTO) das notas fiscais a verificar
- `<data_inicio>` / `<data_fim>`: intervalo de datas para restringir a busca (o mesmo NUMERO_DOCUMENTO pode se repetir em períodos/filiais diferentes)

## Tabelas envolvidas

- `NOTA_FISCAL` (banco do cliente, ex: `CLIENTE_<numero>`): cabeçalho da nota fiscal
- `NATUREZA_OPERACAO_FILIAL` (banco do cliente): liga a nota à Natureza de Operação
- `NATUREZA_OPERACAO` (banco do cliente): natureza de operação e seu `ID_TIPO_NATUREZA_OPERACAO`
- `VIASOFT.TIPO_NATUREZA_OPERACAO`, `VIASOFT.TIPO_MOVIMENTACAO_ESTOQUE`, `VIASOFT.TIPO_SALDO_ESTOQUE`: tabelas de referência **compartilhadas** (schema `VIASOFT`, não por cliente) — mesma lógica usada na query corrigida em `sped/src/main/resources/nativeQuery/fiscal/blocoC/getRegistroC170.sql`

## Observação

O CNPJ 19599290000160 (SOLLO AGROINSUMOS AGROPECUARIOS LTDA) é uma base semente/demo clonada
em vários bancos `CLIENTE_<numero>` de homologação (encontrados pelo menos 10 clones com o
mesmo CNPJ). Para localizar o banco certo, é necessário perguntar ao usuário o nome exato do
banco em uso — não há como inferir com certeza só pelo CNPJ do arquivo TXT.
