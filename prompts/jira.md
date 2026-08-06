# Uso do Contexto do Jira

Os campos abaixo já foram buscados e renderizados como texto plano por `core/pontes/jira_adapter.py` — você não precisa (e não deve tentar) buscar a tarefa novamente por conta própria. Antes de gerar qualquer caso de teste, confirme internamente que leu TODAS as seções a seguir que estiverem presentes no contexto (a maioria fica em campos customizados separados, NÃO só na descrição):

| Campo | Conteúdo típico |
|---|---|
| `summary` | Título da tarefa |
| `description` | Descrição / História de usuário / Critérios de aceite |
| `customfield_10068` | Solução técnica do desenvolvedor ("Alteração", "Adequação", "Implementação") |
| `customfield_10059` | Detalhamento técnico por arquivo / Planos de Teste numerados (1, 2, 3...) |
| `customfield_10049` | Checklist de desenvolvimento (Rotinas/Menus, Preparação do ambiente) |
| `customfield_10082` | Revisão de código (Aprovado, Pontos positivos, Requisitos e regras de negócio) |
| `customfield_10051` | Microsserviço / Revisão de código |
| `comment` | Comentários da tarefa — podem conter contexto adicional do dev/analista |

**Sinais de que existe escopo além da `description`** (procure ativamente por eles no contexto fornecido):
- Solução técnica menciona arquivos/telas/componentes que não aparecem nos critérios de aceite
- Existe um painel "Reprovação 01", "Reprovação 02" etc. — indica correção adicional feita após reprovação, que também precisa de caso de teste
- Checklist de desenvolvimento tem bullets que vão além dos requisitos formais
- Existe "Plano de teste 1", "Plano de teste 2", "Plano de teste 3"... tratando de assuntos diferentes — **nunca pare no primeiro plano encontrado, cubra todos**
- Solução técnica lista entidades filhas além das citadas nos requisitos

Se você gerar casos cobrindo apenas o que está na `description` (critérios de aceite + requisitos), a cobertura tipicamente fica em 40-60% do escopo real da tarefa.

**Ignore** o campo `customfield_10050` (cenários de teste já existentes/antigos) para fins de geração de casos novos — pode estar incompleto, mal formulado, ou cobrir uma regra desatualizada. Gere casos NOVOS a partir das fontes acima, sem parafrasear ou adaptar o que já estiver escrito lá.

Se alguma seção desta tabela estiver ausente do contexto fornecido, ela simplesmente não existe nesta tarefa — não invente conteúdo para preenchê-la.

## Consulta ao Confluence

O contexto já inclui, na seção "# Conhecimento Relevante" (quando presente), o conteúdo de páginas do Confluence já sincronizadas localmente e resolvidas automaticamente a partir das linhas "Caminho: ..." da tarefa (ver `core/pontes/knowledge_index.py`, que casa o caminho contra `knowledge/confluence/rotinas.md`). Use os nomes reais de telas, campos, abas e botões encontrados nessa seção (ex: "Aba Detalhes", "Local de estoque padrão - entradas"), nunca nomes genéricos ou inventados.

Se a tarefa referenciar outras páginas do Confluence (links `/wiki/spaces/.../pages/<ID>` ou smartlinks) que não apareceram na seção "Conhecimento Relevante" (ex: sem "Caminho:" reconhecível, ou rotina ainda não sincronizada) e você tiver, nesta conversa, acesso a uma ferramenta de consulta ao Confluence, consulte a página ANTES de gerar os casos.

Se nenhuma das duas fontes cobrir a rotina, prossiga com os nomes presentes na própria tarefa e **não invente** nomes de elementos de UI que não estejam em nenhuma fonte fornecida.
