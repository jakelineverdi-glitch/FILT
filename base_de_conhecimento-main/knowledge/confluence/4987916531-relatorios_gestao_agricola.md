---
confluence_page_id: 4987916531
confluence_versao: 4
titulo: "Relatórios » Gestão Agrícola"
status: ativa
sincronizado_em: 2026-08-05T13:26:37
---

# Relatórios » Gestão Agrícola

Objetivo
O relatório "Gestão Agrícola" foi desenvolvido para fornecer ao produtor rural uma visão abrangente dos custos e lucros associados à sua safra, permitindo um acompanhamento detalhado e contínuo da rentabilidade. Com uma centralização eficiente das operações, o relatório integra informações sobre insumos, despesas operacionais, rendimentos e receitas provenientes da venda dos produtos, proporcionando ao produtor uma análise clara do desempenho econômico de cada ciclo produtivo. Esse recurso facilita a tomada de decisões estratégicas, como ajustes no planejamento da próxima safra, otimização de recursos e maximização da lucratividade.
Acesso
Produtor Rural » Relatórios » Gestão Agrícola
Índice
1.0 Pré-requisitos
Para garantir a emissão correta do relatório, é fundamental existirem dados lançados nas rotinas abaixo:
- ‘Registrar Atividades’: rotina utilizada para realizar o registro das atividades realizadas na lavoura. 
- ‘Nota Fiscal’: rotina utilizada para gerar as notas fiscais de venda da produção. 
2.0 Funcionalidade dos campos e botões
Ao acessar a rotina, será apresentado o filtro, onde haverá campos para seleção que serão utilizados para gerar corretamente o relatório:
- Empresa: campo para selecionar o grupo empresarial, e dessa forma filtrar apenas estabelecimentos pertencentes a mesma. Campo não obrigatório.
- Estabelecimento: campo para selecionar qual estabelecimento deseja filtrar os dados. Campo obrigatório. 
- Proprietário: campo para selecionar um proprietário específico para filtrar os dados. Caso seja preenchido, trará dados apenas as fazendas do proprietário filtrado. Campo não obrigatório. 
- Fazenda: campo para selecionar qual fazenda deseja visualizar os dados. Campo obrigatório. 
- Safra: campo para selecionar qual safra deseja visualizar as informações. Campo obrigatório. 
- Cultura: campo para qual cultura deseja filtrar as informações. Caso seja selecionado, trará apenas dados referente a cultura filtrada. Poderá ser filtrada mais de uma cultura. Campo não obrigatório. 
- Atividades: Campo para selecionar as atividades registradas na lavoura, permitindo uma filtragem mais detalhada dos dados com base nas atividades realizadas. Este campo é opcional e, se preenchido, mostrará apenas as atividades relacionadas às informações filtradas.
- Data Inicial/Final: Campos para definir um intervalo de datas, permitindo que o usuário filtre os dados do relatório com base em um período específico, seja para a safra, vendas de produção ou apontamentos de atividades.
- Gerar relatório por: campo para selecionar se o relatório irá apresentar os apontamentos e/ou as vendas de produção. Por padrão, ambos vem selecionados. Campo obrigatório. 
- Natureza de operação: campo para selecionar quais naturezas de operação devem ser listadas para considerar como venda de produção. Caso esteja selecionada a opção “Vendas de produção” no campo “Gerar por relatório por”, esse campo será de preenchimento obrigatório. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório por apontamento
Ao clicar selecionar os dados no filtro e acionar o botão ‘Filtrar’ então serão evidenciados os dados para aquelas informações selecionadas. 
Para o relatório 'Por apontamento' são considerados todos os dados lançados para aquela empresa, fazenda e safra, obrigatoriamente. São evidenciados os apontamentos de safra e os apontamentos de patrimônio, garantindo que o produtor tenha uma visão clara dos custos daquela safra. 
3.1 Apontamento de safra
Para a seção ‘Apontamento de safra’ são segregadas as informações por área, cultura e atividade. Para cada atividade registrada naquela área e cultura, são evidenciados os seguintes dados:
- Data registro: evidencia a data do registro daquela atividade;
- Apontamento: traz o número do apontamento, contém um link que direciona o usuário para o apontamento em questão;
- Cultivar: esse campo carrega a informação do cultivar utilizado no talhão. 
- Item: esse campo evidencia itens, máquinas, pessoas e custos adicionais associados aquele apontamento;
- Tipo: evidencia a qual seção aquele item pertence, podendo ser ‘Insumo’, ‘Patrimônio’, ‘Responsável’ e/ou ‘Custos adicionais’;
- Unidade: traz qual a unidade de medida daquele item. Sendo as unidades:
- Insumos: trará a unidade de medida vinculada ao item associado ao apontamento;
- Patrimônio: trará o tipo de contador vinculado ao bem selecionado. Caso não exista a informação preenchida no cadastro do bem, então o campo retornará em branco;
- Responsável: trará sempre ‘horas’;
- Custos adicionais: trará sempre ‘unidade’.
- Quantidade total: trará a quantidade total do item associada aquele apontamento;
- Valor unitário (R$): trará o valor unitário do item em que está vinculado aquele apontamento;
- Valor total (R$): trará o valor total do item atribuído ao apontamento;
- Valor/ha (R$): será a divisão do valor total pela quantidade de hectares da área vinculada ao apontamento. 
No final de cada atividade, trará um totalizador do valor total e do valor/ha daquela atividade. Garantindo que seja possível uma análise detalhada de cada atividade. 
[conteúdo visual omitido — ver página/tarefa original]
Ao final da listagem de apontamentos de safra de cada área é evidenciado ainda um totalizador por item, ou seja, apresenta todos os valores segregados por:
- Total geral por área: soma de todos os valores totais de todas as atividades para aquela área;
- Total insumos: soma de todos os itens classificados como ‘Insumos’;
- Total patrimônio: soma de todos os itens classificados como ‘Patrimônio’;
- Total serviços: soma de todos os itens do tipo serviços.
3.2 Apontamento de patrimônio
Para a seção ‘Apontamento de patrimônio’ são segregadas as informações por patrimônio e atividade. Para cada atividade registrada para aquele patrimônio, são evidenciados os seguintes dados:
- Data registro: evidencia a data do registro daquela atividade;
- Apontamento: traz o número do apontamento, contém um link que direciona o usuário para o apontamento em questão;
- Item: esse campo evidencia itens, pessoas e custos adicionais associados aquele apontamento;
- Tipo: evidencia a qual seção aquele item pertence, podendo ser ‘Insumo’, ‘Responsável’ e/ou ‘Custos adicionais’;
- Unidade: traz qual a unidade de medida daquele item. Sendo as unidades:
- Insumos: trará a unidade de medida vinculada ao item associado ao apontamento;
- Responsável: trará sempre ‘horas’;
- Custos adicionais: trará sempre ‘unidade’.
- Quantidade total: trará a quantidade total do item associada aquele apontamento;
- Valor unitário (R$): trará o valor unitário do item em que está vinculado aquele apontamento;
- Valor total (R$): trará o valor total do item atribuído ao apontamento.
No final de cada atividade, trará um totalizador do valor total daquela atividade. Garantindo que seja possível uma análise detalhada de cada atividade. 
[conteúdo visual omitido — ver página/tarefa original]
Ao final da listagem de apontamentos de patrimônio de cada patrimônio é evidenciado ainda um totalizador por item, ou seja, apresenta todos os valores segregados por:
- Total geral patrimônio: soma de todos os valores totais de todas as atividades para aquele patrimônio;
- Total insumos: soma de todos os itens classificados como ‘Insumos’;
- Total serviços: soma de todos os itens do tipo serviços.
3.3 Vendas de produção
Para a seção ‘Vendas de produção’ são segregadas as informações das vendas realizadas a partir da(s) natureza(s) de operação filtrada(s) e que contenham o campo ‘Safra’ preenchido na nota fiscal. Assim, serão filtradas todas as notas emitidas para aquele estabelecimento e safra. 
[conteúdo visual omitido — ver página/tarefa original]
Os dados são segregados por item, dessa forma, apresentará todas as notas fiscais do mesmo item e na sequência os demais itens.
- Data de emissão/Data de entrada: em notas de saída apresentará a data de emissão da nota fiscal. Em notas de entrada apresentará a data de entrada da nota fiscal. 
- Destinatário/Remetente: trará o nome da pessoa vinculada a nota fiscal. Quando for nota de saída trará o nome do destinatário e em notas de entrada trará o nome do remetente. 
- Número: esse campo evidencia o número da nota fiscal;
- Unidade: evidencia a unidade de medida do item vinculado a nota fiscal;
- Quantidade: traz a quantidade do item naquela nota fiscal;
- Valor unitário (R$): trará o valor unitário do item em que está vinculado aquela nota fiscal;
- Valor total (R$): trará o valor total do item atribuído a nota fiscal.
No final da seção ‘Vendas de produção’, trará um totalizador do valor total das vendas realizadas. 
[conteúdo visual omitido — ver página/tarefa original]
3.4 Totalizador geral
Ao final da tela será apresentado um totalizador gerar. Neste totalizador existirá três dados:
- Total apontamentos: trará o total de todos os apontamentos, sejam eles de safra ou de patrimônio. Ou seja, será o total de custos que a safra gerou. 
- Total vendas de produção: trará o total de vendas realizadas, de todos os itens encontrados. Ou seja, será o total de lucro que a safra gerou.
- Resultado da safra: para apresentar esse dado, será realizado o cálculo do total de vendas de produção subtraído pelo total de apontamentos. Caso a safra possua lucro, o valor será apresentado em azul, caso apresente prejuízos o valor será apresentado em vermelho. 
4.0 Rateio de valores
Como é possível incluir múltiplas áreas em um único apontamento, o sistema realiza um rateio proporcional dos valores informados nas seções de ‘Insumos’ e 'Máquinas’. Esse rateio é calculado com base na representatividade de cada área no conjunto total das áreas selecionadas para o apontamento.
Dessa forma, o percentual de rateio para cada área corresponde à sua participação em relação à área total apontada. Em outras palavras, a fração de cada item de custo atribuída a uma área específica será determinada pelo quanto essa área representa no somatório das áreas incluídas no apontamento, garantindo que o custo seja distribuído de forma proporcional.
Exemplo: Se o apontamento abrange duas áreas, onde a Área A representa 60% da área total e a Área B, 40%, então os valores atribuídos a cada uma das seções serão divididos seguindo essa proporção, garantindo uma distribuição justa e proporcional dos custos entre as áreas.
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2411
04/11/2024
Autor: Marina Cristina Pissáia
NSA
17/12/2025
Revisor: Maria Eduarda Battisti
03/02/2026
Autor: Eduardo Krause
 
