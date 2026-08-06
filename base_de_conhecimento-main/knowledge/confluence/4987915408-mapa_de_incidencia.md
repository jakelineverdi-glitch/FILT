---
confluence_page_id: 4987915408
confluence_versao: 3
titulo: "Mapa de Incidência"
status: ativa
sincronizado_em: 2026-08-05T13:26:34
---

# Mapa de Incidência

Objetivo
A rotina 'Mapa de Incidência' tem como objetivo fornecer ao produtor rural uma visualização detalhada dos dados referentes aos registros de monitoramento de pragas. Essa ferramenta permite uma análise ampla e clara das incidências registradas, facilitando a identificação de padrões de infestação e áreas mais afetadas.
Com essas informações, o produtor pode tomar decisões de forma mais rápida e precisa, adotando medidas corretivas ou preventivas de controle de pragas no momento adequado. A visualização centralizada e abrangente dos dados possibilita uma gestão mais eficiente da lavoura, contribuindo para a redução de perdas e otimização do uso de defensivos agrícolas, promovendo uma estratégia de controle mais sustentável e eficaz.
Acesso
Produtor Rural » Monitoramento de Pragas » Mapa de Incidência
Índice 
1.0 Pré-requisitos
Para garantir que os dados do mapa de incidência sejam gerados corretamente, é necessário realizar alguns cadastros e processos prévios. Esses passos são fundamentais para o correto monitoramento e controle de pragas. Os principais cadastros e processos são:
- Cadastro de Praga: todas as pragas a serem monitoradas devem ser cadastradas na rotina ERP » Produtor Rural » Monitoramento de Pragas » Cadastro de Pragas. Nesse cadastro, é importante informar o nível de controle de cada praga, facilitando a gestão e o planejamento das ações de combate.
- Registrar Monitoramento: é necessário registrar os monitoramentos das pragas na rotina ERP » Produtor Rural » Monitoramento de Pragas » Registrar Monitoramento. Esse processo garante o acompanhamento contínuo da evolução da população de pragas na lavoura, fornecendo dados essenciais para a tomada de decisão e a geração do mapa de incidência.
Para que o mapa de calor seja gerado, é necessário que a área possua mapa cadastrado, além dos registros estarem vinculados a uma latitude e longitude no mapa, garantindo assim que a informação seja precisa. 
2.0 Funcionalidade dos campos e botões 
A seguir, uma breve descrição das funcionalidades dos campos e botões apresentados na rotina:
- Filtro ‘Período’ : utilizado para selecionar a data inicial e a data final para buscar os registros realizados para trazer os dados e compor a geração do mapa de incidência e gráfico diário; 
- Filtro ‘Monitoramento’: permite selecionar dados importantes para retornar os dados que irão compor a geração do mapa de incidência e gráfico diário;
- ‘Fazenda’: permite selecionar uma fazenda específica para trazer os dados referente aos registros;
- ‘Área’: permite selecionar uma área específica da fazenda para trazer os dados referente aos registros de monitoramentos;
- ‘Praga’: permite selecionar uma praga para realizar a busca dos registros de monitoramentos. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Mapa de calor
Após realizar a inclusão das rotinas mencionadas, caso a área/talhão possua mapa desenhado e o(s) monitoramento(s) foram feitos a partir do mapa (quando contém planejamento) ou foi incluída a latitude e longitude no momento de realizar o registro, então ao filtrar os dados na rotina será gerado o mapa de calor da área. 
O mapa de calor é gerado a partir da comparação de dados, a comparação acontece entre os registros realizados e o nível de controle realizado para a praga filtrada. O mapa de calor é representado pelas cores: verde, amarelo, laranja e vermelho.
Cada cor representa o nível de presença da praga na área filtrada. Quanto mais próximo de vermelho, mais próximo do nível de controle a praga se encontra.
- Verde: representa a ausência da praga naquele ponto amostrado;
- Amarelo: representa a baixa incidência da praga naquele ponto amostrado;
- Laranja: representa uma incidência próxima ao nível de controle a praga naquele ponto amostrado;
- Vermelho: representa a presença da praga naquele ponto amostrado, onde a mesma atingiu ou ultrapassou o nível de controle. 
Caso seja filtrado um período maior de um dia, então será apresentado todos os pontos amostrados de todos os registros incluídos no período informado.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Gráfico diário
Também será possível gerar o gráfico diário, que apresentará os valores das pragas registrados por dia, conforme o período filtrado. Esse gráfico oferece uma visualização mais detalhada e facilita a tomada de decisões de forma mais assertiva e estratégica. Para a visualização do gráfico não é necessário possuir mapa cadastrado na área selecionada.
O gráfico diário é gerado com base nas informações inseridas na rotina ERP » Produtor Rural » Monitoramento de Pragas » Registrar Monitoramento. No eixo Y, são exibidos os valores observados da praga selecionada, enquanto no eixo X são apresentadas as datas correspondentes aos registros.
Caso haja mais de um registro para a mesma data e praga, o sistema calculará a média dos valores registrados, apresentando essa média no gráfico para garantir uma visão consolidada e precisa.
A rotina de Mapa de Incidência foi aprimorada com o objetivo de oferecer maior clareza na visualização dos dados de pragas monitoradas nas lavouras. Essa melhoria visa garantir que o controle fitossanitário seja aplicado no momento certo, aumentando a eficiência das ações e reduzindo custos com defensivos.
O principal foco da alteração está na reformulação do gráfico diário, que agora passa a ser exibido no formato de barras empilhadas. O eixo horizontal representa o nome do planejamento ou registro (campo “Descrição”), enquanto o eixo vertical exibe a quantidade de pragas encontradas. Cada barra é dividida por ponto monitorado, permitindo analisar não apenas o total registrado por dia, mas também a contribuição individual de cada ponto. Balões informativos foram incluídos em cada barra, trazendo detalhes como nome da área, ponto, quantidade encontrada, data e cor representativa. Além disso, uma legenda mostra a correspondência entre as cores e os pontos monitorados.
Também foram feitas melhorias nos filtros da rotina. Os campos Data inicial, Data final, Fazenda, Área e Praga se tornaram obrigatórios para a geração do gráfico, com validações visuais (como bordas vermelhas e mensagens de aviso) para indicar o preenchimento incorreto. Foi adicionado um botão “Filtrar”, que valida os campos antes de buscar os dados. Caso não existam registros para os filtros aplicados, o sistema exibe uma mensagem informando a ausência de lançamentos. Se a área selecionada não possuir um mapa cadastrado, uma notificação de aviso é apresentada, mas ainda assim o gráfico diário será exibido caso existam dados.
Essas alterações visam tornar a análise mais visual, precisa e alinhada com a realidade do campo, facilitando a tomada de decisão do produtor rural.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2410
27/09/2024
Autor: Marina Cristina Pissáia
2412
28/11/2024
Revisor: Marina Cristina Pissáia
2505
07/07/2025
Maria Eduarda Battisti
