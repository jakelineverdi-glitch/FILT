---
confluence_page_id: 4987913957
confluence_versao: 2
titulo: "Painéis de Gestão » Rendimento Médio"
status: ativa
sincronizado_em: 2026-08-05T13:25:24
---

# Painéis de Gestão » Rendimento Médio

Objetivo
A rotina 'Rendimento Médio' oferece ao produtor rural uma análise detalhada e visual do rendimento médio por safra, fazenda e cultura. Com essa funcionalidade, o produtor pode identificar facilmente qual safra apresentou o melhor desempenho, além de detectar possíveis gargalos na produção. A comparação entre o rendimento médio esperado das sementes plantadas e o rendimento médio efetivamente alcançado proporciona uma visão clara e precisa para otimizar os resultados.
Acesso
Produtor Rural » Painéis de Gestão » Rendimento Médio
Índice 
1.0 Pré-requisitos
Para assegurar a geração correta dos gráficos de rendimento médio, é fundamental realizar lançamentos em rotinas específicas, garantindo a precisão das informações:
- Planejamento de Safra: para possibilitar a comparação entre os valores planejados e realizados, é essencial incluir um planejamento de safra. Dessa forma, os dados serão representados com exatidão.
- Registrar Colheita: é necessário registrar as colheitas, vinculando-as ao planejamento, fazenda, safra e cultura. Isso assegura que os dados concretos do rendimento realizado estejam disponíveis, permitindo a comparação entre diferentes safras.
2.0 Funcionalidade dos campos
"A seguir, uma breve descrição das funcionalidades dos campos disponíveis na rotina:
- Campo 'Safra': permite selecionar a safra desejada para filtrar os dados que serão utilizados na geração dos gráficos.
- Campo 'Fazenda': possibilita a escolha da fazenda cujos dados serão filtrados para a geração dos gráficos.
- Campo 'Cultura': permite selecionar a cultura específica para filtrar os dados a serem utilizados nos gráficos.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Gráfico: Safra
Para gerar corretamente o gráfico de 'Safra', é imprescindível incluir planejamentos de safra e também registros de colheita. Com isso, o sistema consegue evidenciar os dados planejados e realizados. Caso seja incluso apenas planejamentos de safra ou registros de colheita, então seja gerada apenas uma coluna do gráfico, conforme a informação incluída. 
[conteúdo visual omitido — ver página/tarefa original]
Para preencher a coluna 'Planejado', o sistema utiliza o planejamento de safra existente para a safra, fazenda e cultura selecionadas. Se o rendimento médio esperado foi informado no planejamento, esse valor será exibido na coluna.
Quando houver mais de uma área associada ao mesmo planejamento, o sistema calculará a média ponderada dos rendimentos das diferentes cultivares, somando os rendimentos médios e dividindo pelo total de cultivares. O rendimento médio planejado é sempre expresso em 'Sacas de 60kg/ha'.
[conteúdo visual omitido — ver página/tarefa original]
Para gerar o gráfico do rendimento médio realizado, o sistema utilizará os dados inseridos na rotina 'Registrar Colheita'. Para garantir a exatidão das informações, é fundamental que o planejamento, safra, fazenda e cultura sejam corretamente selecionados.
Ao registrar uma colheita, os valores são informados em quilogramas, e o sistema fará o seguinte cálculo:
((Total de quilogramas registrados / unidade de medida da saca) / total de hectares colhidos)
- Total de quilogramas registrados: soma de todos os valores informados no campo ‘Peso líquido’ dos registros de colheita encontrados para a safra, fazenda e cultura selecionadas.
- Unidade de medida da saca: será sempre 60kg, unidade padrão.
- Total de hectares colhidos: soma de todos os valores informados no campo ‘Área colhida (ha)’ dos registros de colheita encontrados para a safra, fazenda e cultura. 
Dessa forma, o rendimento médio realizado será sempre apresentado em 'Sacas de 60kg/ha', permitindo a comparação precisa entre os valores planejados e realizados.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Gráfico: Comparativo
Para gerar corretamente o gráfico comparativo entre as safras, é essencial registrar todas as colheitas de forma contínua ao longo dos ciclos produtivos. Esses registros formam um histórico de dados, permitindo a comparação entre safras de diferentes fazendas, mas com a mesma cultura.
Esse comparativo oferece uma base sólida para avaliar o desempenho ao longo do tempo, identificando tendências, variações de rendimento e oportunidades de melhoria. Com esses dados, o produtor pode tomar decisões informadas para otimizar o manejo agrícola, ajustar práticas e aprimorar a produtividade em safras futuras.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2410
30/09/2024
Autor: Marina Cristina Pissáia
