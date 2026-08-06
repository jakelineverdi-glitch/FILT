---
confluence_page_id: 4987922364
confluence_versao: 2
titulo: "Contábil » Centro de Resultado"
status: ativa
sincronizado_em: 2026-08-05T13:27:03
---

# Contábil » Centro de Resultado

Objetivo
Permitir a configuração e gestão das áreas ou unidades de negócio responsáveis pelos resultados financeiros da empresa, possibilitando a alocação de receitas e despesas por centro de resultado. Esse cadastro tem como finalidade estruturar a organização para análises gerenciais, facilitando a apuração de lucratividade por setor, projeto ou filial, além de subsidiar relatórios financeiros detalhados.
Acesso
Cadastros » Contábil » Centro de Resultado
Índice
1.0 Pré-requisito
Não existem pré-requisitos específicos para utilizar a rotina.
2.0 Centro de Resultados
Permitir que o usuário cadastre, visualize, edite e exclua centros de resultado utilizados no controle gerencial da empresa. Esses centros são usados para segmentar receitas e despesas por setores, departamentos, projetos ou unidades, possibilitando análises financeiras mais detalhadas e apoiando a tomada de decisões estratégicas.
[conteúdo visual omitido — ver página/tarefa original]
- Botão “Novo” (canto superior direito): Permite cadastrar um novo centro de resultado, abrindo a tela de criação.
- Colunas da tabela:
- Código: Identificador numérico único atribuído a cada centro de resultado.
- Descrição: Nome do centro de resultado, como “Centro de Resultado Padrão”.
- Ações (ícone de lixeira): Permite excluir o centro de resultado selecionado.
- Paginação (centro inferior da tabela): Permite navegar entre páginas de resultados caso existam múltiplos registros.
- Filtro (ícone de funil): Possibilita aplicar filtros para facilitar a busca por centros de resultado específicos.
- Botão de Ajuda (ícone de "play" com círculo): Pode conter uma explicação visual ou tutorial da rotina (caso implementado).
2.1 filtros
Os filtros permitem ao usuário buscar registros com mais precisão.
[conteúdo visual omitido — ver página/tarefa original]
- Código: Permite filtrar centros de resultado com base em seu código numérico.
- Exemplo: pesquisar o centro de resultado com código "3".
- Descrição: Permite buscar pelo nome do centro de resultado.
- Útil quando o usuário conhece parte da descrição, como “Padrão”.
- Inativo (checkbox “Todos”):
- Quando marcado, exibe todos os centros de resultado, inclusive os que estão inativos.
- Quando desmarcado, exibe apenas os ativos.
Botões
- Filtrar: Aplica os critérios informados e atualiza a lista conforme os filtros.
- Limpar: Apaga os valores digitados nos campos e redefine o filtro.
3.0 Cadastro do Centro de Resultado
Para a inclusão de um novo registro clique em Novo, ira direcionar a tela de cadastro, ela permite criar e estruturar centros de resultado que servirão como divisores contábeis internos, com o objetivo de identificar e analisar a performance financeira por setores, projetos ou unidades da empresa.
[conteúdo visual omitido — ver página/tarefa original]
Descrição*: Campo obrigatório para nomear o centro de resultado (ex: “Centro de Resultado Matriz” ou “Comercial”), essa descrição será exibida em relatórios e telas financeiras do sistema.
 Máscara: Estrutura hierárquica que define o padrão de codificação dos centros, é configurada previamente e usada para manter a organização e agrupamento dos centros.
- Exemplo: uma máscara “01.01” indica que o centro “01 Centro de Resultado” está abaixo do grupo “00 Centro de Resultado Padrão”.
 Definir Máscara: Abre uma janela modal onde o usuário define a quantidade de dígitos por nível hierárquico da estrutura dos centros, garante que o cadastro siga um padrão uniforme de codificação.
