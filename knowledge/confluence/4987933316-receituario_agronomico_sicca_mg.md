---
confluence_page_id: 4987933316
confluence_versao: 2
titulo: "Receituário Agronômico » SICCA (MG)"
status: ativa
sincronizado_em: 2026-08-05T13:27:37
---

# Receituário Agronômico » SICCA (MG)

Objetivo
O Sistema de Controle do Comércio de Agrotóxicos e Afins (SICCA) é uma plataforma desenvolvida pelo Instituto Mineiro de Agropecuária (IMA) para monitorar e controlar a comercialização e o uso de agrotóxicos no estado. Ele visa fornecer informações mais seguras e ágeis sobre o uso desses produtos em Minas Gerais. 
O SICCA é utilizado por revendedores e aplicadores de agrotóxicos, que devem enviar relatórios semestrais de controle nos meses de janeiro e julho, conforme a legislação vigente no estado. Esses relatórios incluem informações sobre o estoque, nome comercial dos produtos e a quantidade comercializada. O envio desses dados, aliado à fiscalização de estabelecimentos comerciais e propriedades rurais, visa garantir o cumprimento da legislação e proteger a população do uso incorreto desses produtos. 
Além disso, o IMA é responsável por fiscalizar o comércio de agrotóxicos em Minas Gerais, verificando o cadastro dos produtos à venda, as condições de armazenamento, as embalagens e se a venda foi feita mediante receita agronômica. 
Acesso
Processos » Receituário Agronômico » SICCA (MG)
Índice
1.0 Pré-requisitos
Para gerar o arquivo SICCA (MG) corretamente, é necessário realizar alguns cadastros prévios, garantindo que o envio seja realizado sem erros. 
- Cadastros » Itens » Item: é necessário informar o código da embalagem na aba ‘SICCA (MG)’ ao cadastrar um item que esteja com a caixa de seleção ‘Defensivo’ marcada, isso irá garantir que o arquivo seja gerado corretamente;
[conteúdo visual omitido — ver página/tarefa original]
- Cadastros » Pessoas » Pessoa: é opcional preencher o campo ‘Fantasia’ no complemento da pessoa, garantindo que esse nome seja enviado como o ‘Nome da propriedade’ no arquivo enviado ao SICCA. Caso esse campo não seja preenchido, no momento do envio do arquivo, será utilizado o nome da pessoa;
[conteúdo visual omitido — ver página/tarefa original]
2.0 Filtrar dados referente as notas fiscais
Para gerar o arquivo e realizar o envio ao SICCA (MG) é necessário acessar a rotina Processos » Receituário Agronômico » SICCA (MG), no momento do acesso será apresentado um filtro que permitirá informar os dados que deseja gerar o arquivo. No filtro são apresentados os seguintes campos:
- 'Empresa': campo para filtrar um grupo empresarial cadastrado. Campo não obrigatório;
- ‘Estabelecimento’: campo para selecionar um estabelecimento que deseja filtrar as notas fiscais. Caso seja filtrada uma ‘Empresa’ serão apenas apresentados os estabelecimentos vinculados a essa. Campo obrigatório;
- ‘Data inicial’: campo para informar a data inicial que deseja buscar as notas fiscais emitidas. Campo obrigatório;
- ‘Data final’: campo para informar a data final que deseja buscar as notas fiscais emitidas. Campo obrigatório;
- ‘Natureza de operação’: campo para filtrar uma ou mais naturezas de operação que deseja enviar ao SICCA (MG), poderão ser filtradas naturezas de operação de saída e/ou entrada. Campo obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
Após filtrar os dados obrigatórios, será apresentado em tela uma tabela contendo todas as notas das naturezas de operação filtradas que contenham item defensivo agrícola. Nessa tabela será possível visualizar separadamente as notas de operações de saída e de entrada. 
Na aba ‘SAÍDAS’ será possível validar as seguintes informações:
- ‘Série/Número’: nesse campo será evidenciado a série e número da nota fiscal que contenha a saída de um item defensivo. Será possível clicar sobre a informar e ser direcionado a nota fiscal em questão;
- ‘Data emissão’: data da emissão da nota fiscal listada;
- ‘Pessoa’: nome da pessoa destinatária vinculada a nota fiscal; 
- ‘Natureza de operação’: descrição da natureza de operação utilizada na nota fiscal listada; 
[conteúdo visual omitido — ver página/tarefa original]
Será possível expandir cada nota fiscal listada, apresentando os dados referente ao item e receituário:
- ‘Item’: será apresentado o código e a descrição do item defensivo vinculado a nota fiscal;
- ‘Registro MA’: trará o registro MA vinculado ao item da nota fiscal;
- ‘Número receituário’: evidencia o número do receituário vinculado ao item da nota fiscal; 
- ‘Cultura’: traz a cultura vinculada ao receituário apresentado;
- ‘Diagnóstico’: traz a descrição do diagnóstico vinculado ao receituário apresentado; 
- ‘Embalagem SICCA’: apresenta o código da embalagem vinculado ao cadastro do item. Caso não possua o código da embalagem SICCA vinculado ao item, será apresentada uma tag com ‘Não consta’, ao clicar sobre a tag será aberta uma nova guia direcionando para o cadastro do item e preenchimento do campo em questão;
- ‘Quantidade’: apresenta a quantidade convertida do item, ou seja, em itens comercializados com a unidade de medida KG, LT, G, etc, será necessário preencher o campo ‘Multiplicador’ na seção ‘Movimentação’ do cadastro desse item, garantindo que seja realizada a conversão da venda em embalagens para envio ao SICCA. Em itens cadastrados com unidade de medida igual UN, GL, BD, etc, não deve ser informado o campo ‘Multiplicador’ no cadastro do item; 
- ‘Responsável técnico’: trará o nome do responsável técnico responsável pela emissão do receituário agronômico; 
- ‘Nome da propriedade’: trará o nome ‘Fantasia’ informado no cadastro da pessoa vinculada ao receituário agronômico. Caso esse campo não esteja preenchido, esse campo virá com o nome da pessoa em questão; 
[conteúdo visual omitido — ver página/tarefa original]
Na aba ‘ENTRADAS’ será possível validar as seguintes informações:
- ‘Série/Número’: nesse campo será evidenciado a série e número da nota fiscal que contenha a entrada de um item defensivo. Será possível clicar sobre a informar e ser direcionado a nota fiscal em questão;
- ‘Data de entrada’: data da da nota fiscal listada no estoque da empresa;
- ‘Pessoa’: nome da pessoa fornecedora vinculada a nota fiscal; 
- ‘Natureza de operação’: descrição da natureza de operação utilizada na nota fiscal listada; 
[conteúdo visual omitido — ver página/tarefa original]
Será possível expandir cada nota fiscal listada, apresentando os dados referente ao item:
- ‘Item’: será apresentado o código e a descrição do item defensivo vinculado a nota fiscal;
- ‘Registro MA’: trará o registro MA vinculado ao item da nota fiscal;
- ‘Embalagem SICCA’: apresenta o código da embalagem vinculado ao cadastro do item. Caso não possua o código da embalagem SICCA vinculado ao item, será apresentada uma tag com ‘Não consta’, ao clicar sobre a tag será aberta uma nova guia direcionando para o cadastro do item e preenchimento do campo em questão;
- ‘Quantidade’: apresenta a quantidade convertida do item, ou seja, em itens comercializados com a unidade de medida KG, LT, G, etc, será necessário preencher o campo ‘Multiplicador’ na seção ‘Movimentação’ do cadastro desse item, garantindo que seja realizada a conversão da venda em embalagens para envio ao SICCA. Em itens cadastrados com unidade de medida igual UN, GL, BD, etc, não deve ser informado o campo ‘Multiplicador’ no cadastro do item; 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Gerar arquivo .csv
Após filtrar e realizar a conferência de todas as informações geradas, será possível realizar o download do arquivo .csv para envio ao SICCA (MG). Para isso, é necessário acionar o botão ‘Download’ localizado no canto superior direito da tela. Ao acionar esse botão, todas as notas fiscais listadas nas abas ‘SAÍDAS’ e ‘ENTRADAS’ irão compor o arquivo. 
[conteúdo visual omitido — ver página/tarefa original]
Para cada CNPJ deverá ser gerado um arquivo, uma vez que o nome do arquivo é composto pelo CNPJ da empresa que estará realizando o envio das informações. O arquivo será composto pelos seguintes campos:
CAMPO
DESCRIÇÃO
FORMATO
FUNCIONALIDADE
OBRIGATÓRIO?
01
CNPJ do estabelecimento
Campo numérico.
É preenchido com o CNPJ do estabelecimento que foi filtrado.
Sim
02
Tipo de movimentação
Campo texto.
É preenchido com valores igual ‘ENTRADA’ ou ‘SAÍDA’.
Sim
03
Número da nota
Campo numérico.
É preenchido com o número da nota fiscal encontrada. 
Sim
04
Série da nota
Campo texto.
É preenchido com a série da nota fiscal encontrada. Se o documento não possuir série, será informado os números 00 (zero zero).
Sim
05
Data entrada no estoque/Data emissão da nota
Campo numérico.
É preenchido no formato aaaa-mm-dd.
Se a nota fiscal for ENTRADA, a data preenchida é data de entrada no estoque do estabelecimento. 
Se a nota fiscal for SAIDA, a data preenchida é a data de emissão da nota fiscal.
Sim
06
Razão social/nome do produtor
Campo texto.
Apresenta o nome ou a razão social da pessoa vinculada a nota fiscal. 
Sim
07
CPF / CNPJ
Campo numérico.
É preenchido com o CPF ou CNPJ da pessoa associada a nota fiscal. 
Sim
08
Endereço produtor/estabelecimento
Campo texto livre.
É preenchido com o endereço da pessoa vinculada a nota fiscal.
Obrigatório para notas de SAÍDA
09
Código município produtor/estabelecimento - IBGE
Campo numérico. 
Traz o código do município da pessoa associada a nota fiscal conforme o site do IBGE:  
Quando for SAÍDA irá retornar o código do município do proprietário da fazenda, ou seja, o município do destinatário da nota fiscal. 
Quando for ENTRADA retorna o código do município do destino do agrotóxico, ou seja, o município da revenda.
Obrigatório para notas de SAÍDA
10
Número da receita agronômica
Campo texto.
Traz o número da receita vinculada a nota fiscal.
Não
11
Nome da propriedade/estabelecimento
Campo texto.
Traz o nome ‘Fantasia’ preenchido no complemento do cadastro da pessoa vinculada a nota fiscal. 
Obrigatório para notas de SAÍDA
12
Inscrição estatual da propriedade
Campo texto.
Traz a inscrição estadual vinculada ao complemento selecionado na nota fiscal.
Não
13
Município da revenda/município da propriedade - IBGE
Campo numérico.
Traz o código do município do estabelecimento conforme o site do IBGE: .
Quando for SAÍDA trará o código do município da propriedade, ou seja, o município da entrega do produto. 
Quando for ENTRADA será o mesmo código do município do campo 09. 
Sim
OS CAMPOS A SEGUIR REPRESENTAM OS ITENS DA NOTA FISCAL E SÃO ILIMITADOS
14
Número de registro do agrotóxico no MAPA
Campo numérico.
Traz o código do “Registro MA” do item. 
Sim
15
Quantidade
Campo numérico inteiro, sem decimais.
Traz a quantidade convertida do item em embalagens.
Sim
16 
Embalagem
Campo numérico.
Traz o código da embalagem atribuída ao item no cadastro do mesmo.
Sim
- Os campos que não são obrigatórios, não serão enviados no arquivo;
- O arquivo utiliza como separador de valores o caractere ponto e vírgula;
- O nome das colunas não estão presentes no arquivo, apenas os dados das movimentações;
- O nome do arquivo é o número do CNPJ do estabelecimento. Por exemplo: ‘00123456000100.csv’;
4.0 Obrigatoriedade do envio
Para empresas localizadas no estado de Minas Gerais, todas as comercializações de defensivos realizadas deverão ser enviadas ao SICCA (MG), independente do estado do consulente de destino. Ou seja, todas as saídas e entradas serão enviadas no arquivo. 
Para empresas que não estão localizadas no estado de Minas Gerais, mas que realizarem a comercialização de defensivos agrícolas para um consulente do estado em questão, deverá ser enviado o arquivo ao órgão fiscalizador. Ou seja, apenas as notas de saída para consulentes do estado de Minas Gerais serão enviadas, as notas de entrada dessas empresas não serão enviadas e não serão listadas na rotina, mesmo que no filtro seja informado uma natureza de operação que possua movimentação. 
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
 2504
18/03/2025
Autor: Marina Cristina Pissáia
