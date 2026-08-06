---
id: gia_to-segmento-m
titulo: "Segmento M — Saídas e/ou Prestações e Entradas e/ou Aquisições do Estabelecimento do Contribuinte por Município de Origem (campo 15)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento M

tags:
  - gia_to
  - giam
  - icms
  - segmento_m

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 16

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento M

## Descrição

Saídas e/ou Prestações e Entradas e/ou Aquisições do Estabelecimento do Contribuinte por Município de Origem (campo 15)

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| M1 | Segmento | 1 | 1 | 1 | A | =M |
| M2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| M3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| M4 | Retificação | 2 | 19 | 20 | N |  |
| M5 | Município de Origem | 14 | 21 | 34 | N | Código IBGE |
| M6 | Domicílio Fiscal | 1 | 35 | 35 | A | A=Atual, B=Anterior |
| M7 | Saídas e/ou Prestações | 14 | 36 | 49 | N | CFOP válidos: tabela 3.12.1 (faixa 5.xxx) |
| M8 | Entradas e/ou Aquisições | 14 | 50 | 63 | N | CFOP válidos: tabela 3.12.2 (faixas 1.xxx/2.xxx/3.xxx) |

Preenchimento obrigatório só para contribuintes com inscrição estadual centralizada e para as atividades econômicas do item 15 do Manual GIAM. As tabelas 3.12.1/3.12.2 listam os CFOPs válidos de saída e de entrada por município de origem — conferir contra as tabelas oficiais de CFOP do ERP em caso de divergência.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
