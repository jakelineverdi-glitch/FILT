---
id: gia_to-segmento-e
titulo: "Segmento E — Demonstrativo do ICMS a Recolher"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento E

tags:
  - gia_to
  - giam
  - icms
  - segmento_e

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 10

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento E

## Descrição

Demonstrativo do ICMS a Recolher

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| E1 | Segmento | 1 | 1 | 1 | A | =E |
| E2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| E3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| E4 | Retificação | 2 | 19 | 20 | N |  |
| E5 | Tipo de ICMS | 1 | 21 | 21 | A | Normal=N, Diferencial de Alíquota (Entradas)=D, Substituição Tributária=S, Complementação de Alíquota=C, Diferencial de Alíquota (Saídas)=F, Fundo Combate a Pobreza=P |
| E6 | Data de vencimento | 8 | 22 | 29 | DATA | DDMMAAAA — Simples Nacional não preenche se E5=N |
| E7 | Valor do ICMS a Recolher | 14 | 30 | 43 | N | Simples Nacional não preenche se E5=N |

Um registro E por tipo de ICMS apurado (campo E5 é a chave de negócio dentro do período).

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
