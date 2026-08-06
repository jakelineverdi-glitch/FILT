---
confluence_page_id: 4987918707
confluence_versao: 11
titulo: "Pessoas » Pessoa"
status: ativa
sincronizado_em: 2026-08-05T13:26:42
---

# Pessoas » Pessoa

Objetivo
A rotina de cadastro de Pessoa tem como objetivo centralizar e organizar as informações de pessoas físicas e jurídicas relacionadas ao sistema. Essa funcionalidade permite o gerenciamento eficiente de dados essenciais, que servem como base para outras operações do sistema, garantindo a consistência e a integridade das informações.
Acesso
Cadastros » Pessoas » Pessoa
Índice
1.0 Pré-requisitos
Não existem pré-requisitos específicos para cadastrar uma nova pessoa, entretanto, algumas rotinas exigem cadastro prévio para vincular a pessoa:
- Cadastros » Pessoas » Tipo Pessoa: caso deseje categorizar a pessoa cadastrada, é necessário realizar o cadastro prévio na rotina;
- Cadastros » Pessoas » Grupo de Crédito: caso a pessoa cadastrada será vinculada a um limite de crédito de grupo, é necessário realizar o cadastro prévio na rotina;
2.0 Novo Cadastro
Ao acessar o cadastro de pessoas, será apresentado inicialmente uma tabela com todas as pessoas cadastradas naquela empresa. No canto superior direito haverá um botão Novo, onde ao ser acionado será aberta uma nova tela para inclusão de um novo cadastro. 
2.1 Filt IA+
No formulário de novo cadastro de Pessoa, será exibido um banner informativo (topo do formulário) com Filt IA+. 
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o banner, o sistema abrirá um modal de pré-cadastro, solicitando os campos CPF, Nome completo e Data de nascimento. Ao confirmar, o assistente Filt IA+ executará o pré-cadastro da pessoa e retornará os dados estruturados para pré-preenchimento do formulário principal, reduzindo o tempo de digitação e acelerando a coleta de dados.
[conteúdo visual omitido — ver página/tarefa original]
Para melhor desempenho da IA, forneça informações claras. Informe o CPF apenas com números (sem pontos ou traços).
[conteúdo visual omitido — ver página/tarefa original]
2.2 Seção ‘Pessoa’
Serão apresentados os seguintes campos para preenchimento:
- CPF/CNPJ: campo para preenchimento do número do cadastro da pessoa física ou do cadastro nacional da pessoa jurídica. Campo obrigatório;
Caso seja informado um número de CPF, então habilitará os seguintes campos para preenchimento:
- Data de Nascimento: campo para preencher o dia, mês e ano do nascimento da pessoa. Campo não obrigatório;
Após a confirmação do CPF e da Data de Nascimento CORRETOS, o sistema realizará automaticamente uma consulta na Receita Federal, que retornará com o Nome Completo. Os demais campos ainda precisam ser preenchidos manualmente.
- Nome: campo para preencher o nome da pessoa ou a razão social da empresa que está sendo cadastrada. Campo obrigatório;
- CAEPF: campo para preencher o número do Cadastro de Atividade Econômica da Pessoa Física, esse cadastro é fornecido a pessoas que exerçam atividades econômicas como contribuinte individual, segurado especial ou equiparado a empresa. Campo não obrigatório;
- País: campo para seleção do país onde a pessoa reside ou que a empresa está localizada. Campo obrigatório;
- Data de Cadastro: este campo é preenchido automaticamente pelo sistema e não pode ser editado, pois registra a data em que o cadastro foi realizado.
- Anonimizar dados: se estiver marcado, os dados do cadastro de pessoa não serão enviados nas integrações com marcas comerciais (Corteva).
[conteúdo visual omitido — ver página/tarefa original]
Agora, caso seja informado um número de CNPJ, ao terminar de digitar o número, o sistema fará uma busca automaticamente no cadastro da Receita Federal e preencherá os seguintes campos:
- Nome;
- País;
- Fantasia;
- Indicador Inscrição Estadual;
- Endereço;
Após a busca automática do sistema, ainda é necessário o preenchimento de alguns campos, entre eles:
- Regime tributário: campo para selecionar o regime tributário da pessoa que está sendo cadastrada. Campo obrigatório;
Haverá um campo ainda para preenchimento, que deverá ser preenchido indiferente da pessoa ser jurídica ou física, sendo o campo:
- Atribuição: campo para selecionar a(s) característica(s) da competência da pessoa que está sendo cadastrada. Existem as opções: Cliente, Fornecedor, Motorista, Responsável técnico, Vendedor, Transportadora, Contador, Revendedor e Consulente. Campo obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 CNPJ Alfanumérico
O CNPJ alfanumérico é o novo padrão de identificação de empresas no Brasil lançado pela Receita Federal do Brasil. Ele combina letras e números, mantém a estrutura de 14 caracteres e serve para evitar o esgotamento das combinações numéricas. Essa implementação da Receita passa a ter valor a partir de julho/2026 e o Filt já está adequado para recebimento dos registros. A busca continua funcionando da mesma forma que já funcionava antes.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Atribuição Cliente
Essa atribuição é definida para pessoas que adquirem mercadorias ou contratam serviços na empresa.
Além disso, quando a pessoa for classificada como Cliente, o campo "Forma de Pagamento Cliente" será exibido no cadastro de pessoa. Esse campo permite que o usuário defina as formas de pagamento autorizadas para aquele cliente. Durante o processo de Pedido de Venda ou Nota Fiscal, o sistema irá restringir as opções de pagamento às formas definidas no cadastro do cliente, conforme as regras de negócio abaixo.
2.3.1 Exibição do Campo "Forma de Pagamento Cliente":
- Quando a pessoa tiver a atribuição de cliente, será exibido um campo "Forma de Pagamento Cliente" no cadastro de pessoa.
- É possível selecionar várias formas de pagamento para este cliente, com as opções:
- Dinheiro
- Duplicata/Boleto
- Cartão
- Cheque
- Adiantamento
- Crédito de Devolução
- Bens e Ativos
- PIX
- Este campo não é obrigatório: Caso o cliente não tenha nenhuma forma de pagamento vinculada, o sistema não exigirá que esse campo seja preenchido.
[conteúdo visual omitido — ver página/tarefa original]
2.3.2 Restrição nas Formas de Pagamento no Pedido de Venda e Nota Fiscal:
- Quando um Pedido de Venda ou Nota Fiscal for gerado para um cliente, o sistema bloqueará o uso de formas de pagamento que não estejam vinculadas ao cliente.
- Somente as formas de pagamento vinculadas ao cliente poderão ser utilizadas para a transação.
2.3.3 Mensagem de Alerta para Forma de Pagamento Incompatível:
- Caso o cliente possua apenas formas de pagamento que não sejam compatíveis com a Natureza de Operação selecionada (por exemplo, uma natureza que só aceita pagamento em dinheiro, mas o cliente tem apenas boleto), o sistema exibirá uma mensagem de alerta:
- Mensagem de alerta:
"Este cliente não possui nenhuma forma de pagamento compatível com a natureza de operação selecionada. Revise o cadastro do cliente ou utilize uma natureza compatível com a forma de pagamento desejada."
2.3.4 Exibição de Formas de Pagamento Vinculadas à Natureza de Operação:
- Caso o cliente não tenha formas de pagamento cadastradas, o sistema exibirá as formas de pagamento vinculadas à Natureza de Operação no momento de Pedido de Venda ou Nota Fiscal.
2.3.5 Impacto nas Funcionalidades:
- Pedido de Venda e Nota Fiscal são as únicas rotinas impactadas por esse campo.
- Outras rotinas que não envolvem Pedido de Venda ou Nota Fiscal não terão restrições relacionadas ao campo "Forma de Pagamento Cliente".
2.4 Atribuição Fornecedor
Essa atribuição é definida para pessoas que fornecem matéria-prima, produtos ou presta serviços para a empresa.
Quando o endereço da pessoa estiver localizado no estado do Paraná, os campos Número do Registro ADAPAR e Validade do Registro serão exibidos. Embora não sejam de preenchimento obrigatório, é recomendável preenchê-los, pois são utilizados em processos específicos do sistema, como na integração com a ADAPAR.
[conteúdo visual omitido — ver página/tarefa original]
Esta seção também conta com o botão Realizar Consulta ADAPAR, que, ao ser acionado, redireciona o usuário para a página de pesquisa de comerciantes de produtos veterinários no site da ADAPAR.
2.5 Atribuição Motorista
Essa atribuição é definida para pessoas que realizam serviço de transporte na empresa ou para a empresa. Ao selecionar essa opção, é necessário informar campos adicionais ao cadastro, sendo eles:
- CNH: campo para preencher o número da Carteira Nacional de Habilitação do motorista. Campo obrigatório;
- Local da CNH: campo para selecionar o local de emissão do documento. Campo não obrigatório;
- Validade: campo para informar o dia, mês e ano do vencimento da CNH. Campo obrigatório;
- Categoria da CNH: campo para selecionar a categoria que o condutor está habilitado a conduzir. Campo obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
2.6 Atribuição Responsável Técnico
Essa atribuição é definida para pessoas que são responsáveis técnicos para a empresa, podendo ser um engenheiro agrônomo ou um técnico agrícola. Ao selecionar essa opção, é necessário informar campos adicionais ao cadastro, sendo eles:
- Título Responsável Técnico Receituário Agronômico: campo para selecionar o título da formação. Campo obrigatório;
- CREA: campo para preencher o número do registro profissional do Conselho Regional de Engenharia e Agronomia. Campo obrigatório caso seja selecionado Engenheiro agrônomo no campo Título Responsável Técnico Receituário Agronômico;
- CFTA: campo para preencher o número do registro profissional do Conselho Federal dos Técnicos Agrícolas. Campo obrigatório caso seja selecionado Técnico agrícola no campo Título Responsável Técnico Receituário Agronômico;
- SIGEN (SC): Para que seja possível realizar a emissão e envio de receituários para o SIGEN, é necessário informar o número do registro CIDASC do responsável técnico, bem como login e senha SIGEN. Caso o responsável técnico tenha emitido receitas para o estado de SC em outro sistema e queira seguir a sequência das receitas, o campo Última receita emitida neste ano deve ser preenchido com a última numeração utilizada da ART/TRT.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.7 Atribuição Vendedor
Essa atribuição é definida para pessoas que são vendedoras na empresa. Ao selecionar essa opção, é necessário informar campos adicionais ao cadastro, sendo eles:
- Gerar Comissão: campo para selecionar o período que a comissão será gerada ao vendedor. Podendo ser selecionado entre as opções Na Quitação Total da Nota, De Acordo com o Recebimento das Duplicatas ou No faturamento da nota fiscal. Campo não obrigatório;
- Forma de Pagamento: campo para selecionar o meio disponível para o pagamento da comissão. Podendo ser selecionado entre as opções Adiantamento ou Duplicata. Campo não obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
 2.8 Atribuição Transportadora
