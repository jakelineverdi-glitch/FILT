---
id: efd_reinf-nota-tecnica-02-2026
titulo: "EFD-Reinf — Nota Técnica 02/2026"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - sped
  - efd_reinf

assuntos:
  - EFD-Reinf
  - R-4010
  - Nota técnica

tags:
  - efd_reinf
  - sped_reinf
  - r-4010
  - nota_tecnica

fonte:
  tipo: documento_oficial
  nome: "Nota Técnica EFD-Reinf 02/2026"
  versao: "ajuste sobre a versão 2.1.2 dos leiautes"
  atualizacao: "2026"

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# EFD-Reinf — Nota Técnica 02/2026

Ajustes nos leiautes da versão 2.1.2 da EFD-Reinf. Posterior ao [controle_alteracoes.md](../controle_alteracoes.md)
(2.1.2a → 2.1.2b) — ainda não incorporado a uma nova versão numerada do leiaute na data desta extração.

## Leiaute do R-4010

Campo `{tpIsencao}` do grupo `{rendIsento}`: inclusão do tipo de isenção **"12 - Lucros e dividendos
distribuídos nos termos do § 3º do art. 6º-A da Lei nº 9.250/1995"**.

Lista de valores válidos do campo `{tpIsencao}` após o ajuste: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 99.

Regra adicional: só é permitido informar [5, 6, 7, 11, 12] se o declarante for PJ
(`{ideContri/tpInsc}` = [1]).

Ver também: "Tabela 01 – Regras para utilização dos tipos de isenção" no Anexo I dos leiautes, e
[regras_validacao.md](../regras_validacao.md) para as regras nomeadas referenciadas no leiaute.

## "Tabela 01 – Natureza de Rendimentos" do Anexo I dos leiautes

a) **Exclusão** do tipo de isenção "5 - Valores pagos a titular ou sócio de microempresa ou empresa de
pequeno porte, exceto pró-labore, alugueis e serviços prestados" do código de natureza de rendimento
**"10001 – Rendimento decorrente do trabalho com vínculo empregatício"**, com vigência a partir de
**05/2026**.

- Vigência anterior (01/09/2023 a 30/04/2026): tipos de isenção válidos incluíam 1, 2, 3, 4, 5, 7, 8.
- Vigência nova (a partir de 01/05/2026): tipos de isenção válidos passam a ser 1, 2, 3, 4, 5, 7, 8
  (sem o "5" listado como deduções, conforme tabela do ajuste — conferir a tabela completa no PDF fonte
  ao implementar, a nota técnica traz duas linhas de vigência para o mesmo código 10001).

b) **Inclusão** do tipo de isenção "12 – Lucros e dividendos distribuídos nos termos do § 3º do art. 6º-A
da Lei nº 9.250/1995" no código de natureza de rendimento **"12001 – Lucro e dividendo"**, com vigência a
partir de **01/2026**.

## Riscos para testes

- Testar o preenchimento do campo `{tpIsencao}` = 12 no R-4010 para períodos de apuração a partir de
  01/2026, e a rejeição desse valor para períodos anteriores.
- Testar que o valor "5" no código de natureza de rendimento 10001 passa a ser rejeitado a partir do
  período de apuração 05/2026 (regra de vigência por período, não por data de envio).
- Conferir se o cadastro de naturezas de rendimento do ERP já reflete as duas janelas de vigência do
  código 10001 (antes e depois de 05/2026) e do código 12001 (antes e depois de 01/2026) — risco de o
  cadastro estar com regra única sem quebra por vigência.

## Conhecimentos relacionados

> A preencher posteriormente.
