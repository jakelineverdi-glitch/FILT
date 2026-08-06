# Pedidos ainda não implementados

Registro de pedidos do usuário que ainda não existem no projeto (funcionalidade,
script, integração, extração, fluxo etc.). Serve para não perder o pedido caso a
decisão de implementar seja adiada — consultar depois para decidir se implementa
ou ajusta algo.

Cada entrada: data da sessão, o que foi pedido, e contexto suficiente para decidir depois.

---

## [RESOLVIDO] (2026-08-06) Validar a geração de casos de teste

Usuária trouxe o prompt equivalente de outro projeto (Filt) já validado em
produção e uma lista concreta de violações reais encontradas na geração da
NMTZ-10629 (palavras vagas, título "Validar que...", tabela dentro do Gherkin, 9
sub-abas sem caso, fórmula sem resultado calculado). Implementado nesta sessão:

- `core/gerenciadores/test_validator.py`: 4 novas checagens determinísticas
  (título proibido e tabela em Gherkin como erro; palavras vagas e
  quase-duplicação como aviso) — testadas contra o arquivo real da NMTZ-10629
  (bate exatamente com os problemas relatados) e contra o da NMTZ-11728 (sem
  falso positivo bloqueante).
- `prompts/bdd.md`: regras explícitas para as 4 checagens acima + REGRA CRÍTICA 6
  (lista enumerada de sub-abas/filtros gera 1 caso por item — causa raiz real do
  gap das 9 sub-abas, confirmada no snapshot bruto da tarefa, não era problema de
  Confluence nem de campo do Jira) + reforço da REGRA CRÍTICA 2 (transcrever o
  resultado calculado, não só a fórmula).
- `core/pontes/knowledge_index.py` (novo): liga o Confluence já sincronizado
  (`knowledge/confluence/`, 382 páginas) ao pipeline de geração — antes
  `trechos_conhecimento` ficava sempre vazio. Testado ponta a ponta com
  `context_manager.montar_contexto("NMTZ-10629")`.
- `core/pontes/jira_adapter.py`: fallback `fields=*all` (com denylist de
  metadados irrelevantes) quando o tipo da issue não é Melhoria/Bug — antes só
  logava aviso e seguia com os mesmos 9 campos fixos.

**Limitação residual conhecida (ainda pendente):** o mapeamento de campos do
Jira (`jira_adapter.CAMPOS`) só foi validado ponta a ponta uma vez (NMTZ-8105) —
falta confirmar contra uma tarefa real com múltiplos "Plano de teste" numerados
que `customfield_10059` carrega todos eles.

---

## [RESOLVIDO PARCIALMENTE] (2026-08-06) Definir e registrar as etapas do processo de teste + validador de casos executados

Definição e formato decididos com a usuária nesta sessão — ver `CONTEXTO_PROJETO.md`
seção 14 para o desenho completo. Resumo:
- As 3 etapas do processo (Homologação AT → Homologação Master → Produção),
  URLs de cada uma, e a regra de que a geração de casos só ocorre na 1ª etapa,
  agora estão documentadas formalmente em `CONTEXTO_PROJETO.md` (antes só
  implícito, espalhado entre `bdd.md`, `jira.md` e `CLAUDE.md`).
- Novo arquivo `execucao_<CHAVE>.md` (gerado por `criar_pasta_tarefa.py`)
  registra, por tarefa, o status de cada caso em cada um dos 3 estágios.
- `bugs_<CHAVE>.md` ganhou os campos Data encontrada/Estágio/O que vai ser
  feito, + seção de Observações para reincidência dentro da mesma tarefa.

**Ainda falta (não feito nesta sessão):**
- Um **validador determinístico** (nos moldes de `test_validator.py`) para
  `execucao_<CHAVE>.md` — hoje é só formato/template, sem checagem automática
  (ex.: exigir data quando status não é "Pendente", bloquear se faltar link de
  evidência num caso reprovado, etc.).
- **Bugs recorrentes entre tarefas diferentes** (não dentro da mesma tarefa) —
  não existe índice/busca que cruze o conteúdo de `bugs_<CHAVE>.md` entre
  tarefas distintas. Ainda não decidido com a usuária se/como resolver.

---

## [DESCARTADO] (2026-08-06) Identificar automaticamente qual banco `CLIENTE_<numero>` corresponde a uma tarefa

O servidor MySQL do ERP tem ~189 bancos `CLIENTE_<numero>` (um por cliente, ver
`knowledge/investigacao/banco_dados/README.md`) e nenhum deles é "o banco de homologação" — hoje não
há nenhum jeito automático de saber qual `CLIENTE_<numero>` usar ao verificar
uma tarefa nova (a usuária escolhe manualmente hoje).

