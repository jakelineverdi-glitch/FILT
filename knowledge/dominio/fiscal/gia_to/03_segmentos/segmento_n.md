---
id: gia_to-segmento-n
titulo: "Segmento N — Relação de Mercadorias e/ou Produtos Adquiridos de Outros Municípios Tocantinenses com Diferimento do ICMS — Total das Notas Fiscais por Inscrição Estadual (campo 16)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento N

tags:
  - gia_to
  - giam
  - icms
  - segmento_n

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 17

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento N

## Descrição

Relação de Mercadorias e/ou Produtos Adquiridos de Outros Municípios Tocantinenses com Diferimento do ICMS — Total das Notas Fiscais por Inscrição Estadual (campo 16)

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| N1 | Segmento | 1 | 1 | 1 | A | =N |
| N2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| N3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| N4 | Retificação | 2 | 19 | 20 | N |  |
| N5 | Identificação da Empresa | 9 | 21 | 29 | N | Inscrição no CCI-TO do remetente |
| N6 | Domicílio Fiscal | 1 | 30 | 31 | A | A=Atual, B=Anterior |
| N7 | Município | 7 | 32 | 38 | N | Código IBGE |
| N8 | Valor Total das Notas Fiscais informadas para a inscrição do campo N5 | 14 | 39 | 52 | N |  |

Um registro N por remetente (Inscrição N5); o somatório dos O8 (Segmento O) para o mesmo remetente deve ser igual ao N8 (regra de consistência entre segmentos).

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
