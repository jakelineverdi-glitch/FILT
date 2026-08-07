---
id: efd_reinf-referencias-complementares
titulo: "EFD-Reinf — Referências complementares (não transcritas integralmente)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - sped
  - efd_reinf

assuntos:
  - EFD-Reinf
  - Referências

tags:
  - efd_reinf
  - sped_reinf
  - referencias

fonte:
  tipo: documento_oficial
  nome: "Anexo I dos leiautes da EFD-Reinf – Tabelas; Manual de orientação do usuário da EFD-Reinf"
  versao: "2.1.2b (Anexo I) / 2.1.2.1 (Manual do usuário)"
  atualizacao: "outubro de 2025 (Anexo I) / agosto de 2023 (Manual do usuário)"

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# EFD-Reinf — Referências complementares

Estes dois documentos ficam em `fonte/efd-reinf/`, mas **não foram transcritos campo a campo** para
Markdown — são tabelas de código extensas (Anexo I) ou um guia de processo/negócio muito longo (Manual do
usuário), com baixo retorno por transcrição integral comparado ao leiaute dos eventos (já extraído em
[02_eventos/](02_eventos/)). Consulte o PDF fonte diretamente quando a tarefa exigir um código específico
dessas tabelas; se um código citado numa tarefa não bater com o que está aqui resumido, sinalizar e reabrir
o PDF fonte antes de seguir (mesmo princípio do gatilho de remapeamento de schema do ERP, ver `CLAUDE.md`).

## Anexo I dos leiautes da EFD-Reinf – Tabelas (`Leiautes da EFD-Reinf versão 2.1.2b - Anexo I - Tabelas.pdf`, 71 páginas)

Tabelas de código referenciadas pelos campos dos eventos (ex: campo `{natRendimento}` do R-4010/R-4020
usa a Tabela 01):

- **Tabela 01 – Natureza de Rendimentos** (p. 3-15) — códigos de natureza de rendimento (ex: 10001, 12001),
  organizados por grupo (10 - Rendimento do Trabalho e da Previdência Social, 12 - Rendimento do Capital,
  etc.), com colunas de FCI, 13º, RRA, deduções aplicáveis, rendimento isento, país exterior PF/PJ,
  declarante, tributo (IR) e vigência (início/fim). Tem entradas com vigência quebrada por data — ver
  [notas_tecnicas/nota_tecnica_02_2026.md](notas_tecnicas/nota_tecnica_02_2026.md) para o ajuste mais
  recente conhecido (códigos 10001 e 12001).
- **Tabela 02 – Forma de tributação sobre rendimentos de beneficiários domiciliados no exterior** (p. 16)
- **Tabela 03 – Informações relativas a rendimentos de beneficiários domiciliados no exterior** (p. 17)
- **Tabela 06 – Classificação de serviços prestados mediante cessão de mão de obra/empreitada** (p. 18)
- **Tabela 07 – Países** (p. 19-23)
- **Tabela 08 – Classificação tributária** (p. 24) — valores do campo `{classTrib}` usado em vários eventos
  (ex: R-1000, referenciado por REGRA_EVE_ASSOCDESP e REGRA_COMPAT_CLASSTRIB em
  [regras_validacao.md](regras_validacao.md))
- **Tabela 09 – Códigos de atividades, produtos e serviços sujeitos à CPRB** (p. 25-70)
- **Tabela 10 – Eventos da EFD-Reinf** (p. 71) — lista consolidada dos eventos (mesma lista já coberta em
  [02_eventos/](02_eventos/), sem detalhamento de campos).

## Manual de orientação do usuário da EFD-Reinf (`Manual de orientação do usuário efd-reinf.pdf`, 186 páginas, versão 2.1.2.1 — anexo à versão 2.1.2 dos leiautes, aprovados pelo ADE Cofis nº 23/2023)

Guia de processo/negócio (não é especificação de leiaute — complementa, não substitui,
[02_eventos/](02_eventos/)). Sumário (Capítulo I – Informações Gerais, Capítulo II – Informações
técnicas, Capítulo III – Orientações específicas por evento) cobre, entre outros:

- Quem é obrigado a adotar a EFD-Reinf (cap. I, item 2)
- Relação dos eventos e pré-requisitos entre eles (cap. I, item 5) — útil para entender dependências
  (ex: REGRA_EXISTE_INFO_CONTRIBUINTE exige R-1000 vigente antes de outros eventos)
- Empresa "Baixada" (cap. I, item 6)
- Autenticação no acesso à EFD-Reinf (cap. I, item 8)
- Identificadores (cap. I, item 10)
- **Retificações e alterações** (cap. I, item 11) e **Exclusões** (cap. I, item 12) — processo de negócio
  por trás das regras REGRA_EVE_IND_RETIFICACAO / REGRA_EVE_PERMITE_EXCLUSAO já resumidas em
  [regras_validacao.md](regras_validacao.md)
- **Regras de arredondamento de retenções** (cap. I, item 13) — relevante para casos de teste de valores
  calculados
- Órgãos Públicos (OP) (cap. I, item 14)
- Orientações específicas por evento (cap. III) — exemplos de preenchimento por evento, complementares ao
  leiaute técnico já extraído

## Evento R-4010.xlsx (`fonte/efd-reinf/Evento R-4010.xlsx`)

Planilha de exemplo/apoio para o evento R-4010 (Pagamentos/créditos a beneficiário pessoa física) — não
convertida para Markdown (formato tabular, mais útil aberta diretamente no Excel/LibreOffice quando
necessário).

## Conhecimentos relacionados

> A preencher posteriormente.