Detalhes: Área onde são listadas as contas já criadas no plano de centro de resultado atual, exibe os centros em estrutura hierárquica (pai e filhos), permitindo expandir e organizar a árvore conforme o crescimento da empresa, os centros podem ser incluídos ou excluídos por ações do usuário. 
3.1 Definir Mascara
É utilizada para configurar a estrutura hierárquica dos códigos no momento da criação ou manutenção de centros de resultado no ERP, o formato da codificação dos centros de resultado com base em níveis estruturados por quantidade de dígitos, garantindo organização, padronização e facilidade de leitura nos relatórios contábeis e gerenciais.
[conteúdo visual omitido — ver página/tarefa original]
- Número de dígitos por nível:
Cada nível representa uma camada de agrupamento ou detalhamento. O valor informado define quantos dígitos o código daquele nível terá.
- Nível 1: definido com 2 dígitos → Exemplo: 01
- Nível 2: definido com 2 dígitos → Exemplo: 01
- Nível 3 ao 5: definidos com 0 dígitos → Não serão utilizados.
- Exemplo a ser gerado:
Exibe um exemplo prático da máscara que será utilizada. Com a configuração atual, será gerado um código no formato 01.01.
- Salvar: Aplica a máscara configurada e a estrutura passa a ser usada nos cadastros de centros de resultado.
- Cancelar: Fecha a janela sem gravar alterações.
Após definir a máscara clique em “SALVAR”.
3.2 Criar níveis do centro de resultado
No card “Detalhes” será criado os níveis do centro de resultados e também a descrição de cada centro, tem como propósito gerenciar os detalhes do centro de resultado selecionado, permitindo ao usuário visualizar e configurar informações como código, descrição e quais filiais estão autorizadas a utilizá-lo.
Ao clicar na descrição pré-configurada abre os campos para edição:
[conteúdo visual omitido — ver página/tarefa original]
- Código: Campo numérico que representa o identificador único do centro de resultado.
- Exemplo: 00 para o centro padrão.
- Descrição *: Nome que identifica o centro de resultado.
- Exemplo: Centro de Resultado Padrão.
- Filiais: Lista de filiais vinculadas ao centro de resultado.
- Aviso: "Bloqueado caso seja registro padrão ou possua saldo contábil", Isso significa que, se o centro for o padrão do sistema ou já estiver em uso contábil, algumas edições (como código ou status) serão bloqueadas para evitar inconsistências.
Ao clicar com o botão direito do mouse sobre a descrição do nível permite incluir novos centros de resultado.
[conteúdo visual omitido — ver página/tarefa original]
Abrirá a tela para informar a descrição:
[conteúdo visual omitido — ver página/tarefa original]
- Código: Campo preenchido automaticamente com base na estrutura da máscara. Ele representa a hierarquia do centro dentro do plano de resultados e não pode ser editado.
- Descrição *: Campo obrigatório onde o usuário deve inserir o nome descritivo do centro de resultado
Defina uma descrição e clique em “SALVAR”
A cada novo centro de resultado salvo, a tela permanecerá aberta e o sistema avançará automaticamente para o próximo código, facilitando o cadastro contínuo conforme a necessidade. Após finalizar as inclusões desejadas, basta clicar em “Voltar” para retornar à tela principal do Centro de Resultado.
Importante: todo centro de resultado é criado inicialmente com o status “Inativo”. Para que ele possa ser utilizado nos lançamentos, é necessário marcar manualmente a opção “Ativo”.
Ao clicar com o botão direito do mouse no centro de resultado criado é possível Excluir:
[conteúdo visual omitido — ver página/tarefa original]
Observação: Caso o centro de resultado já tenha sido utilizado em algum lançamento, sua exclusão não será permitida. Nesses casos, é necessário apenas inativá-lo.
Após a criação, os centros de resultado podem ser editados ou novos centros podem ser incluídos diretamente na mesma rotina.
Quando concluir o preenchimento das informações, clique no botão “Salvar”, localizado no cabeçalho da tela.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
23/04/2023
Autor: Marianne
2507
24/07/2025
Autor: Heloize
 
