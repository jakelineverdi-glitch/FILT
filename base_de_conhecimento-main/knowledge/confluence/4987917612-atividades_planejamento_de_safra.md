---
confluence_page_id: 4987917612
confluence_versao: 2
titulo: "Atividades » Planejamento de Safra"
status: ativa
sincronizado_em: 2026-08-05T13:28:51
---

# Atividades » Planejamento de Safra

Objetivo
A rotina Planejamento de Safra, disponível no aplicativo Mobile, tem como finalidade permitir que produtores rurais e gestores agrícolas realizem o planejamento completo das safras de forma digital e integrada. Por meio dessa rotina, é possível organizar áreas produtivas, cadastrar culturas e cultivares, definir rendimentos estimados, acompanhar prazos e metas, e integrar os dados com o sistema ERP Web.
Essa funcionalidade contribui para:
- Melhor alocação de recursos;
- Tomada de decisão mais ágil e estratégica;
- Redução de custos e desperdícios;
- Integração das informações de campo com o backoffice.
Além disso, o sistema permite o acompanhamento visual das áreas planejadas, distinção por status (atrasado, em andamento, cadastrado, concluído) e controle detalhado por safra e cultura, otimizando a gestão agrícola como um todo.
---
Acesso
📍 Caminho no sistema: Filt Produtor Rural mobile » Atividades » Planejamento de Safra
---
Índice
- Objetivo
- Acesso
- Índice
- 1.0 Pré-requisitos
- 2.0 Utilização da Rotina
- 2.1 Tela Inicial - Listagem de Planejamento
- 2.2 Inclusão de Novo Planejamento
- 2.3 Cadastro dos Detalhes do Planejamento
- 2.4 Cadastro de cultivares por área
- 2.5 Edição de Planejamento
- 2.6 Sincronização com o ERP Web
- 3.0 Versão do sistema documentado
---
1.0 Pré-requisitos
- Mobile » Propriedade » Fazendas
Permite o cadastro e consulta das fazendas disponíveis para planejamento.
- Mobile » Cadastros » Safra
Define as safras que poderão ser associadas aos planejamentos.
- Mobile » Cadastros » Cultivar
Contém as cultivares que poderão ser vinculadas às áreas no planejamento.
- Permissões obrigatórias: O usuário deve ter acesso ao módulo Produtor Rural, e o tipo de contribuinte precisa estar classificado como Pessoa Física ou Jurídica no segmento “Propriedade Rural”.
---
2.0 Utilização da Rotina
2.1 Tela Inicial – Listagem de Planejamentos
Para acessar a rotina, na tela inicial do aplicativo, selecionar a opção de atividades e em seguida planejamento de safra. 
[conteúdo visual omitido — ver página/tarefa original]
Ao acessar a rotina, será apresentada uma lista com todos os planejamentos de safra do estabelecimento, organizados por status e ordem cronológica. Cada planejamento exibe:
- Código
- Descrição
- Áreas vinculadas
- Safra
- Cultura
Status exibidos nas seções:
Status
Cor da tag
Informação adicional
Atrasado
Vermelha
Exibe quantos dias está atrasado
Em andamento
Amarela
Exibe quantos dias faltam para o fim
Cadastrado
Cinza
Exibe quantos dias faltam para iniciar
Concluído
Verde
Apenas a palavra “Concluído”
[conteúdo visual omitido — ver página/tarefa original]
Funcionalidades da tela:
- 🔍 Campo de busca por descrição, safra ou cultura
- ➕ Botão no canto inferior para adicionar novo planejamento
- ⬅️ Botão para retornar à tela anterior
[conteúdo visual omitido — ver página/tarefa original]
---
2.2 Inclusão de Novo Planejamento
Ao clicar no botão ➕, será aberta a tela “Novo Planejamento”.
Campos obrigatórios:
Campo
Tipo
Fonte/Descrição
Fazenda
Menu suspenso
Listagem vinda da rotina Mobile » Propriedade » Fazendas
Áreas/Talhões
Seleção múltipla
Traz áreas da fazenda selecionada, com imagem ou ícone de localização
⚠️ O botão “Planejar” só será habilitado após seleção da fazenda e pelo menos uma área.
[conteúdo visual omitido — ver página/tarefa original]
---
2.3 Cadastro dos Detalhes do Planejamento
Após clicar em “Planejar”, o usuário será direcionado para preencher os dados:
Campo
Tipo
Regras
Descrição
Texto
Obrigatório
Safra
Menu suspenso
Obrigatório – Traz dados do cadastro de safras
Cultura
Pesquisa
Obrigatório 
Unidade de medida
Pesquisa
Obrigatório – Traz dados do ERP – Estoque
Valor estimado
Numérico (R$)
Opcional
Data inicial/final
Calendário
Obrigatório 
🔄 Apenas uma safra pode ser vinculada por planejamento. Para culturas diferentes, devem ser criados planejamentos distintos.
[conteúdo visual omitido — ver página/tarefa original]
---
2.4 Cadastro de Cultivares por Área
Ao clicar no botão ➕ em cada seção de área, o usuário acessa a tela “Novo Planejamento” (cultivar).
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Campos obrigatórios:
Campo
Tipo
Observações
Área/Talhão
Bloqueado
Vem preenchido com o talhão selecionado
Cultivar
Menu suspenso
Listagem de cultivares cadastradas
Percentual
Numérico (%)
Vinculado ao campo “Área” – cálculo automático conforme preenchido
Área
Numérico (ha)
Vinculado ao campo “Percentual” – cálculo automático
Rendimento esperado
Numérico (inteiro)
Exibido como unidade de medida + “/ha” (ex.: “Sacas/ha”)
📌 É validado automaticamente se a soma do uso da área não ultrapassa 100% da área cadastrada para a mesma safra.
[conteúdo visual omitido — ver página/tarefa original]
---
2.5 Edição de Planejamento
O planejamento só poderá ser editado se não houver atividades vinculadas (em andamento ou concluídas). Caso existam, os campos ficam bloqueados para alteração.
---
2.6 Sincronização com o ERP Web
- A sincronização ocorre automaticamente com internet ativa.
- Caso esteja offline, a sincronização poderá ser feita manualmente em:
📍 Mobile » Ajustes » Sincronizar dados
---
3.0 Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
1.0
10/07/2025
Maria Battisti
