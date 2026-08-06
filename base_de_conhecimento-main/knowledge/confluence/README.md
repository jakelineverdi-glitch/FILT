# Documentação do Confluence (sincronizada)

Espelho local, em Markdown, das páginas do Confluence referenciadas por
`CONFLUENCE_ROOT_PAGE_ID` (`.env`) — gerado automaticamente por
`core/orquestradores/confluence_sync.py`, acionado pelo menu
(`ferramentas.bat` ou `python scripts/menu.py`, opção 1).

**Não edite os arquivos `<page-id>-<slug>.md` manualmente** — eles são
sobrescritos na próxima sincronização. Se algo estiver errado, corrija no
Confluence e sincronize de novo.

## Como funciona

- Cada página vira um arquivo `<page-id>-<slug-do-titulo>.md`, com
  frontmatter (`confluence_page_id`, `confluence_versao`, `titulo`,
  `status`, `sincronizado_em`).
- Rodar a sincronização de novo só baixa páginas novas ou com versão mais
  recente que a local — não refaz tudo.
- Página removida do Confluence não é apagada aqui — só marcada
  (`status: possivelmente_removida`), pra você decidir o que fazer.
- Imagem/vídeo/anexo dentro da página vira a marcação
  `[conteúdo visual omitido — ver página/tarefa original]` no lugar —
  não gera erro nem cria buraco silencioso no texto.
- `indice.md` (gerado por `scripts/gerar_indice_confluence.py`) lista
  título, status e ID de cada página já sincronizada.

## Log de execução

Cada verificação/sincronização é registrada em `logs/confluence_sync.log`
(pasta não versionada — é histórico de execução local, não conhecimento).