**Investigação feita nesta sessão (via `database_helper.executar_query_homologacao`, só leitura):**
- `CONTROLE` (banco de sistema) tem só 3 tabelas (`CHAVE_SEQUENCIA`, `OUTBOX`, `TASK`) — nenhuma
  relacionada a mapeamento cliente↔ambiente. Descartado como fonte.
- `VIASELL.CLIENTE.ID` **é** o número do `CLIENTE_<numero>` (confirmado: `ID=101161` →
  `FANTASIA='CLIENTE_101161'`, o banco já usado na NMTZ-11728).
- `VIASELL.AUTOMACAO_BACKUP` registra cópias de banco entre ambientes
  (`ID_CLIENTE_ORIGEM`/`ID_CLIENTE_DESTINO`, `AMBIENTE_ORIGEM`/`AMBIENTE_DESTINO` =
  `HOMOLOGACAO`/`PRODUCAO`/etc., `RAZAO_SOCIAL_DESTINO`). Em alguns registros o nome do destino
  inclui a chave da tarefa (ex.: `"Aguetoni NMTZ 9300"`), o que sugeria uma heurística de busca.
  **Validação falhou:** buscar `"11728"` em `RAZAO_SOCIAL_DESTINO`/`CLIENTE.RAZAO_SOCIAL`/`FANTASIA`
  deu **zero resultados**, mesmo sabendo que `CLIENTE_101161` foi o banco real usado nessa tarefa —
  a chave do Jira não fica registrada de forma consistente em nenhuma dessas tabelas.

**Conclusão:** não há hoje, neste banco MySQL, nenhuma fonte confiável pra automatizar esse
mapeamento. Descartado como caminho, pelo menos com os dados atuais.

**Lead do Jenkins avaliado e descartado pela usuária:** a criação do AT é acompanhada pelo Jenkins,
mas a usuária confirmou que o `CLIENTE_<numero>` **varia de banco pra banco, sem relação fixa
alguma com a tarefa** — não existe fonte (nem no MySQL, nem no Jenkins) capaz de mapear isso de
forma confiável. Decisão final: **não automatizar**. A partir de agora, sempre que for necessário
acessar o banco numa tarefa, confirmar o `CLIENTE_<numero>` diretamente com a analista antes de
rodar qualquer consulta — nunca assumir ou reaproveitar o número de outra tarefa. Registrado
também em `knowledge/investigacao/banco_dados/README.md`.

---

## (2026-08-06) Indexar e plugar o código-fonte do ERP ao projeto

Usuária pediu para indexar o código-fonte real do ERP e ligá-lo ao projeto. Já existe código
pronto de uma sessão anterior (`scripts/indexar_codigo_fonte.py` +
`core/gerenciadores/source_analyzer.py`, citado no README como "Não executado"), mas nunca foi
rodado de ponta a ponta contra código real. Verificado nesta sessão:

- **`SOURCE_CODE_PATH` não existe no disco.** `.env` aponta pra
  `D:\base_de_conhecimento\source_code`, que não existe neste ambiente — não há checkout do
  código-fonte disponível pra indexar agora.
- **Provável bug de `sys.path`, ainda não corrigido.** `indexar_codigo_fonte.py` importa
  `core.gerenciadores.source_analyzer` sem o `sys.path.insert(0, ...)` que outros scripts
  precisaram adicionar (ver `relatorio_metricas.py`, e a suspeita já registrada em
  `CONTEXTO_PROJETO.md` seção 7) — muito provavelmente quebra com `ModuleNotFoundError` ao rodar
  `python scripts/indexar_codigo_fonte.py` de fora da pasta `scripts/`. Não testado (falta o
  código-fonte pra rodar de verdade).
- **Dependências (`tree-sitter`, `tree-sitter-java`, `tree-sitter-typescript`) já instaladas** —
  isso não é um bloqueio.
- **Inconsistência de escopo:** `.env.example` descreve `SOURCE_CODE_PATH` como "código-fonte do
  ERP Filt (Delphi)", mas `source_analyzer.py` foi construído pra indexar **Java (backend) +
  Angular/TypeScript (frontend)** dos microsserviços "nimitz" (`SERVICOS_PILOTO`: fiscal,
  contabil, sped, financeiro) — não Delphi. Se o código que a usuária quer indexar for o legado
  Delphi, este analisador não serve; precisaria de um outro, ou de ajuste de escopo.

**Falta decidir com a usuária:** qual código-fonte de fato indexar (Delphi legado vs.
microsserviços Java/Angular "nimitz" — são coisas diferentes), o caminho real do checkout no
ambiente onde isso vai rodar, e então corrigir o `sys.path` e testar ponta a ponta contra código
real antes de considerar "plugado".

