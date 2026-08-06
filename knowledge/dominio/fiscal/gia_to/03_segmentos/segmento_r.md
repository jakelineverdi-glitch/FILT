---
id: gia_to-segmento-r
titulo: "Segmento R — Especificação dos Outros Débitos (campo 5.2.1)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento R

tags:
  - gia_to
  - giam
  - icms
  - segmento_r

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 21

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento R

## Descrição

Especificação dos Outros Débitos (campo 5.2.1)

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| R1 | Segmento | 1 | 1 | 1 | A | =K (sic — mesmo valor de exemplo do PDF fonte, mas o segmento real é R) |
| R2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| R3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| R4 | Retificação | 2 | 19 | 20 | N |  |
| R5 | Código da Base Legal | 2 | 21 | 22 | N | Verificar Tabela de Código de Base Legal p/ Outros Débitos (3.17.1) |
| R6 | Valor do Débito | 14 | 23 | 36 | N |  |

Tabela de Base Legal (3.17.1): 01 a 06 = dispositivos legais específicos; 98 = Portaria SEFAZ 916/2005 (débito transportado do período anterior, <R$50); 99 = Outros.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
