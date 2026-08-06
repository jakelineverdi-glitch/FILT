---
id: gia_to-segmento-z
titulo: "Segmento Z — Indica o Final da Declaração"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento Z

tags:
  - gia_to
  - giam
  - icms
  - segmento_z

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 23

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento Z

## Descrição

Indica o Final da Declaração

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| Z1 | Segmento | 1 | 1 | 1 | A | =Z |
| Z2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| Z3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| Z4 | Retificação | 2 | 19 | 20 | N |  |
| Z5 | Total de Registros da declaração | 3 | 21 | 23 | N | Não incluindo o segmento Z |

Último registro do arquivo — fecha a declaração e totaliza os registros (exceto ele mesmo).

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