---

## [RESOLVIDO] (2026-08-06) Verificar mojibake de stdout em todos os scripts geradores de índice

Ao investigar e corrigir o mojibake de acentuação ao consultar o banco do ERP (ver
`core/pontes/database_helper.py` e `scripts/mapear_schema_erp.py`, já corrigidos nesta sessão —
causa real: no Windows o `sys.stdout` cai pra cp1252 quando não é console interativo, não é bug de
charset da conexão MySQL nem dos dados), o mesmo padrão de mojibake ("�ndice", "P�ginas") apareceu
no console ao rodar o hook de pre-commit que regenera os índices. Confirmado que os arquivos
gerados em disco (`INDICE.md`, `TAREFAS.md`, `knowledge/confluence/indice.md`, `rotinas.md`) já
estavam em UTF-8 válido — era só exibição no terminal, sem corrupção de dado.

Aplicado o mesmo guard (`if sys.platform == "win32": ... reconfigure encoding="utf-8"`) nos 4
scripts geradores, e reexecutados um a um pra confirmar — saída no console agora sai correta
("Índice", "Páginas", "não") e os arquivos gerados continuam idênticos (sem diff):

- `scripts/gerar_indice_raiz.py`
- `scripts/gerar_indice_tarefas.py`
- `scripts/gerar_indice_confluence.py`
- `scripts/gerar_indice_rotinas.py`

---

## [RESOLVIDO] (2026-08-06) Validador de casos de teste: comparar Jira atual vs. `casos_de_teste_<CHAVE>.md`

Usuária pediu um validador que revise os casos de teste **atualizados no Jira** (ela mesma
edita/adiciona casos direto na tarefa) contra os casos já **registrados no projeto**
(`tarefas/<CHAVE>/casos_de_teste_<CHAVE>.md`), já que podem estar iguais ou terem diferenças.

**Correção de premissa importante durante a investigação:** o campo certo NÃO é
`customfield_10059` (esse é o "Plano de Teste" em prosa, insumo pra gerar casos, ver
`prompts/jira.md:10`) — é `customfield_10050`, cujo rótulo real no Jira é **"Casos de testes"**
(confirmado com a usuária e via API do Jira). Hoje esse
campo já vem, na maioria das tarefas, no mesmo formato Gherkin usado no projeto ("Caso de Teste NN -
Título" + bloco ` ``` `), às vezes com uma tabela de dados de apoio e "Resultado Esperado" depois do
bloco — conteúdo que o gerador de casos ignora de propósito (`prompts/jira.md:25`) mas que agora
serve de fonte para comparação/sincronização.

**Implementado:**
- `core/gerenciadores/casos_teste_sync.py`: `comparar(chave)` busca `customfield_10050` via
  `jira_adapter.buscar_issue(forcar_atualizacao=True)`, extrai os casos dos dois lados (regex
  tolerante a anotação parentética no título, ex. "(opcional, não exigido...)") e casa por número —
  só aceita o pareamento direto se título OU passos tiverem alguma semelhança (reaproveita
  `_similaridade` de `test_validator.py`), pra não confundir "mesmo número, caso totalmente
  diferente" com "caso editado". Números que não colam tentam casar por título mais parecido do
  outro lado (cobre inserção/remoção no meio deslocando a numeração). `aplicar_atualizacao()` regrava
  o arquivo com número e evidência do projeto preservados, título/passos vindos do Jira; casos novos
  no Jira entram com número sequencial novo; casos que saíram do Jira **nunca são apagados**, só
  marcados com aviso (mesmo princípio de `confluence_sync.marcar_paginas_removidas`).
- `scripts/validar_casos_de_teste.py <CHAVE> [--dry-run]`: CLI que roda a comparação, imprime o
  relatório e já regrava o arquivo (a não ser que `--dry-run`).
- Testado contra a NMTZ-11728 real: detectou que o Caso 04 perdeu no Jira a anotação "(opcional, não
  exigido pelas fontes oficiais)" (aplicado — único diff real) e que todos os casos têm tabela de
  dados extra no Jira não copiada automaticamente (só sinalizada no relatório). Testado também com
  dados sintéticos pra cobrir os caminhos não exercitados pela NMTZ-11728 (caso novo, caso removido,
  caso renumerado, mesmo número reaproveitado por um caso não relacionado).
- Decisões confirmadas com a usuária: casar por número/título e depois conteúdo; saída = já atualizar
  `casos_de_teste_<CHAVE>.md` automaticamente (com relatório); roda só sob demanda (não entra no
  fluxo automático do `CLAUDE.md`).

---
