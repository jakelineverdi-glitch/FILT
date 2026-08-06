---
confluence_page_id: 4987922794
confluence_versao: 2
titulo: "Patrimônio » Bens"
status: ativa
sincronizado_em: 2026-08-05T13:27:05
---

# Patrimônio » Bens

Objetivo
Bens patrimoniais são os ativos pertencentes à empresa que contribuem para seu funcionamento e desenvolvimento, participando direta ou indiretamente na produção de seus produtos e/ou na prestação de seus serviços. A correta identificação desses bens permite realizar a gestão patrimonial, controlando seu estado de conservação e monitorando o valor agregado de cada item ao longo do tempo. Através dessa rotina será possível configurar a apropriação do CIAP, assim como a depreciação dos bens. Além disso, é essencial realizar a contabilização das atividades relacionadas aos bens, como consumo de combustível, manutenção e outros custos operacionais, garantindo que cada movimentação seja corretamente registrada nas contas contábeis apropriadas, como contas de débito e crédito. Isso assegura a precisão e a rastreabilidade das informações financeiras da empresa, facilitando a análise de custos e o controle do patrimônio.
Acesso
Cadastros » Patrimônio » Bens
Índice
1.0 Pré-Requisitos
Cadastros » Pessoas » Pessoa: Permite o cadastro de clientes, fornecedores, transportadoras e colaboradores. Aqui você define informações como nome, CNPJ/CPF, endereço, telefone, e dados complementares da pessoa física ou jurídica que irá interagir com o sistema. Esse cadastro é essencial para gerar pedidos, notas fiscais e movimentações financeiras.
Cadastros » Itens » Item: Neste menu são cadastrados os produtos ou serviços comercializados. Cada item recebe um código único e pode conter dados como descrição, unidade de medida, grupo, marca, preço de venda, custo, entre outros. É fundamental para o controle de vendas, estoque e faturamento.
Cadastros » Contábil » Plano de Contas: Permite criar, editar e gerenciar o Plano de Contas contábil da empresa, definindo a estrutura hierárquica das contas sintéticas e analíticas utilizadas para registro das operações financeiras e fiscais.
Cadastros » Contábil » Centro de Resultado: Rotina destinada ao cadastro e gerenciamento de Centros de Resultado, possibilitando o controle e a apuração de receitas, despesas e resultados por área, projeto ou unidade de negócio.
Cadastros » Patrimônio » Grupos de bens: Criar os grupos de bens patrimoniais para facilitar a classificação e gerenciamento de contabilização e depreciação por exemplo.
Configurações » Contábil » Configuração: Tela utilizada para definir parâmetros e regras gerais da contabilidade no sistema, como integração com outros módulos, critérios de contabilização e opções de apuração.
Configurações » Contábil » Contabilização: Permite configurar e gerenciar as regras de contabilização das operações, vinculando eventos e transações às contas contábeis correspondentes, de forma automática e parametrizada.
Processos » Movimentações Fiscais » Nota Fiscal: Através do registro de uma nota fiscal de imobilizado é possível criar o cadastro dos bens,
2.0 Cadastro de Bens
Para realizar o cadastro de um bem no Filt, há duas maneiras, através da escrituração de uma nota fiscal de compra do Imobilizado ou através do cadastro manual do bem.
2.1 Cadastrando um novo Bem Patrimonial
2.1.1 Seção 'Bem'
- Identificação: Define se o registro corresponde a um Bem principal ou a um Componente vinculado a um bem já existente.
- Número do bem: Permite definir um número para seu Bem.
- Descrição: Nome ou título atribuído ao bem patrimonial, de forma clara e objetiva.
- Número NF: Número da Nota Fiscal referente à aquisição do bem.
- Série NF: Série da Nota Fiscal utilizada na compra do bem.
- Data de Aquisição: Data (dia, mês e ano) em que o bem foi adquirido.
- Data de Início da Depreciação: Data (dia, mês e ano) a partir da qual a depreciação do bem será contabilizada.
- Fornecedor: Pessoa física ou jurídica responsável pelo fornecimento do bem.
- Complemento: Informação complementar de endereço relacionada ao fornecedor.
- Grupo do Bem: Categoria ou grupo patrimonial ao qual o bem será vinculado no sistema. O grupo do bem deve estar pré-cadastrado para poder selecioná-lo. Através da documentação é possível verificar como realizar o cadastro corretamente.
- Item: Seleção de um item previamente cadastrado no sistema para vinculação ao bem.
[conteúdo visual omitido — ver página/tarefa original]
2.1.2 Seção 'Dados Adicionais'
Esta seção não possui preenchimento obrigatório; contudo, recomenda-se que as informações sejam completadas a fim de proporcionar maior controle e facilitar a identificação dos bens cadastrados.
- Modelo: Informe o modelo do bem;
- Ano Modelo: Informe o ano do bem cadastrado;
- Fabricante: Aqui deve ser informado o fabricante do bem;
- Tipo: Nesse campo são apresentadas algumas opções já cadastradas no Filt para categorização dos bens (não sendo possível cadastro de novos tipos).
- Tipo de contador: Este campo é habilitado automaticamente quando o bem se tratar de um veículo ou maquinário agrícola. Permite selecionar a unidade de medição utilizada para o controle: quilômetros ou horas.
- Contador atual: Campo destinado ao registro do valor atual do contador, de acordo com o tipo definido no campo Tipo de Contador. Serve como referência para acompanhamento e controle do uso do bem.
[conteúdo visual omitido — ver página/tarefa original]
2.1.3 Seção 'Valores'
- Quantidade: Indica o número de unidades do bem patrimonial que estão sendo registradas no cadastro.
- Valor unitário: Corresponde ao custo individual de cada unidade do bem, sem considerar impostos ou despesas adicionais.
- Valor aquisição: Representa o valor total pago pelo bem na data de sua compra, incluindo todos os custos necessários para colocá-lo em funcionamento, como frete, instalação e impostos incidentes.
- Valor para depreciação: É o valor do bem que será utilizado como base para o cálculo da depreciação, considerando o valor de aquisição e deduzindo eventuais valores que não se depreciam.
- Valor depreciado antes da aquisição: Refere-se ao montante já depreciado do bem antes de ser adquirido pela empresa, aplicável em casos de bens usados ou transferidos de outra entidade.
- Valor residual: Valor estimado que o bem terá ao final de sua vida útil, ou seja, o montante que se espera recuperar por meio de venda, sucata ou reaproveitamento após a depreciação total.
[conteúdo visual omitido — ver página/tarefa original]
2.1.4 Seção 'Contabilização'
2.1.4.1 Aba ‘Geral’
- Contabilização Por: Define o critério utilizado para a escrituração contábil, permitindo classificá-la por bem individual ou por grupo patrimonial. 
- Bem: Ao selecionar a opção Por Bem, será exibida uma nova aba denominada Contabilização por Bem. Nesta aba, é possível configurar individualmente as contas contábeis relacionadas à aquisição, baixa, depreciação, entre outras operações específicas do bem.
- Grupo: Ao selecionar a opção Por Grupo, a contabilização será realizada com base nas contas contábeis previamente configuradas no cadastro do grupo de imobilizado. Essa configuração possibilita a automação da contabilização de vários bens pertencentes ao mesmo grupo, como, por exemplo, uma frota de veículos.
- Centro de Resultado: Determina o Centro de Resultados ao qual serão vinculadas e organizadas as informações financeiras relacionadas ao bem.
- Encargo: Especifica se o tratamento contábil do encargo será realizado por meio de depreciação ou amortização, conforme a natureza do bem.
- Taxa de Depreciação Fiscal: Percentual de depreciação aplicado ao bem, definido segundo as Instruções Normativas da Receita Federal.
- Percentual de Depreciação Societária: Percentual de depreciação atribuído ao bem com base em avaliação patrimonial, utilizado para fins societários.
- Calcula Depreciação: Quando habilitado, a aba Depreciação Fiscal executará automaticamente o cálculo mensal de depreciação do bem. A partir do momento que o registro for salvo, a depreciação ocorrerá de forma automática.
- Controla Crédito PIS/COFINS: Quando habilitado, disponibiliza a aba Configuração PIS/COFINS para parametrização, permitindo o controle e aproveitamento de créditos.
- Bem Tangível: Quando habilitado, indica que o bem é classificado como ativo permanente e possui existência física.
[conteúdo visual omitido — ver página/tarefa original]
2.1.4.1.1 Subseção ‘Atividade de Bens’
A conta de débito e a conta de crédito são elementos fundamentais na contabilização de atividades relacionadas aos bens do ativo imobilizado da empresa. Elas são usadas para registrar os impactos financeiros das operações realizadas com os bens, como consumo de combustível ou manutenção, e garantir que as movimentações sejam refletidas corretamente nas demonstrações contábeis.
- Conta de Débito: Quando você realiza uma atividade relacionada ao bem, como consumo de combustível ou manutenção, a conta de débito é usada para registrar o custo dessa operação. Normalmente, utiliza-se uma conta de custos (diretos ou indiretos), que será apropriada posteriormente através de um rateio. Esse débito vai aumentar o valor das despesas da empresa, refletindo o custo da atividade.
Exemplo: Se você usar combustível para operar uma máquina, o sistema irá debitar uma conta de custos, refletindo a despesa gerada por essa operação.
- Conta de Crédito: Por outro lado, a conta de crédito é usada para refletir a saída de um recurso, como um item de estoque. Geralmente, utiliza-se uma conta de estoque (como estoque de diesel ou lubrificantes), que será debitada quando o consumo for apontado. Ou seja, quando um bem consome ou utiliza um recurso (como combustível ou óleo), o estoque é reduzido, e a conta de crédito reflete essa diminuição.
Exemplo: Se o diesel for consumido por um trator, a conta de crédito será debitada do estoque de diesel para refletir a saída do material.
- Histórico Padrão: O histórico é uma descrição que será associada ao lançamento contábil gerado pela atividade do bem. Esse campo é opcional e tem como objetivo padronizar as descrições das atividades contábeis. Por exemplo, o histórico pode incluir informações como "Apontamento de Combustível - Trator 100" ou "Manutenção Preventiva - Colhedora 200", facilitando a rastreabilidade das movimentações.
[conteúdo visual omitido — ver página/tarefa original]
2.1.4.2 Aba 'Contabilização por Bem'
Quando a opção Contabilização por “Bem” é selecionada, o sistema disponibiliza a aba Contabilização por Bem, onde podem ser definidas, de forma individualizada, as contas contábeis utilizadas para aquisição, baixa, depreciação e demais operações vinculadas ao bem.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.1.4.3 Aba 'Depreciação Fiscal'
Ao habilitar esta opção, a aba Depreciação Fiscal passará a realizar automaticamente o cálculo mensal de depreciação do bem. Após o salvamento do registro, o processo de depreciação será executado de forma automática pelo sistema.
- O lançamento contábil será gerado a partir do momento em que a depreciação for processada no sistema e o seu registro ocorrerá quando o usuário fizer a 'Contabilização de bens'. Para mais informações, acesse . 
Nessa aba, será possível acompanhar todos os meses de depreciação realizados, assim como saldos de total depreciado e valores a depreciar.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.1.4.4 Aba 'Configuração PIS/COFINS'
- Modalidade do Crédito PIS/COFINS: Define a modalidade de apuração do crédito, podendo ser Aquisição ou Depreciação/Amortização. Quando selecionada a opção Aquisição, é obrigatório informar a base de cálculo referente à aquisição e o número de parcelas destinadas à apropriação do crédito.
- Identificação do Bem Incorporado: Classifica o bem incorporado ao ativo imobilizado, de acordo com as opções disponíveis:
- Edificações e benfeitorias em imóveis próprios;
- Edificações e benfeitorias em imóveis de terceiros;
- Instalações;
- Máquinas;
- Equipamentos;
- Veículos.
- Identificador da Utilização do Bem: Indica a finalidade ou o uso a que o bem se destina.
- Identificador de Origem do Bem: Especifica a procedência do bem incorporado ao ativo imobilizado, conforme as opções:
- Aquisição no mercado interno;
- Aquisição no mercado externo (importação).
- Valor da Aquisição a Excluir da Base: Informa a parcela do valor do encargo de depreciação ou amortização que deve ser desconsiderada na base de cálculo do crédito.
- CST de PIS/COFINS: Código da Situação Tributária aplicável, conforme tabela oficial da Receita Federal.
- Alíquota de PIS: Percentual da contribuição para o PIS.
- Alíquota de COFINS: Percentual da contribuição para a COFINS.
- Configuração do Tipo de Crédito: Define a forma de apuração do crédito referente ao PIS e à COFINS.
- Natureza do Crédito: Especifica a natureza do crédito utilizada, conforme a tabela oficial da Receita Federal.
[conteúdo visual omitido — ver página/tarefa original]
2.1.4.5 Aba 'CIAP'
Nesta aba são registradas as informações necessárias para a apropriação mensal do CIAP (Controle de Crédito de ICMS do Ativo Permanente). Abaixo, será mostrado a apuração do CIAP mensalmente, demonstrando o valor apropriado e o crédito estornado.
- Valor Crédito ICMS: Informe o valor do crédito de ICMS quando houver direito à sua utilização.
- Valor Crédito ICMS ST: Informe o valor do crédito de ICMS Substituição Tributária (ST) quando aplicável.
- Valor Crédito Difal: Informe o valor do crédito de Diferença de Alíquota (Difal) quando houver direito à apropriação.
- Valor Apropriação Mensal: Indique o valor que será apropriado e contabilizado mensalmente.
[conteúdo visual omitido — ver página/tarefa original]
2.1.5 Seção 'Adição/Avaliação Positiva'
Avaliação positiva de bem patrimonial é o resultado de vistoria e conciliação patrimonial que atesta que o ativo está corretamente identificado e localizado, encontra-se em condições normais de operação, está em conformidade documental e regulatória, e não apresenta indícios de perda de valor (valor recuperável ≥ valor contábil), com vida útil remanescente coerente — não exigindo baixa, ajuste de valor ou manutenção corretiva imediata.
Ao clicar para adicionar, será aberta uma modal com alguns campos para preenchimento:
[conteúdo visual omitido — ver página/tarefa original]
- Data: Informe a data em que foi realizada a avaliação ou o ajuste do bem patrimonial.
- Vida útil: Indique a quantidade de meses restantes para a realização da depreciação do bem.
- Valor residual: Campo calculado automaticamente pelo sistema, resultante da diferença entre o Valor total de aquisição e a depreciação acumulada até a data da avaliação.
- Valor do acréscimo: Informe o valor monetário referente à avaliação ou ao ajuste realizado no bem.
- Novo valor residual: Calculado automaticamente pelo sistema, somando o Valor residual atual ao Valor do acréscimo informado.
2.1.6 Seção 'Baixa/Avaliação Negativa'
A avaliação negativa é o parecer de que um bem está com problema sério ou fora do padrão — por exemplo, não foi encontrado, não funciona, oferece risco, está sem documentação adequada ou perdeu valor além do razoável. Diante disso, a empresa decide entre corrigir (manutenção/ajuste) ou dar baixa.
A baixa é o encerramento do ciclo do bem: ele sai definitivamente do patrimônio da empresa porque foi vendido, descartado/sucateado, perdido, roubado, obsoleto ou substituído. Ao dar baixa, paramos a depreciação e registramos, com os documentos de apoio, se houve ganho ou perda nessa saída.
[conteúdo visual omitido — ver página/tarefa original]
- Tipo: Selecione o que está registrando:
- Avaliação negativa: o bem apresenta problema relevante (não localizado, inoperante, risco, pendência documental ou perda de valor) e permanece no patrimônio até decisão.
- Baixa: o bem sai definitivamente do patrimônio (venda, sucateamento, sinistro, roubo/extravio, obsolescência ou substituição).
- Data: Informe a data do evento (data da vistoria no caso de Avaliação negativa ou data efetiva da Baixa). Essa data será usada nos cálculos e, quando aplicável, para encerrar a depreciação.
- Vida útil: Preenchido automaticamente a partir do cadastro do bem, indicando a vida útil remanescente na Data informada.
- Motivo: Escolha o motivo conforme o Tipo selecionado:
- Venda;
- Transferência;
- Avaliação Negativa;
- Devolução;
- Perda;
- Roubo/Furto;
- Outros.
- Valor: Informe o valor monetário do evento:
- Avaliação negativa: preencha somente se houver ajuste de valor (impairment).
- Baixa: valor de realização (ex.: venda). Em sucateamento/perda total, use R$ 0,00.
Quando houver ajuste, o sistema recalcula o valor residual conforme as regras do módulo.
2.1.7 Seção 'Manutenção de Bem'
Registro informativo das manutenções realizadas no bem. O preenchimento não altera o valor residual, o custo ou a depreciação — serve apenas para compor o histórico do patrimônio.
Como lançar
- Clique em Adicionar para abrir a modal.
- Informe os campos:
- Serviço: Lista os serviços cadastrados disponíveis para vinculação à manutenção, buscando exclusivamente itens do tipo “09 – Serviço” no caminho Filt → Cadastros → Itens → Item. O preenchimento do serviço é obrigatório apenas quando nenhum produto for informado; caso serviço e produto sejam informados simultaneamente, o serviço terá finalidade apenas de registro, sendo priorizada a validação pelo serviço.
- Produto: Lista os produtos cadastrados disponíveis para vinculação à manutenção, considerando como Produto todos os itens que não sejam do tipo “09 – Serviço”, buscados no caminho Filt → Cadastros → Itens → Item. O campo é obrigatório apenas quando nenhum serviço for selecionado no campo Serviço do requisito anterior. Quando apenas o produto for informado, a validação da manutenção será realizada exclusivamente com base no produto específico informado.
- Quantidade: Define a quantidade necessária para a manutenção, sendo de preenchimento obrigatório quando um produto for informado. O campo aceita valores decimais (por exemplo, 4,5 litros) e recomenda-se que a quantidade seja informada com base no manual do bem, como no caso em que o fabricante indica a capacidade de 3 litros de óleo para o motor. Essa definição prévia facilita o processo de manutenção, evitando a necessidade de consultas constantes aos manuais.
- Intervalo (Contador): Define as horas de uso para a próxima manutenção, devendo ser informado como valor inteiro (por exemplo, 400h). Esse campo estabelece o ciclo de manutenção do bem e é aplicável a máquinas e veículos que possuem contador de horas de uso.
- Alerta (Contador): Define a antecipação para o alerta de manutenção em horas, devendo ser informada como valor inteiro (por exemplo, 250h) e sempre inferior ao intervalo definido. Esse campo permite o planejamento prévio da equipe de manutenção, possibilitando ações antes do vencimento do ciclo.
- Tipo de tempo: Define a unidade temporal utilizada para a manutenção, disponibilizando as opções Dias, Meses ou Anos. Esse campo é destinado a bens como equipamentos fixos e estruturas, cuja manutenção é controlada por período de tempo em vez de contador de uso.
- Intervalo de tempo: Define o intervalo de tempo entre as manutenções, devendo ser informado como valor inteiro (por exemplo, 6 meses) e estando diretamente relacionado ao tipo de tempo selecionado. Esse campo estabelece a periodicidade exata em que a manutenção deve ser realizada.
- Alerta de tempo (dias): Define a antecipação para o alerta de manutenção em dias, sendo de preenchimento obrigatório para bens imóveis e informado como valor inteiro (por exemplo, 15 dias). Esse campo permite que o alerta seja gerado com antecedência, facilitando a programação das manutenções.
- Contador da última manutenção: é permitido sua edição somente durante o cadastro inicial e bloqueando alterações após o salvamento. O valor informado manualmente deve ser validado para garantir que seja menor ou igual ao contador atual do bem, e, após o salvamento inicial, o campo deve permanecer disponível apenas para leitura.
- Atividade: deve ser somente leitura, não permitindo edição manual pelo usuário, e ser atualizado automaticamente pelo sistema com base na última manutenção preventiva registrada (tratamento em tarefa específica). Esse campo deve ser preenchido com o código da atividade de bens que originou a última manutenção preventiva do bem; Sua finalidade é permitir rápida visualização da atividade que gerou a manutenção, facilitar ajustes ou complementações quando necessário e auxiliar no controle e na rastreabilidade das manutenções preventivas, devendo ser atualizado sempre que uma nova manutenção preventiva for registrada no sistema.
- Data da última manutenção: campo somente leitura, preenchido automaticamente com base na data da última manutenção preventiva registrada e atualizado sempre que houver novo registro de manutenção do tipo preventiva.
- Data da próxima manutenção: campo somente leitura, calculado automaticamente a partir da Data da Última Manutenção, do Tipo de Tempo e do Intervalo de Tempo, sendo atualizado sempre que houver alteração nesses campos ou novo registro de manutenção.
- Contador atual do bem: campo somente leitura, que deve refletir o último valor registrado na tabela de histórico de contadores, sendo atualizado automaticamente após o registro de nova atividade ou ajuste de contador.
- Contador da próxima manutenção: campo somente leitura, calculado automaticamente pela fórmula Contador da Próxima Manutenção = Contador da Última Manutenção + Intervalo (Contador), sendo atualizado após o registro de nova manutenção preventiva ou alteração do campo Intervalo.
[conteúdo visual omitido — ver página/tarefa original]
2.1.8 Seção 'Ajuste e troca de contadores'
Registro informativo das trocas de contadores realizadas no bem. O preenchimento não altera o valor residual, o custo ou a depreciação — serve apenas para compor o histórico do patrimônio.
Para realizar o lançamento deste registro, basta clicar no botão “Adicionar“, localizado no canto direito da seção.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar no botão, você pode perceber que uma nova tela foi aberta, com algumas informações a serem preenchidas:
[conteúdo visual omitido — ver página/tarefa original]
- Tipo de Troca: campo obrigatório, sendo de seleção entre os tipos “Ajuste“ ou “Troca“. 
- Indica se será um Ajuste (quando houve erro ao registrar o contador) ou uma Troca (quando o equipamento teve o horímetro/contador físico substituído).
- Número de série: usado para identificação do novo horímetro/contador instalado. Esse campo é opcional, usado apenas quando há troca física.
- Contador atual: Mostra o valor do contador no momento do registro. É preenchido automaticamente pelo sistema e não pode ser alterado.
- Sempre que houver um ajuste ou troca, este campo é recalculado automaticamente pelo sistema, estando sempre atualizado para uma próxima alteração.
- Novo contador: Valor atualizado do contador. Esse campo deve ser informado quando faz o ajuste ou registra a troca.
- Data da troca: Data em que o ajuste/troca está sendo registrada. O sistema preenche automaticamente no formato DD/MM/AAAA, mas pode ser editado se necessário.
- Hora da troca: Hora em que a atualização está sendo registrada. Também é preenchido automaticamente no formato HH:MM:SS.
2.1.9 Seção 'Limite de contador entre atividades'
O limite de contador em um maquinário é um parâmetro que define a quantidade máxima de uso, horas de operação ou ciclos que um equipamento pode atingir antes de exigir manutenção, inspeção ou substituição de componentes. Sua importância está em prevenir falhas inesperadas, reduzir riscos de acidentes e evitar custos elevados com quebras corretivas. Ao controlar o desgaste natural das peças, o limite de contador contribui para aumentar a vida útil do maquinário, garantir a segurança operacional e manter a eficiência do equipamento, além de apoiar o planejamento de manutenções preventivas e a continuidade das operações.
Esta seção conta com apenas dois campos:
- Contador atual: mostra o valor acumulado de uso do maquinário até o momento (ex.: horas trabalhadas ou ciclos já realizados), servindo como base para acompanhar o desgaste e a evolução da operação.
- Limite de horas entre apontamentos: define o intervalo máximo permitido de uso entre um registro e outro, funcionando como um controle para evitar que o equipamento opere além do recomendado sem acompanhamento, manutenção ou validação, ajudando a prevenir falhas e garantir a segurança e a eficiência operacional.
[conteúdo visual omitido — ver página/tarefa original]
Observe que o campo “Contador atual“ está bloqueado para edição. Ele permanecerá assim, pois não é um campo editável. Este campo será sempre incrementado conforme seja rodado o horímetro, através do Registro de Atividade do tipo “Patrimônio“ ou entao se houver ajuste/troca de contador.
2.2 Nota Fiscal de compra do Imobilizado
Para verificar como realizar a escrituração correta da compra de um imobilizado no Filt, é possível acessar a documentação .
Uma vez que foi feita a escrituração da nota fiscal com um item do Ativo Imobilizado, o cadastro de um Bem é feito automaticamente no sistema com as informações principais pré-cadastradas.
2.2.1 Seção 'Bem'
A seção ‘Bem’ será exibida preenchida automaticamente e com os campos desabilitados para edição, pois as informações são vinculadas diretamente à nota fiscal. Esse comportamento garante a rastreabilidade do bem em relação ao documento fiscal de origem, assegurando integridade e confiabilidade nos registros.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Seção 'Dados Adicionais'
Nesta seção é possível registrar informações complementares para fins de controle do bem. Os dados inseridos não passam por validação automática, permitindo que sejam utilizados de forma livre conforme a necessidade operacional.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Seção 'Valores'
Nesta seção, todas as informações são carregadas automaticamente a partir da nota fiscal e não podem ser alteradas pelo usuário.
[conteúdo visual omitido — ver página/tarefa original]
2.2.4 Seção 'Contabilização'
2.2.4.1 'Geral'
Nessa sessão as alterações são mais flexíveis. Aqui o usuário pode optar por selecionar a contabilização por grupo ou bem. 
Quando selecionado 'Contabilização por' bem, será aberta uma nova aba onde é possível cadastrar as contas contábeis tal qual explicado no tópico 2.1.2 Sessão 'Contabilização'.
2.2.4.2 'Calcula Depreciação'
Ainda é possível marcar a opção 'Calcula Depreciação', onde será aberta uma nova aba e o registro da depreciação será feito automaticamente a partir da data de inclusão da nota fiscal de compra do bem.
- O lançamento contábil será gerado a partir do momento em que a depreciação for processada no sistema e o seu registro ocorrerá quando o usuário fizer a 'Contabilização de bens'. Para mais informações, acesse . 
[conteúdo visual omitido — ver página/tarefa original]
2.2.4.3 'Controla crédito PIS/COFINS'
Ao marcar a opção 'Controla crédito PIS/COFINS' uma nova aba será aberta e as informações devem ser preenchidas manualmente.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.2.4.4 'CIAP'
Por fim, a aba CIAP, serão apresentados os dados de ICMS a creditar (diretamente da nota fiscal e não editáveis) e conforme o cálculo do CIAP for sendo feito através da rotina   o sistema apresentará um grid com os valores calculados. 
[conteúdo visual omitido — ver página/tarefa original]
2.2.4.5 Demais seções
As demais sessões, Adição, Baixa e Manutenção devem ser preenchidas, quando vier ao caso, conforme já detalhado a partir do tópico 2.1.3 Sessão 'Adição/Avaliação Positiva'.
[conteúdo visual omitido — ver página/tarefa original]
Por fim, salve o registro para que o bem seja efetivamente cadastrado no sistema. A partir desse momento, ele será considerado nos cálculos de apropriação de impostos e depreciação.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2303
16/03/2023
Autor: Eduarda
2508
14/08/2025
Revisor: Raquel Trombeta
2508
16/09/2025
Revisor: Maria E. Battisti
2510
28/10/2025
Revisor: Eduardo Krause
NSA
18/12/2025
Revisor: Maria E. Battisti
