---
id: gia_to-segmento-h
titulo: "Segmento H — Estoque Físico do Fechamento do Último Dia do Mês"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento H

tags:
  - gia_to
  - giam
  - icms
  - segmento_h

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 11

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento H

## Descrição

Estoque Físico do Fechamento do Último Dia do Mês

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| H1 | Segmento | 1 | 1 | 1 | A | =H |
| H2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| H3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| H4 | Retificação | 2 | 19 | 20 | N |  |
| H5 | Número do Tanque de Combustível | 4 | 21 | 24 | N |  |
| H6 | Código do Produto Armazenado no Tanque | 10 | 25 | 34 | N |  |
| H7 | Quantidade | 10 | 35 | 44 | N | Desconsiderar as casas decimais |

Obrigatório só para contribuintes CNAE 4731-8/00.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
