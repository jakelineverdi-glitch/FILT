---
id: gia_to-segmento-p
titulo: "Segmento P — Especificação do Diferencial de Alíquotas por UF (campo 7.6.1)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento P

tags:
  - gia_to
  - giam
  - icms
  - segmento_p

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 19

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento P

## Descrição

Especificação do Diferencial de Alíquotas por UF (campo 7.6.1)

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| P1 | Segmento | 1 | 1 | 1 | A | =P |
| P2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| P3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| P4 | Retificação | 2 | 19 | 20 | N |  |
| P5 | Domicílio Fiscal | 1 | 21 | 21 | A | A=Atual, B=Anterior |
| P6 | Código da UF | 2 | 22 | 23 | A | Verificar Tabela UF (3.4.1) |
| P7 | Valor Contábil | 14 | 24 | 37 | N |  |
| P8 | Base de Cálculo | 14 | 38 | 51 | N |  |
| P9 | Diferencial de Alíquota | 14 | 52 | 65 | N |  |
| P10 | Alíquota | 4 | 66 | 69 | N | Sem vírgula (ex: 1200 = 12,00%) — Tabela de Alíquotas 3.15.1 traz alíquota interna/interestadual por UF; campo novo na versão 10.0 |

Campo P10 é novidade da versão 10.0 (ver seção 2 — atualização 9.6 → 10.0).

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
