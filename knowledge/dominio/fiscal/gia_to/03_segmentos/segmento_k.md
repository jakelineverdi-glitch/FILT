---
id: gia_to-segmento-k
titulo: "Segmento K — Especificação de Outros Créditos (campo 6.2.1)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento K

tags:
  - gia_to
  - giam
  - icms
  - segmento_k

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 13

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento K

## Descrição

Especificação de Outros Créditos (campo 6.2.1)

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| K1 | Segmento | 1 | 1 | 1 | A | =K |
| K2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| K3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| K4 | Retificação | 2 | 19 | 20 | N |  |
| K5 | Código da Base Legal | 2 | 21 | 22 | N | Verificar Tabela de Código de Base Legal p/ Outros Créditos (3.10.1) |
| K6 | Valor do Crédito | 14 | 23 | 36 | N |  |

Tabela de Base Legal (3.10.1) tem ~50 códigos específicos de leis estaduais do TO, além de 98 (Portaria SEFAZ 916/2005 — saldo <R$50) e 99 (Outras).

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
