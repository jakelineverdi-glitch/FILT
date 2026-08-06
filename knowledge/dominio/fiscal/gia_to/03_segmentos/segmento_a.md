---
id: gia_to-segmento-a
titulo: "Segmento A — Informações Econômico-Fiscais / Identificação do Contribuinte / Apuração do Imposto"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento A

tags:
  - gia_to
  - giam
  - icms
  - segmento_a

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 3

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento A

## Descrição

Informações Econômico-Fiscais / Identificação do Contribuinte / Apuração do Imposto

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| A1 | Segmento | 1 | 1 | 1 | A | =A |
| A2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| A3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| A4 | Retificação | 2 | 19 | 20 | N |  |
| A5 | Atividade Econômica Principal | 7 | 21 | 27 | N |  |
| A6 | Tipo de estabelecimento | 1 | 28 | 28 | A | U=Único, M=Matriz, F=Filial |
| A7 | Portador de TARE | 1 | 29 | 29 | A | S=Sim / N=Não |
| A8 | Tipo de Escrituração | 1 | 30 | 30 | A | F=Fiscal, C=Contábil |
| A9 | Saldo Inicial de Caixa | 14 | 31 | 44 | N |  |
| A10 | Saldo Final de caixa | 14 | 45 | 58 | N |  |
| A11 | Usuário de ECF | 1 | 59 | 59 | A | S=Sim / N=Não |
| A12 | CPF declarante | 11 | 60 | 70 | N |  |
| A13 | Nome declarante | 50 | 71 | 120 | A |  |
| A14 | Nº CRC Contabilista | 10 | 121 | 130 | N |  |
| A15 | UF CRC Contabilista | 2 | 131 | 132 | A |  |
| A16 | Nome Contabilista | 50 | 133 | 182 | A |  |
| A17 | Telefone Contabilista | 20 | 183 | 202 | A |  |
| A18 | Saída/prestações com Débito do Imposto | 14 | 203 | 216 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| A19 | Outros Débitos | 14 | 217 | 230 | N | Preencher com zero quando o período de referência for posterior a 08/2012 |
| A20 | Estorno de Créditos (incluir os créditos transferidos) | 14 | 231 | 244 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| A21 | Entradas/aquisições com Crédito do Imposto | 14 | 245 | 258 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| A22 | Outros Créditos (incluir os Créditos Recebidos por Transferência) | 14 | 259 | 272 | N | Preencher com zero |
| A23 | Estornos de Débito | 14 | 273 | 286 | N | Não preencher caso contribuinte seja optante pelo Simples Nacional |
| A24 | Saldo Credor do Período Anterior | 14 | 287 | 300 | N | Preencher com zero |
| A25 | Deduções | 14 | 301 | 314 | N | Preencher com zero |
| A26 | Diferencial de Alíquota a recolher | 14 | 315 | 328 | N | Preencher com zero |
| A27 | Valor dos Produtos | 14 | 329 | 342 | N |  |
| A28 | Base de Cálculo | 14 | 343 | 356 | N |  |
| A29 | ICMS Substituição Tributária | 14 | 357 | 370 | N |  |
| A30 | Crédito de ICMS | 14 | 371 | 384 | N |  |
| A31 | Outros Créditos | 14 | 385 | 398 | N |  |
| A32 | Número do TARE | 20 | 399 | 418 | A | Informar caso possua TARE |
| A33 | Versão do Arquivo | 5 | 419 | 423 |  | =10.00 |
| A34 | Data Vencimento do TARE | 8 | 424 | 431 | DATA | DDMMAAAA — informar caso possua TARE |
| A35 | Diferencial de Alíquota do Período | 14 | 432 | 445 | N | Preencher com zero |
| A36 | Diferencial de Alíquota a Recolher Transportado do Período Anterior | 14 | 446 | 459 | N | Preencher com zero |
| A37 | Tipo de Encerrante considerado na Escrituração de LMC | 1 | 460 | 460 | A | Mecânico=M ou Eletrônico=E — obrigatório só para CNAE 4731-8/00 |
| A38 | Observações sobre os Encerrantes informados no segmento G | 255 | 461 | 715 | A |  |
| A39 | Complementação de Alíquota do Período | 14 | 716 | 729 | N | Preencher com zero |
| A40 | Diferencial de Alíquota Consumidor Final (Saídas) do Período | 14 | 730 | 743 | N | Preencher com zero |
| A41 | Houve Mudança de Domicílio | 1 | 744 | 744 | A | S=Sim, N=Não |
| A42 | Município Anterior | 7 | 745 | 751 | N | Código IBGE — informar caso possua mudança de domicílio |
| A43 | Data Inicial da Cidade Atual | 8 | 752 | 759 | DATA | DDMMAAAA — informar caso possua mudança de domicílio |
| A44 | Data Final da Cidade Atual | 8 | 760 | 767 | DATA | DDMMAAAA — informar caso possua mudança de domicílio |
| A45 | Data Inicial da Cidade Anterior | 8 | 768 | 775 | DATA | DDMMAAAA — informar caso possua mudança de domicílio |
| A46 | Data Final da Cidade Anterior | 8 | 776 | 783 | DATA | DDMMAAAA — informar caso possua mudança de domicílio |

Segmento âncora da declaração: identificação do contribuinte, apuração do imposto e informações adicionais (TARE, mudança de domicílio).

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
