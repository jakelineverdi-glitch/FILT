# Instruções para o Claude neste projeto

Contexto completo da arquitetura e decisões: [CONTEXTO_PROJETO.md](CONTEXTO_PROJETO.md). Estrutura de pastas: [README.md](README.md).

## Fluxo automático ao receber uma tarefa do Jira

Sempre que o usuário informar uma chave do Jira (ex: `NMTZ-11728`) ou colar um link
`https://nimitz.atlassian.net/browse/<CHAVE>`, antes de prosseguir com qualquer análise:

1. Verificar se `tarefas/<CHAVE>/` já existe.
2. **Se NÃO existir:**
   - Rodar `python scripts/criar_pasta_tarefa.py <CHAVE>` para criar a pasta com o snapshot do Jira e os arquivos-modelo (`bugs_`, `rotinas_`, `consultas_bd_`, `casos_de_teste_`, `execucao_`, `conhecimento_extraido_`, `evidencias_<CHAVE>/`, `arquivos_<CHAVE>/`).
   - Rodar `python scripts/gerar_indice_tarefas.py` para atualizar `TAREFAS.md` na raiz.
3. **Se JÁ existir:**
   - Rodar `python scripts/criar_pasta_tarefa.py <CHAVE> --atualizar-jira` para atualizar `tarefa_<CHAVE>.md` com o snapshot mais recente do Jira (status, comentários, campos podem ter mudado desde a última vez).
   - Ler o conteúdo já registrado na pasta (`bugs_`, `rotinas_`, `consultas_bd_`, `casos_de_teste_`, `conhecimento_extraido_`) e usar como base da conversa — não repetir trabalho já feito, e continuar a partir do que já está registrado em vez de recomeçar do zero.
4. Rodar sempre `python scripts/gerar_indice_tarefas.py` depois de qualquer criação/atualização de pasta, para manter `TAREFAS.md` em dia.
5. Não exibir no chat o conteúdo/resumo da tarefa (snapshot do Jira, campos, descrição). Apenas confirmar que a pasta foi verificada/criada e o índice atualizado, e perguntar ao usuário o que deseja fazer a seguir (ex.: criar casos de teste, verificar dados da tarefa, buscar algo no BD/Confluence).
6. Nunca sobrescrever manualmente os arquivos de trabalho (`bugs_`, `casos_de_teste_`, `rotinas_`, `consultas_bd_`, `execucao_`, `conhecimento_extraido_`) — eles são editados ao longo do trabalho na tarefa; só o script decide o que regravar (e só `tarefa_<CHAVE>.md`, com `--atualizar-jira`).
7. Isso não é um pipeline automático de execução — só a criação/atualização da pasta, o índice e a leitura do que já existe são automáticos. A busca em banco de dados/Confluence e a execução dos casos de teste continuam sendo feitas apenas quando o usuário pedir explicitamente.

## Gatilho para remapear o schema do banco ERP

`knowledge/investigacao/banco_dados/schema/` documenta um recorte do schema real do banco MySQL do ERP Filt (gerado por `scripts/mapear_schema_erp.py`, que só roda sob demanda — nunca automaticamente, pois depende de conexão ao vivo com o banco). Esse mapeamento pode ficar desatualizado quando o Filt ganha uma versão nova.

Sempre que, durante uma tarefa, aparecer uma tabela ou coluna do ERP que **não bate** com o que está documentado ali (nome diferente, coluna que não existe, tabela mencionada na tarefa mas ausente do mapeamento), sinalizar isso ao usuário e sugerir rodar `python scripts/mapear_schema_erp.py` de novo antes de seguir — não rodar automaticamente sem perguntar, já que é uma consulta ao vivo ao banco.

## Registro automático de pedidos ainda não implementados

Sempre que o usuário pedir para fazer algo que ainda não existe no projeto (uma funcionalidade, script, integração, extração, fluxo etc. que hoje não está implementado):

1. Avisar no chat que aquilo ainda não foi implementado.
2. Adicionar uma nota em `PENDENCIAS.md`, contendo: data da sessão, o que foi pedido, e contexto suficiente para decidir depois se vale implementar e como.
3. Perguntar ao usuário como prosseguir no momento (implementar agora, deixar como pendência, ou ignorar) — o registro não substitui essa pergunta, só garante que o pedido não se perca caso a decisão seja adiada.
