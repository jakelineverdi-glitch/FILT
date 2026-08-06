---
id: gia_to-segmento-s
titulo: "Segmento S — Especificação do Diferencial de Alíquotas Consumidor Final (Saídas) por UF (campo 7.13.1)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento S

tags:
  - gia_to
  - giam
  - icms
  - segmento_s

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 21

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento S

## Descrição

Especificação do Diferencial de Alíquotas Consumidor Final (Saídas) por UF (campo 7.13.1)

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| S1 | Segmento | 1 | 1 | 1 | A | =P (sic — mesmo valor de exemplo do PDF fonte, mas o segmento real é S) |
| S2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| S3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| S4 | Retificação | 2 | 19 | 20 | N |  |
| S5 | Domicílio Fiscal | 1 | 21 | 21 | A | A=Atual, B=Anterior |
| S6 | Código da UF | 2 | 22 | 23 | A | Verificar Tabela UF (3.4.1) |
| S7 | Valor Contábil | 14 | 24 | 37 | N |  |
| S8 | Base de Cálculo | 14 | 38 | 51 | N |  |
| S9 | Diferencial de Alíquota | 14 | 52 | 65 | N |  |
| S10 | Alíquota Consumidor | 4 | 66 | 69 | N | Sem vírgula — Tabela de Alíquotas 3.18.1 (alíquota interna do consumidor final por UF) |
| S11 | Origem | 14 | 70 | 83 | N |  |
| S12 | Destino | 14 | 84 | 97 | N |  |

Segmento inteiramente novo na versão 10.0 (não existia na 9.6) — ver seção 2, item 2.1.9. As observações de S1 e R1 no PDF fonte trazem '=K' e '=P' respectivamente, aparentemente reaproveitadas por engano de outro segmento na publicação oficial; sinalizar para o usuário se isso gerar dúvida ao validar o preenchimento real (campo Segmento deve conter o próprio código do segmento, R e S, não K/P).

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
