---
chave: NMTZ-11728
---

# Consultas usadas — NMTZ-11728

> Não copie a query aqui. Referencie a consulta reaproveitável em
> `knowledge/investigacao/banco_dados/consultas_sql/` (ver
> `consultas_sql/README.md`) e anote os parâmetros específicos usados nesta
> tarefa. Se a consulta ainda não existe no catálogo, crie ela lá primeiro.
>
> ```
> - [Nome da consulta](../../knowledge/investigacao/banco_dados/consultas_sql/nome-da-consulta.md) — parâmetros usados: ...
> ```

- [Vínculo da Natureza de Operação com Tipo de Saldo de Estoque "FÍSICO"](../../knowledge/investigacao/banco_dados/consultas_sql/natureza-operacao-vinculo-fisico.md) — banco: `CLIENTE_101161`; notas verificadas: 87278, 176309, 853683, 904, 499065, 303745, 122111, 18217, 18215, 18225, 5566; período: 04/2026-05/2026. Confirmou que todos os itens com IND_MOV=0 no arquivo pós-correção têm Natureza de Operação vinculada a Tipo de Saldo de Estoque "FÍSICO" (Compra/Transferência de mercadoria), e todos com IND_MOV=1 não têm esse vínculo (Compra de material de uso/consumo, Compra de combustível) — valida os Casos de Teste 01 e 02.

- [Vínculo da Natureza de Operação com Tipo de Saldo de Estoque "FÍSICO"](../../knowledge/investigacao/banco_dados/consultas_sql/natureza-operacao-vinculo-fisico.md) — banco: `CLIENTE_101161`; mesma lógica de vínculo, mas aplicada sem filtro de documento para levantar, por período (`DATE_FORMAT(DATA_EMISSAO,'%Y-%m')`), a contagem de notas com e sem vínculo físico — usada para achar um período com pelo menos 4 notas de cada tipo, para o Caso de Teste 04 (opcional). Único período com essa condição: **05/2026** (665 notas com vínculo físico, exatamente 4 sem vínculo). Notas selecionadas:
  - Sem vínculo físico (IND_MOV=1 esperado): 37 (07/05, Entrada, Aquisição Serviços de Terceiros), 41 (06/05, Entrada, Aquisição Serviços de Terceiros), 37533 (02/05, Entrada, Compra de Combustível), 1 (18/05, Saída, Prestação de Serviços - Emissão Própria).
  - Com vínculo físico (IND_MOV=0 esperado): 904 (07/05, Entrada, Compra de Mercadoria — já usada nos Casos 01/02), 1412, 1413, 1414 (04/05, Saída, Venda de Mercadoria Consumidor Final - NFCe).
