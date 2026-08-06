---
confluence_page_id: 4987918393
confluence_versao: 6
titulo: "Usuários » Grupos de Usuários"
status: ativa
sincronizado_em: 2026-08-05T13:26:40
---

# Usuários » Grupos de Usuários

Objetivo
A rotina 'Grupo de Usuários' tem como objetivo permitir o cadastro de grupos de usuários e a concessão das respectivas permissões de acesso às rotinas do sistema, conforme o perfil e as atividades desempenhadas por cada equipe. Através dessa rotina, é possível centralizar o gerenciamento de permissões, garantindo que cada usuário vinculado ao grupo acesse apenas as funcionalidades correspondentes à sua função, proporcionando maior segurança e controle sobre as operações realizadas no sistema.
Acesso
Cadastros » Usuários » Grupo de Usuários
Índice
1.0 Pré-requisitos
Para utilizar esta rotina, é necessário que o usuário possua permissão de acesso à rotina Cadastros » Usuários » Grupo de Usuários.
2.0 Tela principal
Ao acessar a rotina, será exibida a listagem com todos os grupos de usuários cadastrados no sistema. O sistema já disponibiliza, por padrão, alguns grupos de usuários pré-cadastrados, que podem ser utilizados ou servir como base conforme a necessidade da empresa:
- Administrador
- Gerencial
- Contador
- Financeiro
- Comercial
A listagem apresenta as seguintes colunas:
- Código: código identificador do grupo de usuários, gerado automaticamente pelo sistema;
- Descrição: nome do grupo de usuários cadastrado;
- Ações: permite realizar a exclusão do grupo de usuários por meio do ícone de lixeira.
As colunas 'Código' e 'Descrição' permitem a ordenação dos registros, em ordem crescente ou decrescente, ao clicar sobre o título da coluna. Também é possível definir a quantidade de registros exibidos por página no campo 'Linhas por página'.
Para incluir um novo grupo de usuários, deve-se clicar no botão 'Novo'.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Filtros
Ao clicar no botão de filtro, localizado no canto superior direito da tela, será exibida uma janela que permite refinar a busca dos grupos de usuários cadastrados. Os campos disponíveis são:
- Código: permite filtrar os registros pelo código do grupo de usuários;
- Descrição: permite filtrar os registros pela descrição (nome) do grupo de usuários;
- Inativo: ao marcar a caixa de seleção 'Todos', serão exibidos na listagem também os grupos de usuários inativos, além dos ativos.
Após preencher os campos desejados, deve-se clicar no botão 'Filtrar' para aplicar o filtro. Para remover os filtros aplicados e limpar os campos, basta clicar no botão 'Limpar'.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Tela de criação
Para incluir um novo grupo de usuários, deve-se clicar no botão 'Novo'. Será exibida a tela de cadastro, contendo a seção 'Grupo de Usuário' com o seguinte campo:
- Descrição: identifica o nome do grupo de usuários que está sendo cadastrado. Esse nome pode ser genérico ou específico, conforme a necessidade da empresa (por exemplo: "Vendedores", "Financeiro", "Administradores"), e é utilizado para facilitar a identificação e o gerenciamento dos grupos cadastrados no sistema. Campo de preenchimento obrigatório.
Após preencher o campo, deve-se clicar no botão 'Salvar'. Ao salvar o cadastro, será habilitada a seção 'Permissões', onde serão concedidos os acessos às rotinas do sistema para os usuários vinculados ao grupo.
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 Adicionar permissões
Para conceder as permissões ao grupo de usuários, deve-se clicar no botão 'Adicionar', localizado na seção 'Permissões'. Será exibida uma janela contendo o seguinte campo:
- Menu: lista suspensa que permite selecionar a rotina do sistema para a qual a permissão será concedida.
Ao selecionar a rotina desejada, serão exibidas as permissões disponíveis para ela, organizadas em dois agrupamentos:
- Geral: permissões padrão da rotina, que controlam as ações básicas que os usuários do grupo poderão realizar, como 'Visualizar', 'Incluir', 'Alterar' e 'Excluir';
- Específicas: permissões particulares de cada rotina, que controlam comportamentos ou visualizações específicas dentro dela. As opções exibidas variam conforme a rotina selecionada.
Também estão disponíveis as opções 'Conceder Permissão Total', que ativa todas as permissões da rotina de uma só vez, e 'Remover Permissão Total', que desativa todas as permissões selecionadas.
Após ativar as permissões desejadas, deve-se clicar no botão 'Salvar' para que a rotina seja adicionada à listagem de permissões do grupo. É necessário que ao menos uma permissão da rotina esteja ativada, caso contrário, a rotina não será adicionada ao grupo. Para fechar a janela sem salvar, basta clicar no botão 'Cancelar'.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Demais opções da seção 'Permissões'
Ao lado do botão 'Adicionar', na seção 'Permissões', está disponível um botão de opções com as seguintes ações:
- Recarregar Permissões: atualiza a listagem de permissões concedidas ao grupo;
- Retrair/Expandir Todos: retrai/expande todas as rotinas listadas na seção, facilitando a visualização quando o grupo possui muitas permissões concedidas.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Importar permissões
Ao clicar no botão 'Permissões', localizado na parte superior da tela de cadastro, será exibida a janela 'Importar Permissões', que permite copiar as permissões de um grupo de usuários já cadastrado para o grupo atual. A janela contém o seguinte campo:
- Grupo: lista suspensa que permite selecionar o grupo de usuários do qual as permissões serão importadas.
Após selecionar o grupo desejado, deve-se clicar no botão 'Importar' para que as permissões sejam copiadas. Para fechar a janela sem importar, basta clicar no botão 'Cancelar'.
Essa funcionalidade é útil para agilizar o cadastro de novos grupos que possuam permissões semelhantes a grupos já existentes, evitando a necessidade de conceder as permissões manualmente, uma a uma.
[conteúdo visual omitido — ver página/tarefa original]
2.2.4 Exclusão e inativação do grupo
Na parte superior da tela de cadastro, está disponível um botão de opções com as seguintes ações:
- Excluir: realiza a exclusão do grupo de usuários. A exclusão somente será permitida caso o grupo não possua vínculos no sistema, como usuários associados a ele;
- Inativar cadastro: realiza a inativação do grupo de usuários. Grupos inativos deixam de ser exibidos na listagem principal da rotina, podendo ser visualizados por meio do filtro 'Inativo'.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Permissões Específicas
Além das permissões gerais, algumas rotinas do sistema possuem permissões específicas, que controlam comportamentos ou visualizações particulares dentro da rotina. Essas permissões são exibidas no agrupamento 'Específicas' ao adicionar ou editar a permissão da rotina correspondente.
As permissões específicas disponíveis são detalhadas nas seções abaixo.
3.1 Visualizar Apenas Pedidos Vendedor
Rotinas: Processos » Vendas » Pedido Venda e Processos » Vendas » Consulta Pedidos.
A permissão específica 'Visualizar Apenas Pedidos Vendedor' permite restringir a visualização dos pedidos de venda por vendedor. Por padrão, essa opção não vem selecionada.
Ao ativar essa permissão, os usuários vinculados ao grupo somente poderão visualizar, nas rotinas mencionadas, os pedidos de venda em que estejam selecionados como vendedor e/ou pedidos que ainda estejam sem vendedor vinculado. Pedidos de outros vendedores não serão listados.
Quando a permissão não estiver ativada, serão apresentados todos os pedidos, de todos os vendedores, incluindo os pedidos sem vendedor vinculado.
Essa permissão também pode ser configurada individualmente por usuário, na seção 'Permissões Customizadas' da rotina Cadastros » Usuários » Usuário. Nesse caso, a configuração realizada no cadastro do usuário prevalece sobre a configuração do grupo de usuários. Caso o usuário não possua uma permissão customizada definida para essa opção, será respeitada a configuração do grupo ao qual ele está vinculado.
4.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2302
20/02/2023
Autor: Eduarda
15/07/2026
Autor: Eduardo Krause
