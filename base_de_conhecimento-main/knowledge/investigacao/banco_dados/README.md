# Banco de Dados — ERP Filt (Homologação)

Pasta exclusiva para tudo relacionado ao banco MySQL de homologação do ERP
Filt, incluindo o catálogo de consultas reaproveitáveis em `consultas_sql/`
(ver `consultas_sql/README.md`) — antes ficava na raiz do projeto, movido
pra cá por ser especificamente sobre este banco.

## Como acessar

- Credenciais em `.env` (`ERP_DB_HOST`, `ERP_DB_PORT`, `ERP_DB_USER`,
  `ERP_DB_PASSWORD`, `ERP_DB_NAME` — deixado vazio de propósito, ver abaixo).
- Código de acesso: `core/pontes/database_helper.py`. Usuário só tem permissão
  `SELECT` + `SHOW VIEW` no servidor (sem escrita, reforçado também por
  `database_helper.executar_query_homologacao()`, que só aceita `SELECT`/`WITH`
  e nunca roda sem pedido explícito).

## Estrutura do servidor

Um único servidor MySQL 8.0 hospeda **~199 bancos**:

- **~189 bancos `CLIENTE_<numero>`** — um por cliente do ERP, mesmo schema
  replicado entre eles (~1.100-1.140 tabelas cada). `CLIENTE_0` é o
  banco-modelo/template (vazio, sem dado real) — os demais têm dado real
  (ex: `CLIENTE_100731` tem ~12.600 notas fiscais).
- **5 bancos de sistema, não-cliente:** `CONTROLE`, `JIRA`, `OAUTH`,
  `VIASELL`, `VIASOFT` — ainda não explorados/documentados.
- Bases internas do MySQL: `information_schema`, `mysql`, `mysql_audit`,
  `performance_schema`, `sys`.

Por isso `ERP_DB_NAME` fica vazio no `.env`: não há um banco único, é preciso
qualificar toda consulta com `NOME_DO_BANCO.tabela` (ex:
`CLIENTE_100731.NOTA_FISCAL`). **Não há como automatizar qual `CLIENTE_<numero>`
usar** — investigado e descartado (ver `PENDENCIAS.md`): o número varia de
banco pra banco sem nenhuma fonte confiável de mapeamento (nem nos bancos de
sistema do servidor, nem no Jenkins que provisiona o ambiente). **Sempre
confirme com a analista qual `CLIENTE_<numero>` usar antes de rodar qualquer
consulta** — nunca assuma ou reaproveite o número de outra tarefa.

## Schema mapeado

`schema/` — ver [indice.md](schema/indice.md). Gerado automaticamente por
[scripts/mapear_schema_erp.py](../../../scripts/mapear_schema_erp.py) a partir de
`information_schema` de um banco `CLIENTE_<numero>` real (usado só como
referência de estrutura, já que o schema é replicado entre os clientes). Cobre
hoje as tabelas centrais de fiscal (notas fiscais/tributação), contábil
(lançamentos/saldos), financeiro (contas a pagar/receber), SPED (ajustes de
apuração ICMS/IPI/PIS-COFINS) e dois cadastros de apoio (Pessoa, Item) — não é
o schema completo (~1.100 tabelas por banco), só o recorte relevante para
geração/validação de casos de teste (ver pendência original em
`CONTEXTO_PROJETO.md`).

**Não editar os arquivos em `schema/` manualmente** — rode o script de novo
para atualizar (ex: depois de uma migração de schema, ou para adicionar mais
tabelas ao mapeamento, edite a lista `GRUPOS` no script).

## Limitações conhecidas

- Mapeamento foi extraído de **um único tenant** (`CLIENTE_100731`) — schema
  deveria ser idêntico entre clientes (mesma versão de migração), mas isso não
  foi confirmado formalmente contra outro tenant.
- Cobre só as tabelas centrais dos domínios do projeto (`fiscal`, `contabil`,
  `financeiro`, `sped`) — não o schema inteiro (~1.100 tabelas/banco). Para
  mapear mais tabelas, adicione à lista `GRUPOS` em
  `scripts/mapear_schema_erp.py` e rode de novo.
