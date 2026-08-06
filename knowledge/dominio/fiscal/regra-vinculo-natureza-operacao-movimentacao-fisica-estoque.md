---
id: fiscal-vinculo-natureza-operacao-movimentacao-fisica-estoque
titulo: "Vínculo da Natureza de Operação com Tipo de Saldo de Estoque \"FÍSICO\" determina a movimentação física de estoque, não o Local de Estoque informado no item"
tipo: REGRA_NEGOCIO
status: PENDENTE

dominio:
  - fiscal

assuntos:
  - Natureza de Operação
  - Movimentação de estoque
  - SPED Fiscal (EFD ICMS/IPI)
  - Registro C170 / IND_MOV

tags:
  - natureza_operacao
  - estoque
  - sped_fiscal
  - ind_mov

fonte:
  tipo: tarefa_jira
  chave: NMTZ-11728
  descricao: "Investigação de bugs/validação da correção do campo IND_MOV do registro C170"

criado_em: 2026-08-06
atualizado_em: 2026-08-06
---

# Vínculo da Natureza de Operação com Tipo de Saldo de Estoque "FÍSICO"

## Descrição

Todo item de nota fiscal tem um Local de Estoque informado (`NOTA_FISCAL_ITEM.ID_LOCAL_ESTOQUE`),
independentemente de a operação ter ou não movimentação física de estoque. **Ter Local de
Estoque preenchido no item não significa que o sistema gerou movimentação física** — é só o
local pretendido/configurado, existe em toda nota.

O que decide se a movimentação física é de fato gerada é a **Natureza de Operação** da nota:
seu Tipo de Natureza de Operação precisa estar vinculado, via Tipo de Movimentação de Estoque,
a um Tipo de Saldo de Estoque = "FÍSICO" (tabelas de referência compartilhadas, schema
`VIASOFT`: `TIPO_NATUREZA_OPERACAO` → `TIPO_MOVIMENTACAO_ESTOQUE` → `TIPO_SALDO_ESTOQUE`).

Só quando esse vínculo existe o sistema cria de fato o(s) registro(s) em `ESTOQUE_MOVIMENTO`
(ligados à nota via `ESTOQUE_MOVIMENTO_NOTA_FISCAL_ITEM`). Sem o vínculo, nenhum registro é
criado em `ESTOQUE_MOVIMENTO`, mesmo com Local de Estoque configurado no item.

## Evidência (verificada em banco real, `CLIENTE_101161`)

| Nota | Natureza de Operação | Vínculo FÍSICO | Local de Estoque no item | Registro em `ESTOQUE_MOVIMENTO`? |
|---|---|---|---|---|
| Compra de Material de Uso e Consumo | Não Movimenta Estoque - Entrada | Não | Sim (informado) | Nenhum |
| Compra de Combustível | Não Movimenta Estoque - Entrada | Não | Sim (informado) | Nenhum |
| Compra de Mercadoria | Compra - Entrada | Sim | Sim (informado) | Gerado (entrada + saída, com `ID_TIPO_SALDO_ESTOQUE` = FÍSICO e DISPONÍVEL) |

## Por que isso é reaproveitável

É exatamente essa mesma lógica de vínculo (Natureza de Operação → Tipo de Saldo de Estoque
"FÍSICO") que determina o valor do campo IND_MOV do registro C170 do SPED Fiscal (EFD
ICMS/IPI) — ver `sped/src/main/resources/nativeQuery/fiscal/blocoC/getRegistroC170.sql`. Útil
para qualquer investigação futura sobre "por que este item não movimentou estoque" ou "por
que o IND_MOV está diferente do esperado": não adianta checar o cadastro do item/Local de
Estoque, o ponto de verificação certo é o vínculo da Natureza de Operação usada na nota.

## Consulta reaproveitável

Ver [natureza-operacao-vinculo-fisico](../../investigacao/banco_dados/consultas_sql/natureza-operacao-vinculo-fisico.md)
no catálogo de consultas — mesma lógica de junção usada pra confirmar o vínculo.

## Como validar isso sem acessar o banco (rotina do sistema)

**Recomendado — Relatórios » Estoque » Ficha Estoque.** Filtre por Empresa, Estabelecimento,
Item e período. Para cada movimentação no período, mostra Data de Movimentação, Natureza de
Operação e Documento. **Validado na prática (2026-08-06):** só retorna os documentos/notas que
de fato geraram movimentação — notas cuja Natureza de Operação não tem vínculo com "FÍSICO"
simplesmente não aparecem na ficha, mesmo o item tendo Local de Estoque informado. Bate
exatamente com o que `ESTOQUE_MOVIMENTO` mostra no banco.

Alternativa que existe mas **não funcionou na prática** (2026-08-06, mesmo item, mesmo
período): **Relatórios » Estoque » Movimentação do item.** Em teoria deveria mostrar o mesmo
tipo de informação (abas "Notas Fiscais de Entrada"/"Saída", "Movimentação por Local"), mas no
teste real o item não apareceu mesmo havendo movimentação confirmada no banco para ele no
período filtrado. Causa não confirmada — suspeita de filtro implícito de
Estabelecimento/Filial na tela (a Ficha Estoque pede Estabelecimento explicitamente no filtro;
a Movimentação do Item, pela documentação, não pede). Não descartar essa rotina, mas preferir
a Ficha Estoque até essa causa ser confirmada.

**Atenção à data a informar no filtro (vale para ambos os relatórios):** o relatório usa a
**Data de Entrada/Saída** da nota (`NOTA_FISCAL.DATA_ENTRADA_SAIDA`), não a Data de Emissão —
é essa data que vira `ESTOQUE_MOVIMENTO.DATA_MOVIMENTACAO`. As duas podem ser diferentes (ex:
nota emitida em 30/04 mas com entrada/saída registrada em 06/05) — se filtrar só pela data de
emissão, pode não encontrar a movimentação mesmo ela existindo. Ao validar, sempre alargue o
período pra cobrir a Data de Entrada/Saída, não só a Data de Emissão.

Relatório relacionado, mas menos direto pra esse tipo de checagem pontual: **Relatórios »
Estoque » Consulta estoque** (mostra só a posição/saldo atual do item, não o histórico de
movimentações por nota).

## Conhecimentos relacionados

- Tarefa [NMTZ-11728](../../../tarefas/NMTZ-11728/tarefa_NMTZ-11728.md) (correção do IND_MOV do C170)
