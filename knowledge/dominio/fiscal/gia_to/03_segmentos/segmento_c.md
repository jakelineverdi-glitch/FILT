---
id: gia_to-segmento-c
titulo: "Segmento C — Demonstrativo do Estoque"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento C

tags:
  - gia_to
  - giam
  - icms
  - segmento_c

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 7

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento C

## Descrição

Demonstrativo do Estoque

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| C1 | Segmento | 1 | 1 | 1 | A | =C |
| C2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| C3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| C4 | Retificação | 2 | 19 | 20 | N |  |
| C5 | Tributadas (Estoque Inicial) | 14 | 21 | 34 | N |  |
| C6 | Isentas e/ou Tributadas (Estoque Inicial) | 14 | 35 | 48 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| C7 | Outras (Estoque Inicial) | 14 | 49 | 62 | N |  |
| C8 | Substituição Tributária (Estoque Inicial) | 14 | 63 | 76 | N |  |
| C9 | Valor Total (Estoque Inicial) | 14 | 77 | 90 |  | = C5+C6+C7+C8 |
| C10 | Tributadas (Estoque Final) | 14 | 91 | 104 | N |  |
| C11 | Isentas e/ou Tributadas (Estoque Final) | 14 | 105 | 118 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| C12 | Outras (Estoque Final) | 14 | 119 | 132 | N |  |
| C13 | Substituição Tributária (Estoque Final) | 14 | 133 | 146 | N |  |
| C14 | Valor Total (Estoque Final) | 14 | 147 | 160 |  | = C10+C11+C12+C13 |

Estoque inicial e final do período por natureza de tributação.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
