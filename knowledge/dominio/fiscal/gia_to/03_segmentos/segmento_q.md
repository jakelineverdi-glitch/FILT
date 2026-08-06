---
id: gia_to-segmento-q
titulo: "Segmento Q — Especificação da Complementação de Alíquotas por UF (campo 7.9.1)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento Q

tags:
  - gia_to
  - giam
  - icms
  - segmento_q

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 20

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento Q

## Descrição

Especificação da Complementação de Alíquotas por UF (campo 7.9.1)

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| Q1 | Segmento | 1 | 1 | 1 | A | =Q |
| Q2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| Q3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| Q4 | Retificação | 2 | 19 | 20 | N |  |
| Q5 | Domicílio Fiscal | 1 | 21 | 21 | A | A=Atual, B=Anterior |
| Q6 | Código da UF | 2 | 22 | 23 | A | Verificar Tabela UF (3.4.1) |
| Q7 | Valor Contábil | 14 | 24 | 37 | N |  |
| Q8 | Base de Cálculo | 14 | 38 | 51 | N |  |
| Q9 | Complementação de Alíquota | 14 | 52 | 65 | N |  |
| Q10 | Alíquota | 4 | 66 | 69 | N | Sem vírgula — Tabela de Alíquotas 3.15.1; campo novo na versão 10.0 |

Preenchimento exclusivo de contribuintes optantes pelo Simples Nacional. Campo Q10 é novidade da versão 10.0.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
