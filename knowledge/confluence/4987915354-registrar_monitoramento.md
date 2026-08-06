---
confluence_page_id: 4987915354
confluence_versao: 3
titulo: "Registrar Monitoramento"
status: ativa
sincronizado_em: 2026-08-05T13:26:34
---

# Registrar Monitoramento

Objetivo
A rotina 'Registrar Monitoramento' permite ao usuário registrar precisamente as ocorrências de pragas em suas áreas cultivadas, garantindo o acompanhamento sistemático das infestações e facilitando a tomada de decisão para controle fitossanitário. Com esta funcionalidade, é possível vincular os registros de monitoramento a fazendas e talhões específicos, armazenando informações como localização geográfica, data de coleta, pragas encontradas e níveis de infestação, promovendo uma gestão eficaz da saúde vegetal.
Acesso
ERP » Produtor Rural » Monitoramento de Pragas » Registrar Monitoramento
Índice
1.0 Pré-requisitos
Para utilizar esta rotina, é necessário ter cadastrados previamente no sistema: 
- Cadastro de Fazendas: disponível em ERP » Produtor Rural » Propriedades » Cadastro de Fazendas, é obrigatório para selecionar a propriedade onde o monitoramento será realizado.
- Cadastro de Talhões: acessível em ERP » Produtor Rural » Propriedades » Cadastro de Áreas Talhões, é necessário para definir as áreas específicas de monitoramento dentro da fazenda selecionada.
- Cadastro de Pragas: localizado em ERP » Produtor Rural » Monitoramento de Pragas » Cadastro de Pragas, é essencial para vincular as pragas que serão monitoradas durante a atividade.
2.0 Listagem Inicial
Ao acessar a rotina "Registrar Monitoramento", será exibida uma tabela contendo todos os monitoramentos de pragas previamente cadastrados no sistema. A listagem apresenta as seguintes colunas:
- ‘Fazenda’: exibe o nome da propriedade rural onde o monitoramento foi realizado. Por exemplo: "Fazenda Santa Maria" ou "Sítio Esperança". Este campo é preenchido automaticamente com base no cadastro de fazendas do sistema.
- ‘Área/Talhão’: mostra a área específica dentro da fazenda que foi monitorada, como "Talhão 01 - Soja" ou "Área Norte - Milho". O sistema vincula automaticamente os talhões cadastrados à fazenda selecionada.
- ‘Ação (Remover)’: apresenta um ícone de lixeira para exclusão do registro de monitoramento. Ao clicar neste ícone, o sistema solicitará confirmação antes de remover permanentemente o monitoramento selecionado.
[conteúdo visual omitido — ver página/tarefa original]
- Inclusão de Novo Monitoramento:
Para registrar um novo monitoramento de pragas, acione o botão ‘Novo’, localizado no canto superior direito da tela. Esta ação abrirá uma janela com o formulário de cadastro, dividido em seções (como ‘Geral’ e ‘Monitoramento’, detalhadas nos itens 2.1 e 2.2).
2.1 Seção "Geral"
O campo 'Fazenda' apresenta em lista suspensa todas as propriedades rurais cadastradas no sistema. Ao selecionar uma fazenda, o sistema automaticamente carrega no campo 'Área/Talhão' os talhões vinculados àquela propriedade, permitindo ao usuário selecionar a área específica onde o monitoramento será registrado. Estes dois campos são obrigatórios para dar continuidade ao processo.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Seção "Monitoramento"
Após a seleção da fazenda e talhão, o sistema exibe uma listagem dos monitoramentos já realizados naquela área, contendo informações como data do registro e descrição. Nesta seção encontra-se o botão 'Adicionar', que ao ser acionado abre a funcionalidade de mapeamento georreferenciado.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Adicionar Ponto de Amostragem
Ao clicar no botão 'Adicionar', o sistema apresenta uma interface com mapa integrado onde o usuário deve marcar o ponto exato da coleta. Após a seleção da localização no mapa, o botão 'Salvar' armazena as coordenadas geográficas (latitude e longitude) e abre automaticamente a janela para registro detalhado das pragas encontradas.
[conteúdo visual omitido — ver página/tarefa original]
2.4 Registrar Ocorrências de Pragas
Na janela de Registrar Monitoramento, os campos:
- 'Data do Monitoramento' é preenchido automaticamente com a data atual, podendo ser ajustado manualmente quando necessário. 
- O campo 'Descrição' permite ao usuário adicionar observações relevantes sobre as condições do monitoramento. 
- Para cadastrar as pragas encontradas, o botão 'Adicionar Praga' habilita os campos de seleção: 
- 'Nome da Praga' (lista suspensa com todas as pragas cadastradas no sistema), 
- 'Quantidade Encontrada' (campo numérico obrigatório) e 'Estágio de Desenvolvimento' (informação complementar sobre a praga). 
- O sistema calcula automaticamente a densidade populacional com base nos parâmetros pré-definidos para cada cultura. 
- Os botões 'Salvar' e 'Cancelar' permitem respectivamente armazenar ou descartar as informações registradas.
[conteúdo visual omitido — ver página/tarefa original]
2.5 Detalhes Adicionais:
- Filtros: A tabela permite filtrar os resultados por período, descrição e Status do monitoramento utilizando o botão de busca acima da listagem.
[conteúdo visual omitido — ver página/tarefa original]
- Ordenação: Os dados podem ser organizados por qualquer coluna (ex.: clicar em "Fazenda" para ordenar em ordem alfabética).
- Paginação: Quando há muitos registros, a tabela exibe controles de navegação na parte inferior.
3.0 Versão do Sistema Documentado
Versão do Sistema
Data
Autor/Revisor
2506
30/06/2025
Adriano França
