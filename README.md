# Base de Conhecimento V1

Plataforma de apoio a analistas de QA/testes de um ERP: conhecimento técnico, de negócio e de testes armazenado em Markdown, consultado por scripts Python, com o Claude atuando apenas onde há raciocínio real a fazer (não como banco de dados).

Contexto completo da arquitetura e decisões: [CONTEXTO_PROJETO.md](CONTEXTO_PROJETO.md).

## Configuração inicial (rodar uma vez após clonar)

```bash
git config core.hooksPath .githooks
```

Isso ativa o hook `.githooks/pre-commit`, que regenera `INDICE.md` e `TAREFAS.md` automaticamente a cada commit. É uma configuração **local** (fica em `.git/config`, não é versionada) — precisa ser rodada por cada pessoa que clonar o repositório.

Também copie `.env.example` para `.env` e preencha com suas credenciais (Jira, banco do ERP, etc.):

```bash
cp .env.example .env
```

Pra abrir a central de ferramentas (Confluence, índices, métricas), dê duplo clique em `ferramentas.bat` na raiz — ou rode `python scripts/menu.py` diretamente.

## Estrutura

```
fonte\                     Documentos oficiais originais (ex: manuais em PDF), nunca modificados
knowledge\                 Conhecimento em Markdown (fonte da verdade)
  confluence\              Documentação do Confluence sincronizada (páginas -> Markdown, ver "Documentação do Confluence" abaixo)
  investigacao\banco_dados\ Documentação do banco ERP (servidor, schema mapeado) — ver knowledge/investigacao/banco_dados/README.md
    consultas_sql\           Catálogo de consultas SQL reaproveitáveis, referenciadas por tarefas/
tarefas\                   Registro por tarefa do Jira verificada (tarefa_, bugs_, rotinas_, consultas_bd_, casos_de_teste_, execucao_, conhecimento_extraido_<CHAVE>.md + evidencias_<CHAVE>/, arquivos_<CHAVE>/)
core\
  pontes\                  Integração com sistemas externos (Jira, Confluence, banco ERP, cache em arquivo)
  orquestradores\          Fluxos de múltiplas etapas (Jira -> contexto -> prompt, sincronização do Confluence)
  gerenciadores\           Lógica determinística de domínio (índice, roteamento, validação, métricas)
    extrator_pdf\          Extrator de PDF: motor reaproveitável de extração de PDF -> Markdown (ver seu README.md)
scripts\                   CLIs que executam as ações acima (ou use ferramentas.bat / scripts/menu.py)
indices\                   Índices gerados pelos scripts (não é fonte da verdade — pode ser recriado)
prompts\                   Módulos de prompt usados pelo prompt_builder
cache\                     Cache em arquivo (gerado em tempo de execução)
logs\                      Logs de execução (ex: sincronização do Confluence) — não versionado
```

Este projeto **não usa banco de dados**. Toda persistência é em arquivo (Markdown, JSON).

## O que já foi executado

### Extração de manuais SPED (ECD, e outros por vir)

```
python scripts/extrair_ecd.py --todos
```

Lê `fonte/ecd/manual_ecd_leiaute_9.pdf`, identifica registros do manual e gera:
- `knowledge/dominio/sped/ecd/04_registros/bloco_{bloco}/{registro}.md`
- `knowledge/dominio/sped/ecd/indice.md`

Processa o manual inteiro por padrão (filtro piloto do registro I157, usado só para validação inicial, está desativado). O motor de extração é reaproveitável — ver `core/gerenciadores/extrator_pdf/README.md` para criar um extrator de outro manual (ex: `scripts/extrair_efd_icms_ipi.py`, ainda não testado contra um PDF real — serve de exemplo de estrutura).

**Status: extração validada.** O script:
- ✅ Detecta o início real de cada registro (descarta sumário e listagens de capítulos)
- ✅ Filtra cabeçalho/rodapé que se repetem em toda página
- ✅ Reconstrói parágrafos a partir de linhas fragmentadas
- ✅ Remove duplicatas de blocos de texto
- ✅ Registra a página impressa no documento (rodapé) em vez da página física do arquivo

### Índice centralizado

```
python scripts/gerar_indice_raiz.py
```

Gera `INDICE.md` na raiz a partir de todo `knowledge/dominio/`. Roda automaticamente a cada commit via `.githooks/pre-commit` (ver "Configuração inicial" acima).

### Relatório de métricas de uso

```
python scripts/relatorio_metricas.py
```

Lê `indices/metricas_uso.jsonl` (gravado a cada geração de caso de teste concluída, ver `core/gerenciadores/metrics.py`) e mostra consumo estimado (tokens por heurística de caracteres) acumulado e por chamada.

### Registro de tarefas verificadas

> Automático: ao informar uma chave/link do Jira na conversa com o Claude, ele roda os dois comandos abaixo por conta própria (ver `CLAUDE.md`) — criando a pasta se for tarefa nova, ou atualizando só o snapshot do Jira e usando o que já está registrado como base se a tarefa já existir. Os comandos abaixo servem pra rodar manualmente, se preferir.

