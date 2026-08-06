---
confluence_page_id: 4987917520
confluence_versao: 2
titulo: "Atividades » Registro de Colheita"
status: ativa
sincronizado_em: 2026-08-05T13:28:51
---

# Atividades » Registro de Colheita

Objetivo
A rotina "Registro de Colheita" tem como objetivo auxiliar o produtor rural registrar de maneira organizada e detalhada as informações relacionadas às suas colheitas. Esse processo envolve a documentação dos aspectos da colheita, como a área colhida, o tipo de cultura, os veículos utilizados, o destino da produção, e outros detalhes cruciais para a gestão da produção agrícola.
Acesso
App » Produtor Rural » Registro de Colheita
Índice
1.0 Pré-requisitos
Para garantir que o registro das colheitas da safra sejam gerados corretamente, é necessário verificar se existem alguns cadastros básicos, que visam otimizar o desempenho da rotina. Esses cadastros incluem:
- Cadastro de ‘Safra’;
- Cadastro de ‘Fazenda’;
- Cadastro de ‘Áreas/Talhões’;
- Cadastro de ‘Local de Estoque’;
- Cadastro de ‘Item’. 
Se algum cadastro não estiver gerado, é necessário realizá-lo para podermos iniciar o processo de registro de colheita. 
2.0 Funcionalidade dos campos
As funcionalidades são essenciais para garantir que as informações inseridas pelo usuário sejam precisas, organizadas e integradas ao sistema ERP adequadamente. 
- Campo 'Safra': campo para selecionar a safra a qual deseja inserir no registro.
- Campo 'Data da Pesagem': campo numérico que o usuário irá utilizar para informar a data da pesagem do produto colhido.
- Campo ‘Número do romaneio’: Utilizado para informar o número do romaneio da pesagem realizada. Campo não obrigatório;
- Campo 'Cultura': campo que permite selecionar a cultura específica colhida.
- Campo ‘Fazenda’: campo que compõe as fazendas cadastradas no ERP. O sistema busca automaticamente as fazendas disponíveis para seleção.
- Campo 'Complemento': É preenchido automaticamente após preencher a fazenda, retornando o complemento da fazenda preenchido no seu cadastro. 
- Card ‘Areas/Talhão’: campo para seleção da área/talhão pertencente à fazenda selecionada. Vincula a colheita a uma área específica da propriedade, facilitando o controle de produtividade por talhão.
[conteúdo visual omitido — ver página/tarefa original]
- Card Dados motorista/transporte: possui apenas o campo placa veículo como obrigatório. É a placa do veículo utilizado para transportar a colheita deve ser registrada para rastreamento e controle de logística.
- Campo Local de Estoque: Campo para seleção do local de estoque onde a produção será armazenada. 
- Card ‘Dados do Item’: O item refere-se ao produto colhido e deve estar vinculado ao cadastro de itens no sistema.
- Card ‘Pesagem': possui os campos 'Peso Total’, ‘Tara’, ‘Peso Bruto’, ‘Descontos’ e ‘Peso Líquido’, o campo 'peso líquido’ é calculado automaticamente subtraindo o valor dos descontos do peso bruto. Também pode ser inserido manualmente, se desejado.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Registro de colheita
Após concluir todos os cadastros básicos necessários para incluir um registro de colheita, é possível realizar a inclusão de um registro.
Para realizar um registro de colheita, o usuário irá acessar a rotina App » Registro de Colheitas e em seguida na tela de registro de colheitas irá clicar no botão “+“ no canto inferior direito da tela:
[conteúdo visual omitido — ver página/tarefa original]
 
Em seguida é necessário preencher inicialmente os seguintes campos:
- Safra;
- Data pesagem;
- Cultura;
- Fazenda.
[conteúdo visual omitido — ver página/tarefa original]
Após informados esses campos que são obrigatórios, será necessário adicionar uma área/talhão.
Clicando em “+ Adicionar” no campo “Dados da área/talhão” irá abrir a tela para selecionar a Área/Talhão vinculada a fazenda selecionada.
 
[conteúdo visual omitido — ver página/tarefa original]
 
Nessa mesma tela poderá ser informado a “Cultivar” e quantidade de hectares em “Área colhida”.
Após é somente clicar no botão “Salvar área”, assim o aplicativo voltará para a tela de registro com a área adicionada. 
[conteúdo visual omitido — ver página/tarefa original]
Em seguida no campo Dados motorista/transporte, é necessário preencher:
- Placa do veículo;
Nesse campo existe mais informações que podem ser adicionadas, mas não são obrigatórias, como:
- Transportadora; (o campo complemento preenche automaticamente ao preencher transportadora).
- Motorista;
Em seguida no campo “Dados destino Produção” será necessário preencher onde ficará armazenado a produção colhida na opção:
- Local de estoque;
Finalizando o processo será necessário inserir algumas informações no campo  “Dados do item”.
- Item: inserindo o item colhido.
Abaixo do item, existe também o “PH”: (peso hectolítrico), que não é um campo obrigatório, mas com preenchendo ele será possível inserir essa informação no registro, garantindo maior precisão nos dados de controle.
[conteúdo visual omitido — ver página/tarefa original]
Há também um espaço dedicado para registrar eventuais descontos aplicados à produção colhida, como perdas ou ajustes de qualidade. Esses descontos são importantes para manter um histórico detalhado, permitindo um acompanhamento mais assertivo da colheita e auxiliando na análise de resultados.
Não é um campo obrigatório, mas se faz presente as opções:
- Desconto;
- Grau;
- % Desconto;
- Quantidade descontada;
[conteúdo visual omitido — ver página/tarefa original]
O ultimo campo a ser informado é o campo Pesagem para incluir os dados referentes ao peso do romaneio lançado. Dessa forma, será possível preencher os seguintes campos:
- Peso total;
- Tara;
- Peso bruto;
- Descontos;
- Peso líquido.
[conteúdo visual omitido — ver página/tarefa original]
O valor presente no campo ‘Peso líquido’ irá compor o saldo em estoque do item selecionado anteriormente.
4.0 Salvar o registro
Para finalizar o registro e salvar os dados informados é somente clicar no botão “Salvar”, localizado no final da tela de registro. 
[conteúdo visual omitido — ver página/tarefa original]
Salvando o registro após preenchida as informações em todos os campos obrigatórios, o aplicativo redirecionará novamente para a tela inicial de registros de colheita, apresentando uma mensagem de “Salvo com Sucesso” 
[conteúdo visual omitido — ver página/tarefa original]
O aplicativo sincronizará com o ERP apresentando esse novo registro com os demais registros cadastrados no ERP e também no aplicativo.   
Após salvar essa nova colheita, o produtor rural pode facilmente acompanhar o destino da produção, incluindo o armazenamento em locais específicos ou o envio para venda. Isso facilita o controle de estoque e evita perdas ou desvios. Também serve como histórico da produção, permitindo que o produtor consulte dados antigos e compare com a produção atual, e acompanhe a melhoria contínua dos processos.
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2410
03/10/2024
Autor: Kaliston Vinicius de Carvalho
