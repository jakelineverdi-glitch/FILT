---
id: gia_to-segmento-d
titulo: "Segmento D — Detalhamento das Entradas/Saídas de Mercadorias e/ou Aquisições/Prestações de Serviços por Unidade da Federação"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento D

tags:
  - gia_to
  - giam
  - icms
  - segmento_d

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 8

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento D

## Descrição

Detalhamento das Entradas/Saídas de Mercadorias e/ou Aquisições/Prestações de Serviços por Unidade da Federação

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| D1 | Segmento | 1 | 1 | 1 | A | =D |
| D2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| D3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| D4 | Retificação | 2 | 19 | 20 | N |  |
| D5 | Indica se Entrada ou Saída | 1 | 21 | 21 | N | Entrada=0 / Saída=1 |
| D6 | Código da UF | 2 | 22 | 23 | N | Verificar Tabela UF (item 3.4.1) |
| D7 | Base de Cálculo Entrada ou Base de Cálculo Contribuinte Saída | 14 | 24 | 37 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| D8 | Base de Cálculo Não Contribuinte Saída | 14 | 38 | 51 | N | Em caso de Entrada deve ser igual a zero; não preencher caso Simples Nacional |
| D9 | Isentas/Não Tributadas | 14 | 52 | 65 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| D10 | Outras | 14 | 66 | 79 | N |  |
| D11 | Substituição Tributária | 14 | 80 | 93 | N |  |
| D12 | Valor Contábil Entrada ou Valor Contábil Contribuinte Saída | 14 | 94 | 107 | N |  |
| D13 | Valor Contábil Não Contribuinte Saída | 14 | 108 | 121 | N | Em caso de Entrada deve ser igual a zero |
| D14 | Crédito do Imposto Entrada ou Débito do Imposto Contribuinte Saída | 14 | 122 | 135 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| D15 | Débito do Imposto Não Contribuinte Saída | 14 | 136 | 149 | N | Em caso de entrada deve ser igual a zero; não preencher caso Simples Nacional |
| D16 | Domicílio Fiscal | 1 | 150 | 150 | A | A=Atual, B=Anterior |

Mesmas informações do Segmento B, mas quebradas por UF de origem/destino. A Tabela UF (3.4.1) também vale para os campos I8, P6 e Q6.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
