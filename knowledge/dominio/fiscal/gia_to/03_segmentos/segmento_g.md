---
id: gia_to-segmento-g
titulo: "Segmento G — Informações dos Encerrantes das Bombas de Combustíveis"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - fiscal
  - gia_to

assuntos:
  - GIA-TO
  - GIAM
  - ICMS
  - Segmento G

tags:
  - gia_to
  - giam
  - icms
  - segmento_g

fonte:
  tipo: documento_oficial
  nome: "Leiaute Arquivo Texto GIAM Eletrônica"
  versao: "10.0"
  atualizacao: "27 de novembro de 2019 (Anexo III à Portaria SEFAZ TO nº 1.392/2019)"
  pagina_inicio: 10

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Segmento G

## Descrição

Informações dos Encerrantes das Bombas de Combustíveis

## Campos

| Campo | Descrição | Tamanho | Posição Inicial | Posição Final | Formato | Observações |
|---|---|---|---|---|---|---|
| G1 | Segmento | 1 | 1 | 1 | A | =G |
| G2 | Inscrição Estadual | 9 | 2 | 10 | N |  |
| G3 | Período de Referência | 6 | 13 | 18 | N | MMAAAA |
| G4 | Retificação | 2 | 19 | 20 | N |  |
| G5 | Número de Série da Bomba | 20 | 21 | 40 |  |  |
| G6 | Número do Bico | 2 | 41 | 42 | N |  |
| G7 | Código do Produto | 10 | 43 | 52 |  | Verificar Tabela de Produtos (3.6.1) |
| G8 | Encerrante Inicial | 10 | 53 | 62 |  | Desconsiderar as casas decimais |
| G9 | Encerrante Final | 10 | 63 | 72 |  | Desconsiderar as casas decimais |
| G10 | Volume Comercializado Sem Intervenção | 10 | 73 | 82 |  | Desconsiderar as casas decimais |
| G11 | Volume Comercializado Com Intervenção | 10 | 83 | 92 |  | Desconsiderar as casas decimais |

Obrigatório só para contribuintes CNAE 4731-8/00 (Comércio Varejista de Combustíveis para Veículos Automotores). Tabela de Produtos (campo G7): 0000000001=Gasolina Automotiva, 0000000002=Álcool Carburante Hidratado, 0000000003=Óleo Diesel.

## Regras de validação

> A preencher a partir das regras de validação da GIA-TO.

## Riscos para testes

> A preencher após análise de QA.

## Cenários de teste

> A preencher após análise de QA.

## Conhecimentos relacionados

> A preencher posteriormente.
