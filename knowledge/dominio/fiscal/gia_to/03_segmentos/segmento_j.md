---
id: gia_to-segmento-j
titulo: "Segmento J — Informações sobre TARE"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento J

tags:
  - gia_to
  - giam
  - icms
  - segmento_j

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 12

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento J

## Descrição

Informações sobre TARE

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| J1 | Segmento | 1 | 1 | 1 | A | =J |
| J2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| J3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| J4 | Retificação | 2 | 19 | 20 | N |  |
| J5 | Número do TARE | 20 | 21 | 40 | N |  |
| J6 | Data de Vencimento do TARE | 8 | 41 | 48 | DATA | DDMMAAAA |

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
