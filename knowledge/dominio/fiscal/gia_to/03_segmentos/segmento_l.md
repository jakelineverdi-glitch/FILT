---
id: gia_to-segmento-l
titulo: "Segmento L — Especificação das Deduções (campo 7.2.1)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento L

tags:
  - gia_to
  - giam
  - icms
  - segmento_l

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 15

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento L

## Descrição

Especificação das Deduções (campo 7.2.1)

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| L1 | Segmento | 1 | 1 | 1 | A | =L |
| L2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| L3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| L4 | Retificação | 2 | 19 | 20 | N |  |
| L5 | Código da Base Legal | 2 | 21 | 22 | N | Verificar Tabela de Código de Base Legal p/ Deduções (3.11.1) |
| L6 | ICMS Devido | 14 | 23 | 36 | N | Preencher se L5 = 01 ou 02 |
| L7 | Média do ICMS | 14 | 37 | 50 | N | Preencher se L5 = 01 ou 02 |
| L8 | Valor da Dedução | 14 | 51 | 64 | N |  |

Tabela de Base Legal (3.11.1): 01/02 = Lei 1.355/02 art.9º I; 03 a 06 = leis específicas; 99 = Outras.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
