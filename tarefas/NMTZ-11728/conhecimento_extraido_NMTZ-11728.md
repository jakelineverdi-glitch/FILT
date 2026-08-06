---
chave: NMTZ-11728
---

# Conhecimento extraído — NMTZ-11728

> Preenchido só quando esta tarefa revelar algo reaproveitável em
> `knowledge/` (regra de negócio, rotina->área, etc.) — a maioria das
> tarefas não gera nada aqui. Ver `core/orquestradores/knowledge_extractor.py`
> para o fluxo de extração (rotina + nota).

## Regra de negócio extraída

**Rotina:** SPED Fiscal / Natureza de Operação / Movimentação de Estoque.

**Nota:** o Local de Estoque informado no item da nota fiscal não indica se houve
movimentação física — todo item tem um Local de Estoque, com ou sem movimentação. O que
determina se o sistema gera de fato o registro em `ESTOQUE_MOVIMENTO` é o vínculo da Natureza
de Operação com Tipo de Saldo de Estoque "FÍSICO" (mesma lógica usada no cálculo do IND_MOV do
registro C170). Publicado em
[knowledge/dominio/fiscal/regra-vinculo-natureza-operacao-movimentacao-fisica-estoque.md](../../knowledge/dominio/fiscal/regra-vinculo-natureza-operacao-movimentacao-fisica-estoque.md).
