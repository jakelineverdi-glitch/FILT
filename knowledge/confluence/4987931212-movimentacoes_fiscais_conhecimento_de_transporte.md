---
confluence_page_id: 4987931212
confluence_versao: 3
titulo: "Movimentações Fiscais » Conhecimento de Transporte"
status: ativa
sincronizado_em: 2026-08-05T13:27:34
---

# Movimentações Fiscais » Conhecimento de Transporte

Objetivo
A rotina de Conhecimento de Transporte Eletrônico (CT-e) tem como finalidade registrar e documentar o transporte de cargas realizadas por empresas de transporte rodoviário, aéreo, ferroviário, aquaviário e multimodal. O CT-e é um documento fiscal eletrônico emitido através de sistema autorizado pela Secretaria da Fazenda Estadual, contendo uma chave de acesso única que permite sua consulta e validação pela Receita Federal e órgãos fiscalizadores. Além de cumprir com as obrigações fiscais, o CT-e também serve como comprovante de entrega, baseando o faturamento e pagamento pelos serviços prestados. No sistema, o lançamento do CT-e centraliza e organiza as informações logísticas, fiscais e financeiras do transporte, contribuindo para o controle operacional e a gestão de custos.
Acesso
Processos » Movimentações Fiscais » Conhecimento de Transporte 
Índice
1.0 Pré-requisitos
Cadastros » Empresas » Matriz/Filial:  Nesta rotina é definida a pessoa jurídica vinculada à empresa responsável pela emissão dos documentos fiscais. Para possibilitar a emissão de Conhecimentos de Transporte (CT-e), é obrigatório que a atribuição 'Transportadora' esteja devidamente associada ao cadastro da empresa.
Cadastros » Pessoas » Pessoa: Permite o cadastro de clientes, fornecedores, transportadoras e colaboradores. Aqui você define informações como nome, CNPJ/CPF, endereço, telefone, e dados complementares da pessoa física ou jurídica que irá interagir com o sistema. Esse cadastro é essencial para gerar pedidos, notas fiscais e movimentações financeiras.
Cadastros » Operações » Natureza de operação: A natureza define como será selecionada a tributação utilizada naquela movimentação, nesse cadastro também permite colocar regras de tipo de emissão ou cadastro, evitando erros dos usuários.
Cadastros » Operações » Operação fiscal: A operação fiscal define como será selecionada a contabilização e também define o CFOP utilizado na emissão ou cadastro de documentos fiscais.
Cadastros » Operações » Tributação: Aqui são definidos os parâmetros fiscais de cada produto ou serviço: ICMS, IPI, PIS, COFINS, entre outros tributos. Também permite personalizar a tributação conforme o estado, tipo de cliente ou regime tributário da empresa.
Configurações » Contábil » Contabilização: Esse cadastro define como será contabilizados os impostos, receita de venda, compra, estoque de mercadoria, entre outras opções dependendo da operação que será utilizada.
Cadastros » Financeiro » Conta Bancária/Caixa: No caso de movimentações em dinheiro é necessário realizar esse cadastro para ser utilizado na contabilização do documento fiscal.
Configurações » Financeiro » Contas para Acerto: Quando não possuir uma contabilização definida para aquela operação ou item, é através dessa configuração que irá trazer as contas do financeiro para o lançamento contábil do documento fiscall.
Configuração » Documentos Fiscais » DF-e: Para realizar a emissão de um conhecimento de transporte eletrônico, é imprescindível que o certificado digital esteja devidamente vinculado no sistema. 
Configurações » Documentos Fiscais » Modelo/Série: Nessa rotina, deve ser cadastrado o modelo e série de documento fiscal que será emitido pelo sistema.
2.0 Conhecimento de Transporte - Entrada
Ao acessar a rotina, será exibida a tela principal com a listagem dos documentos já cadastrados. Para incluir um novo conhecimento de entrada, clique em ‘Novo’. A seguir, serão apresentadas as seções organizadas em seções:
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seção 'CT-e'
A seção de Conhecimento de Transporte Eletrônico (CT-e) concentra todas as informações necessárias para a correta emissão e gestão do documento fiscal eletrônico voltado às operações de transporte de cargas.
[conteúdo visual omitido — ver página/tarefa original]
- Natureza de Operação: A ‘Natureza da Operação’ estabelece o enquadramento fiscal da movimentação, definindo se a operação será classificada como entrada ou saída.
- Entrada: Nesse caso de entrada, a natureza de operação permite registrar e vincular documentos fiscais de terceiros recebidos, possibilitando a importação da chave de acesso.
- Modelo do Documento: Este campo permanece bloqueado para edição, sendo preenchido automaticamente com a informação vinculada à natureza de operação cadastrada. Atualmente, o modelo de documento disponível é o 57.
- Tipo de CT-e: O tipo de CT-e corresponde à modalidade de emissão do conhecimento de transporte eletrônico, definindo sua finalidade no processo de transporte e a forma de tratamento pelo fisco. Esse campo também é preenchido de forma automática, de acordo com a natureza de operação selecionada.
- Tipo de Serviço: Campo destinado a identificar a modalidade do serviço prestado vinculada ao conhecimento de transporte eletrônico, conforme as regras fiscais e de transporte aplicáveis. Esse campo é preenchido conforme a natureza de operação e pode ser de três tipos:
- CT-e Normal: Campo utilizado para registrar a emissão de um conhecimento de transporte eletrônico padrão, representando a prestação do serviço de transporte de cargas de forma regular e completa, conforme legislação vigente.
- CT-e de Complemento de Valores: Campo destinado à emissão de um conhecimento de transporte eletrônico complementar, utilizado quando há necessidade de acrescentar valores não incluídos no documento original, como diferenças de tributos ou ajustes no valor do frete.
- CT-e Substituto: Campo utilizado para emissão de um conhecimento de transporte eletrônico substituto, aplicável quando é necessário substituir um CT-e anterior, garantindo a correção das informações sem perder a rastreabilidade do documento original.
- Centro de Resultado: Campo utilizado para associar o CT-e a um centro de custo específico da empresa, permitindo a correta classificação financeira e contábil das operações de transporte.
- Safra: Campo que relaciona o conhecimento de transporte eletrônico a uma safra previamente cadastrada, garantindo a rastreabilidade e o vínculo da operação com o período agrícola correspondente. Campo destinado a complementar a informação, não sendo obrigatório seu preenchimento.
- Número CT-e: Campo que apresenta o número sequencial do conhecimento de transporte eletrônico, definido pelo emissor conforme a numeração autorizada pela SEFAZ.
- Série: Campo que identifica a série do documento, utilizada em conjunto com o número do CT-e para compor a chave de acesso do documento fiscal.
- Data Emissão: Campo que registra a data oficial de emissão do conhecimento de transporte eletrônico, conforme autorizado pelo fisco.
- Hora Emissão: Campo que registra o horário exato em que o CT-e foi emitido, complementando a informação da data de emissão.
- Data Execução: Campo que informa a data prevista para a execução do transporte, permitindo acompanhar o início da prestação do serviço.
- Hora Execução: Campo que informa o horário previsto para a execução do transporte, detalhando o momento em que a prestação deve iniciar.
- Situação: Campo que indica o status do conhecimento de transporte eletrônico dentro do sistema. No registro inicial é apresentado como “a pagar”, demonstrando que o documento ainda possui pendência financeira.
- Emitente: Campo destinado a identificar a empresa ou transportadora responsável pela emissão do CT-e, conforme dados cadastrais registrados no sistema.
- Emitente Complemento: Campo que detalha informações adicionais do emitente, permitindo armazenar dados complementares relevantes à identificação da transportadora.
2.2 Seção 'Documento Referenciado'
Nesta seção, ao selecionar a opção “Adicionar Documento”, o usuário poderá vincular ao CT-e uma compra previamente registrada no sistema. Essa funcionalidade possibilita relacionar o conhecimento de transporte eletrônico a notas fiscais de entrada, garantindo maior rastreabilidade e integridade das informações fiscais e contábeis.
[conteúdo visual omitido — ver página/tarefa original]
Para inserir os documentos, o usuário deve clicar em “Adicionar Documento”. Na tela exibida, será possível pesquisar pelas notas fiscais já registradas no sistema e selecionar aquela que possui vínculo com o CT-e. Após a escolha, basta confirmar a operação clicando em “Finalizar”.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Seção 'Remetente'
O campo “Remetente” é preenchido de forma automática pelo sistema, a partir das informações do documento fiscal previamente vinculado.
[conteúdo visual omitido — ver página/tarefa original]
2.4 Seção 'Local de Coleta/Entrega'
Os dados aqui também serão preenchidos de acordo com a nota fiscal vinculada anteriormente, podendo ser alterados se necessário.
- Cidade Coleta: Campo que identifica a cidade onde ocorrerá a coleta da mercadoria a ser transportada, servindo como ponto inicial do transporte.
- Cidade Entrega: Campo que informa a cidade de destino da mercadoria, representando o local onde a carga deve ser entregue ao destinatário.
- Cidade de Origem dos Serviços: Campo destinado a indicar a cidade de origem do serviço de transporte, utilizada para fins fiscais e de enquadramento tributário da operação.
[conteúdo visual omitido — ver página/tarefa original]
2.5 Seção 'Valor da Prestação'
Nesta seção é apresentado o valor total da prestação do serviço de transporte. Esse valor é calculado a partir de itens previamente configurados na natureza de operação, podendo contemplar até quatro componentes distintos:
- Pedágio: Representa o valor correspondente às tarifas de pedágio vinculadas ao transporte.
- Serviços de Frete: Corresponde ao valor do frete contratado para a execução do transporte da mercadoria.
- Multas: Campo destinado ao registro de valores referentes a multas incidentes sobre o serviço prestado.
- Pedágio CT-e: Indica valores adicionais de pedágio informados especificamente no conhecimento de transporte eletrônico.
Por meio das caixas de seleção, o usuário pode definir a composição do valor ‘Total da Prestação’, determinando também quais itens serão considerados no cálculo do ‘Valor Total’.
[conteúdo visual omitido — ver página/tarefa original]
2.6 Seção 'Imposto'
Uma vez que exista uma tributação cadastrada para ICMS e PIS / COFINS, quando salvar o registro do CT-e de entrada, esses dados serão preenchidos automaticamente. 
2.6.1 ICMS
- Operação Fiscal: Campo destinado à indicação do CFOP (Código Fiscal de Operações e Prestações) que define o tipo de operação realizada, como prestação tributada, isenta, com substituição tributária ou outras modalidades previstas na legislação fiscal.
- CST/CSOSN ICMS: Código que identifica a situação tributária da operação em relação ao ICMS, de acordo com a tabela do Código de Situação Tributária (CST) ou do Código de Situação da Operação no Simples Nacional (CSOSN), conforme o regime tributário da empresa.
- Base de Cálculo ICMS: Valor utilizado como referência para a aplicação da alíquota do ICMS, servindo como base para a apuração do imposto devido na operação.
- Valor de Redução da Base de Cálculo: Valor correspondente à redução aplicada sobre a base de cálculo do ICMS, quando previsto por legislação ou benefícios fiscais, impactando diretamente no montante tributável.
- Alíquota ICMS: Percentual definido pela legislação fiscal que deve ser aplicado sobre a base de cálculo para determinação do valor do ICMS.
- Valor ICMS: Montante do ICMS apurado, obtido a partir da aplicação da alíquota sobre a base de cálculo, considerando eventuais reduções ou benefícios aplicáveis.
- Percentual FCP: Percentual destinado ao Fundo de Combate à Pobreza (FCP), aplicável em determinadas operações interestaduais, conforme legislação vigente.
- Valor FCP: Valor calculado para o FCP, resultante da aplicação do percentual definido sobre a base de cálculo correspondente.
- Alíquota Interna da UF de Término da Prestação: Percentual do ICMS vigente no estado de destino da prestação de serviço de transporte, utilizado para fins de partilha do imposto interestadual.
- Valor do ICMS de Partilha para UF de Término: Valor correspondente à parcela do ICMS destinada ao estado de destino, conforme as regras de partilha do imposto em operações interestaduais previstas na legislação.
- Crédito Outorgado/Presumido: Campo destinado ao registro do valor de crédito presumido ou outorgado de ICMS, quando aplicável, em decorrência de incentivos ou benefícios fiscais concedidos pela legislação estadual.
[conteúdo visual omitido — ver página/tarefa original]
2.6.2 PIS/COFINS
- Natureza do Frete: Classificação do tipo de operação de frete quanto à sua tributação para fins de PIS e COFINS. Permite indicar se a operação é tributada, isenta, suspensa ou não sujeita à incidência, conforme a legislação aplicável.
- CST PIS e COFINS: Código que define a situação tributária da operação em relação ao PIS e à COFINS, de acordo com as tabelas oficiais da Receita Federal, considerando o regime tributário da empresa e o enquadramento da operação.
- Base de Cálculo PIS/COFINS: Valor utilizado como referência para aplicação das alíquotas de PIS e COFINS, servindo de base para o cálculo das contribuições devidas.
- Alíquota PIS: Percentual estabelecido pela legislação que deve ser aplicado sobre a base de cálculo para determinar o valor da contribuição ao PIS. Considera até 4 casas decimais.
- Valor PIS: Montante da contribuição ao PIS apurado a partir da aplicação da alíquota correspondente sobre a base de cálculo informada.
- Alíquota COFINS: Percentual previsto em lei que deve ser aplicado sobre a base de cálculo para apuração da contribuição ao COFINS. Considera até 4 casas decimais.
- Valor COFINS: Montante da contribuição ao COFINS calculado a partir da aplicação da alíquota definida sobre a base de cálculo da operação.
- Valor Não Tributado: Valor da operação que não sofre incidência de PIS e COFINS, aplicável em situações de isenção, suspensão, não incidência ou outros enquadramentos legais que afastem a tributação.
Após o cálculo, é possível revisar todos os valores apresentados antes de salvar o CT-e.
[conteúdo visual omitido — ver página/tarefa original]
2.6.3 IBS CBS
Quando for utilizada uma natureza de operação que possua CST e classificação tributária do IBS e CBS configurados, o sistema irá carregar automaticamente os dados calculados conforme as definições dessa natureza. Caso a natureza de operação não possua essas configurações, será possível informar ou ajustar manualmente os valores necessários.
- CST IBS CBS: Neste campo, é possível selecionar o CST do IBS/CBS que será utilizado na emissão de uma natureza de operação específica. Dessa forma, sempre que essa natureza de operação for selecionada para a emissão da nota fiscal, a configuração do CST será aplicada automaticamente, respeitando a hierarquia de prioridades, na qual a natureza de operação prevalece.
- Classificação Tributária IBS CBS: Neste campo, é possível definir a classificação tributária do IBS/CBS vinculada à natureza de operação. Essa classificação será utilizada para determinar o tratamento tributário aplicável na emissão da nota fiscal, sendo aplicada automaticamente sempre que a natureza de operação correspondente for selecionada, em conformidade com as regras fiscais vigentes.
- Base de Cálculo: A base de cálculo será apurada automaticamente a partir do valor total da prestação do serviço de transporte, com a dedução dos valores correspondentes ao ICMS, PIS e COFINS calculados.
- Base de cálculo = Valor total Prestação - ICMS - PIS - COFINS
- IBS
- Alíquota (%): Percentual do Imposto sobre Bens e Serviços aplicado sobre a base de cálculo definida para a operação, conforme a legislação vigente e as configurações da natureza de operação ou tributação.
- Redução (%): Percentual de redução aplicado sobre a base de cálculo do IBS, quando houver benefício fiscal ou regra específica que permita a diminuição do valor tributável.
- Alíquota Efetiva (%): Percentual resultante da aplicação da alíquota do IBS considerando a redução informada, representando a carga tributária efetivamente aplicada à operação.
- Valor: Montante do IBS calculado pelo sistema, obtido a partir da aplicação da alíquota efetiva sobre a base de cálculo apurada.
- CBS
- Alíquota (%): Percentual do CBS aplicado sobre a base de cálculo definida para a operação, conforme a legislação vigente e as configurações da natureza de operação ou tributação.
- Redução (%): Percentual de redução aplicado sobre a base de cálculo do CBS, quando houver benefício fiscal ou regra específica que permita a diminuição do valor tributável.
- Alíquota Efetiva (%): Percentual resultante da aplicação da alíquota do CBS considerando a redução informada, representando a carga tributária efetivamente aplicada à operação.
- Valor: Montante do CBS calculado pelo sistema, obtido a partir da aplicação da alíquota efetiva sobre a base de cálculo apurada.
[conteúdo visual omitido — ver página/tarefa original]
2.7 Seção Acerto Financeiro
A seção Acerto Financeiro permite registrar a forma de liquidação do serviço prestado através do CT-e, detalhando o tipo de recebimento acordado entre as partes. Essa configuração é essencial para o controle financeiro, integração contábil e geração de títulos a pagar ou receber, quando aplicável.
Para cadastrar um novo acerto financeiro, clique no botão ‘Adicionar’. Será exibida uma tela com as opções disponíveis para seleção.
[conteúdo visual omitido — ver página/tarefa original]
Formas de Pagamento: Campo destinado ao registro da forma de recebimento ou pagamento vinculada ao CT-e. Entre as opções disponíveis estão dinheiro, duplicata, cartão, Pix e outros métodos previamente configurados na natureza de operação. Após selecionar o tipo de acerto financeiro desejado, basta clicar em “Concluir” para finalizar a inclusão. O sistema permite a adição de múltiplos acertos financeiros em um mesmo CT-e, possibilitando o detalhamento das formas de pagamento utilizadas. Essa flexibilidade garante maior precisão na conciliação bancária e no controle contábil das operações.
[conteúdo visual omitido — ver página/tarefa original]
2.8 Seção Informações Adicionais
A seção Informações Adicionais é utilizada para incluir mensagens complementares no CT-e, com o objetivo de atender exigências legais, fiscais ou fornecer instruções operacionais e comerciais relevantes. Essa seção está dividida em duas partes:
2.8.1 Informações ao Fisco/Contribuinte
Nesta área, é possível adicionar mensagens destinadas especificamente ao fisco e ao contribuinte. Para isso, deve-se clicar no botão ‘Adicionar’, o que abrirá um modal onde podem ser informadas:
- Mensagem ao Fisco: Campo voltado a registrar observações com fins fiscais, conforme exigido por legislações estaduais ou federais.
- Mensagem ao Contribuinte: Campo destinado à comunicação com o destinatário do CT-e, contendo instruções, avisos ou informações adicionais pertinentes ao transporte.
As informações inseridas aqui são impressas nos campos específicos do Documento Auxiliar do CT-e (DACTE), conforme previsto na legislação.
[conteúdo visual omitido — ver página/tarefa original]
2.8.2 Observação Complementar D95
Abaixo das informações ao fisco e contribuinte, encontra-se a área de Observação Complementar D95. Essa funcionalidade permite a seleção de mensagens complementares previamente cadastradas no sistema, que serão automaticamente inseridas no CT-e.
Para utilizar, selecione uma Observação Complementar a partir da lista disponível. Uma vez seleciona, será aberto uma seção adicional:
[conteúdo visual omitido — ver página/tarefa original]
2.8.2.1 Outras obrigações D197
Quando for cadastrada uma informação complementar no registro D195, o sistema deve automaticamente gerar o registro D197 correspondente, garantindo o vínculo entre os dois registros e assegurando a consistência das informações fiscais. O D197 será criado a partir dos dados inseridos no D195, respeitando os parâmetros definidos para cada operação.
O registro D197 faz parte do SPED Fiscal (EFD-ICMS/IPI). Ele serve para detalhar as informações complementares de documento fiscal de serviço de transporte (que vêm do registro D195). Em outras palavras:
- O D195 identifica a observação ou informação complementar vinculada a um documento de transporte (CT-e, por exemplo).
- O D197 guarda os detalhes dessa informação, como o código de ajuste, a base de cálculo, alíquota, valor de ICMS ou outros dados necessários para justificar créditos, débitos ou benefícios fiscais relacionados à operação.
Ou seja, o D197 é usado para registrar ajustes de apuração de ICMS vinculados a documentos de transporte, complementando o que foi informado no D195.
[conteúdo visual omitido — ver página/tarefa original]
Após preencher todos as seções, basta clicar em 'Salvar' para que o sistema registre a entrada do CT-e.
2.9 Menu '3 pontos'
[conteúdo visual omitido — ver página/tarefa original]
Ao acessar o menu '3 pontos' serão exibidas algumas opções:
- Lançamento contábil gerado: Registra automaticamente no módulo contábil os débitos e créditos referentes ao CT-e emitido, garantindo a integração das informações fiscais e contábeis.
- Acerto Financeiro: Vincula o CT-e aos títulos a pagar ou a receber, possibilitando o controle do fluxo financeiro relacionado ao frete.
- Recontabilizar CT-e: Refaz o lançamento contábil do CT-e em caso de ajustes ou correções, garantindo a consistência entre os módulos fiscal e contábil.
- Imprimir Recibo: Disponibiliza a impressão do comprovante de emissão ou de recebimento do CT-e, servindo como registro administrativo.
- Excluir: Por se tratar da escrituração de um conhecimento de transporte de terceiros, esta rotina permite a exclusão do documento de forma semelhante ao procedimento realizado com notas fiscais de entrada.
3.0 Conhecimento de Transporte - Saída - Vínculo de documentos próprios
Para emitir um CT-e no ambiente de homologação, é obrigatório que todas as pessoas envolvidas no processo fiscal estejam cadastradas com a nomenclatura fixa 'CTE EMITIDO EM AMBIENTE DE HOMOLOGAÇÃO - SEM VALOR FISCAL'. Caso essa regra não seja seguida, a emissão será rejeitada. Importante ressaltar que essa exigência é válida exclusivamente para o ambiente de homologação.
Conforme informado nos pré-requisitos, é indispensável que a atribuição 'Transportadora' esteja vinculada ao cadastro da pessoa associada à empresa.
Ao acionar a opção 'Novo', a natureza de operação 'CT-E SAÍDA' deverá ser selecionada. Essa natureza já está previamente cadastrada no sistema e deve ser utilizada para a correta emissão do documento.
3.1 Seção 'CT-e'
A seção de Conhecimento de Transporte Eletrônico (CT-e) concentra todas as informações necessárias para a correta emissão e gestão do documento fiscal eletrônico voltado às operações de transporte de cargas.
[conteúdo visual omitido — ver página/tarefa original]
- Natureza de Operação: A ‘Natureza da Operação’ estabelece o enquadramento fiscal da movimentação, definindo se a operação será classificada como entrada ou saída.
- Saída: No caso de saída, o cadastro da natureza de operação permite a seleção de outras naturezas que podem ser referenciadas durante a emissão do CT-e. Essa funcionalidade possibilita a emissão de CT-e de emissão própria, bem como de documentos relacionados a operações com notas fiscais de terceiros, garantindo maior flexibilidade no registro e controle das operações de transporte. 
[conteúdo visual omitido — ver página/tarefa original]
- Modelo do Documento: Este campo permanece bloqueado para edição, sendo preenchido automaticamente com a informação vinculada à natureza de operação cadastrada. Atualmente, o modelo de documento disponível é o 57.
- Tipo de CT-e: O tipo de CT-e corresponde à modalidade de emissão do conhecimento de transporte eletrônico, definindo sua finalidade no processo de transporte e a forma de tratamento pelo fisco. Esse campo também é preenchido de forma automática, de acordo com a natureza de operação selecionada.
- Tipo de Serviço: Campo destinado a identificar a modalidade do serviço prestado vinculada ao conhecimento de transporte eletrônico, conforme as regras fiscais e de transporte aplicáveis. Esse campo é preenchido conforme a natureza de operação e pode ser de três tipos:
- CT-e Normal: Campo utilizado para registrar a emissão de um conhecimento de transporte eletrônico padrão, representando a prestação do serviço de transporte de cargas de forma regular e completa, conforme legislação vigente.
- CT-e de Complemento de Valores: Campo destinado à emissão de um conhecimento de transporte eletrônico complementar, utilizado quando há necessidade de acrescentar valores não incluídos no documento original, como diferenças de tributos ou ajustes no valor do frete.
- CT-e Substituto: Campo utilizado para emissão de um conhecimento de transporte eletrônico substituto, aplicável quando é necessário substituir um CT-e anterior, garantindo a correção das informações sem perder a rastreabilidade do documento original.
- Centro de Resultado: Campo utilizado para associar o CT-e a um centro de custo específico da empresa, permitindo a correta classificação financeira e contábil das operações de transporte.
- Safra: Campo que relaciona o conhecimento de transporte eletrônico a uma safra previamente cadastrada, garantindo a rastreabilidade e o vínculo da operação com o período agrícola correspondente. Campo destinado a complementar a informação, não sendo obrigatório seu preenchimento.
- Número CT-e: Campo que apresenta o número sequencial do conhecimento de transporte eletrônico, informado automaticamente segue o sequencial definido conforme as configurações definidas em . 
- Série: Assim como o número do CT-e, aqui o campo será preenchido automaticamente também conforme as configurações de emissão de CT-e, modelo 57.
- Data Emissão: Campo que registra a data oficial de emissão do conhecimento de transporte eletrônico, conforme autorizado pelo fisco. Gera automaticamente a partir da emissão do CT-e.
- Hora Emissão: Campo que registra o horário exato em que o CT-e foi emitido, complementando a informação da data de emissão. Gera automaticamente a partir da emissão do CT-e.
- Data Execução: Campo que informa a data prevista para a execução do transporte, permitindo acompanhar o início da prestação do serviço.
- Hora Execução: Campo que informa o horário previsto para a execução do transporte, detalhando o momento em que a prestação deve iniciar.
- Tomador: Campo destinado a identificar o responsável pelo pagamento do serviço de transporte. Pode ser remetente, destinatário, expedidor, recebedor ou uma terceira pessoa, conforme definido na operação. Esta informação é obrigatória para determinar quem assume os custos da prestação de serviço. Abaixo, no tópico 3.3 Seção 'Remetente/Destinatário'  estarão melhor definidas as pessoas envolvidas no processo.
- Modalidade: Campo utilizado para indicar a modalidade de transporte adotada no conhecimento eletrônico, como rodoviário, aéreo, ferroviário, aquaviário ou dutoviário. A escolha da modalidade assegura que o documento esteja em conformidade com a legislação e com as características da operação realizada. Atualmente, o Filt trabalha somente com a modalidade Rodoviário.
- Data Entrega Prevista: Campo que permite registrar a data estimada para a entrega da mercadoria ao destinatário. Essa informação auxilia no planejamento logístico e no acompanhamento do transporte, servindo como referência para controle interno e comunicação com clientes.
- Data Emissão da Declaração: Campo destinado a armazenar a data em que o CT-e foi oficialmente emitido. Essa data corresponde ao momento em que o documento é validado e autorizado, possuindo relevância legal e fiscal para controle da operação de transporte.
- Emitente: Campo destinado a identificar a empresa ou transportadora responsável pela emissão do CT-e. Por se tratar da geração do documento eletrônico, os dados do emitente são preenchidos automaticamente a partir do cadastro da empresa, garantindo consistência e padronização das informações.
- Emitente Complemento: Campo que armazena informações adicionais referentes ao emitente, permitindo detalhar dados complementares que sejam relevantes para a identificação da transportadora ou empresa emissora. Esse campo é utilizado para registrar dados específicos que não constam no cadastro principal, mas que podem ser necessários em determinadas operações.
3.2 Seção 'Documento Referenciado'
Como a emissão do CT-e está vinculada a documentos próprios, ao clicar em 'Adicionar Documentos' será exibida uma janela que permite selecionar as notas fiscais emitidas pela própria empresa. Nessa tela, o usuário poderá aplicar filtros por pessoa, data de emissão, série e número do documento para facilitar a busca.
[conteúdo visual omitido — ver página/tarefa original]
Após localizar a nota fiscal desejada, basta marcar a caixa de seleção correspondente e clicar em ‘Finalizar’ para concluir o vínculo do documento ao CT-e.
[conteúdo visual omitido — ver página/tarefa original]
3.3 Seção 'Remetente/Destinatário'
- Expedidor: Campo destinado a identificar a pessoa ou empresa responsável pela expedição da mercadoria. Trata-se do agente que disponibiliza a carga para o transporte, podendo ser diferente do remetente em determinadas operações logísticas.
- Remetente: Campo destinado a identificar a pessoa ou empresa que emitiu a nota fiscal vinculada ao CT-e. No contexto de emissão própria, o remetente corresponde à própria empresa emissora do documento fiscal, sendo a origem formal da operação de transporte. Será preenchido automaticamente de acordo com a nota fiscal vinculada.
- Destinatário: Campo utilizado para identificar a pessoa ou empresa a quem a mercadoria está destinada. O destinatário representa o ponto final do transporte, sendo fundamental para a correta entrega e para a emissão do documento eletrônico em conformidade com a nota fiscal. Será preenchido automaticamente de acordo com a nota fiscal vinculada.
- Recebedor: Campo destinado a identificar a pessoa ou empresa que irá efetivamente receber a mercadoria no local de destino. Pode coincidir ou não com o destinatário, sendo utilizado especialmente em operações em que o destinatário comercial é diferente do recebedor físico.
- Outros: Campo utilizado para contemplar situações em que o responsável pelo transporte ou pela operação não se enquadra como expedidor, remetente, destinatário ou recebedor. Serve para registrar terceiros envolvidos, assegurando flexibilidade na definição dos participantes da operação logística.
[conteúdo visual omitido — ver página/tarefa original]
3.4 Seção 'Local de Coleta/Entrega'
Os dados aqui também serão preenchidos de acordo com a nota fiscal vinculada anteriormente, podendo ser alterados se necessário.
- Cidade Coleta: Campo que identifica a cidade onde ocorrerá a coleta da mercadoria a ser transportada, servindo como ponto inicial do transporte.
- Cidade Entrega: Campo que informa a cidade de destino da mercadoria, representando o local onde a carga deve ser entregue ao destinatário.
- Cidade de Origem dos Serviços: Campo destinado a indicar a cidade de origem do serviço de transporte, utilizada para fins fiscais e de enquadramento tributário da operação.
[conteúdo visual omitido — ver página/tarefa original]
3.5 Seção 'Valor da Prestação'
3.5.1 'Dados da Carga'
Nessa seção, será atualizada automaticamente com o item predominante na nota fiscal vinculada. Os campos são editáveis:
- Item Predominante: Campo que identifica o produto ou mercadoria de maior relevância constante na nota fiscal vinculada. Essa informação é preenchida automaticamente pelo sistema, mas pode ser ajustada manualmente quando necessário.
- Valor Total da Carga: Campo destinado a registrar o valor total da mercadoria transportada, conforme indicado nos documentos fiscais vinculados. Esse valor representa a base para conferência e controles fiscais.
- Valor para Averbação: Campo utilizado para informar o valor da carga que será considerado na averbação do seguro de transporte. Pode ser igual ou diferente do valor total da carga, de acordo com as regras de seguro adotadas pela transportadora.
- Outras Características da Carga: Campo que permite detalhar informações adicionais sobre a carga, como condições especiais, natureza da mercadoria ou observações relevantes que não estejam contempladas nos demais campos.
- Unidade de Medida: Campo destinado a identificar a unidade de medida utilizada para a carga, como quilos, toneladas, metros cúbicos ou outra unidade aplicável.
- Quantidade: Campo utilizado para informar a quantidade total de mercadorias transportadas, considerando a unidade de medida definida no campo anterior.
- Tipo de Medida: Campo que especifica a categoria de medida adotada para a carga, como peso, volume, quantidade de volumes ou outra métrica aplicável à operação.
[conteúdo visual omitido — ver página/tarefa original]
3.5.2 'Componentes'
Nesta seção é apresentado o valor total da prestação do serviço de transporte. Esse valor é calculado a partir de itens previamente configurados na natureza de operação, podendo contemplar até quatro componentes distintos:
- Pedágio: Representa o valor correspondente às tarifas de pedágio vinculadas ao transporte.
- Serviços de Frete: Corresponde ao valor do frete contratado para a execução do transporte da mercadoria.
- Multas: Campo destinado ao registro de valores referentes a multas incidentes sobre o serviço prestado.
- Pedágio CT-e: Indica valores adicionais de pedágio informados especificamente no conhecimento de transporte eletrônico.
Por meio das caixas de seleção, o usuário pode definir a composição do valor ‘Total da Prestação’, determinando também quais itens serão considerados no cálculo do ‘Valor Total’.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar em adicionar, é possível selecionar mais componentes de cobrança, conforme necessário:
[conteúdo visual omitido — ver página/tarefa original]
3.6 Seção 'Imposto'
Uma vez que exista uma tributação cadastrada para ICMS e PIS / COFINS, quando salvar o registro do CT-e de entrada, esses dados serão preenchidos automaticamente. 
3.6.1 ICMS
- Operação Fiscal: Campo destinado à indicação do CFOP (Código Fiscal de Operações e Prestações) que define o tipo de operação realizada, como prestação tributada, isenta, com substituição tributária ou outras modalidades previstas na legislação fiscal.
- CST/CSOSN ICMS: Código que identifica a situação tributária da operação em relação ao ICMS, de acordo com a tabela do Código de Situação Tributária (CST) ou do Código de Situação da Operação no Simples Nacional (CSOSN), conforme o regime tributário da empresa.
- Base de Cálculo ICMS: Valor utilizado como referência para a aplicação da alíquota do ICMS, servindo como base para a apuração do imposto devido na operação.
- Valor de Redução da Base de Cálculo: Valor correspondente à redução aplicada sobre a base de cálculo do ICMS, quando previsto por legislação ou benefícios fiscais, impactando diretamente no montante tributável.
- Alíquota ICMS: Percentual definido pela legislação fiscal que deve ser aplicado sobre a base de cálculo para determinação do valor do ICMS.
- Valor ICMS: Montante do ICMS apurado, obtido a partir da aplicação da alíquota sobre a base de cálculo, considerando eventuais reduções ou benefícios aplicáveis.
- Percentual FCP: Percentual destinado ao Fundo de Combate à Pobreza (FCP), aplicável em determinadas operações interestaduais, conforme legislação vigente.
- Valor FCP: Valor calculado para o FCP, resultante da aplicação do percentual definido sobre a base de cálculo correspondente.
- Alíquota Interna da UF de Término da Prestação: Percentual do ICMS vigente no estado de destino da prestação de serviço de transporte, utilizado para fins de partilha do imposto interestadual.
- Valor do ICMS de Partilha para UF de Término: Valor correspondente à parcela do ICMS destinada ao estado de destino, conforme as regras de partilha do imposto em operações interestaduais previstas na legislação.
- Crédito Outorgado/Presumido: Campo destinado ao registro do valor de crédito presumido ou outorgado de ICMS, quando aplicável, em decorrência de incentivos ou benefícios fiscais concedidos pela legislação estadual.
[conteúdo visual omitido — ver página/tarefa original]
3.6.2 PIS/COFINS
- Natureza do Frete: Classificação do tipo de operação de frete quanto à sua tributação para fins de PIS e COFINS. Permite indicar se a operação é tributada, isenta, suspensa ou não sujeita à incidência, conforme a legislação aplicável.
- CST PIS e COFINS: Código que define a situação tributária da operação em relação ao PIS e à COFINS, de acordo com as tabelas oficiais da Receita Federal, considerando o regime tributário da empresa e o enquadramento da operação.
- Base de Cálculo PIS/COFINS: Valor utilizado como referência para aplicação das alíquotas de PIS e COFINS, servindo de base para o cálculo das contribuições devidas.
- Alíquota PIS: Percentual estabelecido pela legislação que deve ser aplicado sobre a base de cálculo para determinar o valor da contribuição ao PIS. Considera até 4 casas decimais.
- Valor PIS: Montante da contribuição ao PIS apurado a partir da aplicação da alíquota correspondente sobre a base de cálculo informada. Considera até 4 casas decimais.
- Alíquota COFINS: Percentual previsto em lei que deve ser aplicado sobre a base de cálculo para apuração da contribuição ao COFINS.
- Valor COFINS: Montante da contribuição ao COFINS calculado a partir da aplicação da alíquota definida sobre a base de cálculo da operação.
- Valor Não Tributado: Valor da operação que não sofre incidência de PIS e COFINS, aplicável em situações de isenção, suspensão, não incidência ou outros enquadramentos legais que afastem a tributação.
Após o cálculo, é possível revisar e editar, se necessário, todos os valores apresentados antes de salvar o CT-e.
[conteúdo visual omitido — ver página/tarefa original]
3.6.3 IBS CBS
Quando for utilizada uma natureza de operação que possua CST e classificação tributária do IBS e CBS configurados, o sistema irá carregar automaticamente os dados calculados conforme as definições dessa natureza. Caso a natureza de operação não possua essas configurações, será possível informar ou ajustar manualmente os valores necessários.
- CST IBS CBS: Neste campo, é possível selecionar o CST do IBS/CBS que será utilizado na emissão de uma natureza de operação específica. Dessa forma, sempre que essa natureza de operação for selecionada para a emissão da nota fiscal, a configuração do CST será aplicada automaticamente, respeitando a hierarquia de prioridades, na qual a natureza de operação prevalece.
- Classificação Tributária IBS CBS: Neste campo, é possível definir a classificação tributária do IBS/CBS vinculada à natureza de operação. Essa classificação será utilizada para determinar o tratamento tributário aplicável na emissão da nota fiscal, sendo aplicada automaticamente sempre que a natureza de operação correspondente for selecionada, em conformidade com as regras fiscais vigentes.
- Base de Cálculo: A base de cálculo será apurada automaticamente a partir do valor total da prestação do serviço de transporte, com a dedução dos valores correspondentes ao ICMS, PIS e COFINS calculados.
- Base de cálculo = Valor total Prestação - ICMS - PIS - COFINS
- IBS
- Alíquota (%): Percentual do Imposto sobre Bens e Serviços aplicado sobre a base de cálculo definida para a operação, conforme a legislação vigente e as configurações da natureza de operação ou tributação.
- Redução (%): Percentual de redução aplicado sobre a base de cálculo do IBS, quando houver benefício fiscal ou regra específica que permita a diminuição do valor tributável.
- Alíquota Efetiva (%): Percentual resultante da aplicação da alíquota do IBS considerando a redução informada, representando a carga tributária efetivamente aplicada à operação.
- Valor: Montante do IBS calculado pelo sistema, obtido a partir da aplicação da alíquota efetiva sobre a base de cálculo apurada.
- CBS
- Alíquota (%): Percentual do CBS aplicado sobre a base de cálculo definida para a operação, conforme a legislação vigente e as configurações da natureza de operação ou tributação.
- Redução (%): Percentual de redução aplicado sobre a base de cálculo do CBS, quando houver benefício fiscal ou regra específica que permita a diminuição do valor tributável.
- Alíquota Efetiva (%): Percentual resultante da aplicação da alíquota do CBS considerando a redução informada, representando a carga tributária efetivamente aplicada à operação.
- Valor: Montante do CBS calculado pelo sistema, obtido a partir da aplicação da alíquota efetiva sobre a base de cálculo apurada.
3.7 Seção Acerto Financeiro
A seção Acerto Financeiro permite registrar a forma de liquidação do serviço prestado através do CT-e, detalhando o tipo de recebimento acordado entre as partes. Essa configuração é essencial para o controle financeiro, integração contábil e geração de títulos a pagar ou receber, quando aplicável.
Para cadastrar um novo acerto financeiro, clique no botão ‘Adicionar’. Será exibida uma tela com as opções disponíveis para seleção.
[conteúdo visual omitido — ver página/tarefa original]
Formas de Pagamento: Campo destinado ao registro da forma de recebimento ou pagamento vinculada ao CT-e. Entre as opções disponíveis estão dinheiro, duplicata, cartão, Pix e outros métodos previamente configurados na natureza de operação. Após selecionar o tipo de acerto financeiro desejado, basta clicar em “Concluir” para finalizar a inclusão. O sistema permite a adição de múltiplos acertos financeiros em um mesmo CT-e, possibilitando o detalhamento das formas de pagamento utilizadas. Essa flexibilidade garante maior precisão na conciliação bancária e no controle contábil das operações.
[conteúdo visual omitido — ver página/tarefa original]
3.8 Seção Informações Adicionais
A seção Informações Adicionais é utilizada para incluir mensagens complementares no CT-e, com o objetivo de atender exigências legais, fiscais ou fornecer instruções operacionais e comerciais relevantes. Essa seção está dividida em duas partes:
3.8.1 Informações ao Fisco/Contribuinte
Nesta área, é possível adicionar mensagens destinadas especificamente ao fisco e ao contribuinte. Para isso, deve-se clicar no botão ‘Adicionar’, o que abrirá um modal onde podem ser informadas:
- Mensagem ao Fisco: Campo voltado a registrar observações com fins fiscais, conforme exigido por legislações estaduais ou federais.
- Mensagem ao Contribuinte: Campo destinado à comunicação com o destinatário do CT-e, contendo instruções, avisos ou informações adicionais pertinentes ao transporte.
As informações inseridas aqui são impressas nos campos específicos do Documento Auxiliar do CT-e (DACTE), conforme previsto na legislação.
[conteúdo visual omitido — ver página/tarefa original]
3.8.2 Observação Complementar D95
Abaixo das informações ao fisco e contribuinte, encontra-se a área de Observação Complementar D95. Essa funcionalidade permite a seleção de mensagens complementares previamente cadastradas no sistema, que serão automaticamente inseridas no CT-e.
Para utilizar, selecione uma Observação Complementar a partir da lista disponível. Uma vez seleciona, será aberto uma seção adicional:
[conteúdo visual omitido — ver página/tarefa original]
3.8.2.1 Outras obrigações D197
Quando for cadastrada uma informação complementar no registro D195, o sistema deve automaticamente gerar o registro D197 correspondente, garantindo o vínculo entre os dois registros e assegurando a consistência das informações fiscais. O D197 será criado a partir dos dados inseridos no D195, respeitando os parâmetros definidos para cada operação.
O registro D197 faz parte do SPED Fiscal (EFD-ICMS/IPI). Ele serve para detalhar as informações complementares de documento fiscal de serviço de transporte (que vêm do registro D195). Em outras palavras:
- O D195 identifica a observação ou informação complementar vinculada a um documento de transporte (CT-e, por exemplo).
- O D197 guarda os detalhes dessa informação, como o código de ajuste, a base de cálculo, alíquota, valor de ICMS ou outros dados necessários para justificar créditos, débitos ou benefícios fiscais relacionados à operação.
Ou seja, o D197 é usado para registrar ajustes de apuração de ICMS vinculados a documentos de transporte, complementando o que foi informado no D195.
[conteúdo visual omitido — ver página/tarefa original]
Após preencher todos as seções, basta clicar em 'Salvar' para que o sistema faça a emissão do CT-e.
[conteúdo visual omitido — ver página/tarefa original]
Clique em ‘Imprimir' para imprimir o CT-e ou 'Cancelar’ para retornar à tela de emissão.
3.9 Menu '3 pontos'
[conteúdo visual omitido — ver página/tarefa original]
Ao acessar o menu '3 pontos' serão exibidas algumas opções:
- Lançamento contábil gerado: Registra automaticamente no módulo contábil os débitos e créditos referentes ao CT-e emitido, garantindo a integração das informações fiscais e contábeis.
- Informações: Exibe todos os dados do CT-e emitido, como emitente, destinatário, valores, tributos, documentos relacionados e status da autorização.
- Exportar XML: Permite gerar e salvar o arquivo XML do CT-e, no layout exigido pela SEFAZ, para fins de auditoria, compartilhamento ou armazenamento.
- Cancelar: Realiza o cancelamento do CT-e autorizado junto à SEFAZ, respeitando os prazos legais e desde que não tenha ocorrido o fato gerador do transporte.
- Acerto Financeiro: Vincula o CT-e aos títulos a pagar ou a receber, possibilitando o controle do fluxo financeiro relacionado ao frete.
- Recontabilizar CT-e: Refaz o lançamento contábil do CT-e em caso de ajustes ou correções, garantindo a consistência entre os módulos fiscal e contábil.
- Enviar DACTE por E-mail: Permite enviar a representação gráfica do CT-e (DACTE) diretamente por e-mail para clientes, transportadoras ou parceiros.
- Imprimir DACTE: Gera a versão impressa do Documento Auxiliar do CT-e, que acompanha a carga durante o transporte.
- Anular CT-e: Utilizado em casos de erro formal em que o cancelamento não é mais permitido pela SEFAZ, registrando a anulação do documento na contabilidade e no fiscal.
- Imprimir Recibo: Disponibiliza a impressão do comprovante de emissão ou de recebimento do CT-e, servindo como registro administrativo.
- Complemento de Valores: Permite emitir um CT-e complementar para corrigir ou acrescentar valores (como frete, pedágios ou impostos) de um documento já autorizado.
- Carta de Correção: Facilita a emissão da CC-e (Carta de Correção Eletrônica), para ajustes de informações do CT-e que não alterem valores ou dados fiscais principais.
4.0 Conhecimento de Transporte - Saída - Vínculo de documentos de terceiros
Todo processo de emissão do CT-e, vai ser similar ao 3.0 Conhecimento de Transporte   Saída   Vínculo de documentos próprios com ressalva em alguns campos que vamos ver abaixo.
- Natureza de Operação: é necessário acessar o cadastro da natureza e ajustar as configurações abaixo, para que o sistema permita referenciar documentos de terceiros.
- No campo ‘Naturezas Referenciadas’, disponível no cadastro da natureza de operação, quando a opção ‘Permite Referenciar Documentos Fiscais’ for marcada e nenhuma Natureza de Operação for selecionada, o sistema habilitará um campo adicional que possibilita a importação manual da chave de acesso ou do arquivo XML de documentos fiscais emitidos por terceiros.
- Por outro lado, quando a opção 'Permite Referenciar Documentos Fiscais' estiver marcada e uma Natureza de Operação for informada, o sistema realizará automaticamente a busca entre as notas fiscais emitidas pelo próprio sistema Filt que estejam vinculadas a essa natureza, permitindo a associação direta desses documentos à emissão do CT-e.
[conteúdo visual omitido — ver página/tarefa original]
4.1 Seção 'Documento Referenciado'
Como estamos vinculando documentos de terceiros aqui, quando clicar em 'Importar Chave de Acesso NF-e', será aberta uma janela, onde é possível informar somente a chave de acesso da nota fiscal ou buscar pelo arquivo XML diretamente.
- Importar Manualmente: insira a chave e clique em 'Adicionar'.
[conteúdo visual omitido — ver página/tarefa original]
- Importar XML: Clique em 'Adicionar' para selecionar o XML ou os arraste até o campo destinado.
[conteúdo visual omitido — ver página/tarefa original]
4.2 Demais seções de emissão de um CT-e
Todas as demais seções da tela de emissão do CT-e seguem a mesma lógica de preenchimento. A diferença é que, por se tratar de documentos de terceiros, os campos não são preenchidos automaticamente, sendo necessário inserir as informações manualmente.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2907
31/07/2023
Autor: Afonso Krupczak
2508
07/08/2025
Revisor: Maria Carolina
2512
17/12/2025
Revisor: Raquel Trombeta
