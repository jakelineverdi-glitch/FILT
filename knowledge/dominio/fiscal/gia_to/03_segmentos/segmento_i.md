---
id: gia_to-segmento-i
titulo: "Segmento I — Informações da Aquisição de Álcool"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento I

tags:
  - gia_to
  - giam
  - icms
  - segmento_i

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 12

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento I

## Descrição

Informações da Aquisição de Álcool

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| I1 | Segmento | 1 | 1 | 1 | A | =I |
| I2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| I3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| I4 | Retificação | 2 | 19 | 20 | N |  |
| I5 | Número da Nota Fiscal | 10 | 21 | 30 | N |  |
| I6 | Data de Emissão da Nota | 8 | 31 | 38 | DATA | DDMMAAAA |
| I7 | CNPJ do Remetente | 14 | 39 | 52 | N |  |
| I8 | UF de Origem | 2 | 53 | 54 | N | Verificar Tabela UF (3.4.1), mesma codificação do Segmento D |
| I9 | Valor Unitário | 14 | 55 | 68 | N | Quatro casas decimais |
| I10 | Quantidade | 10 | 69 | 78 | N |  |

Obrigatório só para contribuintes CNAE 4731-8/00.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
