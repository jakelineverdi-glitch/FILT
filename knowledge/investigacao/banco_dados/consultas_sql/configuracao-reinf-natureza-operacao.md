---
id: configuracao-reinf-natureza-operacao
titulo: Verifica se os campos do card Sped Reinf foram gravados na configuração da Natureza de Operação (Lançamento Financeiro)
dominio:
  - fiscal
  - financeiro
  - sped
criado_em: 2026-08-06
validado_em: 2026-08-06
---

# Configuração REINF da Natureza de Operação (Lançamento Financeiro)

## Objetivo

Verifica, para naturezas de operação do tipo documento `LANCAMENTO_FINANCEIRO`,
se os campos do card Sped Reinf (Natureza de Rendimento, Tipo de Isenção, Fato
Gerador, Código de Receita Federal do IRRF) foram efetivamente gravados em
`CONFIGURACAO_NATUREZA_OPERACAO_LANCAMENTO_FINANCEIRO`. Útil para investigar
relatos de que o cadastro da Natureza de Operação não está persistindo essas
informações (ver NMTZ-11218).

## Query

```sql
SELECT n.ID_NATUREZA_OPERACAO, n.DESCRICAO, n.TIPO_DOCUMENTO,
       c.ID_NATUREZA_RENDIMENTOS, c.TIPO_ISENCAO, c.FATO_GERADOR,
       c.ID_CODIGO_RECEITA_FEDERAL_IRRF
FROM NATUREZA_OPERACAO n
LEFT JOIN CONFIGURACAO_NATUREZA_OPERACAO_LANCAMENTO_FINANCEIRO c
  ON c.ID_NATUREZA_OPERACAO = n.ID_NATUREZA_OPERACAO
WHERE n.DESCRICAO LIKE '%<termo_busca>%'
```

## Parâmetros

- termo_busca: trecho da descrição da natureza de operação a localizar (ex: `REINF`)

## Tabelas envolvidas

- `NATUREZA_OPERACAO`: cadastro principal de naturezas de operação (todos os tipos de documento)
- `CONFIGURACAO_NATUREZA_OPERACAO_LANCAMENTO_FINANCEIRO`: dados específicos de naturezas do tipo documento `LANCAMENTO_FINANCEIRO`, inclusive os campos do card Sped Reinf (`ID_NATUREZA_RENDIMENTOS`, `TIPO_ISENCAO`, `FATO_GERADOR`, `ID_CODIGO_RECEITA_FEDERAL_IRRF`)
