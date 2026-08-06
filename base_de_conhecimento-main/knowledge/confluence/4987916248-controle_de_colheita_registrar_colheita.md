---
confluence_page_id: 4987916248
confluence_versao: 2
titulo: "Controle de Colheita » Registrar Colheita"
status: ativa
sincronizado_em: 2026-08-05T13:26:37
---

# Controle de Colheita » Registrar Colheita

Objetivo
A rotina de ‘Registro de Colheita’ foi desenvolvida para que o produtor rural registre de forma detalhada todas as colheitas realizadas em sua propriedade. Essa funcionalidade visa aprimorar a gestão e controle das receitas, proporcionando uma visão mais precisa da produtividade e do desempenho financeiro da fazenda.
Acesso
Produtor Rural » Controle de Colheita » Registrar Colheita
Índice
1.0 Pré-requisitos
Para garantir o registro adequado das colheitas feitas da safra, é fundamental realizar previamente alguns cadastros básicos, que visam otimizar o desempenho da rotina. Esses cadastros incluem:
- Cadastro de ‘Safra’;
- Cadastro de ‘Fazenda’;
- Cadastro de ‘Áreas/Talhões’;
- Cadastro de ‘Local de Estoque’;
- Cadastro de ‘Item’.
2.0 Funcionalidade dos campos e botões
Ao acessar inicialmente a rotina, será apresentado um grid com todos os registros de colheita já realizados. Será evidenciado em tela o seguinte botão:
- 'Novo': utilizado para incluir um registro de colheita. Ao clicar no botão, uma nova tela será aberta para inserção das informações necessárias.
2.1 Seção ‘Geral’
Ao clicar no botão ‘Novo’ apresentado no grid inicial da rotina, será berta uma nova tela, onde será possível incluir os seguintes dados:
- ‘Planejamento de safra’: campo utilizado para vincular o registro de colheita a um planejamento de safra realizado. Ao realizar o vínculo, os campos ‘Safra’, ‘Cultura’, ‘Fazenda’ e ‘Embalagem para comercialização’ serão preenchidos conforme o planejamento vinculado. Campo não obrigatório;
- 'Safra': campo utilizado para selecionar a safra referente ao registro de colheita. Campo obrigatório;
- 'Cultura': campo utilizado para selecionar a cultura vinculada ao registro de colheita. Campo obrigatório;
- ‘Número do romaneio’: campo utilizado para informar o número do romaneio da pesagem realizada. Campo não obrigatório;
- ‘Natureza de operação’: campo para selecionar a natureza de operação que estará vinculada ao registro de colheita. Com base na natureza escolhida, ao salvar o registro, o estoque do item será somado nos estoques vinculados a essa natureza. Somente é possível selecionar naturezas de operação com o tipo de emissão ‘Própria’ e que possuam a caixa de seleção ‘Utiliza registro de colheita?’ marcada. Campo obrigatório;
- ‘Data pesagem': campo utilizado para informar a data da realização da pesagem. Não poderá ser incluído datas superiores a data atual. Campo obrigatório;
- 'Fazenda': campo utilizado para selecionar a fazenda vinculada ao registro de atividades. Para registros vinculados a um planejamento, o campo será preenchido automaticamente. Para apontamentos de patrimônio, este campo não é obrigatório;
- 'Complemento': campo utilizado para apresentar o complemento da fazenda selecionada. Não será possível realizar edições no mesmo, uma vez que somente é possível cadastrar um complemento para cada fazenda;
- ‘Embalagem para comercialização': campo utilizado para selecionar qual a embalagem de comercialização do produto colhido. Caso o item esteja cadastrado com unidade de medida igual a 'saca’ então ao salvar o registro será feita a conversão do peso pela embalagem selecionada neste campo. Esse campo também permite gerar corretamente a informação do rendimento médio da propriedade, trazendo a informação na rotina Painéis de Gestão » Rendimento Médio de forma assertiva. Campo obrigatório;
- 'Observações': campo utilizado descrever alguma observação no registro lançado. Campo não obrigatório.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Seção “Dados da área/talhão”
A seguir, são detalhadas as funcionalidades dos botões e campos exibidos na seção 'Dados da área/talhão':
- 'Adicionar área/talhão': este botão estará disponível e será obrigatório somente após incluir uma fazenda no registro de colheita. Ao acionar esse botão, será aberta uma nova tela para incluir informações necessárias na seção. Inclusão obrigatória;
Na nova tela, estará disponível os seguintes campos para preenchimento:
- 'Área/Talhão': campo utilizado para selecionar a área/talhão da fazenda em que a colheita foi realizada. Campo obrigatório;
- 'Cultivar': campo utilizado para selecionar a cultivar relacionada à cultura que foi colhida. Campo não obrigatório;
- 'Área colhida (ha)': campo para informar a quantidade em hectares de área que foi colhida daquela área e cultivar (quando o caso). É importante informar esse campo para gerar corretamente os dados nos gráficos referente ao rendimento médio da propriedade. Campo não obrigatório;
2.3 Seção “Dados do item”
A seguir, são detalhadas as funcionalidades dos campos exibidos na seção 'Dados do item':
- 'Item': campo obrigatório para selecionar o item referente a cultura colhida na propriedade, gerando corretamente o estoque da mesma no local de estoque selecionado;
- 'PH': campo para informar o PH da cultura colhida, quando for o caso. Campo não obrigatório. 
2.3.1 Descontos
Após incluir o item, será possível incluir os descontos vinculados a colheita. Os descontos geralmente incluem: ‘umidade’, ‘grãos ardidos’, ‘grãos esverdeados’ e etc. Nessa seção será possível incluir todos os descontos aplicados na colheita:
- 'Adicionar desconto': ao clicar neste botão, uma nova linha será aberta na tabela para incluir o desconto a ser vinculado ao registro de colheita;
- 'Desconto': campo não obrigatório para ser informada a descrição do desconto aplicado;
- 'Grau': campo não obrigatório destinado a incluir o grau de desconto aplicado; 
- '%Desconto': campo não obrigatório destinado a incluir o percentual de desconto aplicado; 
- 'Quantidade descontada': campo não obrigatório destinado a incluir a quantidade em quilos descontada da cultura. 
2.4 Seção “Pesagem”
A seguir, são detalhadas as funcionalidades dos campos exibidos na seção 'Pesagem':
- 'Peso total': campo não obrigatório para informar o peso total da carga, ou seja, o peso do veículo mais a produção colhida;
- 'Tara': campo não obrigatório para informar o peso do veículo que realizou o transporte da produção colhida;
- ‘Peso bruto': campo não obrigatório. Caso seja preenchido os campos ‘Peso total’ e ‘Tara’, então o cálculo será realizado automaticamente. Caso contrário, poderá ser preenchido apenas o campo 'Peso bruto’;
- ‘Descontos': campo não obrigatório para informar os descontos aplicados a colheita. Caso seja informado descontos na tabela anterior, então o campo irá somar todas as quantidades descontadas para preencher o campo. Caso contrário, poderá ser preenchido apenas o campo 'Descontos’;
- ‘Peso líquido': campo não obrigatório para o peso líquido da produção colhida. Ou seja, o peso real da cultura. Caso os campos ‘Peso total’, ‘Tara’, ‘Peso bruto’ e/ou ‘Descontos’, esse campo será preenchido automaticamente. Caso contrário, poderá ser preenchido apenas o campo 'Peso líquido’.
2.5 Seção “Dados destino produção”
A seguir, são detalhadas as funcionalidades dos campos exibidos na seção 'Dados destino produção'
- 'Local de estoque': campo obrigatório para selecionar o local onde será armazenada a produção colhida. Poderá ser cadastrado locais de estoque de terceiros. 
2.6 Seção “Dados motorista/transporte”
A seguir, são detalhadas as funcionalidades dos campos exibidos na seção 'Dados motorista/transporte'
- ‘Transportadora': campo não obrigatório para selecionar a transportadora que realizou o transporte da produção colhida. Será possível apenas selecionar pessoas que possuírem a atribuição 'Transportadora’ em seu cadastro;
- ‘Complemento': caso o campo 'Transportadora’ seja preenchido, então esse campo será obrigatório. Deverá ser selecionado um complemento daquela transportadora. Caso possua apenas um, será preenchido automaticamente;
- 'Placa veículo': campo obrigatório para informar a placa do veículo que realizou o transporte da produção colhida;
- 'UF placa': campo não obrigatório para selecionar a unidade federativa da placa do veículo que realizou o transporte da produção colhida;
- ‘Motorista': campo não obrigatório para selecionar o motorista que realizou o transporte da produção colhida. Será possível apenas selecionar pessoas que possuírem a atribuição 'Motorista’ em seu cadastro. 
3.0 Registro de colheita
Após concluir todos os cadastros básicos necessários para incluir um registro de colheita, será possível realizar a inclusão de um registro. Para isso, ao acessar a rotina, clique no botão 'Novo', localizado no canto superior direito da tela.
Para realizar um registro de colheita, é necessário preencher inicialmente os seguintes campos:
- Safra;
- Cultura;
- Natureza de operação;
- Data pesagem;
- Fazenda;
- Embalagem para comercialização.
Após o preenchimento de todos os campos mencionados, deverá ser incluída as áreas/talhões onde foi realizada a colheita.
Dessa forma, acione o botão 'Adicionar área/talhão' na seção 'Dados área/talhão' e preencha os campos apresentados em tela. Também poderá ser informado a cultivar e a quantidade de hectares colhida da área. Caso possuam duas cultivares na mesma área, então deverá ser incluída a área novamente.
Na sequência, deve-se incluir o item referente à cultura colhida. O estoque será atualizado automaticamente com base no item selecionado, permitindo que essa produção fique disponível para futuras vendas ou para o consumo interno. Caso a cultura colhida utilize o fator 'PH' (peso hectolítrico), será possível inserir essa informação no registro, garantindo maior precisão nos dados de controle.
Será possível incluir ainda os dados referentes ao peso do romaneio lançado. Dessa forma, será possível preencher os seguintes campos:
- Peso total;
- Tara;
- Peso bruto;
- Descontos;
- Peso líquido. 
O valor presente no campo ‘Peso líquido’ irá compor o saldo em estoque do item selecionado anteriormente. O saldo do peso informado irá somar os estoques vinculados a natureza de operação selecionada. Ao excluir um registro de colheita ou editar o campo ‘Peso líquido’ o saldo em estoque será atualizado conforme a operação realizada. 
Há também um espaço dedicado para registrar eventuais descontos aplicados à produção colhida, como perdas ou ajustes de qualidade. Esses descontos são importantes para manter um histórico detalhado, permitindo um acompanhamento mais assertivo da colheita e auxiliando na análise de resultados.
Também será necessário selecionar o local de armazenamento da produção colhida, que pode ser um depósito interno da propriedade ou um local externo, como uma cerealista. É possível cadastrar locais de armazenamento de terceiros para facilitar o controle, caso a produção seja enviada para fora da fazenda.
Posteriormente, será possível incluir dados referente ao transporte da colheita. Para isso, poderá ser preenchido os campos:
Obrigatoriamente:
- Placa veículo;
E complementarmente, os campos: 
- Transportadora;
- UF veículo;
- Motorista.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Venda da produção
Ao realizar um registro de colheita, será possível realizar a venda da produção ou envio para depósito da mesma a uma cerealista ou em silo próprio. É possível realizar a operação pela rotina ‘Registrar Colheita’ ou diretamente pela rotina ‘Nota Fiscal’.
4.1 Registrar colheita
Para realizar a operação pela rotina ‘Registrar Colheita’ deverá ser selecionado o(s) registro(s) de colheita realizados. Deverá ser selecionado os registros marcando a caixa de seleção presente na tabela inicial da rotina. Ao selecionar um registro, ficará habilitado o botão ‘Registrar operação’ localizado ao lado do botão ‘Novo’. 
Os registros de colheita serão separados por status, sendo eles:
- Cinza: ‘Cadastrado’;
- Amarelo: ‘Faturado parcialmente’;
- Verde: ‘Faturado’.
Somente será possível registrar a operação de registros de colheita com status ‘Cadastrado’ ou ‘Faturado parcialmente’.
Ao acionar o botão, uma nova tela será aberta para inclusão dos dados para emissão ou lançamento da nota fiscal referente a operação realizada a partir daquele registro de colheita. 
No primeiro passo, será possível visualizar o(s) registro(s) selecionados(s), sendo possível editar a quantidade a baixar, caso a operação tenha sido realizada apenas com parte da produção. 
No segundo passo, deverá ser adicionado as informações necessárias para incluir a nota fiscal, os campos a serem preenchidos são:
- 'Natureza de operação': campo para selecionar a natureza de operação que será utilizada para gerar a operação a partir do registro de colheita. Será possível apenas selecionar naturezas de operação que estão com o checkbox ‘Utilizar registro de colheita?’ marcado. Campo obrigatório;
- Caso seja selecionada uma natureza de operação do tipo de emissão ‘Terceiros’, então será necessário preencher os campos:
- ‘Série’: série do documento que está sendo lançado. Campo obrigatório;
- ‘Número:’ número da nota fiscal que está sendo lançada. Campo obrigatório;
- ‘Data’: data da entrada da nota fiscal que está sendo lançada, por padrão será preenchido com a data atual. Campo obrigatório;
- ‘Modelo de documento’: campo para selecionar qual o modelo da nota fiscal que está sendo lançada. Campo obrigatório;
- ‘Chave de acesso’: campo para informar a chave de acesso da nota fiscal que está sendo lançada. Campo será obrigatório caso o modelo de documento selecionado seja do tipo eletrônico;
- Se a natureza de operação selecionada possuir o tipo de emissão ‘Própria’ e o modelo de documento ‘Nota fiscal eletrônica’, esses campos serão preenchidos automaticamente;
- ‘Pessoa’: campo para selecionar a pessoa remetente ou destinatária da nota fiscal que está sendo registrada. Campo obrigatório;
- ‘Complemento’: campo para selecionar o complemento da pessoa rementende ou destinatária da nota fiscal que está sendo registrada. Caso a pessoa possua apenas um complemento, o mesmo será preenchido automaticamente no campo. Campo obrigatório;
- ‘Item’: campo trará o item vinculado ao(s) registro(s) de colheita que foi(ram) selecionado(s). Não será possível editar esse campo;
- ‘Quantidade’: campo trará a quantidade selecionada para baixar do(s) registro(s) de colheita que foi(ram) selecionado(s). Não será possível editar esse campo;
- ‘Valor unitário’: campo para informar o valor unitário do item. Campo obrigatório;
- ‘Valor total’: campo trará o valor total do item, será realizado o cálculo dos campos ‘Quantidade’ x ‘Valor unitário’. Não será possível editar esse campo;
- ‘Tipo do frete’: campo para selecionar qual o tipo do frete da operação realizada. Campo obrigatório;
No último passo, será possível revisar os dados referente aquela operação, caso algum dados esteja preenchido de forma equivocada, será possível retornar aos passos anteriores para editar as informações. Caso esteja tudo correto, será possível concluir a inclusão dos dados. Ao concluir, será aberta a tela da nota fiscal para salvar os dados e emitir/cadastrar a nota fiscal.
4.2 Nota fiscal
Para realizar a operação pela rotina ‘Nota Fiscal’ ao selecionar uma natureza de operação que possua a caixa de seleção ‘Utiliza registro de colheita?’ marcada, então após selecionar a pessoa e o complemento, será aberta uma nova tela para selecionar o(s) registro(s) de colheita que serão vinculados aquela nota fiscal. Não será obrigatório vincular um registro de colheita a nota fiscal. 
Caso selecione um ou mais registros de colheita, ao direcionar para o segundo passo da tela, onde será possível editar a quantidade a baixar de cada um dos registros selecionados. No terceiro passo, será possível informar os valores do item, podendo informar o valor unitário ou o valor por saca do produto. 
Após concluir o terceiro passo, será necessário preencher os demais campos obrigatórios da nota fiscal. Ao salvar a nota, o status do(s) registro(s) de colheita será atualizado conforme a quantidade baixada no mesmo:
- Amarelo: faturado parcialmente;
- Verde: faturado.
Não será possível mais utilizar um registro de colheita ‘faturado’ em outras notas fiscais. Somente será possível vincular registros de colheita com status ‘Faturado parcialmente’ ou ‘Cadastrado’. 
Caso a nota fiscal seja cancelada ou inutilizada, o saldo retornará ao registro de colheita e o status será atualizado. 
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2410
23/09/2024
Autor: Marina Cristina Pissáia
2412
28/11/2024
Revisor: Marina Cristina Pissáia
2412
04/12/2024
Revisor: Marina Cristina Pissáia