```
python scripts/criar_pasta_tarefa.py NMTZ-8105
python scripts/gerar_indice_tarefas.py
```

O primeiro busca a tarefa no Jira e cria `tarefas/NMTZ-8105/` com:
- `tarefa_NMTZ-8105.md` — snapshot dos campos extraídos do Jira
- `bugs_NMTZ-8105.md` — achados encontrados durante a validação
- `rotinas_NMTZ-8105.md` — rotinas do ERP navegadas (pré-preenchido com o que for identificado automaticamente na descrição)
- `consultas_bd_NMTZ-8105.md` — índice de consultas usadas, referenciando `knowledge/investigacao/banco_dados/consultas_sql/` (não duplica a query)
- `casos_de_teste_NMTZ-8105.md` — casos de teste BDD gerados
- `execucao_NMTZ-8105.md` — status de execução por estágio (Homologação AT/Master, Produção — ver `CONTEXTO_PROJETO.md`)
- `conhecimento_extraido_NMTZ-8105.md` — candidatos de conhecimento reutilizável (preenchido só quando aplicável)
- `evidencias_NMTZ-8105/`, `arquivos_NMTZ-8105/` — anexos/prints e arquivos gerados durante o trabalho na tarefa

Modelos preenchidos manualmente ao longo do trabalho — não sobrescreve o
que já existir, exceto `tarefa_<CHAVE>.md` com `--atualizar-jira`. O
segundo gera `TAREFAS.md` na raiz, um índice com chave, área, status e nº
de bugs de cada tarefa já registrada — também roda automaticamente via git
hook.

### Documentação do Confluence

```
python scripts/menu.py   # opção 1
```

Sincroniza `knowledge/confluence/` a partir da página raiz configurada em `CONFLUENCE_ROOT_PAGE_ID` (`.env`) — mesma conta/token do Jira, já que é o mesmo site Atlassian. Fluxo: verifica versão de cada página (leve, sem baixar conteúdo), lista o que é novo/atualizado, **pergunta antes de gravar**. Página excluída do Confluence não é apagada localmente, só marcada (`status: possivelmente_removida`). Cada execução grava um log em `logs/confluence_sync.log`.

Imagem/vídeo/anexo dentro de uma página não quebra a extração — vira uma marcação (`[conteúdo visual omitido]`) no lugar, em vez de erro ou buraco silencioso no texto.

`python scripts/gerar_indice_confluence.py` gera `knowledge/confluence/indice.md` (roda automaticamente ao sincronizar pelo menu, e a cada commit via git hook).

`python scripts/gerar_indice_rotinas.py` gera `knowledge/confluence/rotinas.md` — lista todas as rotinas do sistema, agrupadas pelo primeiro segmento do título de cada página (ex: "Cadastros", "Processos"), a partir do padrão "A » B » C" que a maioria dos títulos já segue. Também roda automaticamente ao sincronizar pelo menu e a cada commit.

### Indexação de código-fonte

```
python scripts/indexar_codigo_fonte.py
```

Depende de `SOURCE_CODE_PATH` no `.env` apontando para o código do ERP. **Ainda não executado** — nunca testado de fato (ver pendência em `CONTEXTO_PROJETO.md` sobre possível bug de `sys.path`).

## Scripts disponíveis

| Script | Função | Status |
|---|---|---|
| `scripts/extrair_ecd.py` | Extrai registros da ECD do PDF para Markdown | Executado (70 registros), qualidade validada |
| `scripts/extrair_efd_icms_ipi.py` | Exemplo de extrator para outro manual SPED | Não testado (sem PDF real ainda) |
| `scripts/gerar_indice_raiz.py` | Gera `INDICE.md` centralizado a partir de `knowledge/dominio/` | Executado, rodando também via git hook |
| `scripts/relatorio_metricas.py` | Resumo de consumo estimado por chamada de geração de teste | Executado |
| `scripts/criar_pasta_tarefa.py` | Cria `tarefas/<CHAVE>/` com snapshot do Jira + modelos de bugs/consultas/casos | Executado (NMTZ-8105) |
| `scripts/gerar_indice_tarefas.py` | Gera `TAREFAS.md` a partir de `tarefas/` | Executado, rodando também via git hook |
| `scripts/menu.py` (ou `ferramentas.bat`) | Menu central: Confluence, índices, métricas | Executado — primeira versão, pendente de revisão (ver `CONTEXTO_PROJETO.md`) |
| `scripts/gerar_indice_confluence.py` | Gera `knowledge/confluence/indice.md` | Executado (382 páginas) |
| `scripts/gerar_indice_rotinas.py` | Gera `knowledge/confluence/rotinas.md` — rotinas agrupadas por caminho de menu | Executado (382 rotinas, 49 grupos) |
| `scripts/indexar_codigo_fonte.py` | Indexa classes Java/TS e tabelas SQL em JSON | Não executado |
