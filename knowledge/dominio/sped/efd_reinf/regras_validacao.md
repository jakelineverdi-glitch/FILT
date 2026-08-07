---
id: efd_reinf-regras-validacao
titulo: "EFD-Reinf — Regras de validação (Anexo II)"
tipo: DOCUMENTACAO
status: APROVADO

dominio:
  - sped
  - efd_reinf

assuntos:
  - EFD-Reinf
  - Regras de validação

tags:
  - efd_reinf
  - sped_reinf
  - regras_validacao

fonte:
  tipo: documento_oficial
  nome: "Anexo II dos leiautes da EFD-Reinf – Regras de validação"
  versao: "2.1.2b"
  atualizacao: "outubro de 2025"

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# EFD-Reinf — Regras de validação (Anexo II)

Cada evento do leiaute (ver [02_eventos/](02_eventos/)) referencia uma ou mais destas regras nomeadas
(ex: "Campo {email} — Regra de validação: REGRA_EMAIL_VALIDO"). Esta tabela centraliza a descrição de
cada regra, para não repetir o texto em cada evento.

| Nome da regra | Descrição |
|---|---|
| REGRA_AQUISPRODUCAO_ESTAB | Não é permitido o envio de mais de um evento num mesmo período de apuração para um mesmo "estabelecimento adquirente", exceto se for para retificação de evento enviado anteriormente. |
| REGRA_BLOQUEIA_CNAE | Se {ideContri/tpInsc} = [1] (CNPJ), o CNPJ indicado em {ideContri/nrInsc} não poderá ter CNAE de fundo ou clube de investimento: 6499-9/01, 6470-1/01 ou 6470-1/02. |
| REGRA_BLOQUEIA_CNPJ_NAT_JURID | Se {ideContri/tpInsc} = [1] (CNPJ), o CNPJ indicado em {ideContri/nrInsc} não poderá ter natureza jurídica de: 119-8 (Comissão polinacional), 212-7 (SCP), 228-3 (Consórcio de empregadores), 303-4 (Serviço notarial/registral), 310-7 (Comissão de conciliação prévia), 321-2 (Fundação/associação domiciliada no exterior), 323-9 (Comunidade indígena), 324-7 (Fundo privado), 329-8 (Frente plebiscitária/referendária), 402-2 (Segurado especial), 408-1 (Contribuinte individual), 409-0 (Candidato a cargo político eletivo), 411-1 (Leiloeiro), 412-0 (Produtor rural PF). |
| REGRA_COMPAT_CLASSTRIB | O evento R-2055 (Aquisição de produção rural) não é permitido se {classTrib} = [22]. |
| REGRA_EMAIL_VALIDO | Formato `<prefixo>@<domínio>`; caracteres permitidos A-Z/a-z/0-9/-/@/./_; prefixo com 2-50 caracteres, sem `@` nas pontas, sem espaço, sem `\|`, sem `..`, `@.` ou `.@` consecutivos; domínio no formato `<nome>.<categoria>.<país>` (país opcional para alguns domínios); nome com 2-26 caracteres, sem só números, sem hífen nas pontas. |
| REGRA_EVE_ASSOCDESP | Para recepção do evento, a {classTrib} informada no evento R-1000 deve ser [11, 99] (associação desportiva com clube de futebol profissional / pessoas jurídicas em geral). |
| REGRA_EVE_ASSOCDESP_PER | Não é permitida, num mesmo evento, repetição de um {cnpjOrigRecurso} (CNPJ da empresa que repassou recursos). |
| REGRA_EVE_BENEF | Não é permitido mais de um evento no mesmo período de apuração para um mesmo beneficiário ({cpfBenef}/{cnpjBenef}) e mesmo {ideEvtAdic}. |
| REGRA_EVE_COMERC_PROD_RURAL | Não é permitido mais de um evento no mesmo período de apuração pelo mesmo estabelecimento. |
| REGRA_EVE_CPRB | Não é permitido mais de um evento no mesmo período de apuração pelo mesmo estabelecimento. |
| REGRA_EVE_IND_RETIFICACAO | Se {indRetif} = [2] (retificação), o número do recibo do evento a ser retificado deve referir-se a um evento válido (não excluído/retificado), do mesmo tipo, mesmo período de apuração e mesma chave. |
| REGRA_EVE_PERMITE_EXCLUSAO | Se o evento periódico a excluir pertence a período já fechado (R-2099/R-4099), a exclusão só é aceita se o movimento estiver reaberto: (a) via R-2098 para série R-2000 (R-2010 a R-2060); (b) via R-4099 com indicativo de reabertura para série R-4000 (R-4010 a R-4080). |
| REGRA_EVE_VALIDA_ESTAB_ADIC | Não é permitido mais de um evento no mesmo período de apuração para o mesmo estabelecimento e mesmo {ideEvtAdic}, exceto retificação. |
| REGRA_EVE_VALIDO_ESTAB | Não é permitido mais de um evento no mesmo período de apuração para o mesmo estabelecimento, exceto retificação. |
| REGRA_EVE_VALIDO_PREST | Idem, considerando também o prestador. |
| REGRA_EVE_VALIDO_TOMAD | Idem, considerando também o tomador. |
| REGRA_EXISTE_INFO_CONTRIBUINTE | O evento só é aceito se existir R-1000 vigente para o {perApur} informado (período entre {iniValid} e {fimValid} do R-1000). |
| REGRA_FUNDO_CLUBE_INVEST | CNPJ de fundo/clube de investimento deve: (a) pertencer à CNAE 6499-9/01, 6470-1/01, 6470-1/02 ou 6470-1/03; (b) não estar "baixado" (situação=8) ou "nulo" (situação=1) no início de validade do R-1050; declarante deve ser PJ de direito privado (grupo 2 da tabela de naturezas jurídicas). |
| REGRA_INFO_PERIODO_CONFLITANTE | Em {inclusao}/{alteracao}, não pode haver outro registro com período conflitante. |
| REGRA_INFO_VALIDA_DTINICIAL | Em arquivo de PJ, {iniValid} deve ser igual ou posterior à data de início de atividades da empresa no CNPJ. |
| REGRA_INFO_VALIDA_RAIZ_CNPJ | Regra geral: CNPJ do contribuinte informado com 8 dígitos (raiz). Exceção — órgãos públicos da administração direta federal (natureza jurídica 101-5, 104-0, 107-4, 116-3): CNPJ completo (14 dígitos), cada CNPJ tratado como contribuinte diferente. |
| REGRA_NOME_VALIDO | Só caracteres [a-z]/[A-Z]/acentuados/espaço; sem `\|`; máx. 70 caracteres; máx. 15 partes; sem 3+ caracteres iguais consecutivos (exceto "III"); sem parte do nome com 21+ caracteres consecutivos sem espaço. |
| REGRA_NOME_VALIDO_EXT | Nome de beneficiário no exterior: 1-70 caracteres, ao menos 1 alfabético; caracteres especiais válidos `/ , . - @ : & * + _ < > ( ) ! ? ' $ % espaço`; sem espaço nas pontas; sem 4+ caracteres especiais repetidos. |
| REGRA_PERMITE_ALT_EXCL_CODSUSP | Não pode haver alteração/exclusão de {nrProc}+{codSusp} em uso em outro evento. |
| REGRA_REABERT_VALIDA_PER_APUR_2000 | Recepção do R-2098 exige evento de encerramento válido (R-2099) para o período indicado. |
| REGRA_REABERT_VALIDA_PER_APUR_4000 | Reabertura da série R-4000 exige que o movimento esteja fechado no período indicado (fechamento/reabertura via R-4099, campo {fechRet}). |
| REGRA_SCP | CNPJ de SCP: (a) não pode ser PJ inapta (situação=4); (b) não pode estar "baixado"/"nulo" antes do mês/ano do evento; (c) se baixado, {perApur} deve ser igual ou anterior ao mês/ano da baixa. Declarante (R-1000) deve ser PJ de direito privado fora do grupo 1 de naturezas jurídicas, ou pessoa física. |
| REGRA_TABGERAL_ALTERACAO_PERIODO_CONFLITANTE | Em alteração de período de validade, não pode existir outro registro com mesma chave em período conflitante. |
| REGRA_TABGERAL_EXISTE_REGISTRO_ALTERADO | Em alteração, deve existir registro com o mesmo código e período de validade informados. |
| REGRA_TABGERAL_EXISTE_REGISTRO_EXCLUIDO | Em exclusão, deve existir registro com o mesmo código e período de validade informados. |
| REGRA_TABGERAL_INCLUSAO_PERIODO_CONFLITANTE | Em inclusão, não pode existir outro registro com a mesma chave em período conflitante. |
| REGRA_TAB_PERMITE_EXCLUSAO | Em {exclusao}, o registro deve existir e só pode ser excluído se nenhum evento enviado anteriormente fizer referência a ele. |
| REGRA_TAB_PERMITE_EXCLUSAO_1050 | Em {exclusao} do R-1050, o registro identificado pelo período de validade deve existir. |
| REGRA_TAB_VALIDA_DT_FUTURA | Informações de tabela não podem ter data de início/fim de validade posterior à data de envio do evento. |
| REGRA_VALIDA_BENEF | Não é permitido mais de um evento no mesmo período de apuração para o mesmo estabelecimento, beneficiário e {ideEvtAdic}, exceto retificação. |
| REGRA_VALIDA_CONTRIBUINTE | Se CNPJ: não pode ser PJ inapta por "Inexistência de Fato" (motivo=15); se baixado, {perApur} ≤ mês/ano da baixa; não pode estar anulado. Se CPF: não pode estar cancelado no mês/ano do {perApur}. |
| REGRA_VALIDA_FONTPAG | Não é permitido mais de um evento no mesmo período de apuração para o mesmo estabelecimento e fonte pagadora, exceto retificação. |
| REGRA_VALIDA_ID_EVENTO | Id do evento = 36 caracteres: `IDTNNNNNNNNNNNNNNAAAAMMDDHHMMSSQQQQQ` — ID (fixo "ID"), T (1=CNPJ/2=CPF), N (CNPJ/CPF do contribuinte, 8 ou 14 posições + zeros à direita), AAAAMMDD (data de geração), HHMMSS (hora de geração), QQQQQ (sequencial, incrementado só em colisão de mesma data/hora). |

## Conhecimentos relacionados

> A preencher posteriormente.