Essa atribuição é definida para pessoas que são transportadoras na empresa ou para a empresa. Ao selecionar essa opção, é necessário informar campos adicionais ao cadastro, sendo eles:
- RNTRC: campo para preencher o número do Registro Nacional de Transportadores Rodoviários de Cargas. Campo obrigatório; 
[conteúdo visual omitido — ver página/tarefa original]
2.9 Atribuição Contador
Essa atribuição é definida para pessoas que são responsáveis pela contabilidade da empresa. Ao selecionar essa opção, é necessário informar campos adicionais ao cadastro, sendo eles:
- CRC: campo para preencher o número do registro do Conselho Regional de Contabilidade. Campo obrigatório;
- Estado de Expedição: campo para selecionar o estado da expedição do CRC. Campo obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
2.10 Atribuição Revendedor
Essa atribuição é definida para pessoas que adquirem mercadorias na empresa, com o intuito de realizar a revenda.
2.11 Atribuição Consulente
Essa atribuição é definida para pessoas que estão permitidas a adquirir defensivos agrícolas. Ao selecionar essa opção, os campos Latitude, Longitude e RG do complemento serão de preenchimento obrigatório.
2.12 Atribuição Méd. Veterinário
Essa atribuição é definida para identificar pessoas que são responsáveis pela comercialização de medicamentos de uso veterinário. Ao selecionar essa opção será exibido automaticamente um card denominado Médico Veterinário juntamente com o campo Registro CRMV onde é obrigatório informar o registro do responsável.
[conteúdo visual omitido — ver página/tarefa original]
2.13 Cadastro ‘CIDASC (SC)’
Ao realizar o cadastro de uma pessoa jurídica, quando a mesma possuir a atribuição cliente, revendedor, fornecedor, vendedor e/ou armazenador, será apresentada uma nova seção chamada “CIDASC (SC)”, nessa seção serão evidenciados dois campos para preenchimento:
- “Número registro CIDASC”: campo para informar o número do registro da CIDASC daquela empresa;
- “Validade do registro”: campo para informar a data de validade do registro daquela empresa, caso a data preenchida seja inferior à data atual, no momento de realizar uma nota fiscal para essa empresa, será bloqueado o faturamento da mesma. 
Essas informações são necessárias para vendas de defensivos agrícolas realizadas no estado de Santa Catarina, onde é obrigatório que as pessoas jurídicas possuam registro perante à CIDASC para realizar a compra. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção ‘Complemento’
Após preencher os dados na seção Pessoa, deverá ser informado ao menos um complemento para a pessoa cadastrada. 
3.1 Aba Geral
Na aba Geral será possível informar dados globais daquele complemento, as informações obrigatórias serão conforme o campo CPF/CNPJ e a atribuição - em alguns casos. Os campos para preenchimento são:
- Fantasia: campo para preenchimento da informação do nome fantasia da empresa, conforme seu registro. Campo obrigatório quando informado um CNPJ no campo CPF/CNPJ. Quando utilizada a busca automática do sistema, o sistema retornará com a mesma informação cadastrada na Receita Federal como Nome Fantasia;
- Perfil Tributário: campo para selecionar a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de um pessoa. Campo obrigatório;
- Indicador Inscrição Estadual: campo para selecionar se o destinatário possui ou não uma Inscrição Estadual vinculada ao ICMS, além de categorizar casos específicos de isenção. Campo obrigatório;
- Inscrição Estadual: campo para informar o número do registro de identificação do contribuinte no Cadastro Tributário Estadual. Essa informação será obrigatória quando selecionado no campo Indicador Inscrição Estadual a opção Contribuinte;
- Inscrição Municipal: campo para informar o número do registro de identificação do contribuinte no Cadastro Tributário Municipal. Campo não obrigatório;
- Inscrição Suframa: campo para informar o número de identificação de permissão na Superintendência da Zona Franca de Manaus. Campo não obrigatório;
- E-mail Principal: campo para informar o e-mail da pessoa. Campo obrigatório;
- E-mail Documento Eletrônico: campo para informar endereço de e-mail para o envio de documentos eletrônicos. Campo obrigatório;
- RG: campo para informar o número do registro geral de Pessoa Física. Campo será obrigatório caso a atribuição selecionada seja Consulente;
- Órgão Emissor RG: campo para selecionar o órgão público brasileiro que realizou a emissão do documento. Campo não obrigatório;
- UF RG: campo para selecionar o estado em que a carteira de identidade foi emitida. Campo não obrigatório;
- Data Expedição do RG: campo para informar o dia, mês e ano da emissão da carteira de identidade. Campo não obrigatório;
- Validade Certidão: Esta informação é essencial para garantir que a empresa esteja operando com documentos vigentes e em conformidade com a legislação. A validade corresponde à data limite até a qual a certidão é considerada válida perante o órgão emissor, sendo utilizada pelo sistema para realizar validações e aplicar as regras de alerta ou bloqueio no faturamento, conforme as configurações definidas.
- Número Certidão: É o identificador único da certidão emitida pelo órgão responsável. Esse número permite localizar, identificar e referenciar a certidão de forma oficial, tanto para fins de auditoria quanto para conferência em sistemas governamentais. Normalmente é composto apenas por números e serve como registro formal do documento.
- Código de autenticidade: É um código fornecido pelo órgão emissor que permite verificar a autenticidade da certidão. Por meio desse código, geralmente em conjunto com o número da certidão, é possível validar o documento no site oficial do órgão emissor, confirmando que a certidão é legítima, não foi adulterada e corresponde às informações registradas no sistema governamental.
- No que tange ao controle de certidão, nenhum dos três campos é obrigatório no cadastro de uma nova pessoa, no entanto, se um dos campos for preenchido, automaticamente os dois restantes se tornam obrigatórios também.
[conteúdo visual omitido — ver página/tarefa original]
Em estados como Mato Grosso, a informação da certidão é obrigatória impressa na nota fiscal. Para que o sistema faça essa validação no momento do faturamento, acesse o menu Cadastros » Empresas » Matriz/Filial, selecione a empresa desejada e navegue pela tela até localizar a seção Tributos. Dentro desse quadro, estão disponíveis as opções Validar certidão na emissão e Bloquear emissão quando a certidão estiver vencida ou ausente. Para saber mais sobre essa configuração, acesse: .
- Tipo Pessoa: campo para categorizar a pessoa cadastrada. Deverá possuir o cadastro prévio na rotina Cadastros » Pessoas » Grupo de Crédito. Campo não obrigatório;
- CNAE: campo para selecionar a Classificação Nacional de Atividades Econômica da pessoa. Campo não obrigatório;
- Área da Propriedade (ha): campo para informar a medida da propriedade em hectares. Campo não obrigatório; 
- Latitude: campo para informar a latitude do endereço daquele complemento. Campo será obrigatório caso a pessoa possua a atribuição Consulente;
- Longitude: campo para informar a longitude do endereço daquele complemento. Campo será obrigatório caso a pessoa possua a atribuição Consulente;
- Optante de Contribuição Previdenciária: campo para informar se a pessoa é contribuinte da previdência social. Campo não obrigatório;
- Observação Complementar: as informações preenchidas neste campo serão utilizadas como observação nos documentos de pedido de venda, NF-e e NFC-e.
[conteúdo visual omitido — ver página/tarefa original]
3.2 Aba Endereço
Para complementar o cadastro, é obrigatório vincular ao menos um endereço principal. Para isso, o usuário deve clicar no botão Adicionar endereço. Se o cadastro for de um CNPJ, o sistema realizará uma busca automática e preencherá o endereço com base nas informações já registradas para a pessoa jurídica. Por outro lado, se o cadastro for de um CPF, o endereço deverá ser informado manualmente, preenchendo os seguintes campos:
- Tipo de Endereço: Selecione se esse endereço se trata do principal, um endereço alternativo, ou ainda se é endereço de cobrança.
- CEP: deverá ser informado o código de endereçamento postal. Campo obrigatório;
- Logradouro: deverá ser informado o nome do logradouro da pessoa. Campo obrigatório;
- Número: campo para informar o número predial. Campo obrigatório;
- Complemento: campo para informar um complemento adicional ao endereço. Campo não obrigatório;
- Bairro: campo para informar o nome do bairro do endereço da pessoa. Campo obrigatório;
- Cidade: campo para informar a cidade do endereço da pessoa. Caso seja preenchido o campo CEP, esse campo buscará automaticamente a informação. Campo obrigatório;
- Telefone Principal: campo para informar o telefone principal da pessoa. Campo obrigatório;
- Telefone Comercial: campo para informar um telefone comercial da pessoa. Campo não obrigatório;
- Referência: campo para informar uma referência para o endereço cadastrado. Campo não obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
3.2.1 SISDEV
Caso a empresa possua na rotina Configurações » Receituário Agronômico a opção SISDEV-MT marcada no campo Integrações estaduais, então serão habilitados dois novos campos para preenchimento no endereço, sendo eles:
- Código da propriedade no SISDEV: campo para selecionar o código daquela propriedade cadastrada perante ao SISDEV, será feita a busca conforme o CPF da pessoa. Campo não obrigatório;
- Unid. Receb. Embalagens SISDEV: campo para selecionar qual pessoa jurídica será o local de recebimento das embalagens de defensivos agrícolas. Serão listadas todas as pessoas jurídicas, entretanto, ao selecionar uma será realizada a validação se o CNPJ da pessoa selecionada consta na base de dados do SISDEV. Campo não obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
3.3 Aba Produtor rural
Caso seja selecionado no campo Indicador Inscrição Estadual a opção Produtor Rural, então será necessário informar campos na aba Produtor Rural, sendo eles:
- Inscrição Produtor: campo para informar úmero do registro do produtor rural no cadastro do ICMS. Campo obrigatório;
- Forma de Recolhimento Funrural: campo para selecionar se o recolhimento do Funrural será realizado sobre a comercialização ou folha de pagamento. Campo obrigatório;
- Indicativo da aquisição: campo para selecionar a forma como será realizado o cálculo das contribuições. Campo não obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
4.0 Seção ‘Certificado Digital’
Caso seja selecionada a opção Responsável Técnico no campo Atribuição será possível vincular um certificado digital a esse cadastro, permitindo assinar de forma digital receituários agronômicos.
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o botão Adicionar localizado na seção, será apresentada uma nova tela para inclusão dos seguintes campos:
- Documentos: campo para selecionar quais documentos poderão ser assinados com aquele certificado digital. Campo obrigatório;
- Estabelecimentos: campo para selecionar quais estabelecimentos poderão utilizar aquele certificado digital para assinar os documentos selecionados. Campo obrigatório;
- Upload do arquivo: campo para realizar o upload do arquivo. Somente serão aceitos arquivos com a extensão .pfx. Campo obrigatório;
- Senha: campo para informar a senha do certificado digital incluído. Caso a senha digitada esteja incorreta, será retornada uma mensagem de erro. Campo obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o botão Salvar será salva a informação do certificado digital e o mesmo ficará vinculado ao cadastro da pessoa. Será validado se o CPF do cadastro da pessoa é igual o CPF do certificado digital, caso haja divergência, será apresentado mensagem de erro na tela e não será possível salvar a informação. 
5.0 Seção ‘Dados Adicionais’
Na seção Dados Adicionais, poderá ser informado as formas de pagamento do fornecedor, no caso do não recolhimento do FUNRURAL ou INSS, informar dados de Processo REINF:
- Forma de Pagamento Fornecedor: Meios disponíveis para o pagamento do fornecedor.
Nessa seção também será possível incluir anexos ao cadastro, como documentos pessoais, cartas de confissão de dívida, entre outros. 
5.1  Observações Adicionais
Dentro da seção de dados adicionais, é possivel preencher “Observações adicionais”. Utilize este campo para registrar o perfil financeiro do cliente. As anotações aparecem no cadastro e no painel de gestão “Clientes”, servindo como base estratégica para análises de crédito e consultas rápidas.
6.0 Seção ‘Limite de Crédito’
Na seção Limite de Crédito poderá ser informado o crédito individual ou do grupo em que a pessoa é vinculada. 
- Individual: haverá os seguintes campos para preenchimento:
- Valor: campo para informar o valor em reais que está disponível em crédito para a pessoa. Campo não obrigatório;
- Valor Disponível: campo realizará o cálculo a partir das compras feitas pela pessoa, quanto existe disponível do crédito fornececido;
- Data Próxima Revisão: campo para informar o dia, mês e ano em que o crédito concedido será revisto. Campo não obrigatório;
- Grupo: haverá os seguintes campos para preenchimento:
- Grupo: deverá ser selecionado o grupo de crédito que a pessoa terá vínculo. Campo obrigatório;
- Valor: campo trará a informação do crédito concedido aquele grupo selecionado;
- Valor Disponível: campo trará a informação do valor disponível para utilização, com base no limite concedido e as compras já realizadas;
[conteúdo visual omitido — ver página/tarefa original]
Ainda na seção Limite de Crédito, é possível atribuir referências para a análise de crédito e cobrança no complemento financeiro através das opções:
- Participação em Empresas;
- Imóveis;
- Veículos, Máquinas e Implementos/Equipamentos;
- Produção;
- Nível Tecnológico;
- Armazenamento de Grãos;
- Referências Bancárias;
- Semoventes;
- Principais Fornecedores;
- Consultor de Vendas.
[conteúdo visual omitido — ver página/tarefa original]
Para atribuir uma ou mais referências deve-se clicar sobre o botão “Adicionar”.
7.0 Cadastro de pessoa do Exterior
Para cadastro de pessoas do exterior, o sistema segue basicamente a mesma lógica. Primeiramente, é necessário informar o País da pessoa a ser cadastrada.
Ao informar qualquer país que não seja o Brasil, os seguintes campos serão habilitados:
- Identificação: Campo destinado ao preenchimento de um número de identificação válido no país de origem, utilizado quando não houver CPF ou CNPJ. O valor informado deve conter entre 5 e 20 caracteres e será usado para associar e controlar o cadastro de pessoas estrangeiras.
- Identificação fiscal Sped Reinf: Informação exigida para atendimento ao SPED Reinf quando se tratar de pessoa do exterior. Deve conter o número de identificação fiscal do contribuinte conforme exigido pela legislação brasileira para operações com não residentes.
- Beneficiário com NIF: Selecionar esta opção quando o beneficiário estrangeiro possuir um Número de Identificação Fiscal (NIF) válido no país de origem. Neste caso, o campo do NIF deve ser preenchido obrigatoriamente com o número correspondente.
- Beneficiário dispensado do NIF: Utilizar esta opção quando, de acordo com a legislação do país de residência do beneficiário, não for exigido o fornecimento do NIF para fins de identificação fiscal. Deve ser justificada a dispensa conforme orientações da Receita Federal.
- País que não exige NIF: utilizado para identificar se o país de residência do beneficiário estrangeiro está entre os que dispensam o uso de NIF.
- NIF - Número de Identificação Fiscal: Número de Identificação Fiscal atribuído pela autoridade tributária do país estrangeiro. Esse dado é utilizado para fins de obrigações acessórias e deve estar de acordo com o formato reconhecido internacionalmente.
- Forma Tributação: Define como será tratada a tributação da pessoa estrangeira conforme legislação vigente. Pode incluir opções como isento, tributado, não residente, entre outras, dependendo do tipo de relação com a empresa e do país de origem.
- Relação da Fonte Pagadora: Indica o tipo de vínculo existente entre a empresa (fonte pagadora) e a pessoa cadastrada. Pode ser utilizado para fins de retenção de tributos e preenchimento correto de obrigações acessórias, como DIRF ou eSocial.
[conteúdo visual omitido — ver página/tarefa original]
7.1 Seção ‘Informações Sped Reinf’
Se houver algum processo previamente cadastrado no sistema para fins de SPED Reinf e que esteja vinculado à pessoa em questão, este deverá ser selecionado neste campo, a fim de garantir o correto envio das informações à Receita Federal. Para realizar o cadastros dos processos, basta acessar a rotina: Configurações » Fiscal » Sped Reinf.
[conteúdo visual omitido — ver página/tarefa original]
7.2 Seção ‘Endereço’
Esta seção é a única que apresenta diferenças em relação aos demais campos do cadastro de pessoa, devido ao fato de se tratar de unidades federativas localizadas fora do Brasil. Nessas situações, a caixa de seleção de endereço será exibida com um conjunto específico de campos, adaptados ao padrão internacional, permitindo o correto preenchimento de informações:
- Tipo de Endereço: Selecione se esse endereço se trata do principal, um endereço alternativo, ou ainda se é endereço de cobrança.
- Código Postal: Campo destinado ao preenchimento do código postal correspondente ao país informado no cadastro. Embora não seja de preenchimento obrigatório nem passe por validação automática, seu fornecimento contribui para a completude e precisão dos dados cadastrais.
- Logradouro: deverá ser informado o nome do logradouro da pessoa. Campo obrigatório.
- Número: campo para informar o número predial. Campo obrigatório.
- Complemento: campo para informar um complemento adicional ao endereço. Campo não Obrigatório.
- Bairro: campo para informar o nome do bairro do endereço da pessoa. Campo obrigatório.
- Cidade: Como se trata de uma unidade federativa fora do país, esse campo e o UF são desabilitados, impedindo edição dos mesmos.
- UF: Campo desabilitado por se tratar de endereço no exterior.
- Telefone Principal: campo para informar o telefone principal da pessoa. Campo não obrigatório.
- Telefone Comercial: campo para informar um telefone comercial da pessoa. Campo não obrigatório.
- Referência: campo para informar uma referência para o endereço cadastrado. Campo não obrigatório.
[conteúdo visual omitido — ver página/tarefa original]
8.0 Ações do cadastro
Após inserir todas as informações referentes a pessoa, clique sobre o botão “Salvar”, caso existam campos obrigatórios não informados, será informado com uma mensagem de erro. Após salvo o cadastro, no ícone de ações, localizado ao lado do botão Salvar, serão as opções:
- Histórico: ao acionar a opção, será disponibilizado o histórico de movimentações financeiras da pessoa. No histórico será possível visualizar:
- Duplicatas a Pagar: Mostra o título de crédito da pessoa, informando as duplicatas quitadas, pendentes e vencidas, inteirando o valor em aberto. 
- Limite de Crédito: Informa o Tipo de Grupo que a pessoa pertence, o valor concedido de crédito dentro do grupo e o valor que ainda tem disponível;
- Cheques Recebidos: Mostra os títulos Recebidos com cheques para quitar contas a receber;
- Compras: Informa a data da última compra, o número do pedido que gerou a compra e o valor. No gráfico disponível é possível verificar os valores das compras em relação aos meses.
- Correspondência: permite enviar cartas de aviso para cobranças. Para incluir um registro de envio de correspondência, Ao acionar o botão Adicionar, deverá ser preenchido os seguintes campos:
- Correspondência: campo para selecionar uma correspondência cadastrada na rotina Cadastros » Financeiro » Correspondência. Campo obrigatório;
- Data Emissão: campo para informar o dia, mês e ano da emissão da correspondência. Campo não obrigatório;
- Hora Emissão: campo para informar a hora que ocorreu a emissão da correspondência. Campo não obrigatório;
- Data Entrega: campo para informar o dia, mês e ano em que foi entregue a correspondência. Campo não obrigatório;
Após o preenchimento dos campos, clique sobre o botão “Adicionar” para ficar registrado o envio da correspondência no cadastro da pessoa.
- Auditoria: ao acionar a opção, será disponibilizada uma tela com as alterações que ocorreram no cadastro da pessoa;
- Excluir: ao acionar a opção, será possível excluir o cadastro da pessoa, caso não haja movimentações no sistema;
- Inativar Cadastro: ao acionar a opção, será possível inativar o cadastro da pessoa;
Versão do sistema documentado
Versão
Data
Autor/Revisor
2302
24/02/2023
Autor: Eduarda
2309
14/09/2023
Revisor: Afonso
2412
06/12/2024
Revisor: Marina Cristina Pissáia
2509
04/09/2025
Revisor: Raquel Trombeta
2512
30/12/2025
Revisor: Mayara Xavier Simões
2601
17/01/2026
Revisor: Edlaine Jovita
2602
03/02/2026
Revisror: Eduardo Krause
