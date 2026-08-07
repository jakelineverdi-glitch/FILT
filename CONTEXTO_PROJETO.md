# CONTEXTO DO PROJETO — BASE DE CONHECIMENTO V1

Última atualização: 2026-08-06

Este documento registra o estado real verificado do projeto e o que foi decidido até o momento. Serve como ponto de retomada para a próxima sessão.

---

## 1. ESTADO ATUAL VERIFICADO

Verificação feita diretamente na pasta `D:\base_conhecimento_v1` (não apenas no documento de planejamento).

Existe:

* A árvore de pastas `knowledge\` completa, conforme planejado (37 diretórios).
* O script `extrair_ecd.py`, na raiz do projeto (não dentro de `scripts\`).

NÃO existe ainda:

* `fonte\ecd\manual_ecd_leiaute_9.pdf` — o PDF fonte ainda não foi colocado no projeto.
* `scripts\`, `indices\`, `config\` — pastas ainda não criadas.
* `knowledge\dominio\sped\ecd\` e suas subpastas (`01_informacoes_gerais`, `04_registros\bloco_i`, etc.) — ainda não criadas.
* `CONTINUAR_PROJETO.md` — ainda não existe.

Ou seja: o projeto está na fase de estrutura de pastas + script protótipo, sem nenhum conteúdo Markdown de conhecimento gerado ainda.

---

## 2. DECISÕES VALIDADAS NESTA SESSÃO

* A arquitetura descrita (Markdown como fonte da verdade, Python fazendo indexação/busca determinística, Claude só para raciocínio sobre contexto já filtrado) foi revisada e considerada adequada. Não há necessidade de mudança.
* Adiar banco de dados continua correto — a escala atual não justifica.
* Separação entre fonte oficial, conhecimento de QA e cenários de teste (seção 14 do doc original) segue válida.

---

## 3. PROBLEMAS ENCONTRADOS NO `extrair_ecd.py`

Bugs a corrigir:

1. `DEFAULT_PDF` aponta para dentro de `knowledge\dominio\sped\ecd\`, mas a fonte oficial deve ficar em `fonte\ecd\` (fora de `knowledge`).
2. `KNOWLEDGE_DIR` é montado duplicando o caminho (`BASE_DIR` já termina em `...\ecd`, e depois é concatenado de novo com `knowledge\dominio\sped\ecd`), gerando um caminho inválido.
3. O script processa todos os registros do PDF de uma vez. O plano original exige validar apenas o registro I157 antes de processar o restante.

Questões em aberto (decisão de design, não bug):

4. O script gera `tipo: DOCUMENTACAO`, tipo que não consta na lista oficial de tipos de conhecimento (seção 5 do doc original: REGRA_NEGOCIO, FUNCIONALIDADE, PROCESSO, FERRAMENTA, PROCEDIMENTO, PADRAO_TAREFA_TESTE, RISCO, MELHORIA, BUG, APRENDIZADO, DECISAO). Precisa decidir se `DOCUMENTACAO` vira um tipo oficial ou se os registros extraídos devem nascer com outro tipo.
5. Os regex de extração (bloco, registro, capítulo) assumem texto limpo em uma única linha. Ainda não tratam cabeçalho/rodapé repetido por página, nem conteúdo que continua na página seguinte — pontos que o próprio doc original já alertava (seção 12).

---

## 4. PRÓXIMOS PASSOS (O QUE FAREMOS)

Ordem sugerida, seguindo o princípio de "validar o I157 antes de expandir":

1. Decidir a questão do tipo `DOCUMENTACAO` (item 4 acima).
2. Corrigir os bugs de caminho no `extrair_ecd.py` (itens 1 e 2).
3. Ajustar o script para permitir extrair/validar apenas o registro I157 isoladamente (item 3).
4. Obter o PDF (`manual_ecd_leiaute_9.pdf`) e colocá-lo em `fonte\ecd\`.
5. Rodar a extração do I157 e validar manualmente a qualidade (cabeçalhos, rodapés, quebras de texto, mistura entre registros).
6. Corrigir o extrator conforme os problemas encontrados na validação.
7. Só então criar o índice Python e testar busca seletiva.
8. Só então considerar expandir para os demais registros/blocos da ECD.

Nenhuma dessas ações foi executada ainda — este arquivo é só o registro do estado e do plano.

---

## 5. PENDÊNCIAS REGISTRADAS (sessão 2026-08-04)

* **(RESOLVIDO em 2026-08-06) Schema do ERP (MySQL de homologação) mapeado.** `scripts/mapear_schema_erp.py` (novo) extrai de `information_schema` as tabelas centrais de fiscal (notas fiscais/tributação), contábil (lançamentos/saldos), financeiro (contas a pagar/receber), SPED (ajustes de apuração) e 2 cadastros de apoio (Pessoa, Item) — 26 tabelas, geradas em `knowledge/investigacao/banco_dados/schema/*.md` (ver `knowledge/investigacao/banco_dados/README.md`). Achado importante sobre a estrutura do servidor: não é um único banco de homologação, são ~189 bancos `CLIENTE_<numero>` (um por cliente, mesmo schema replicado) + 5 bancos de sistema (`CONTROLE`, `JIRA`, `OAUTH`, `VIASELL`, `VIASOFT`); `CLIENTE_0` é o banco-modelo vazio. `sugerir_query()` em `core/pontes/database_helper.py` ainda não foi atualizada para usar esse mapeamento (continua genérica) — próximo passo se fizer sentido.
* **Domínios `contabil`, `financeiro` e `fiscal`** têm apenas `indice.md` vazio em `knowledge/dominio/` — estrutura criada, conteúdo (regras de negócio, documentos de referência) ainda por definir com o usuário.
* **Fluxo de uso do Jira decidido nesta sessão:** não é um pipeline automático fim-a-fim. Claude só busca dados no banco/documentos quando o usuário pedir explicitamente; a execução dos casos de teste é sempre manual, feita pelo usuário.
* **(sessão 2026-08-06, RESOLVIDO) Confluence não estava ligado ao pipeline de geração de casos.** `core/pontes/confluence_adapter.py` já existia e as 382 páginas já estavam sincronizadas em `knowledge/confluence/`, mas `context_manager.montar_contexto()` descartava `rotinas_sugeridas` e `trechos_conhecimento` ficava sempre `[]`. Criado `core/pontes/knowledge_index.py` (resolve `caminho` do ticket -> arquivo local via `rotinas.md`, matching exato/normalizado/parcial, não decide em caso de ambiguidade) e ligado em `context_manager.py`. `prompts/jira.md` atualizado (não afirma mais que o adaptador não existe). **Limitação residual conhecida:** o mapeamento de campos do Jira (`jira_adapter.CAMPOS`) só foi testado ponta a ponta uma vez (NMTZ-8105) — vale rodar contra uma tarefa real com múltiplos "Plano de teste" numerados para confirmar que `customfield_10059` carrega todos eles.
* **(sessão 2026-08-06, RESOLVIDO) `test_validator.py` só checava estrutura, não conteúdo.** Palavra vaga, título "Validar que...", tabela markdown dentro do bloco Gherkin e quase-duplicação de cenário (REGRA CRÍTICA 3 do `bdd.md`) dependiam 100% da autoauditoria do LLM — achado ao revisar manualmente os casos gerados para NMTZ-10629 (casos 05 e 26 violavam essas regras). Adicionadas 4 checagens determinísticas (`_validar_titulo`, `_validar_tabela_em_passos` como erro; `_validar_palavras_vagas`, `_validar_duplicacao` como aviso, para não travar geração legítima por falso positivo). `bdd.md` também ganhou REGRA CRÍTICA 6 (lista enumerada de sub-abas/filtros gera 1 caso por item — era a causa real das 9 sub-abas faltando na NMTZ-10629, não um problema de Confluence ou de campo do Jira).
* **(sessão 2026-08-05) Falta documentar como funciona o teste de conexão/acesso ao banco ERP.** `.env` foi preenchido com `ERP_DB_HOST=10.241.7.30`, `ERP_DB_PORT=23306`, `ERP_DB_USER=joice.toledo.leitura` (usuário só leitura, `GRANT SELECT, SHOW VIEW ON *.*`), `ERP_DB_PASSWORD` preenchida, `ERP_DB_NAME` deixado vazio de propósito — o servidor não tem um único banco de homologação, e sim ~200 bancos (`CLIENTE_<numero>`, `CONTROLE`, `JIRA`, `OAUTH`, `VIASELL`, `VIASOFT`), então quem for consultar precisa qualificar a tabela com `NOME_DO_BANCO.tabela`. Falta criar documentação explicando esse cenário e como testar/validar a conexão (script usado na sessão: conectar via `pymysql` sem `database`, rodar `SHOW DATABASES` e `SHOW GRANTS FOR CURRENT_USER()`).
* **(sessão 2026-08-05) Verificar e extrair outros arquivos que já estão em `fonte\`, além do ECD.** Hoje só `fonte\ecd\manual_ecd_leiaute_9.pdf` tem extrator (`extrair_ecd.py`). Também existem, ainda sem extração/indexação:
  * `fonte\efd-reinf\` — 5 arquivos: `Leiautes da EFD-Reinf versão 2.1.2b.pdf`, `Leiautes da EFD-Reinf versão 2.1.2b - Anexo I - Tabelas.pdf`, `Leiautes da EFD-Reinf versão 2.1.2b - Anexo II - Regras.pdf`, `Controle de alteracoes Leiautes da EFD-Reinf v2.1.2b base v2.1.2a.pdf`, `Evento R-4010.xlsx`.
  * `fonte\teste\` — 1 arquivo: `FISCO-Check List - Teste Geral-010726-142837.pdf`.
  Falta decidir se cada um vai ganhar um extrator próprio (nos moldes do `extrair_ecd.py`/`extrair_efd_icms_ipi.py`) ou outra abordagem, e então gerar o conhecimento correspondente em `knowledge\`.

---

## 6. GERAÇÃO DE CASOS DE TESTE (sessão priorizada)

Módulos de `prompts/` criados (estavam todos faltando, o que quebraria `montar_prompt()`): `base.md`, `seguranca.md`, `cache.md`, `jira.md`, `bdd.md`, `fiscal.md`, `contabil.md`, `financeiro.md`, `sped.md`.

O conteúdo de `bdd.md` foi adaptado do `CLAUDE.md` do projeto anterior (`D:\Claude\Plano de testes- Filt\`), que já era testado em produção contra tarefas reais do Jira (NMTZ-11536, NMTZ-11481, NMTZ-10991 etc.) — regras críticas, 4 fases (escopo, mapeamento, geração, auditoria), estrutura obrigatória e exemplos contrastivos preservados quase integralmente.

Testado: `prompt_builder.selecionar_modulos()` + `montar_prompt()` rodam sem erro para todas as áreas (`fiscal`, `contabil`, `financeiro`, `sped`, nenhuma). `test_validator.validar_saida_bdd()` aprova um caso de exemplo no formato definido pelo `bdd.md`.

**Pendência (gap identificado, não resolvido):** o projeto anterior dependia de consultar o Confluence (via ferramenta MCP própria) para obter nomes reais de telas/campos/botões antes de gerar os casos. Este projeto **ainda não tem `core/pontes/confluence_adapter.py`** — sem ele, tarefas que dependem de documentação de tela no Confluence geram casos menos específicos (`jira.md` já instrui Claude a usar Confluence "se disponível", mas a ferramenta em si não existe aqui ainda).

> **Resolvido na seção 9** — `confluence_adapter.py` foi implementado e testado contra o Confluence real.

Teste real feito com a tarefa NMTZ-8105 (SPED Contribuições, registro 0500): pipeline completo funcionou (busca → contexto → prompt → 7 casos gerados → validação `ok: True`). Achado relevante sobre a própria tarefa: ela foi encerrada **sem correção de código** (comentário e `customfield_10051` confirmam "comportamento já funcionando como esperado, sem necessidade de ação") — os casos gerados servem como roteiro de validação/regressão dos critérios de aceite, não como teste de uma correção.

---

## 7. MÉTRICAS DE USO (estimativa de consumo)

Criado `core/gerenciadores/metrics.py` (`estimar_tokens`, `registrar_uso`, `carregar_registros`) — grava um registro por chamada em `indices/metricas_uso.jsonl` (JSONL, append-only) sempre que `Orchestrator.finalizar_caso_teste()` é chamado: chave da tarefa, área, módulos usados, tamanho do prompt e da saída (chars + tokens estimados por heurística chars/4), número de casos gerados.

`scripts/relatorio_metricas.py` lê esse arquivo e mostra um resumo agregado + detalhe por chamada. Testado e funcionando (registro de teste removido depois, para não poluir o histórico real).

**Bug encontrado (corrigido só no script novo):** `scripts/relatorio_metricas.py` precisou de `sys.path.insert(0, ...)` apontando pra raiz do projeto antes de importar `core.*` — sem isso, `python scripts/arquivo.py` quebra com `ModuleNotFoundError: No module named 'core'` (o Python só põe a pasta do próprio script no `sys.path`, não a raiz do projeto).

**Suspeita não confirmada:** `scripts/indexar_codigo_fonte.py` faz o mesmo `from core...` sem esse ajuste de `sys.path` — muito provavelmente tem o mesmo bug, mas nunca foi executado (README já registra "Não executado"), então isso nunca foi testado de fato. Precisa rodar e confirmar quando `SOURCE_CODE_PATH` estiver disponível.

---

## 8. REGISTRO DE TAREFAS VERIFICADAS (`tarefas/`)

Criada `tarefas/<CHAVE>/` — pasta por tarefa do Jira já verificada, separada de `knowledge/` (conhecimento de domínio, atemporal) e de `cache/` (descartável). Decisão do usuário: versionar no Git (não é gitignored, ao contrário de `cache/`).

Convenção de nomes (todos sufixados com a chave, para ficarem identificáveis mesmo fora do caminho da pasta — ex: várias abas abertas no editor):

- `tarefa_<CHAVE>.md` — snapshot dos campos extraídos do Jira
- `bugs_<CHAVE>.md` — bugs/achados encontrados durante a validação
- `rotinas_<CHAVE>.md` — caminhos de menu/rotina do ERP navegados (pré-preenchido com o que `sugerir_rotinas_do_ticket` identificar na descrição)
- `consultas_bd_<CHAVE>.md` — **índice** das consultas usadas, não a query em si (ver decisão abaixo)
- `casos_de_teste_<CHAVE>.md` — casos de teste BDD gerados
- `conhecimento_extraido_<CHAVE>.md` — candidatos de conhecimento reutilizável (preenchido só quando a tarefa realmente gerar algo; a maioria não gera)
- `evidencias_<CHAVE>/`, `arquivos_<CHAVE>/` — anexos/prints trazidos pelo analista e arquivos gerados durante o trabalho na tarefa, respectivamente. Ambos criados sempre (com `.gitkeep`, já que o Git não versiona pasta vazia), mesmo sem conteúdo ainda. (Sufixo da chave adicionado na sessão 2026-08-06, seção 14 — antes eram só `evidencias/`/`arquivos/`, sem o padrão de nome usado em todo o resto da pasta.)

**Decisão importante:** `consultas_bd_<CHAVE>.md` NÃO guarda a query SQL em si — guarda uma referência pra `knowledge/investigacao/banco_dados/consultas_sql/<nome-da-consulta>.md` (catálogo central, ver `consultas_sql/README.md`) + os parâmetros específicos usados naquela tarefa. Isso evita reescrever a mesma query em várias tarefas e, com o tempo, documenta organicamente o schema do ERP (pendência da seção 6) conforme as consultas reais forem sendo salvas no catálogo. (Movido da raiz do projeto pra dentro de `knowledge/investigacao/banco_dados/` na sessão 2026-08-06, a pedido do usuário — antes ficava separado de propósito, ver histórico da seção; ver seção 14/15 para o racional atualizado.)

`scripts/criar_pasta_tarefa.py <CHAVE>` cria toda a estrutura acima (reaproveita `context_manager.montar_contexto`, que agora também expõe `rotinas_sugeridas` — antes calculado e descartado, ver ajuste em `context_manager.py`). Não sobrescreve nenhum arquivo já existente (todos editados manualmente ao longo do trabalho); `tarefa_<CHAVE>.md` só é regravado com `--atualizar-jira`.

`scripts/gerar_indice_tarefas.py` gera `TAREFAS.md` na raiz (chave, tipo, área, status, nº de bugs), lendo o frontmatter de `tarefa_<CHAVE>.md` e contando `## Bug NN` em `bugs_<CHAVE>.md`. Roda automaticamente a cada commit via `.githooks/pre-commit`, junto com o `gerar_indice_raiz.py`.

Testado de ponta a ponta com a NMTZ-8105 (migrada da convenção de nomes anterior, sem sufixo, usada só nesta mesma sessão antes de fechar o padrão final): pasta com todos os arquivos/pastas acima, rodar o script de novo confirma que nada é sobrescrito, índice `TAREFAS.md` gerado corretamente (0 bugs, status `CONCLUIDA`).

---

## 9. DOCUMENTAÇÃO DO CONFLUENCE (`knowledge/confluence/`)

Implementado o adaptador e a sincronização, decididos nas sessões anteriores:

- **`core/pontes/adf_utils.py`** (novo) — parser ADF→texto extraído de `jira_adapter.py` (antes `_adf_para_texto`, privado ali), agora compartilhado entre Jira e Confluence. Ajuste: nó de mídia (imagem/vídeo/anexo) agora vira uma marcação `[conteúdo visual omitido]` em vez de sumir silenciosamente (era string vazia antes).
- **`core/pontes/confluence_adapter.py`** (novo) — API REST do Confluence Cloud (`/wiki/api/v2/...`), mesma conta/token do Jira. `buscar_metadado_pagina` (leve, só versão), `buscar_pagina` (conteúdo completo, cache por `CacheManager` namespace `"confluence"`), `listar_ids_filhas_diretas`/`listar_ids_descendentes` (paginação via cursor).
- **`core/orquestradores/confluence_sync.py`** (novo) — `verificar_atualizacoes()` (só metadado, não baixa conteúdo), `sincronizar_paginas()` (baixa e grava só o confirmado), `marcar_paginas_removidas()` (nunca apaga, só marca `status: possivelmente_removida`). Grava log em `logs/confluence_sync.log` (pasta não versionada — `logs/` no `.gitignore`).
- **`scripts/gerar_indice_confluence.py`** (novo) — gera `knowledge/confluence/indice.md`.
- **`scripts/menu.py` + `ferramentas.bat`** (novo) — menu de texto (`input()`/`print()` puro, sem dependência) que centraliza ações manuais: Confluence, índices, métricas. `ferramentas.bat` só chama `python scripts\menu.py` + `pause`.

**Pendência registrada a pedido do usuário: revisar o menu (`scripts/menu.py`) depois.** Primeira versão, funcional e testada, mas o formato (menu numerado simples) não foi validado no uso real do dia a dia — pode precisar de ajuste.

**Bug de API descoberto e corrigido durante o teste**: o parâmetro `body-format` da API v2 do Confluence exige valores em maiúsculo (`ATLAS_DOC_FORMAT`, não `atlas_doc_format`) e não aceita `"none"` — pra buscar só metadado, o parâmetro deve ser omitido inteiramente, não passado como `"none"`.

**Testado contra o Confluence real** (espaço DPU, página raiz 4987912193 "Filt Documentação"): metadado, conteúdo completo (página "Matriz/Filial", 16 mil caracteres, extraído sem erro), listagem paginada de filhas, fluxo completo verificar→confirmar→gravar→marcar removidas, e o menu (`scripts/menu.py`) de ponta a ponta. Dados de teste removidos depois (`knowledge/confluence/`, `logs/confluence_sync.log`) para não deixar uma sincronização parcial como se fosse a primeira sincronização real — a sincronização completa da árvore fica pra quando o usuário acionar pelo menu.

Config nova em `.env`/`.env.example`: `CONFLUENCE_ROOT_PAGE_ID` (reaproveita `JIRA_BASE_URL`/`JIRA_EMAIL`/`JIRA_API_TOKEN`, mesma conta Atlassian).

Ajuste posterior no `menu.py`: cores via ANSI (`SetConsoleMode` + `ENABLE_VIRTUAL_TERMINAL_PROCESSING`, sem dependência nova) e redimensionamento automático do console (`mode con`) conforme a quantidade de itens a exibir (ex: lista de páginas do Confluence pendentes). Não foi possível confirmar visualmente o resultado num console Windows real durante a sessão (só testado via harness automatizado, que não é um console de verdade) — vale conferir com um duplo clique real no `ferramentas.bat`.

---

## 10. LOG POR PROCESSO + LOG GERAL

Criado `core/gerenciadores/logger.py` — `registrar_log(processo, mensagem)` grava em dois lugares: `logs/<processo>.log` (histórico daquele processo específico) e `logs/geral.log` (tudo, em ordem cronológica, prefixado com o nome do processo). Não depende de nenhuma biblioteca de logging, é só append em arquivo texto com timestamp — mesmo padrão simples já usado no projeto (`metrics.py`, cache em arquivo).

Ligado a todos os processos existentes nesta sessão:

| Processo | Log | O que registra |
|---|---|---|
| `jira_adapter` | `logs/jira_adapter.log` | cache hit/desatualizado, busca via API, aviso de tipo não validado |
| `confluence_sync` | `logs/confluence_sync.log` | migrado do log próprio que já existia (`_registrar_log` privado) para o logger compartilhado — mesmo arquivo de saída, agora também aparece em `geral.log` |
| `database_helper` | `logs/database_helper.log` | sugestão de query gerada, query executada em homologação (nº de linhas), consulta bloqueada (motivo) |
| `extrator_pdf` | `logs/extrator_pdf.log` | início e conclusão da extração (nome do extrator, nº de unidades geradas) |
| `criar_pasta_tarefa` | `logs/criar_pasta_tarefa.log` | pasta criada/verificada por chave |
| `orchestrator` | `logs/orchestrator.log` | prompt preparado (área, tamanho, mínimo de casos), finalização (ok/erros, nº de casos), cache hit em `processar()` |
| `indice_conhecimento` | `logs/indice_conhecimento.log` | `INDICE.md` gerado, nº de domínios |
| `indice_tarefas` | `logs/indice_tarefas.log` | `TAREFAS.md` gerado, nº de tarefas |
| `indice_confluence` | `logs/indice_confluence.log` | `knowledge/confluence/indice.md` gerado, nº de páginas (só loga se houver ao menos 1 página — sem página, só avisa e não grava nada) |

Testado cada um individualmente (import limpo + execução real onde seguro: cache hit do Jira, sugestão de query, os três geradores de índice, preparo de prompt do orchestrator) — confirmado que grava certo nos dois arquivos (`<processo>.log` e `geral.log`). Registros de teste removidos depois (`logs/` não é versionado, mas evita lixo local).

**Não fica registrado ainda**: qual opção do `menu.py` foi acionada (o menu em si não loga, só as funções que ele chama, que já logam individualmente).

---

## 11. BUG REAL ENCONTRADO NA PRIMEIRA SINCRONIZAÇÃO COMPLETA DO CONFLUENCE

O usuário rodou a sincronização completa de verdade (árvore inteira a partir de `CONFLUENCE_ROOT_PAGE_ID`, dezenas/centenas de páginas) e a verificação quebrou no meio com `ReadTimeoutError` — uma única falha de rede transitória (comum quando se faz centenas de chamadas HTTP sequenciais) derrubava o processo inteiro, sem re-tentar e sem salvar o progresso já feito.

Corrigido em `core/pontes/confluence_adapter.py`:
- `_get_com_retry()` — retry com espera crescente (1s, 2s) só para `Timeout`/`ConnectionError` (não repete em erro HTTP de verdade como 404/401). Timeout por requisição aumentado de 15s para 20s. Aplicado em `buscar_metadado_pagina`, `_buscar_pagina_completa` e `listar_ids_filhas_diretas`.

Corrigido em `core/orquestradores/confluence_sync.py`:
- `verificar_atualizacoes()` e `sincronizar_paginas()` agora capturam exceção por página individualmente — uma página que falhar (mesmo depois do retry) vira `situacao: "erro"` (ou é pulada na sincronização), logada, e o processo **continua** com as demais em vez de abortar tudo.
- `menu.py` mostra as páginas com erro separadamente antes de perguntar se quer atualizar.

Testado (sub-árvore pequena, cenário de sucesso) — sem regressão. Não foi possível reproduzir o timeout de propósito pra testar o caminho de erro de ponta a ponta (é uma falha de rede transitória, não determinística) — vale o usuário rodar a sincronização completa de novo pra confirmar que agora ela sobrevive a esse tipo de falha.

**Atualização:** o usuário rodou a sincronização completa de verdade (árvore inteira, 382 páginas). O fix funcionou — duas falhas de rede transitórias ocorreram e foram recuperadas pelo retry automaticamente, sem interromper nada. Resultado final: 382 páginas sincronizadas, 0 com erro, ~10 minutos no total. Conteúdo commitado (`3d0d2a8`). Confirmado numa amostra real (`Empresas/Filiais » Matriz/Filial`, 16KB) que a extração e a marcação de mídia omitida funcionam corretamente em conteúdo de verdade, não só nos testes pequenos.

Achado esperado, não é bug: ~50 páginas ficaram sem conteúdo próprio (ex: `Filt » Cadastros`) — são páginas "capa" que só têm a macro do Confluence que lista páginas-filho automaticamente, sem texto redigido pela equipe.

---

## 12. CRIAÇÃO/ATUALIZAÇÃO AUTOMÁTICA DA PASTA DA TAREFA (revisão da decisão da seção 5)

A pedido do usuário: a partir de agora, sempre que uma chave/link do Jira for informado na conversa, o Claude cria `tarefas/<CHAVE>/` automaticamente (se não existir) e, se já existir, atualiza o snapshot (`tarefa_<CHAVE>.md`, via `--atualizar-jira`) e usa o conteúdo já registrado na pasta (bugs, rotinas, consultas, casos de teste, conhecimento extraído) como base da conversa, em vez de recomeçar do zero. Instrução gravada em `CLAUDE.md` (novo arquivo na raiz).

Isso **revisa parcialmente** a decisão registrada na seção 5 ("não é um pipeline automático fim-a-fim") — ela continua valendo para busca em banco de dados/Confluence e execução de casos de teste (isso permanece manual, só a pedido explícito). O que muda é só a criação/atualização da pasta de registro em si, que passa a ser automática.

Testado nesta sessão com `NMTZ-11728`: `python scripts/criar_pasta_tarefa.py NMTZ-11728` criou a pasta do zero; rodar de novo com `--atualizar-jira` regravou só o snapshot (cache hit, "updated não mudou") e pulou (`[SKIP]`) todos os arquivos de trabalho já existentes; `gerar_indice_tarefas.py` refletiu a nova tarefa em `TAREFAS.md`.

---

## 13. ÍNDICE DE ROTINAS (`knowledge/confluence/rotinas.md`)

A pedido do usuário: um índice das rotinas do sistema, organizado por caminho de menu, útil pra responder "onde fica cada rotina" sem abrir página por página. `scripts/gerar_indice_rotinas.py` lê o `titulo` do frontmatter de cada página já sincronizada em `knowledge/confluence/`, agrupa pelo primeiro segmento (antes do primeiro "»") e lista o restante do caminho — páginas cujo título não segue o padrão "A » B » C" vão pra uma seção separada ("Sem caminho identificado").

Testado contra os dados reais (382 páginas): 49 grupos, 25 páginas sem padrão identificado (provavelmente títulos de página avulsos, tipo "Abrir PDV" ou "Acesso ao Looker Studio", sem hierarquia de menu).

Automatizado em dois gatilhos, mesmo padrão já usado pro `INDICE.md`/`TAREFAS.md`/`knowledge/confluence/indice.md`:
- Roda junto com `gerar_indice_confluence()` sempre que a sincronização do Confluence é confirmada pelo menu (`scripts/menu.py`).
- Roda a cada commit via `.githooks/pre-commit` (só se `knowledge/confluence/` existir, mesma guarda condicional do índice normal do Confluence).

---

## 14. PROCESSO DE TESTE DO FILT ERP (3 estágios) + EXECUÇÃO POR TAREFA

A pedido do usuário: documentar formalmente as etapas do processo de teste como um todo — item que ficava só implícito, espalhado entre `bdd.md`, `jira.md` e o fluxo manual do `CLAUDE.md` (pendência registrada em `PENDENCIAS.md`, resolvida aqui).

### As 3 etapas

Toda correção/melhoria passa pelos mesmos 3 ambientes, nesta ordem, antes de chegar ao usuário final:

1. **Homologação AT** — ambiente exclusivo daquela tarefa (nenhuma outra melhoria/bug roda nele). Precisa ser criado com o ID da tarefa antes de testar; URL segue o padrão `https://erp-homologacao-<chave-em-minúsculo>.viasoftcloud.com.br/` (ex.: `NMTZ-11728` → `https://erp-homologacao-nmtz-11728.viasoftcloud.com.br/`). **É aqui, e só aqui, que os casos de teste (BDD) são gerados** — nos outros dois estágios eles só são repetidos.
2. **Homologação Master** — ambiente compartilhado, URL fixa `https://erp-homologacao.viasoftcloud.com.br/`. Acumula o que já foi aprovado em várias tarefas anteriores. O dev sobe a correção/melhoria pra lá, e o mesmo conjunto de casos gerado no Homologação AT é **repetido** (regressão) — não se gera caso novo aqui.
3. **Produção** — URL fixa `https://app.filterp.com.br/`. Só depois de aprovado em Homologação Master. Repete de novo os mesmos casos, validação final antes de ficar disponível para o cliente.

Uma reprovação em Homologação Master ou Produção pode divergir do resultado obtido em Homologação AT (ex.: conflito com outra tarefa que já está no ambiente compartilhado) — por isso o resultado é registrado por estágio, não um único status geral por caso.

### Onde cada coisa fica registrada

| O quê | Onde | Escopo |
|---|---|---|
| Definição do processo (esta seção: as 3 etapas, URLs, regra de que a geração só ocorre no Homologação AT) | Aqui, `CONTEXTO_PROJETO.md` | Única, global — não muda por tarefa |
| Execução de uma tarefa específica nos 3 estágios (URL do AT gerado, data de cada teste, status por caso) | `tarefas/<CHAVE>/execucao_<CHAVE>.md` (novo, gerado por `criar_pasta_tarefa.py`) | Por tarefa |
| Casos de teste (Gherkin) | `tarefas/<CHAVE>/casos_de_teste_<CHAVE>.md` (já existia) | Por tarefa — gerados uma vez, referenciados (não repetidos) no `execucao_` |

`execucao_<CHAVE>.md` tem uma seção por estágio (`## Homologação AT`, `## Homologação Master`, `## Produção`), cada uma com a URL daquele estágio e uma tabela `Caso | Status` (status possíveis por ora: ✅ Aprovado, ❌ Reprovado, ⬜ Pendente — lista pode crescer depois). Optou-se por um único arquivo com 3 seções em vez de 3 arquivos separados: o conteúdo de cada estágio é pequeno (URL + poucas linhas) e o fluxo é sequencial — fragmentar obrigaria abrir 3 arquivos pra ver o processo completo de uma tarefa.

### Formato de `bugs_<CHAVE>.md` ajustado

Cada achado agora registra **Data encontrada**, **Estágio** (em qual dos 3 ambientes apareceu) e **O que vai ser feito**. Se o mesmo bug reaparecer (em outro estágio, ou depois de supostamente corrigido), não cria `## Bug` novo — adiciona uma linha em "Observações" do bug original, com data e estágio. Isso resolve a reincidência **dentro da mesma tarefa**, entre estágios; reincidência de um bug entre **tarefas diferentes** continua sem mecanismo de busca cruzada — sinalizado como gap conhecido, não resolvido nesta sessão.

Aplicado retroativamente ao formato de `bugs_<CHAVE>.md` das 4 tarefas já registradas (cabeçalho de instruções) e ao Bug 01 da NMTZ-11728 (único com conteúdo real — ganhou os campos Estágio/O que vai ser feito com base no que já estava descrito no texto).

### O que foi avaliado e mantido como está

Antes de desenhar o que faltava, foi feito um levantamento do uso real dos arquivos-modelo nas 4 tarefas já registradas (não achismo — conteúdo lido arquivo por arquivo). `arquivos/` está vazia em 4 de 4 tarefas (só `.gitkeep`) — seria candidata a deixar de ser criada por padrão, mas o usuário decidiu **manter como está** (a criação automática). `consultas_bd_`, `rotinas_` (seção manual) e `conhecimento_extraido_` também têm baixo uso (3 de 4 tarefas só com o texto-modelo), mas isso é esperado por design (a maioria das tarefas não vai gerar conteúdo ali) — não foram alterados.

**Ajuste de nome (mesma sessão):** `evidencias/` e `arquivos/` eram as únicas pastas/arquivos da tarefa sem o sufixo da chave (todo o resto — `bugs_<CHAVE>.md`, `casos_de_teste_<CHAVE>.md`, etc. — já seguia esse padrão, justamente pra ficar identificável fora do caminho da pasta). A pedido do usuário, passaram a ser `evidencias_<CHAVE>/` e `arquivos_<CHAVE>/`, no script e retroativamente nas 4 tarefas já registradas (pastas renomeadas, links internos de evidência na NMTZ-11728 atualizados).

### Pendência ainda aberta

O gap de **bugs recorrentes entre tarefas diferentes** (não dentro da mesma tarefa) continua sem solução — não existe hoje nenhum índice/busca que cruze o conteúdo de `bugs_<CHAVE>.md` entre tarefas distintas. Fica registrado aqui como próximo passo possível, não decidido ainda com o usuário.

---

## 15. NOVAS FONTES ADICIONADAS À BIBLIOTECA: EFD ICMS/IPI, EFD Contribuições e GIA-TO (sessão 2026-08-06)

A pedido do usuário, mesmo princípio já usado para a ECD: guardar o PDF oficial em `fonte/` e gerar conhecimento em Markdown em `knowledge/dominio/`, para servir de referência ao gerar/validar casos de teste de tarefas relacionadas.

**Guia Prático EFD ICMS/IPI** (`fonte/efd_icms_ipi/manual_efd_icms_ipi.pdf`, Versão 3.2.3, Atualização 06/05/2026) — `scripts/extrair_efd_icms_ipi.py` (já existia como esqueleto não confirmado contra o PDF real; valores de versão/atualização preenchidos e confirmados nesta sessão). 263 registros gerados em `knowledge/dominio/sped/efd_icms_ipi/04_registros/`.

**Guia Prático da EFD Contribuições** (`fonte/efd_contribuicoes/manual_efd_contribuicoes.pdf`, Versão 1.35, Atualização 18/06/2021) — `scripts/extrair_efd_contribuicoes.py` (novo). 203 registros gerados em `knowledge/dominio/sped/efd_contribuicoes/04_registros/`.

Achado que valeu ajuste no motor genérico: os dois Guias Práticos usam um template de cabeçalho/rodapé diferente do "Manual de Orientação do Leiaute" da ECD (que começa com "Anexo ao Ato Declaratório Executivo Cofis") — o cabeçalho aqui é "Guia Prático [...] – Versão X" / "Atualização: ...". Adicionado `PADROES_CABECALHO_RODAPE_GUIA_PRATICO` em `core/gerenciadores/extrator_pdf/valores_padrao_sped.py`, ao lado do já existente `PADROES_CABECALHO_RODAPE_RFB` (que continua exclusivo da ECD).

Segundo achado, mais estrutural: nos dois Guias Práticos, o marcador usado pela ECD para distinguir o início real de um registro (`Nível Hierárquico`) frequentemente fica fora da janela de 15 linhas do motor — o Guia Prático intercala parágrafos inteiros de texto legal/explicativo entre o título "Registro XXXX:" e a tabela de campos, diferente da ECD (onde o marcador aparece logo em seguida). Solução adotada nos dois extratores novos/ajustados: `marcadores_inicio_real=[]` (aceita todo match como conteúdo real). O risco teórico de falso positivo — uma menção a "registro C100:" dentro de uma frase de changelog no fim do documento — não se materializou: a regra de "primeira ocorrência ganha" do motor garante que a definição real (sempre no capítulo de registros, antes do changelog) seja capturada primeiro; ocorrências posteriores são ignoradas pelo motor porque o código já existe no dicionário de unidades.

**GIA-TO / GIAM** (`fonte/gia_to/leiaute_giam_10.0.pdf`, Leiaute 10.0, Anexo III à Portaria SEFAZ TO nº 1.392/2019) — **não é um manual SPED/RFB** (é uma declaração estadual do Tocantins) e **não usa o motor genérico** de extração. Motivo: o leiaute é uma sequência de tabelas de campo por posição fixa organizadas em "Segmentos" (A a Z, sem blocos), e o PyMuPDF quebra os títulos de segmento em uma palavra por linha quando ficam colados a uma tabela anterior (comum neste documento) — o casamento de regex linha-a-linha do motor genérico não ficou confiável para este PDF específico (23 páginas). Em vez disso, `scripts/extrair_gia_to.py` (novo) contém os dados dos 19 segmentos transcritos à mão a partir do PDF (script roda uma vez; só precisa rodar de novo se a SEFAZ-TO publicar uma nova versão do leiaute). Gerado em `knowledge/dominio/fiscal/gia_to/03_segmentos/` (não em `sped/`, já que não é um documento do SPED federal).

Achado no próprio PDF oficial da GIA-TO (não é bug da extração, é inconsistência da publicação): nas tabelas de campo dos Segmentos R e S, a coluna "Observações" do primeiro campo (R1, S1) traz `=K` e `=P` respectivamente — valores que fazem sentido para os Segmentos K e P, mas não para R e S. Registrado como observação no Markdown de cada um; sinalizar ao usuário se isso gerar dúvida ao validar preenchimento real (o campo Segmento deve conter o próprio código do segmento).

`scripts/gerar_indice_raiz.py` rodado após a geração — `INDICE.md` já lista os três domínios novos (`dominio/fiscal/gia_to`, `dominio/sped/efd_contribuicoes`, `dominio/sped/efd_icms_ipi`).

---

## 16. NOVA FONTE ADICIONADA À BIBLIOTECA: EFD-Reinf (sessão 2026-08-06)

Resolve a pendência registrada na seção 5 ("`fonte/efd-reinf/` — 5 arquivos, ainda sem extração/indexação"). O
usuário trouxe também 2 arquivos novos que não estavam na pendência original: `NOTA TÉCNICA EFD_REINF
02_2026.pdf` e uma versão atualizada de `Evento R-4010.xlsx`.

**Leiaute dos eventos** (`fonte/efd-reinf/Leiautes da EFD-Reinf versão 2.1.2b.pdf`, 75 páginas, Versão
2.1.2b, outubro de 2025, Anexo ao ADE Cofis nº 23/2023) — `scripts/extrair_efd_reinf.py` (novo). 23 eventos
gerados em `knowledge/dominio/sped/efd_reinf/02_eventos/` (R-1000 a R-9015).

Diferença estrutural em relação à família ECD/EFD ICMS-IPI/EFD Contribuições: a EFD-Reinf organiza o
leiaute em **eventos** (`R-NNNN - <título>`), sem agrupamento em blocos — usa `padrao_grupo=None`. Isso expôs
uma limitação do motor genérico: `gerar_indice`/`executar` sempre criavam uma subpasta
`<rotulo_grupo>_desconhecido/` mesmo sem conceito de grupo. Corrigido em `core/gerenciadores/extrator_pdf/engine.py`
— pastas de unidade só ganham a subpasta de grupo quando `config.padrao_grupo is not None` (não afeta os
extratores já existentes, todos com grupo definido). Novo padrão `PADRAO_EVENTO_REINF` e novo preset de
cabeçalho/rodapé `PADROES_CABECALHO_RODAPE_EFD_REINF` em `valores_padrao_sped.py` (o cabeçalho aqui é só o
título do documento repetido, sem "Atualização:"/"RFB/Subsecretaria").

**Regras de validação nomeadas** (`Anexo II - Regras.pdf`, 4 páginas, ~37 regras `REGRA_XXX`) — pequeno o
suficiente para transcrever à mão em [regras_validacao.md](knowledge/dominio/sped/efd_reinf/regras_validacao.md),
já que cada evento no leiaute só referencia o *nome* da regra (ex: "REGRA_EMAIL_VALIDO"), sem repetir a
descrição.

**Controle de alterações** (2.1.2a → 2.1.2b, 1 página) e a **Nota Técnica 02/2026** (ajuste no R-4010 e na
Tabela 01 de Natureza de Rendimentos, ainda não incorporado a uma versão numerada do leiaute) também
transcritos à mão, em [controle_alteracoes.md](knowledge/dominio/sped/efd_reinf/controle_alteracoes.md) e
[notas_tecnicas/nota_tecnica_02_2026.md](knowledge/dominio/sped/efd_reinf/notas_tecnicas/nota_tecnica_02_2026.md).

**Não transcritos integralmente** (baixo retorno vs. esforço): o Anexo I - Tabelas (71 páginas, tabelas de
código como Natureza de Rendimentos, Países, Classificação Tributária, CPRB) e o Manual de orientação do
usuário (186 páginas, guia de processo/negócio, versão 2.1.2.1 — levemente anterior à 2.1.2b do leiaute).
Ambos ficam só em `fonte/efd-reinf/`, com um resumo do que cada um contém (sumário + página) em
[referencias_complementares.md](knowledge/dominio/sped/efd_reinf/referencias_complementares.md), para
saber quando vale abrir o PDF fonte direto. `Evento R-4010.xlsx` (planilha de exemplo) também só referenciado,
não convertido.

`indice.md` da EFD-Reinf tem uma seção "Outros documentos" adicionada manualmente (não gerada pelo script) —
comentário deixado no próprio arquivo para reaplicar essa seção se o leiaute mudar de versão e o script for
rodado de novo. `scripts/gerar_indice_raiz.py` rodado após a geração — `INDICE.md` já lista `dominio/sped/efd_reinf`.
