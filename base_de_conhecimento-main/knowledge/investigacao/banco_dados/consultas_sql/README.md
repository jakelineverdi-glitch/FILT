# Catálogo de Consultas SQL

Consultas reaproveitáveis contra o banco do ERP (homologação, somente
leitura — ver `core/pontes/database_helper.py`), documentadas uma vez e
referenciadas por várias tarefas em `tarefas/<CHAVE>/consultas_bd_<CHAVE>.md`.

Isso evita reescrever a mesma query em cada tarefa e, com o tempo, vai
documentando organicamente o schema real do ERP (tabelas/colunas), que
ainda não foi levantado formalmente (ver `CONTEXTO_PROJETO.md`).

## Como adicionar uma consulta nova

Crie um arquivo `<nome-da-consulta>.md` aqui, seguindo o modelo:

```markdown
---
id: nome-da-consulta
titulo: O que essa consulta verifica
dominio:
  - area (ex: contabil, fiscal, sped)
criado_em: AAAA-MM-DD
validado_em: AAAA-MM-DD
---

# Título da consulta

## Objetivo

O que essa consulta responde/valida.

## Query

\`\`\`sql
SELECT ...
\`\`\`

## Parâmetros

- nome_do_parametro: o que é

## Tabelas envolvidas

- tabela_x: o que representa
```

## Como referenciar numa tarefa

No `consultas_bd_<CHAVE>.md` da tarefa, linke a consulta usada e anote os
parâmetros específicos daquela execução — não copie a query de novo:

```markdown
- [Nome da consulta](../../knowledge/investigacao/banco_dados/consultas_sql/nome-da-consulta.md) — parâmetros usados: conta=1.1.01.001, período=jan/2026
```
