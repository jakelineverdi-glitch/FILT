---
id: gia_to-segmento-b
titulo: "Segmento B — Entradas e Saídas de Mercadorias, Bens e/ou Serviços no Estabelecimento do Contribuinte"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento B

tags:
  - gia_to
  - giam
  - icms
  - segmento_b

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 6

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento B

## Descrição

Entradas e Saídas de Mercadorias, Bens e/ou Serviços no Estabelecimento do Contribuinte

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| B1 | Segmento | 1 | 1 | 1 | A | =B |
| B2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| B3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| B4 | Retificação | 2 | 19 | 20 | N |  |
| B5 | Indica se Entrada ou Saída | 1 | 21 | 21 | N | Entrada=0 / Saída=1 |
| B6 | Código Fiscal de Operações e de Prestações | 4 | 22 | 25 | N | Anexo XXVI do Regulamento do ICMS — Decreto 2.912/2006 |
| B7 | Base de Cálculo | 14 | 26 | 39 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| B8 | Isentas / Não Tributadas | 14 | 40 | 53 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| B9 | Outras | 14 | 54 | 67 | N |  |
| B10 | Substituição Tributária | 14 | 68 | 81 | N |  |
| B11 | Valor Contábil | 14 | 82 | 95 | N |  |
| B12 | Crédito do Imposto (Entrada) ou Débito do Imposto (Saída) | 14 | 96 | 109 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| B13 | Domicílio Fiscal | 1 | 110 | 110 | A | A=Atual, B=Anterior |

Totais de entradas e saídas por CFOP.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
