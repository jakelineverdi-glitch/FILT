---
confluence_page_id: 4987914493
confluence_versao: 2
titulo: "Painéis de Gestão » Custos por Atividade"
status: ativa
sincronizado_em: 2026-08-05T13:25:25
---

# Painéis de Gestão » Custos por Atividade

Objetivo
A rotina "Custos por Atividade" foi desenvolvida para oferecer uma visão detalhada e interativa dos valores planejados e realizados, distribuídos por safra, fazenda e cultura. Ela possibilita ao produtor rural monitorar e comparar com precisão o desempenho financeiro de cada atividade agrícola, identificando quais foram as mais rentáveis e quais geraram os maiores custos. Além disso, essa rotina fornece dados essenciais para a tomada de decisões estratégicas, permitindo ao usuário ajustar práticas e alocação de recursos para maximizar a eficiência econômica das operações agrícolas.
Acesso
Produtor Rural » Painéis de Gestão » Custos por Atividade
Índice 
1.0 Pré-requisitos
Para garantir que os gráficos do Resultado da Safra sejam gerados corretamente, é necessário realizar alguns lançamentos em determinadas rotinas, Planejamento de Safra e Registrar Atividades referentes à safra, fazenda e cultura selecionadas, garantindo assim a precisão das informações:
- Planejamento de Safra: apresenta os custos estimados de cada atividade para o planejamento daquela safra, fazenda e cultura;
- Registrar Atividades: são analisados os registros da rotina, relacionados à mesma safra, fazenda e cultura planejada.
Caso existam apenas planejamentos de safra, sem registros de atividades correspondentes, os dados não serão exibidos, pois não haverá custos reais realizados para serem apresentados. No entanto, se houver apenas registros de atividades para uma determinada categoria, os dados serão exibidos normalmente, refletindo os custos reais realizados naquela atividade. Essa lógica assegura que o gráfico seja gerado com base em dados efetivos, proporcionando uma visão mais precisa dos custos operacionais.
2.0 Funcionalidade dos campos
A seguir, uma breve descrição das funcionalidades dos campos apresentados na rotina:
- Campo 'Safra': campo para selecionar a safra a qual deseja filtrar os dados para gerar os gráficos;
- Campo ‘Fazenda’: campo para selecionar qual fazenda deseja realizar o filtro dos dados para avaliação;
- Campo ‘Cultura’: campo para selecionar qual cultura deseja visualizar as informações referente as atividades. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Gráfico: Custo por atividade
Para gerar corretamente o gráfico de 'Custo por atividade', é imprescindível registrar todas as atividades relacionadas à safra.
O gráfico tem como objetivo principal demonstrar os valores planejados e realizados por atividades na safra daquela cultura. Esses dados servem como um histórico, permitindo ao produtor visualizar quais atividades possuíram maiores gastos e poder tomar decisões estratégicas para as próximas safras. Essa visualização também facilita a tomada de decisões mais informadas e estratégicas, como a escola de insumos, técnicas de cultivo e alocação de recursos, visando sempre a otimização da produção e maximizando os lucros. 
Esse histórico também é fundamental para a elaboração de orçamentos futuros e previsões financeiras mais precisas. Ao entender o comportamento dos custos em diferentes situações e safras, o produtor pode ajustar os planos financeiros e preparar-se para possíveis desafios, garantindo uma gestão financeira mais eficiente e sustentável para a propriedade rural. 
Para gerar o gráfico corretamente, o sistema realiza uma validação prévia para verificar se há planejamentos de safra cadastrados na rotina ERP » Produtor Rural » Gestão de Safra » Planejamento de Safra, considerando os filtros de safra, fazenda e cultura selecionados. Caso existam planejamentos cadastrados que atendam aos critérios filtrados, o sistema então agrega os custos estimados de cada atividade vinculada ao planejamento correspondente.
No cálculo do custo estimado, são somados os valores informados para diferentes categorias de despesas, abrangendo insumos (como sementes, fertilizantes e defensivos agrícolas), maquinário (custo de uso e manutenção das máquinas), equipe (salários e benefícios dos trabalhadores envolvidos) e quaisquer custos adicionais especificados. Essa metodologia permite que o sistema apresente uma visão precisa e detalhada dos custos projetados para o produtor rural, facilitando a análise e o acompanhamento financeiro de cada safra, fazenda e cultura.
[conteúdo visual omitido — ver página/tarefa original]
Em seguida, o sistema verifica se há registros de atividades para a safra, fazenda e cultura selecionadas. Caso existam registros, o sistema agrupa as atividades semelhantes e apresenta um totalizador consolidado para cada tipo de atividade.
Para cada registro de atividade, são considerados os valores totais registrados nos cards “Insumos Planejados”, “Insumos”, “Máquinas”, “Equipe” e “Custos Adicionais”. Essa estrutura permite uma análise segmentada e detalhada dos recursos utilizados, destacando as variações entre o planejado e o realizado em cada uma das categorias de custo.
[conteúdo visual omitido — ver página/tarefa original]
Com base nessas informações, o sistema gerará um gráfico detalhado dos custos por atividade, permitindo ao usuário visualizar e comparar as despesas associadas a cada categoria de atividade. Esse gráfico possibilita uma análise visual intuitiva dos custos, facilitando a identificação de áreas com maior impacto financeiro e o acompanhamento dos gastos em relação ao planejamento inicial.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2411
25/10/2024
Autor: Marina Cristina Pissáia
