---
chave: NMTZ-11218
---

# Consultas usadas — NMTZ-11218

> Não copie a query aqui. Referencie a consulta reaproveitável em
> `knowledge/investigacao/banco_dados/consultas_sql/` (ver
> `consultas_sql/README.md`) e anote os parâmetros específicos usados nesta
> tarefa. Se a consulta ainda não existe no catálogo, crie ela lá primeiro.
>
> ```
> - [Nome da consulta](../../knowledge/investigacao/banco_dados/consultas_sql/nome-da-consulta.md) — parâmetros usados: ...
> ```

- [Configuração REINF da Natureza de Operação](../../knowledge/investigacao/banco_dados/consultas_sql/configuracao-reinf-natureza-operacao.md) — parâmetros usados: termo_busca=REINF, banco=CLIENTE_101841 (homologação). Resultado: natureza `ID_NATUREZA_OPERACAO=138`, `DESCRICAO='REINF '`, `TIPO_DOCUMENTO='LANCAMENTO_FINANCEIRO'`. Só `FATO_GERADOR='PAGAMENTO'` gravado; `ID_NATUREZA_RENDIMENTOS`, `TIPO_ISENCAO` e `ID_CODIGO_RECEITA_FEDERAL_IRRF` estão `NULL` — indica que nem todos os campos do card Sped Reinf estão sendo persistidos no cadastro dessa natureza.
