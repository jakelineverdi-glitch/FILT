---
confluence_page_id: 4987930377
confluence_versao: 20
titulo: "Movimentações Fiscais » Nota Fiscal"
status: ativa
sincronizado_em: 2026-08-06T14:06:41
---

# Movimentações Fiscais » Nota Fiscal

Objetivo
A rotina de notas fiscais tem como principal objetivo registrar formalmente as operações comerciais realizadas, sejam elas de venda de produtos ou prestação de serviços. Esse registro é obrigatório para fins de controle fiscal, permitindo que os órgãos governamentais acompanhem e fiscalizem as transações da empresa.
Além disso, a nota fiscal é fundamental para a contabilidade, pois fornece as informações necessárias para o registro de receitas, custos e despesas. Esses dados também são utilizados na geração de relatórios financeiros e no cálculo correto de impostos e tributos.
Acesso
Processos » Movimentações Fiscais » Notas fiscais
Índice
1.0 Pré-requisitos
Antes de emitir notas fiscais pelo sistema, é essencial realizar alguns cadastros e configurações iniciais. Esses ajustes garantem que os documentos fiscais sejam gerados corretamente e de acordo com as exigências legais. Para isso, é necessário preencher previamente as seguintes informações obrigatórias:
Cadastros » Pessoas » Pessoa: Permite o cadastro de clientes, fornecedores, transportadoras e colaboradores. Aqui você define informações como nome, CNPJ/CPF, endereço, telefone, e dados complementares da pessoa física ou jurídica que irá interagir com o sistema. Esse cadastro é essencial para gerar pedidos, notas fiscais e movimentações financeiras.
Cadastros » Itens » Item: Neste menu são cadastrados os produtos ou serviços comercializados. Cada item recebe um código único e pode conter dados como descrição, unidade de medida, grupo, marca, preço de venda, custo, entre outros. É fundamental para o controle de vendas, estoque e faturamento.
Cadastros » Itens » Safra: Utilizado quando há necessidade de controlar produtos por safra, como no caso de grãos. Aqui você registra os períodos de safra disponíveis para vincular aos itens durante a venda ou controle interno.
Configurações » Documentos fiscais » Modelo/Série: Permite configurar os modelos e séries das notas fiscais emitidas pela empresa, como NF-e (modelo 55) ou NFC-e (modelo 65). A série é um número que identifica diferentes sequências de numeração de notas, sem essa configuração realizada não permitirá emitir notas, gerando um erro na emissão. 
Configurações » Documentos fiscais » Certificado: Neste menu é feito o cadastro do certificado digital da empresa, utilizado para a assinatura eletrônica e transmissão de notas fiscais para a SEFAZ. O certificado deve estar válido e ser compatível com o sistema, do tipo A1.
Configurações » Documentos fiscais » Envio de E-mail: Define como o sistema enviará automaticamente as notas fiscais e boletos por e-mail aos clientes, qual e-mail deve ser utilizado como remetente desses documentos. 
Cadastros » Operações » Natureza de operação: A natureza define como será selecionada a tributação utilizada naquela movimentação, nesse cadastro também permite colocar regras de tipo de emissão ou cadastro, evitando erros dos usuários. 
Cadastros » Operações » Operação fiscal: A operação fiscal define como será selecionada a contabilização e também define o CFOP utilizado na emissão ou cadastro de documentos fiscais. 
Cadastros » Operações » Tributação: Aqui são definidos os parâmetros fiscais de cada produto ou serviço: ICMS, IPI, PIS, COFINS, entre outros tributos. Também permite personalizar a tributação conforme o estado, tipo de cliente ou regime tributário da empresa.
Configurações » Contábil » Contabilização: Esse cadastro define como será contabilizados os impostos, receita de venda, compra, estoque de mercadoria, entre outras opções dependendo da operação que será utilizada. 
Cadastros » Financeiro » Conta Bancária/Caixa: No caso de movimentações em dinheiro é necessário realizar esse cadastro para ser utilizado na contabilização do documento fiscal. 
Configurações » Financeiro » Contas para Acerto: Quando não possuir uma contabilização definida para aquela operação ou item, é através dessa configuração que irá trazer as contas do financeiro para o lançamento contábil do documento fiscal.
2.0 Seção ‘Nota fiscal’
Ao acessar a rotina de ‘Nota fiscal’, será apresentado inicialmente uma tabela com todos as notas cadastradas naquele estabelecimento. No canto superior direito haverá um botão ‘Novo’, onde ao ser acionado será aberta uma nova tela para inclusão de um novo registro.
Serão apresentados os seguintes campos para preenchimento:
- Natureza de operação: Indica o tipo de movimentação que está sendo realizada na nota fiscal. Pode representar, por exemplo, uma venda, compra, devolução, transferência de estoque, bonificação, entre outras. Essa informação é essencial para a correta tributação e escrituração fiscal. O cadastro é realizado na rotina Cadastros » Operações » Natureza de operação e vinculado a uma tributação. 
- Entrada/Saída: Define se a nota fiscal representa uma entrada de mercadorias (como uma compra ou devolução de cliente) ou uma saída de mercadorias (como uma venda, remessa ou transferência). Esse campo não pode ser alterado e é apenas informativo, nele traz o que foi definido na natureza de operação selecionada. 
- Modelo de documento: Indica o tipo de documento fiscal que está sendo utilizado. Se for um modelo eletrônico irá obrigar a informar a chave de acesso da nota fiscal, exceto se for uma nota de serviços. Caso for selecionado uma natureza de operação que o tipo de emissão é própria o campo fica desabilitado, e irá preencher com o que foi definido no cadastro da natureza. Exemplos de modelo de documento:
- NF-e (modelo 55): Nota Fiscal Eletrônica, usada para vendas de produtos.
- NFC-e (modelo 65): Nota Fiscal de Consumidor Eletrônica, usada no varejo.
- NF (modelo 01): Nota fiscal.
- Chave de acesso: é um código numérico único composto por 44 dígitos, gerado automaticamente para identificar de forma exclusiva cada documento fiscal eletrônico que será dado entrada no sistema, o campo só é habilitado para naturezas de operação do tipo de emissão de terceiros e que seja do modelo eletrônico. 
- Série: Numeração que identifica uma sequência específica de notas fiscais dentro do mesmo modelo. Deve ser cadastrada na rotina Configurações » Documentos fiscais » Modelo/Série para documentos de emissão própria, os documentos de emissão de terceiros devem ser informados manualmente ou informa automaticamente ao preencher a chave de acesso. 
- Número: É o número sequencial da nota fiscal dentro de uma série. Cada nova nota emitida recebe o próximo número disponível. Esse campo garante o controle e a rastreabilidade das notas emitidas. Para notas de emissão própria esse número é preenchido automaticamente ao transmitir a nota fiscal, para notas de emissão de terceiro deve ser informado manualmente ou o preenchimento é automático ao informar a chave de acesso. 
- Data emissão: Data em que a nota fiscal foi oficialmente emitida. Essa data deve refletir o momento em que a operação foi registrada e é usada para apuração de impostos e controle fiscal na emissão própria. Para as notas de emissão de terceiros esse campo identifica o momento que a nota foi emitida na origem, mas não valida dados fiscais, sendo a data de entrada que fará essa validação. Não permite alterar esse campo na emissão própria, é desabilitado no momento que seleciona a natureza de operação.
- Hora de emissão: Horário exato em que a nota foi emitida no sistema. Também faz parte das informações exigidas pela legislação fiscal, principalmente para operações eletrônicas. Não permite alterar esse campo na emissão própria, é desabilitado no momento que seleciona a natureza de operação.
- Data de Entrada/Saída: Data em que a mercadoria efetivamente entrou no estoque (entrada) ou saiu da empresa (saída). Pode ser diferente da data de emissão, por exemplo, se a entrega ocorrer em outro dia. Para as notas de entrada é a data que irá ocorrerá a geração das informações fiscais e contábeis. 
- Hora de Entrada/Saída: Hora em que a movimentação física da mercadoria ocorreu (entrada ou saída). Essa informação é registrada para controle logístico e conferência de prazos.
- Pessoa: Refere-se à pessoa física ou jurídica envolvida na nota fiscal, seja como cliente ou fornecedor.
- Complemento: Seleção do complemento vinculado a pessoa selecionada, os diferentes complementos podem ser devido outras incrições estaduais ou endereços. 
- Safra: Campo utilizado quando a nota envolve produtos agrícolas, permitindo indicar a safra ou período de colheita a que os itens pertencem. Esse dado é importante para rastreabilidade, controle de qualidade e exigências fiscais do setor.
- Complemento do Emitente: Este campo foi desenvolvido especialmente para atender o produtor rural pessoa física. Ele permite que produtores que possuam mais de uma inscrição estadual vinculada ao mesmo CPF escolham qual inscrição estadual será utilizada no momento da emissão da nota fiscal, garantindo maior controle e correta identificação fiscal da operação. Esse campo irá constar tanto na emissão de notas fiscais, quanto no registro de notas de entrada.
- Vendedor: caso a seleção da natureza de operação for um tipo de venda que gera o financeiro, o campo vendedor será habilitado. Para cadastrar um vendedor ele deve ter a atribuição de “Vendedor” no cadastro da pessoa e ser vinculada essa pessoa no cadastro do usuário. 
- Após o cadastro da Nota Fiscal, o botão de três pontos será habilitado com a opção “Alterar Vendedor”. Ao selecioná-la, o sistema abrirá a modal “Vendedor”, permitindo escolher um novo vendedor e atualizar o cadastro da Nota Fiscal.
- A alteração só será possível se o vendedor previamente selecionado não tiver comissão gerada ou paga.
- Se o vendedor selecionado já tiver comissão gerada ou paga, o sistema exibirá uma mensagem de alerta informando que a troca não é possível, bloqueando a função de alteração.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção ‘Item’
Para vincular itens à nota fiscal, é necessário que o item já tenha sido cadastrado na rotina Cadastros » Itens » Item. Após isso, clique em “Adicionar”, no canto superior direito da seção
[conteúdo visual omitido — ver página/tarefa original]
- Código de barras GTIN: é um identificador único para produtos comerciais, utilizado mundialmente para rastreamento e controle de mercadorias. Ele pode ter diferentes versões dependendo do número de dígitos. Se possuir leitor de código de barras instalado na máquina e o item tem no cadastro a informação do código, é possível fazer a leitura e será realizada a busca do item nos cadastros e realizar o preenchimento automático. 
- Código de barras diverso: é um código utilizado para produtos que não possuem um GTIN oficial. Se possuir leitor de código de barras instalado na máquina e o item tem no cadastro a informação do código, é possível fazer a leitura e será realizada a busca do item nos cadastros e realizar o preenchimento automático. 
- Item: a busca pode ser realizada pela descrição ou pelo código do item já cadastrado no sistema. No momento da seleção já é realizada a validação se possui tributações vinculadas, não possuindo irá retornar erro na tela e não permite continuar.  Também é realizada a validação do estoque físico e disponível, caso a operação seja uma saída de item de estoque e não possui saldo não irá permitir continuar. Sendo necessário realizar uma entrada para permitir a saída. 
- Unidade: preenchimento automático conforme o cadastro do item.
- Embalagem: caso o item possua vinculo de embalagens diferentes ao cadastro é possível selecionar qual embalagem está sendo movimentada nessa operação. 
- Unidade: preenchimento automático conforme o cadastro da embalagem vinculada ao item.
- Quantidade unitária: informe a quantidade que está sendo movimentada na operação.
- Valor unitário: Quando o item possuir preço de venda previamente cadastrado, esse valor será preenchido automaticamente pelo sistema. Caso o item não possua uma configuração de preço, o valor poderá ser informado manualmente. Mesmo havendo um preço configurado, o valor unitário permanecerá editável, permitindo ajustes conforme a necessidade da operação.
Caso o item controle lote nesse momento irá abrir uma janela para preenchimento dos lotes referente a operação.
3.1 Lotes
3.1.1 Tipo “Geral”
Operações de entrada:
- Número do lote: campo obrigatório que deve ser informado o número do lote do item.
- Tipo: campo desabilitado trazendo a informação de “Geral” ou “Semente” conforme o cadastro do item.
- Item: campo desabilitado trazendo a informação do item que está sendo movimentado. 
- Origem: selecione entre as opções se o lote é de origem de terceiros, consignado ou próprio.
- Terceiros: Indica que o lote pertence a um fornecedor externo e foi adquirido pela empresa.
- Consignado: Refere-se a um lote recebido em consignação, ou seja, a empresa possui os produtos em estoque, mas a propriedade ainda é do fornecedor até que ocorra a venda ou uso. Para movimentação desse tipo de lote é essencial que a entrada seja feita através de remessa com CFOP do tipo 'Brinde, doação ou remessa', para que a saída seja validada com o mesmo tipo de operação.
- Próprio: Significa que o lote pertence integralmente à empresa, seja por ter sido produzido internamente.
- Data fabricação: Campo obrigatório, informe a data em que o lote foi fabricado. É possível selecionar a data do dia atual ou uma data anterior.
- Data validade: Campo obrigatório, informe a data de vencimento do lote. Apenas datas do dia atual ou futuras podem ser selecionadas.
- Fabricante: Campo destinado à identificação do fabricante do item adquirido.
- Registro do fabricante: Campo utilizado para informar o número do registro da empresa nos órgãos regulamentadores.
- Número de registro:  Campo utilizado para que seja informado o campo o número de registro do produto nos órgãos regulamentadores, SEAB, Anvisa, etc.
- Número FCI’: Campo utilizado para informar o número da ficha de importação, quando a origem da mercadoria for importada.
- Garantias: Campo utilizado para informar as garantias do produto, muito utilizado para fertilizantes, onde são informados os componentes químicos utilizados na fabricação.
- Código agregado: Usado para a nota técnica da nota fiscal.
- Quantidade: Essa quantidade irá compor o saldo total do lote. 
[conteúdo visual omitido — ver página/tarefa original]
Após informar os campos necessários, basta clicar em “Salvar“, fechando a tela do lote e voltando ao item. Na tela de inserção do item, ficará um botão “Dados do Lote“ onde as informações podem ser consultadas e/ou alteradas:
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Operações de saída:
- Lote: em operações de saída selecione o lote que já deve estar cadastrado e com saldo.
- Saldo do lote: informação automática que irá trazer o saldo disponível para utilização do lote informado. 
- Quantidade: informe a quantidade desse lote que será utilizada nessa operação.
É possível selecionar mais de um lote para os itens. 
[conteúdo visual omitido — ver página/tarefa original]
Da mesma forma que nos registros de entrada, após informar o lote, será habilitado um botão “Dados do Lote“ para consulta e/ou alteração.
3.1.2 Tipo “Sementes”
Operações de entrada:
3.1.2.1 Card “Lotes”
Nessa seção, tal qual o tipo de lotes “Geral“, o sistema vai trazer os mesmos campos para cadastro do lote.
- Número do lote: campo obrigatório que deve ser informado o número do lote do item.
- Tipo: campo desabilitado trazendo a informação de “Geral” ou “Semente” conforme o cadastro do item.
- Item: campo desabilitado trazendo a informação do item que está sendo movimentado. 
- Origem: selecione entre as opções se o lote é de origem de terceiros, consignado ou próprio.
- Terceiros: Indica que o lote pertence a um fornecedor externo e foi adquirido pela empresa.
- Consignado: Refere-se a um lote recebido em consignação, ou seja, a empresa possui os produtos em estoque, mas a propriedade ainda é do fornecedor até que ocorra a venda ou uso.
- Próprio: Significa que o lote pertence integralmente à empresa, seja por ter sido produzido internamente.
- Data fabricação: Campo obrigatório, informe a data em que o lote foi fabricado. É possível selecionar a data do dia atual ou uma data anterior.
- Data validade: Campo obrigatório, informe a data de vencimento do lote. Apenas datas do dia atual ou futuras podem ser selecionadas.
- Fabricante: Campo destinado à identificação do fabricante do item adquirido.
- Registro do fabricante: Campo utilizado para informar o número do registro da empresa nos órgãos regulamentadores.
- Número de registro:  Campo utilizado para que seja informado o campo o número de registro do produto nos órgãos regulamentadores, SEAB, Anvisa, etc.
- Número FCI: Campo utilizado para informar o número da ficha de importação, quando a origem da mercadoria for importada.
- Garantias: Campo utilizado para informar as garantias do produto, muito utilizado para fertilizantes, onde são informados os componentes químicos utilizados na fabricação.
- Código agregado: Usado para a nota técnica da nota fiscal.
- Quantidade: Essa quantidade irá compor o saldo total do lote. 
3.1.2.2 Card “Sementes”
- Categoria: Selecione a categoria correspondente à semente, podendo ser ‘Básica', ‘Genética’, ‘C1’, ‘C2’, ‘S1’ ou 'S2’.
- Cultivar: É o que o produtor escolhe plantar, com base nas condições da sua lavoura e nos objetivos da produção. Para preencher esse campo, é necessário selecionar uma das opções pré-cadastradas no sistema na rotina Cadastros » Itens » Cultivar.
- Safra: Da mesma maneira, deve ser selecionada uma Safra já cadastrada no sistema. Seu registro pode ser efetuado na rotina: Cadastros » Itens » Safra.
- Espécie: Campo de caráter obrigatório, é onde será informada a espécie da semente adquirida.
- Renasem: Qualquer pessoa física ou jurídica que trabalhe com sementes e mudas de forma comercial precisa estar registrada no Renasem para estar regularizada junto ao MAPA. Por essa condição esse campo se torna obrigatório.
- Peso por Embalagem (KG): Normalmente em sacas, deve ser informado o peso da embalagem do item.
- Tipo Laudo: Também obrigatório, aqui o usuário deverá escolher entre as opções: ‘Atestado', ‘Certificado’ ou 'Termo Conformidade’.
- Número Laudo: De acordo com o 'Tipo de Laudo', informar o número do mesmo.
- Data Laudo: Informar a data de emissão do Laudo.
- Número Boletim de Análise:   O Boletim de Análise de Sementes é como o RG de um lote de sementes, traz informações técnicas e obrigatórias sobre a qualidade do lote de sementes, como ‘% de Pureza’ e '% de Germinação'. Apesar de não ser um campo obrigatório, seu preenchimento garante veracidade aos dois campos abaixo.
- % de Pureza: Informar a porcentagem de Pureza da semente informado através do Boletim de Análise.
- % de Germinação: Informar a porcentagem de Germinação da semente informado através do Boletim de Análise.
[conteúdo visual omitido — ver página/tarefa original]
Operações de saída:
- Lote: em operações de saída selecione o lote que já deve estar cadastrado e com saldo.
- Saldo do lote: informação automática que irá trazer o saldo disponível para utilização do lote informado. 
- Quantidade: informe a quantidade desse lote que será utilizada nessa operação.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.2 Defensivos
Quando o item for Defensivo agrícola e a venda está sendo feita a partir de um pedido de venda, será necessário o preenchimento do campo:
- Equipamento de Aplicação: Campo utilizado para indicar o equipamento de aplicação utilizado no processo agrícola, como pulverizadores, atomizadores, entre outros. É importante selecionar corretamente o equipamento para garantir a eficácia e segurança na aplicação de produtos agrícolas.
- Busca de Receituário Padrão: Campo utilizado para realizar a pesquisa de um receituário padrão com base na cultura ou diagnóstico. Permite encontrar recomendações específicas para o cultivo ou tratamento conforme a cultura agrícola, ou diagnóstico fitossanitário.
Após isso basta clicar em Confirmar, que o sistema redirecionará para o faturamento do pedido e emissão de nota fiscal. 
[conteúdo visual omitido — ver página/tarefa original]
3.3 Editando o Item
Após a inserção de um item em uma nota fiscal, o sistema permite a edição das informações previamente registradas no item, tais como a quantidade, o valor unitário e demais atributos comerciais. Além disso, é possível incluir dados adicionais relacionados a despesas acessórias, que impactam diretamente no valor total da nota fiscal. Tais despesas podem incluir, entre outras:
- Seguro: Indicar o valor correspondente ao custo do seguro incidente sobre a mercadoria na operação;
- Frete: Informar o valor do frete da mercadoria quando este estiver incorporado ao valor total da nota fiscal.
- Despesas Acessórias: Registrar os valores referentes a outras despesas acessórias vinculadas à operação fiscal, excetuando-se frete e seguro.
[conteúdo visual omitido — ver página/tarefa original]
- Frete Gerencial: Ao expandir o botão “Custos”, será exibido o campo Frete Gerencial. Esse campo permite que o usuário acrescente um valor ao custo da mercadoria sem impactar o financeiro e/ou gerar lançamento contábil. O valor informado será considerado no custo do item somente se a variável “Frete Gerencial” estiver incluída na fórmula de cálculo do custo de aquisição do item.
- Custos Adicionais: Essa funcionalidade possibilita agregar custos que não possuem correlação direta com os custos financeiros ou contábeis da nota, como por exemplo embalagens, facilitando o controle e a gestão desses valores adicionais de forma segregada.
- Uma vez inserido na fórmula de custo de aquisição ele irá compor o custo sem alterar o financeiro nem contábil. 
Esses dois campos são individuais por item, não sendo possível ratear entre todos os itens da nota.
[conteúdo visual omitido — ver página/tarefa original]
Ao acessar a aba ICMS, quando utilizada tributação que exige o preenchimento de código de benefício fiscal, o sistema imprimirá a descrição do código no rodapé da nota fiscal já emitida.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
4.0 Seção ‘Frete’
- Tipo de Frete: Campo destinado à identificação da modalidade de frete adotada na operação de transporte da mercadoria, conforme definido pelo emissor da nota fiscal. As opções indicam a responsabilidade pelo pagamento do frete e podem incluir, entre outras:
- CIF (Cost, Insurance and Freight): Frete por conta do remetente/vendedor; o custo do transporte e do seguro está incluso no valor da mercadoria.
- FOB (Free on Board): Frete por conta do destinatário/comprador; a responsabilidade e os custos do transporte passam a ser do adquirente a partir da origem da mercadoria.
- Terceiros: Quando o transporte é contratado por terceiros que não sejam o remetente ou o destinatário.
- Sem frete: Indica operações onde não há contratação de serviço de transporte vinculado à nota fiscal.
- Endereço de Entrega: Será preenchido automaticamente conforme o cadastro da pessoa vinculada à emissão da nota fiscal.
- Tipo Rateio de Frete Gerencial: 
- Valor: Distribui o frete de forma proporcional ao valor total de cada item da nota. Esse cálculo é feito através da fórmula ‘Custo Médio’, já cadastrada por padrão no sistema, onde o cálculo se dá:  Valor do Frete Rateado = (Valor Total do Item / Soma dos Valores de Todos os Itens) × Valor Total do Frete. Para simular o cálculo, é necessário desconsiderar dos totais, os impostos e demais despesas acessórias.
- Quantidade: Distribui o frete de forma proporcional à quantidade de unidades de cada item da nota. O cálculo é mais “direto“, não sendo necessário descontar impostos e despesas acessórias nesse caso: Valor do Frete Rateado = (Quantidade do Item / Soma das Quantidades de Todos os Itens) × Valor Total do Frete.
- Frete Gerencial: O valor informado neste campo não compõe os totais fiscais da Nota Fiscal eletrônica (NF-e), ou seja, não impacta nos campos de valor total do documento. Contudo, ele é considerado internamente pelo sistema para fins de formação do custo de aquisição, sendo proporcionalmente agregado ao custo unitário dos itens vinculados à operação. Essa informação é utilizada exclusivamente para controles gerenciais e de formação de preço, sem reflexo tributário direto (impacta somente em notas fiscais de entrada).
- Transportadora: Nome ou identificação da empresa responsável pelo transporte das mercadorias. O cadastro da transportadora deve ser feito através da rotina Cadastros » Pessoas » Pessoa.
- Código ANTT: Deve ser preenchido na nota fiscal para identificar a transportadora responsável pelo transporte da mercadoria, quando se trata de transporte rodoviário de cargas realizado por terceiros.
- Placa Veículo: Placa de identificação do veículo utilizado para o transporte das mercadorias.
- UF Veículo: Unidade Federativa (estado) em que o veículo utilizado para o transporte está registrado.
- Quantidade Volume: Quantidade total de volumes ou embalagens utilizados para acomodar as mercadorias (conforme a nota fiscal).
- Espécie Volume: Descrição do tipo ou natureza dos volumes utilizados para acomodar as mercadorias, como caixa, pallet, tambor, etc.
- Marca Volume: Marca ou identificação visual atribuída a cada volume, ou embalagem para facilitar a identificação e organização durante o transporte.
- Numeração Volume: Número de identificação atribuído a cada volume ou embalagem para facilitar o controle e rastreamento durante o transporte.
- Peso Líquido Volume: Peso das mercadorias contidas no volume, excluindo o peso da embalagem.
- Peso Bruto Volume: Peso total do volume, incluindo o peso das mercadorias e da embalagem.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Seção ‘Acerto Financeiro’
Ao acionar a função "Adicionar" no card "Acerto Financeiro", o usuário deverá definir o método de acerto a ser aplicado. As opções serão de acordo com a 'Natureza de Operação', podendo optar entre:
5.0.1 - Dinheiro
 Quando selecionada essa opção, o usuário poderá selecionar entre Conta Bancária, Caixa ou ambas.
- - Valor: Informar o valor a ser baixado no portador informado;
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Preenchido automaticamente com detalhes do lançamento.
- Complemento: Não é um campo obrigatório. Ele permite a inclusão de informações adicionais sobre o lançamento.
[conteúdo visual omitido — ver página/tarefa original]
5.0.2 - Duplicata 
Duplicata, nada mais é que um título de crédito emitido pelo credor (fornecedor ou prestador de serviços) como comprovação de uma venda a prazo de bens ou serviços. Ao selecionar essa modalidade de acerto, o pagamento será processado a prazo, possibilitando a emissão de duplicatas ou boletos em parcelas, conforme as condições previamente estabelecidas na negociação.
- - Valor: Informe o valor a ser baixado no portador selecionado.
- Conta Contábil: Defina a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
- Conta Bancária/Caixa: Selecione o portador desejado. Por padrão, o sistema considera o primeiro registro cadastrado.
- Situação: Campo obrigatório onde o usuário define como o crédito será tratado, podendo incluir a emissão de boletos, cheques ou a renegociação da parcela.
- Vencimento: Escolha entre:
- "Conforme Parcelamento", utilizando formas de parcelamento pré-cadastradas.
- "Personalizado", onde o usuário define manualmente a data de vencimento e a quantidade de parcelas.
- Forma Parcelamento: As opções disponíveis devem estar previamente cadastradas no caminho: Cadastros » Financeiro » Forma Parcelamento.
- Histórico Fixo: Preenchido automaticamente com detalhes do lançamento.
- Histórico Complementar: Não é um campo obrigatório. Ele permite a inclusão de informações adicionais sobre o lançamento.
Após preencher pelo menos os campos obrigatórios, clique em “Gerar”. Com as parcelas do acerto financeiro da duplicata geradas, o sistema permite editar a conta financeira individualmente para cada parcela.
É possível selecionar tanto Conta Bancária quanto Caixa, de forma independente entre as parcelas, garantindo que cada parcela seja direcionada corretamente conforme a necessidade da operação (gerando boleto ou apenas a duplicata, conforme a configuração da conta bancária).
Estando todas as informações corretas, finalize o processo clicando em “Salvar” e, em seguida, em “Concluir”.
[conteúdo visual omitido — ver página/tarefa original]
5.0.3 - Cartão
A opção de pagamento via cartão deve ser utilizada exclusivamente para o recebimento de valores. Não é permitido o uso dessa forma de pagamento para outras finalidades.
- - Operação: Selecione se a operação é Débito ou Crédito.
- Valor: Informe o valor a ser baixado na modalidade selecionada.
- Número de parcelas: Esse campo só é habilitado quando a modalidade “Crédito” for selecionada.
- Operadora: Selecione a Operadora do cartão. As opções já vem cadastradas automaticamente no sistema.
- Bandeira: Selecione a Bandeira. Da mesma forma que a Operadora, as opções de Bandeira já vem cadastradas automaticamente no sistema.
- NSU: Número Sequencial Único é um identificador numérico gerado pelas operadoras de cartões, bancos ou sistemas de pagamento para rastrear e diferenciar transações financeiras. Ele é informado na filipeta do cartão.
- Código Autorização: Deve ser informado o código de autorização da transação, também é localizado na filipeta do cartão.
- Conta Contábil: Defina a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
[conteúdo visual omitido — ver página/tarefa original]
5.0.5 - PIX
É um meio de pagamento rápido, seguro, acessível e de baixo custo, permitindo a transferência de recursos em tempo real, a qualquer dia e hora, para facilitar transações entre pessoas, empresas e governo, promovendo inclusão financeira e modernização do sistema de pagamentos no Brasil.
- - Valor: Informar o valor a ser baixado no portador informado;
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Preenchido automaticamente com detalhes do lançamento.
[conteúdo visual omitido — ver página/tarefa original]
5.0.6 - Cheque 
Quando selecionado Cheque como forma de acerto, o usuário selecionará um cheque que já foi incluído anteriormente no sistema via recebimento e desde que não tenha sido compensado, ou é possível cadastrar um Novo diretamente por essa rotina, preenchendo os seguintes campos obrigatórios:
- - Cheque de Terceiros: Quando marcado esse checkbox, o sistema habilitará o campo Pessoa, para que o usuário selecione os dados conforme o cheque emitido por terceiro. Os campos “Terceiro” e “CPF/CNPJ“ serão habilitados para preenchimento.
- Banco: selecione a instituição financeira do cheque.
- Agência: Número da agência da conta do Banco.
- Conta:  Número da Conta da conta do Banco.
- Número do Cheque: Número sequencial do cheque emitido.
- Data de Emissão: Deve ser informada a data de emissão do cheque.
- Pessoa: Se o cheque for próprio, o campo Pessoa será preenchido automaticamente com o cadastro da Pessoa vinculado à conta bancária.
- Complemento: Selecione o complemento do cadastro da pessoa desejado. Caso haja somente um cadastro de complemento, ele será preenchido automaticamente.
- Manter Dados: Quando marcado esse checkbox, caso haja mais de um cheque para realizar o acerto, o sistema manterá alguns dados pré-preenchidos para facilitar o preenchimento dos cheques na sequencia.
- Valor Cheque: Informe o valor a ser baixado nesse cheque.
- Conta Bancária/Caixa: Selecione o portador desejado. Por padrão, o sistema considera o primeiro registro cadastrado.
- Conta Contábil: Defina a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
5.0.7 - Adiantamento
Caso a pessoa possua adiantamentos registrados no sistema na filial logada ou em outras filiais da empresa, o sistema permitirá selecionar para utilizar como meio de pagamento da nota fiscal. É necessário ter acesso as filiais onde o adiantamento foi registrado para que ele seja listado.
- Adiantamentos de fornecedores: podem ser utilizados para quitar notas de entrada;
- Adiantamentos de clientes: utilizados para quitar notas fiscais de saída.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
5.0.8 - Crédito devolução
Da mesma forma que o adiantamento, caso a pessoa possua algum registro de crédito devolução na filial logada ou em outras filiais da empresa, o sistema permitirá selecionar para utilizar como meio de pagamento da nota fiscal. É necessário ter acesso as filiais onde o crédito foi originado para que ele seja listado.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
6.0 Seção ‘Dados Adicionais’
- Informação Complementar: Campo destinado ao registro de informações adicionais pertinentes à operação fiscal, que não constam nos campos padrão da nota fiscal eletrônica, mas que são relevantes para a interpretação da transação, como dados logísticos, tributários ou contratuais. Elas podem ser cadastradas através da rotina Cadastros » Fiscal » Informação Complementar.
- Observação Complementar: Utilizado para a inclusão de anotações ou comentários auxiliares relacionados à nota fiscal ou aos seus itens. Essas observações podem conter esclarecimentos operacionais, instruções específicas ao destinatário ou referências a documentos correlatos. também deve ser cadastrada através da rotina Cadastros » Fiscal » Observação Complementar.
- Informação Complementar: Campo específico da nota fiscal destinado ao detalhamento de dados adicionais de natureza fiscal, legal ou comercial, que devem ser apresentados no campo "Informações Complementares" da DANFE (Documento Auxiliar da Nota Fiscal Eletrônica). Pode incluir, por exemplo, citações de legislações, justificativas de isenções tributárias ou dados exigidos por regimes especiais de tributação. O mais comum sendo o detalhamento dos impostos da operação conforme alíquota IBPT.
- Informação Complementar da Nota: Pode ser preenchido com alguma informação extra, tal como detalhes da entrega.
[conteúdo visual omitido — ver página/tarefa original]
7.0 Opções do menu na rotina de Nota Fiscal 
7.1 Notas fiscais de Entrada
Ao clicar no menu '3 pontos' de um registro de nota fiscal de entrada, uma gama de opções é apresentada ao usuário:
- Acerto Financeiro: O sistema abrirá a tela do acerto financeiro da nota fiscal, permitindo alterá-lo, se necessário.
- Resumo da Nota: Será apresentado um card com as informações mais relevantes do registro, tais como CFOP, quantidade, valor unitário e valor total.
- Lançamento Contábil Gerado: Desde que configuradas as contas de acordo com a operação fiscal, ao clicar nessa opção, o usuário será redirecionado à tela do lançamento contábil. Evidenciando débito e crédito da movimentação de estoque e impostos.
- Cadastro de Doc. de Arrecadação e GNRE: Quando necessário, o Cadastro de Documentos de Arrecadação e GNRE (Guia de Recolhimento de Tributos Estaduais) serve para registrar guias utilizados pelo contribuinte para posteriormente gerir os pagamento dos tributos devidos ao estado. 
- Imprimir Recibo: Ao clicar nessa opção será impresso recibo da operação fiscal.
- Excluir: Ao selecionar esta opção, é necessário ter atenção redobrada, pois notas fiscais de entrada, desde que não resultem em ajuste negativo no estoque, permitirão a exclusão do documento.
- Auditoria: Nessa opção será exibida uma modal, onde o sistema relacionará todas as alterações realizadas no registro.
[conteúdo visual omitido — ver página/tarefa original]
7.1.1 Confirmação de Operação
A fim de agilizar o trabalho do analista fiscal, o Filt agora automatiza o envio do evento de Manifestação do Destinatário diretamente no fluxo de lançamento de notas fiscais de entrada. Ao concluir o registro de uma NF-e de entrada (seja manualmente ou via importação de XML) e, em seguida, salvar e fechar a janela de impressão do recibo, o sistema exibirá uma janela de confirmação perguntando se o usuário deseja "confirmar a operação".
Ao clicar em Confirmar, o Filt transmite automaticamente à SEFAZ (Secretaria da Fazenda) o evento de Confirmação da Operação, um dos quatro eventos possíveis de Manifestação do Destinatário previstos na legislação do NF-e (os demais sendo Ciência da Operação, Desconhecimento da Operação e Operação não Realizada).
7.1.1.1 Efeitos da confirmação
- Uma vez registrado o evento de Confirmação da Operação, o emitente da nota fica impedido de solicitar o cancelamento da NF-e junto à SEFAZ, o que reduz o risco de cancelamentos indevidos ou extemporâneos por parte do fornecedor.
- O evento fica vinculado à chave de acesso da NF-e e pode ser consultado a qualquer momento na tela de Manifestação do Destinatário do Filt ou diretamente no portal da SEFAZ/Receita.
- A confirmação contribui para a regularidade fiscal do destinatário, servindo como evidência de que a operação foi reconhecida e formalmente aceita.
7.1.1.2 Importante
- A Manifestação do Destinatário possui prazo legal para registro (em geral, até 90 dias da autorização da NF-e, conforme Ajuste SINIEF nº 14/2026). Recomenda-se não postergar a confirmação para evitar inconsistências no prazo.
- Caso a operação não corresponda ao recebimento efetivo da mercadoria (nota emitida indevidamente, divergência de itens, operação cancelada, etc.), o usuário não deve confirmar a operação nesta tela - o cenário correto é utilizar os eventos de Desconhecimento ou Operação não Realizada, disponíveis em Processos > Movimentação Fiscal > Manifestação do Destinatário.
- A ausência de manifestação não impede o lançamento contábil/fiscal da nota no Filt, mas pode gerar inconsistências de conformidade perante o Fisco caso o destinatário nunca se manifeste dentro do prazo.
[conteúdo visual omitido — ver página/tarefa original]
Caso o usuário não queria registrar o evento de confirmação, basta clicar em 'Fechar', que nenhum evento será enviado.
7.2 Notas fiscais de Saída
- Acerto Financeiro: O sistema abrirá a tela do acerto financeiro da nota fiscal, permitindo alterá-lo, se necessário.
- Resumo da Nota: Será apresentado um card com as informações mais relevantes do registro, tais como CFOP, quantidade, valor unitário e valor total.
- Pré-visualizar: Esta opção estará disponível enquanto a nota fiscal ainda não tiver sido emitida. Ao utilizá-la, será gerada uma pré-visualização do documento fiscal, permitindo conferir as informações e verificar como a nota ficará antes da emissão definitiva.
- [conteúdo visual omitido — ver página/tarefa original]
- Lançamento Contábil Gerado: Desde que configuradas as contas de acordo com a operação fiscal, ao clicar nessa opção, o usuário será redirecionado à tela do lançamento contábil. Evidenciando débito e crédito da movimentação de estoque e impostos.
- Cadastro de Doc. de Arrecadação e GNRE: Quando necessário, o Cadastro de Documentos de Arrecadação e GNRE (Guia de Recolhimento de Tributos Estaduais) serve para registrar guias utilizados pelo contribuinte para posteriormente gerir os pagamento dos tributos devidos ao estado. 
- Imprimir Recibo: Ao clicar nessa opção será impresso recibo da operação fiscal.
- Cupom Fiscal: Quando se tratar de uma NFC-e, modelo de documento fiscal 65, nessa opção, será possível reimprimir o cupom.
- Imprimir DANFE: O documento fiscal será gerado e exibido no formato A4, pronto para impressão.
- Enviar DANFE Por E-mail:  O documento será enviado no formato PDF para o e-mail vinculado ao cadastro da pessoa para quem foi realizada a emissão da NF-e.
- Impressão Ficha de Emergência:  A Ficha de Emergência será gerada e exibida no formato A4, pronta para impressão, contendo as informações necessárias para situações de emergência no manuseio de defensivos agrícolas. Ela pode ser emitida tanto pela rotina de pedido de venda quanto pela rotina de nota fiscal do sistema. Para que o documento seja exibido corretamente, é necessário que o item seja classificado como defensivo; caso contrário, a ficha não será gerada.
- Protocolo: Será exibido uma modal referente a transmissão do documento fiscal, contendo informações como Status e Protocolo de Autorização.
- Inutilizar Documento: Através dessa opção, é possível realizar a inutilização apenas para documentos que ainda não foram autorizados, ou seja, que estejam com status "Rejeitado" ou "Não Gerado". As instruções de como proceder nesse caso, podem ser consultadas no tópico  7.2.1 Inutilização de Documentos de Saída.
- Recontabilizar NF-e: Caso o lançamento contábil da nota fiscal seja excluído ou a contabilização da operação seja alterada, esta opção permite reprocessar e rentabilizar o lançamento novamente. Acertando os saldos contábeis.
- Exportar XML:  É possível exportar o XML das notas fiscais. Será feito o download do arquivo na máquina do usuário permitindo a conferência dos dados ou o envio do mesmo para os clientes.
- Auditoria: Nessa opção será exibida uma modal, onde o sistema relacionará todas as alterações realizadas no registro.
[conteúdo visual omitido — ver página/tarefa original]
7.2.1 Inutilização de Documentos
Em casos em que uma NF-e ou NFC-e apresente o status "Rejeitado" ou "Não Gerado" na listagem de notas fiscais, o sistema permite realizar a inutilização desses documentos diretamente pela própria interface da nota fiscal.
Para acessar a funcionalidade, abra a nota fiscal desejada e, no menu de ações (ícone de três pontos), selecione a opção "Inutilizar Documento". Ao selecionar essa opção, será exibida uma janela modal solicitando a justificativa para a inutilização. Após preencher o campo de justificativa, clique em "Salvar" para que o evento seja transmitido à Sefaz e a inutilização seja registrada conforme os critérios estabelecidos pelo fisco.
Importante: a funcionalidade segue as validações legais aplicáveis, permitindo a inutilização apenas para documentos que ainda não foram autorizados, ou seja, que estejam com status "Rejeitado" ou "Não Gerado".
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após a inutilização do documento fiscal, é possível consultar as informações do evento por meio do menu de ações da nota fiscal. Para isso, acesse o documento e, no ícone de três pontos, selecione a opção "Protocolo". Será exibida uma janela contendo os dados relacionados ao documento, incluindo o Status, o Protocolo de Autorização, a Data e Hora da autorização e a Justificativa da Inutilização registrada no momento do envio do evento.
[conteúdo visual omitido — ver página/tarefa original]
8.0 Notas Fiscais Específicas
8.1 Devolução de Compra ou Venda
Este processo envolve a configuração correta da Natureza de Operação e o preenchimento de dados relacionados à nota original.
Passo 1: Selecionar a Natureza de Operação correspondente
Para realizar uma nota fiscal de devolução de compra, é essencial que a Natureza de Operação escolhida na nota fiscal esteja configurada corretamente para refletir a operação desejada. Alguns exemplos de tipos de operação são:
- DC: Devolução de Compra - Saída
- DV: Devolução de Venda - Entrada
Além disso, é necessário que a ‘Finalidade da NF-e’ na Natureza de Operação esteja configurada como ‘Devolução de mercadoria’.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Passo 2: Referenciar o Documento de Origem
Toda Nota Fiscal de Devolução deve fazer referência ao documento que originou a devolução, como a nota fiscal original de compra ou venda. No cadastro da Natureza de Operação, é possível configurar se a nota fiscal permitirá ou exigirá o referenciamento de uma ou mais notas fiscais. É fundamental ressaltar que as devoluções devem obrigatoriamente referenciar outro documento fiscal, não apenas por exigência do fisco, mas também para o controle adequado das operações realizadas.
Passo 3: Preenchimento do Campo Natureza de Operação
Ao preencher o campo Natureza de Operação com uma natureza que atende aos requisitos de uma Nota Fiscal de Devolução, um modal chamado Documentos Referenciados será exibido. Nele, você deve preencher as seguintes informações:
- Pessoa: Indique a pessoa a quem a nota de devolução se refere.
- Data Inicial e Data Final: Informe o período que abrange o documento referenciado.
- Natureza de Operação Referenciada: Especifique a natureza de operação do documento referenciado. Por exemplo, ao realizar uma Devolução de Compra, você deve referenciar uma nota fiscal cuja natureza de operação seja Compra de Mercadoria.
[conteúdo visual omitido — ver página/tarefa original]
Passo 4: Seleção e Preenchimento das Notas Fiscais Referenciadas
Após pesquisar e filtrar as informações do documento referenciado, selecione as notas fiscais que serão incluídas nesta devolução.
[conteúdo visual omitido — ver página/tarefa original]
Passo 5: Preenchimento dos Itens e Quantidades
Por fim, preencha os itens e as respectivas quantidades que serão devolvidos. Após isso, basta clicar em finalizar. Você será redirecionado para a tela da nota fiscal, onde deverá selecionar o frete e o acerto financeiro (se necessário) e aí é só salvar a nota fiscal.
[conteúdo visual omitido — ver página/tarefa original]
8.2 Remessa de Compra ou Venda para entrega Futura
Este processo envolve a configuração correta da Natureza de Operação e o preenchimento de dados relacionados à nota original.
Passo 1: Selecionar a Natureza de Operação correspondente
Para realizar uma nota fiscal de ‘Compra para Recebimento Futuro’, é essencial que a Natureza de Operação escolhida na nota fiscal esteja configurada corretamente para refletir a operação desejada. Sempre que houver uma ‘Compra para Recebimento Futuro’, deverá ser referenciada a Natureza de Operação ‘Entrada Remessa de Compra Futura’ ou venda onde a ‘Venda para Entrega Futura' deverá referenciar a 'Remessa de Entrega Futura’.
- CF: Compra para Recebimento Futuro – Entrada
- RF: Remessa Compra Futura - Entrada
- EF: Venda para Entrega Futura – Saída
- RE: Remessa de Entrega Futura – Saída
Além disso, é necessário que a ‘Finalidade da NF-e’ na Natureza de Operação esteja configurada como ‘NF-e Normal’.
Passo 2: Referenciar o Documento de Origem
Toda Nota Fiscal de Remessa Futura deve referenciar o documento que originou a entrada da mercadoria, ou seja, a nota fiscal original de compra ou venda futuras. O processo é feito através do registro de notas fiscais e vai funcionar da mesma forma que uma devolução.
NF Origem
Referência NF Origem
CF: Compra para Recebimento Futuro – Entrada
RF: Remessa Compra Futura - Entrada
EF: Venda para Entrega Futura – Saída
RE: Remessa de Entrega Futura – Saída
Passo 3: Preenchimento do Campo Natureza de Operação
Ao preencher o campo Natureza de Operação com uma natureza que atende aos requisitos de uma Nota Fiscal de Remessa de Mercadoria de Entrega Futura, um modal chamado Documentos Referenciados será exibido. Nele, você deve preencher as seguintes informações:
- Pessoa: Indique a pessoa a quem a nota de devolução se refere.
- Data Inicial e Data Final: Informe o período que abrange o documento referenciado.
- Natureza de Operação Referenciada: Especifique a natureza de operação do documento referenciado. Por exemplo, ao realizar uma Devolução de Compra, você deve referenciar uma nota fiscal cuja natureza de operação seja Compra de Mercadoria.
Depois de selecionar os documentos referenciados, basta seguir o passo-a-passo conforme no exemplo da Devolução.
8.3 Notas complementares
Para emissão de nota de saída ou entrada destinada a complementar quantidade, valor ou imposto, é essencial que a natureza de operação a ser utilizada, esteja cadastrada como Complemento.
- Tipo de Operação: Deve ser selecionado entre as opções:
[conteúdo visual omitido — ver página/tarefa original]
- Tipo de Emissão: Própria;
- Modelo de Documento: Nota Fiscal Eletrônica;
- Finalidade da NF-e: NF-e complementar;
No card ‘Naturezas Referenciadas’ devem ser marcados os dois campos existentes ‘Permite referenciar documentos fiscais’ e ‘obriga referenciar um documento fiscal’.
[conteúdo visual omitido — ver página/tarefa original]
Para emissão do documento, ao informar a natureza de operação com finalidade de NF-e complementar e a pessoa, será apresentada a tela documentos referenciados, onde devem ser preenchidos:
- Item: para uma busca mais precisa, informar o item que será complementado, esta informação é opcional,
- Tipo de Complemento: selecione o tipo de complemento que deseja realizar: quantidade, valor ou imposto.
Clique em pesquisar e será direcionado aos documentos encontrados para referenciar, é possível selecionar apenas uma opção.
Clique em próximo e será apresentado as opções de itens a serem complementados, escolha qual deseja e altere os campos que deseja, conforme: 
- Se em Tipo de complemento foi selecionado quantidade poderão ser alterados quantidade, valor unitário e valor total;
- Se em Tipo de complemento foi selecionado valor poderão ser alterados valor unitário e valor total;
- E se em Tipo de complemento foi selecionado imposto poderão ser alterados base de cálculo, alíquota e valor de impostos de ICMS, PIS, Cofins e ICMS ST. 
Clicando em finalizar, será destinado à tela de nota fiscal onde deve informar o tipo de frete e acerto financeiro quando houver.  Selecione salvar e aguarde a nota ser gerada.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
8.4 Nota Fiscal de Exportação
Este processo envolve a configuração correta da Natureza de Operação e algumas informações a mais para que a emissão de uma venda para o exterior seja realizada corretamente
Passo 1: Selecionar a Natureza de Operação correspondente
Para emitir uma Nota Fiscal de Exportação, é necessário utilizar a Natureza de Operação classificada como 'Venda Destinada à Exportação'. Dentro dessa configuração, deve-se habilitar a opção 'Movimenta Exportação' por meio da marcação do checkbox correspondente. Ao ativar essa funcionalidade, um card específico será disponibilizado na nota fiscal, permitindo o preenchimento dos dados exigidos para operações de exportação.
[conteúdo visual omitido — ver página/tarefa original]
Além disso, é necessário que a ‘Finalidade da NF-e’ na Natureza de Operação esteja configurada como ‘NF-e Normal’.
Passo 2: Configuração correta da pessoa para exportação
No cadastro da pessoa, deve-se alterar o país de Brasil, para o país desejado, isso irá permitir que o campo 'Identificação' substitua o CPF/CNPJ. É obrigatório que esse campo tenha ao menos 5 caracteres para validação.
[conteúdo visual omitido — ver página/tarefa original]
Passo 3: Configuração correta da tributação para exportação
Salvo exceções, notas fiscais de exportação, são isentas de PIS e Cofins e não tem tributação de ICMS, apesar disso, é obrigatório que sejam preenchidos os dados.
Como se trata de exportação, o CFOP deverá obrigatoriamente começar com 7. 
[conteúdo visual omitido — ver página/tarefa original]
Visto que o CST é usado o 41 - Não tributado, no cadastro do item, é obrigatório que seja informado o código de beneficio fiscal condizente com exportação:
[conteúdo visual omitido — ver página/tarefa original]
Passo 4: Emissão da nota fiscal
Após concluir essas configurações, a nota fiscal poderá ser emitida normalmente. Por se tratar de uma operação de exportação, a seção 'Exportação' será automaticamente habilitado, sendo obrigatório o preenchimento dos campos sinalizados com (*). O sistema não realiza validações de consistência sobre os dados inseridos nessa seção, apenas verifica os requisitos mínimos necessários para a geração do XML do documento fiscal.
- Indicador de Documento: Selecione entre as opções o tipo de documento:
- Declaração de Exportação;
- Declaração Simplificada de Exportação;
- Declaração Única de Exportação.
- Natureza da Exportação: Informe se ela será direta ou indireta.
- Exportação Direta: Quando a própria empresa emitente da nota fiscal realiza a exportação da mercadoria ao comprador no exterior, assumindo os trâmites logísticos e aduaneiros.
- Exportação Indireta: Quando a mercadoria é vendida a um terceiro no Brasil (como uma trading ou outro exportador), que será o responsável por realizar a exportação.
- Número da Declaração: Informe o número atribuído à Declaração Única de Exportação (DU-E) ou a documentos equivalentes em regimes anteriores. Serve para identificar a operação no sistema da Receita Federal.
- Data da Declaração: Data em que a DU-E (ou documento correspondente) foi registrada no sistema. Representa o momento formal do início da exportação junto aos órgãos competentes.
- Número Registro de Exportação: Código gerado pelo antigo Registro de Exportação (RE), quando aplicável. É utilizado para vincular a exportação a processos registrados antes da DU-E.
- Data Registro de Exportação: Data de emissão do Registro de Exportação (RE), quando este for exigido. Este campo está em desuso em operações com DU-E, mas pode ser necessário em casos específicos.
- Data Averbação Declaração Exportação: Data em que a Receita Federal confirma a saída da mercadoria do território nacional. A averbação é a comprovação oficial de que a exportação foi realizada.
- Tipo Conhecimento de Frete: Indica o tipo de transporte internacional utilizado, como marítimo, aéreo, rodoviário, ferroviário ou multimodal. Baseia-se no tipo de conhecimento de transporte emitido (ex: BL, AWB, CTe).
- UF Embarque: Unidade da Federação (estado brasileiro) de onde a mercadoria foi embarcada para o exterior. Importante para fins de controle logístico e estatístico.
- País: País de destino final da mercadoria exportada. Deve ser informado de acordo com a codificação vigente (normalmente, a do BACEN ou IBGE).
- Local Exportação: Local físico (porto, aeroporto, ponto de fronteira etc.) onde ocorrerá o embarque da mercadoria para o exterior.
- Local Despacho:  Local onde foi realizado o despacho aduaneiro de exportação, ou seja, onde a mercadoria foi submetida à verificação e liberação da Receita Federal.
[conteúdo visual omitido — ver página/tarefa original]
8.5 Nota Fiscal com ICMS Desonerado
O ICMS desonerado corresponde ao valor do ICMS que, por força de legislação, deixou de ser exigido na operação de venda ou prestação de serviço. Trata-se de um benefício fiscal (como isenção, imunidade, redução de base de cálculo ou suspensão) que dispensa o recolhimento parcial ou total do imposto na operação.
Esse valor deve ser destacado na nota fiscal, juntamente com o motivo da desoneração (código do benefício fiscal ou código do motivo de desoneração, conforme a legislação vigente).
O objetivo da desoneração do ICMS é:
- Reduzir o custo tributário de determinados produtos ou operações;
- Estimular atividades econômicas específicas, determinados setores ou regiões;
- Cumprir políticas públicas (ex.: redução de carga tributária em produtos da cesta básica, transporte escolar, exportações, etc.);
- Evitar a cumulatividade do imposto em determinadas cadeias de produção.
Impacto Financeiro
O valor do ICMS desonerado pode ou não ser descontado do total financeiro da nota fiscal. Isso varia conforme:
- A legislação estadual vigente: Cada estado pode estabelecer regras diferentes quanto à composição do valor total da nota em operações com desoneração;
- O tipo de operação realizada: Algumas operações determinam que o ICMS desonerado seja apenas informativo (não altera o total da nota), enquanto em outras o valor desonerado é abatido do total a pagar;
- Configuração fiscal do contribuinte: Empresas com regimes fiscais diferenciados (ex.: Simples Nacional, Regime Normal, Substituição Tributária) podem ter regras específicas.
Por esse motivo, é importante validar com o contador da empresa ou com a consultoria fiscal o correto tratamento financeiro da desoneração, garantindo que o valor total da nota e os valores de ICMS sejam apurados de acordo com a legislação aplicável.
8.5.1 Saídas com ICMS Desonerado
Para que a desoneração de ICMS seja corretamente aplicada nas notas fiscais de saída, é necessário realizar o cadastro da tributação (Cadastros » Operações » Tributação) dos itens com as seguintes informações:
- Percentual de Desoneração:
Informe o percentual de ICMS que será desonerado sobre o valor da operação. Caso não seja 100% desonerado, informar na base de cálculo o valor da diferença que será tributada. 
- Motivo da Desoneração:
Selecione o motivo aplicável, conforme a legislação vigente (código do motivo de desoneração ou código de benefício fiscal).
- Descontar do Financeiro:
Marque ou desmarque a caixa de seleção que indica se o valor desonerado deve ser descontado do total financeiro da nota fiscal.
- Ao emitir a nota fiscal de saída, o sistema calculará automaticamente o valor desonerado, com base no percentual informado.
- O motivo da desoneração será destacado nos campos próprios do XML da nota fiscal, conforme exigência do layout da NF-e.
- O total da nota será calculado considerando ou não a dedução do valor desonerado, conforme a configuração realizada na tributação do item.
[conteúdo visual omitido — ver página/tarefa original]
8.5.2 Entradas com ICMS Desonerado
No caso de notas fiscais de entrada, a desoneração de ICMS também pode estar presente. O cálculo e a aplicação seguem a mesma lógica e tributação já cadastrada para as notas de saída: percentual de desoneração, motivo e a definição sobre o desconto ou não no financeiro.
Porém, é fundamental que, durante o processo de importação do XML da nota fiscal de entrada, o sistema tenha:
- A tributação do item corretamente configurada e vinculada;
- O motivo da desoneração previamente cadastrado;
- O percentual de desoneração corretamente associado ao item;
- A informação de desconto financeiro estar corretamente configurada.
Caso essas configurações não estejam corretamente definidas, poderão ocorrer divergências no cálculo do imposto, no financeiro da nota e nas validações fiscais posteriores, impactando o lançamento contábil e fiscal da operação.
Por isso, sempre que forem realizadas importações de XML com ICMS desonerado, recomenda-se:
- Validar previamente a parametrização dos itens e da tributação no sistema;
- Conferir se o motivo de desoneração informado no XML está devidamente cadastrado e relacionado à tributação do item;
- Garantir que a regra de desconto no financeiro está alinhada com a prática fiscal adotada pela empresa.
8.6 Nota Fiscal do Consumidor Final - NFC-e
Para emitir uma NFC-e pela rotina de nota fiscal, é necessário realizar algumas configurações básicas no sistema. A seguir, são apresentadas as etapas obrigatórias para que a emissão ocorra com sucesso.
Passo 1: Configuração necessária para emitir NFC-e
É essencial que exista uma configuração ativa de DF-e específica para NFC-e no sistema. Essa configuração pode ser acessada no menu Documentos Fiscais » DF-e, onde deve-se certificar de que a opção de emissão para o modelo NFC-e está devidamente preenchida com os dados obrigatórios como certificado digital, CSC e ambiente de emissão.
[conteúdo visual omitido — ver página/tarefa original]
Passo 2: Selecionar a Natureza de Operação correspondente
Em seguida, ao iniciar o processo de emissão da nota fiscal, o sistema já disponibiliza uma Natureza de Operação padrão para NFC-e, nomeada como "105 - VENDA DE MERCADORIA CONSUMIDOR FINAL - NFCe". Essa natureza deve ser selecionada para garantir que a operação seja corretamente classificada como uma venda ao consumidor final via NFC-e ().
[conteúdo visual omitido — ver página/tarefa original]
Passo 3: Configuração correta da tributação do item
Por fim, ao incluir os itens na nota fiscal, é indispensável que os produtos selecionados estejam com a tributação devidamente configurada para esse tipo de operação. No cadastro da tributação de cada item, deve existir uma configuração ativa com o tipo de operação "NFCS", pois apenas tributações com esse tipo permitirão a emissão da NFC-e de forma válida e conforme exigências fiscais. Essa configuração deve ser adicionada para ICMS e PIS/COFINS ().
[conteúdo visual omitido — ver página/tarefa original]
Com essas três verificações concluídas — configuração de DF-e para NFC-e, seleção da natureza de operação correta e tributação dos itens com operação do tipo NFCS — o usuário poderá seguir com a emissão da nota fiscal normalmente.
8.7 Nota Fiscal de Compra de Imobilizado
Para que seja possível escriturar uma nota fiscal de compra de imobilizado, é necessário cumprir alguns requisitos
8.7.1 - Cadastrar um item com o ‘Tipo do item’ como Ativo Imobilizado
Na rotina Cadastros » Item » Grupos, ao inserir um novo item, é necessário que seja selecionado a opção 08 - Ativo Imobilizado.
[conteúdo visual omitido — ver página/tarefa original]
Uma vez que o item seja classificado como Ativo Imobilizado, será exibido automaticamente um card para o preenchimento do campo “Grupo do Bem”. O cadastro desse grupo deve seguir as orientações descritas na página de documentação disponível em:  .
8.7.1.1 Seção Tributação - ICMS
Para que o sistema consiga identificar um item como Imobilizado, é obrigatório o registro da nota fiscal de entrada com o CFOP apropriado. Para que essa configuração funcione, no cadastro da tributação do item a ser imobilizado, deve-se selecionar um CFOP cujo cadastro contenha o Checkbox 'Movimenta Item no Imobilizado?' marcado. Essa opção pode ser conferida através da rotina Cadastros » Operações » Operação Fiscal.
[conteúdo visual omitido — ver página/tarefa original]
As demais configurações para o cadastro do item permanecem conforme o padrão utilizado para qualquer outro item no sistema, com exceção da seção “Estoque”, que apresenta uma versão reduzida, considerando que itens imobilizados não compõem o estoque da empresa.
8.7.2 - Registrando a compra no Filt
Agora que já realizamos o cadastro do Item Imobilizado no sistema, podemos fazer o processo da escrituração da nota fiscal.
Acessando a rotina Processos » Movimentações Fiscais » Nota Fiscal ao clicar em novo, a natureza selecionada deve ser a ‘Compra de Imobilizado’. Ao preencher o campo da Chave de acesso, algumas informações como Série, Número e a Pessoa (desde que já previamente cadastrada no sistema) serão preenchidos automaticamente.
Preencha com atenção a data de emissão e entrada no sistema, pois é com base na data de Entrada que serão iniciados os cálculos do CIAP e Depreciação quando aplicáveis.
[conteúdo visual omitido — ver página/tarefa original]
Após os dados da nota fiscal serem preenchidos corretamente, deve-se selecionar o item cadastrado como imobilizado. Uma vez selecionado, o local de estoque será automaticamente preenchido com 'ATIVO IMOBILIZADO'.
[conteúdo visual omitido — ver página/tarefa original]
Após selecionar o tipo de frete e o acerto financeiro, deve-se salvar o registro. Uma vez que a nota fiscal foi salva, será criado automaticamente um 'Bem Patrimonial' que ao editar o item da nota fiscal, é possível acessar o cadastro do bem.
Para mais informações sobre cadastro dos bens patrimoniais como CIAP ou Depreciação pode-se consultar a página .
[conteúdo visual omitido — ver página/tarefa original]
8.8 Nota Fiscal de Transferência
A nota fiscal de transferência é o documento fiscal utilizado para registrar a movimentação de mercadorias entre estabelecimentos da mesma empresa, quando há a saída de produtos de uma filial ou matriz para outra. Embora não represente uma venda, essa operação exige emissão de nota fiscal para formalizar a circulação da mercadoria e garantir conformidade com a legislação tributária. Esse tipo de nota tem como principal objetivo documentar a transferência física e fiscal dos produtos, assegurando o controle de estoque, a correta escrituração contábil e o cumprimento das obrigações acessórias. A nota fiscal de transferência gera uma nota de saída no estabelecimento de origem e, consequentemente, uma nota de entrada no estabelecimento de destino, mantendo o vínculo entre os documentos e garantindo rastreabilidade, integridade das informações e regularidade fiscal da operação.
Para a emissão da transferência, selecione uma natureza de operação adequada:
- Transferência de Mercadoria - Saída: utilizada para registrar a saída de mercadorias de um estabelecimento com destino a outro estabelecimento da mesma empresa. Essa operação formaliza a movimentação física e fiscal dos produtos, promovendo a baixa no estoque da unidade de origem e garantindo a emissão do documento fiscal correspondente.
- Transferência de Mercadoria - Entrada: utilizada para registrar, no estabelecimento de destino, o recebimento das mercadorias transferidas. Essa rotina gera a entrada no estoque, assegura a escrituração fiscal correta e mantém o vínculo com a nota fiscal de origem, garantindo rastreabilidade e consistência das informações.
- Transferência de Imobilizado - Saída: utilizada para formalizar a transferência de bens do ativo imobilizado entre estabelecimentos da mesma empresa. Essa operação registra a baixa do bem no estabelecimento de origem, mantendo o controle patrimonial e a conformidade contábil e fiscal da movimentação;
- Transferência de Imobilizado - Entrada: utilizada para registrar, no estabelecimento de destino, a entrada do bem do ativo imobilizado transferido. Com isso, o sistema atualiza o controle patrimonial da unidade recebedora, assegurando a correta vinculação do bem e a continuidade de sua gestão contábil;
- Transferência de saldo credor de ICMS: utilizada quando a apuração do ICMS é centralizada, normalmente na matriz, e uma filial apura saldo credor ao final do período. Nesse caso, é realizada a transferência desse crédito para a matriz, permitindo que o valor seja utilizado na apuração consolidada do imposto, conforme previsto na legislação aplicável.
- Transferência de saldo devedor de ICMS: utilizada quando a apuração do ICMS é centralizada e a filial apura saldo devedor ao final do período. Nessa situação, o valor devido é transferido para a matriz, que ficará responsável pelo recolhimento do imposto, garantindo que a obrigação tributária seja cumprida de forma centralizada e em conformidade com as regras fiscais vigentes.
[conteúdo visual omitido — ver página/tarefa original]
Atualmente, o sistema permite a realização de transferências apenas entre estabelecimentos que pertencem ao mesmo grupo empresarial. Dessa forma, ao selecionar uma operação fiscal do tipo transferência, o campo de seleção de estabelecimento de destino exibirá exclusivamente as unidades vinculadas ao mesmo grupo da empresa logada. Essa regra garante que as transferências ocorram somente entre estabelecimentos legalmente relacionados, mantendo a consistência cadastral e a conformidade fiscal da operação.
[conteúdo visual omitido — ver página/tarefa original]
Após informar o estabelecimento destino, basta adicionar os itens normalmente e informar a modalidade de frete. Como se trata de transferência, não gerará financeiro, então basta clicar em salvar para finalizar a emissão da nota fiscal.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Uma vez emitida a nota fiscal, para registrar a entrada no estabelecimento destino, foi desenvolvida uma rotina automatizada no caminho Processos » Movimentações Fiscais » Entrada de Transferência. Para saber mais, pode acessar a página  onde é descrito em detalhes todos os passos.
8.9 Nota Fiscal de Crédito e Débito - Reforma Tributária
Após criar naturezas específicas para Crédito e Débito (para saber mais ), basta começar o processo de emissão de uma nota fiscal normal.
8.9.1 Nota Fiscal de Crédito
No campo Natureza selecione a natureza criada, no caso se ser uma nota de crédito, será aberto um modal onde é possível selecionar os tipos de nota de crédito:
- 01 - Multa e Juros - Quando selecionado esse tipo, é obrigatório a referência de um documento fiscal, portanto é obrigatório o preenchimento do campo Pessoa para poder avançar com o passo a passo de conseguir fazer a referenciação do documento.
- 02 - Apropriação de crédito presumido de IBS sobre o saldo devedor na Zona Franca de Manaus (conforme art. 450, § 1º, da LC 214/25) - Ao selecionar esse tipo, basta clicar em 'Próximo' que a modal será fechada, pois não ocorre referenciação de outros documentos.
- 03 - Retorno por recusa total na entrega ou por não localização do destinatário na tentativa de entrega - Da mesma forma que no tipo 01, aqui é obrigatório o preenchimento do campo 'Pessoa' para que seja referenciado um documento.
- 04 - Redução de valores - Ao selecionar esse tipo, basta clicar em 'Próximo' que a modal será fechada, pois não ocorre referenciação de outros documentos.
- 05 - Transferência de crédito na sucessão - Ao selecionar esse tipo, basta clicar em 'Próximo' que a modal será fechada, pois não ocorre referenciação de outros documentos.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Ao referenciar um documento, serão listados os itens dessa nota fiscal, para que sejam selecionados também. Nessa tela do passo a passo, é necessário informar a base de cálculo para IBS e CBS. Lembrando que esse tipo de nota fiscal (débito ou crédito) vale apenas para ajuste da tributação de IBS e CBS, não tendo incidência de demais tributos, movimentação financeira ou movimentações de estoque.
[conteúdo visual omitido — ver página/tarefa original]
8.9.1 Nota Fiscal de Débito
Da mesma forma que na nota de crédito, ao selecionar a natureza de Débito, será aberto o modal para selecionar o ‘Tipo' do débito. Para os modelos 02, 03 e 04 é obrigatório a referenciação de um documento fiscal. Para as demais, basta clicar em 'Próximo’ para sair da modal e prosseguir com a emissão da nota.
- 01 - Transferência de créditos para Cooperativas
- 02 - Anulação de Crédito por Saídas Imunes/Isentas - Exige referenciação de documento fiscal
- 03 - Débitos de notas fiscais não processadas na apuração - Exige referenciação de documento fiscal
- 04 - Multa e juros - Exige referenciação de documento fiscal
- 05 - Transferência de crédito na sucessão
- 06 - Pagamento antecipado
- 07 - Perda em estoque
- 08 - Desenquadramento do Simples Nacional (SN)
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
9.0 Principais Motivos de Rejeição ao Emitir NF-e
9.1 Rejeição 207: CNPJ do emitente inválido
Solução: Verifique se o cadastro da empresa na rotina  e o cadastro da empresa em   estão em conformidade. O campo “CNPJ/CPF” quando CNPJ deve possuir 14 números e quando CPF deve conter 11 números, sem espaços e pontuação.
9.2 Rejeição 328: CFOP de devolução de mercadoria para NF e que não tem finalidade de devolução de mercadoria 
Solução: Na rotina , verifique se a natureza utilizada para a emissão da nota de devolução está configurada corretamente. O campo “Finalidade da NF-e” deve estar definido como “Devolução de mercadoria”. Após a alteração, clique em salvar. Volte ao documento com a rejeição, salve o documento novamente e realize a transmissão.
[conteúdo visual omitido — ver página/tarefa original]
9.3 Rejeição 508: CST incompatível na operação com Não Contribuinte
Solução: Verifique na rotina   se o campo “Indicador Inscrição Estadual” está marcado como “Não Contribuinte”.
[conteúdo visual omitido — ver página/tarefa original]
Caso esse cadastro esteja correto, passe para a verificação da tributação do item na aba “ICMS” da própria nota fiscal. Para vendas, somente as seguintes CSTs devem ser utilizadas:
- 00 - Tributada Integralmente
- 20 - Com Redução da Base de Cálculo
- 40 - Isenta
- 41 - Não Tributada
- 60 - ICMS Cobrado Anteriormente por Substituição Tributária
[conteúdo visual omitido — ver página/tarefa original]
Se necessário, a CST pode ser alterada editando o item ou adicionando uma regra de ICMS em .
9.4 Rejeição 696: Operação com não contribuinte deve indicar operação com consumidor final
Solução: Verifique se na rotina  , no card “Geral”, se o campo “Indicador Inscrição Estadual” está “Não Contribuinte”, o campo “Perfil Tributário” deve estar “Consumidor Final”. Após a alteração,clique em salvar. Volte ao documento com a rejeição e transmita novamente.
[conteúdo visual omitido — ver página/tarefa original]
9.5 Rejeição 732: CFOP de operação interestadual e idDest <> 2
Solução: Quando o endereço da "Pessoa" de destino da nota for do mesmo estado que o seu, verifique na aba "Item", no campo "Operação Fiscal" dentro de "Totais", se o número inicia com 5, como exigido para essa situação. A operação pode ser alterada editando o item na nota fiscal.
Após isso, deve ser cadastrado na rotina . Confirme se existe tributação personalizada cadastrada para o tipo de operação utilizada e estado do destinatário, na tributação de ICMS vinculada ao item.
Quando não existir, acesse uma lista de tributação existente, onde o tipo de documento seja NF-E e tributo ICMS, clique em adicionar tributação, preencha na aba “Condições” se a operação é de entrada ou saída, o tipo de operação, a UF de origem e UF de destino. Na aba ICMS, preencha os campos obrigatórios com a operação correta. Clique em adicionar e em seguida salvar. Volte na nota onde ocorreu a rejeição e transmita novamente.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
9.6 Rejeição 778: Informado NCM inexistente
Solução: Verifique na rotina   no campo "NCM". Compare-o com o NCM informado na nota de entrada e certifique-se de que são iguais. A alteração deve ser feita somente após consultar seu contador.
[conteúdo visual omitido — ver página/tarefa original]
9.7 Rejeição 693: Alíquota de ICMS superior a definida para a operação interestadual
Solução: Edite o item e confira se a alíquota de ICMS na aba "ICMS" está correta. Se necessário, ajuste a alíquota editando o item. Em seguida, acesse a rotina  e verifique se as alíquotas de ICMS na tributação personalizada para o tipo de operação utilizada estão corretas.
9.8 Rejeição 930: CST com benefício fiscal e não informado o código de benefício fiscal [nItem: nnn]
Solução: Quando utilizado CST que possui o código de benefício fiscal, como CST 50, 51, 41 e 40 ocorrerá esse erro. É possível editar o item, e informar o código benefício fiscal, na aba “ICMS”. Clique em salvar e transmita o documento novamente.
[conteúdo visual omitido — ver página/tarefa original]
Acesse o cadastro do item com rejeição em , no card de detalhamento clique em adicionar e cadastre as condições para o uso desse benefício. 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
9.9 Rejeição 928: Informado código de benefício fiscal para CST sem benefício fiscal [nItem: nnn]
Solução: Esse erro ocorre quando um código de benefício fiscal é informado para uma CST que não utiliza essa informação, como o CST 00. Para corrigir, edite o item e remova o código de benefício fiscal na aba "ICMS". Salve as alterações e retransmita o documento. Após isso, acesse o cadastro do item rejeitado e verifique se as condições estão corretas na seção de "Detalhamento".
9.10 Rejeição 623: CPF Destinatário não cadastrado. [CPF:XXXXXXXXXXX, IE:4420103234]
Para resolver a Rejeição 623, é necessário verificar se o CPF do destinatário está cadastrado e habilitado na SEFAZ e possui uma inscrição estadual vinculada através do link.
Clique no link do campo "Pessoa" para acessar as informações do destinatário:
- No cadastro da pessoa, localize e ajuste o campo "Indicador de Inscrição Estadual".
- Certifique-se de que a inscrição estadual está corretamente associada ao CPF do destinatário, ou que o indicador está configurado de acordo com a situação cadastral do destinatário (por exemplo, isento de inscrição estadual).
Após realizar as correções:
- Salve as alterações no cadastro do destinatário.
- Retorne ao processo de emissão da nota fiscal e clique em Transmitir a nota para a SEFAZ.
9.11 Rejeição 733: CFOP de operação interna e idDest difere de 1. [nItem:1]
Primeiramente, verifique o endereço da pessoa envolvida na operação. Certifique-se de que o endereço está correto e que a operação é de fato interestadual, ou seja, entre estados diferentes. Em seguida, verifique o item rejeitado na nota fiscal:
- Identifique o CFOP utilizado no item.
- Se o CFOP iniciar com 1 ou 5, ele está configurado para operações internas (dentro do mesmo estado).
- Para operações interestaduais, o CFOP deve iniciar com 2 ou 6.
Se o CFOP utilizado estiver incorreto:
- Substitua o CFOP por um código que comece com 2 ou 6, de acordo com o tipo de operação (entrada ou saída) e a natureza da transação.
Salve as alterações e clique em Transmitir a nota fiscal.
9.12 Rejeição 805: A SEFAZ do destinatario nao permite Contribuinte Isento de Inscricao Estadual
Essa rejeição ocorre quando o estado não permite seleção de isento para pessoas do tipo não contribuinte, para resolver realize os passos abaixo:
- Quando a pessoa da nota fiscal é física o campo “Perfil tributário” deve estar como “Não contribuinte”.
- O campo “Indicador de inscrição estadual” também deve estar com a informação “Não contribuinte”.
- Salve o cadastro de pessoa.
- Retorne na nota fiscal e salve novamente.
- Clique em “Transmitir”. 
9.13 Rejeição 695: Informado indevidamente o grupo de ICMS para a UF de destino. 
Essa rejeição ocorre quando o estado não permite seleção de isento para pessoas do tipo não contribuinte, para resolver realize os passos abaixo:
- Quando a pessoa da nota fiscal é física o campo “Perfil tributário” deve estar como “Consumidor final”.
- O campo “Indicador de inscrição estadual” deve estar com a informação “Não contribuinte”.
- Salve o cadastro de pessoa.
- Retorne na nota fiscal e salve novamente.
- Clique em “Transmitir”. 
9.14 Rejeição 817: Unidade Tributável incompatível com o NCM informado na operação com Comercio Exterior. [nItem:1]
A rejeição ocorreu porque a unidade de medida cadastrada para o item não está de acordo com a exigida pelo NCM informado. Para identificar a unidade correta, acesse o link: https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=/NJarYc9nus= e consulte a versão mais recente da "Tabela de NCM com unidade tributária de comércio exterior".
No exemplo utilizado, o NCM é 87089482 e a unidade cadastrada estava como Kg, o que é incorreto (vide tabela abaixo com NCM e a unidade tributável correspondente). Para corrigir, altere a unidade de medida para Unidade, salve o item, gere uma nova nota fiscal e a rejeição não ocorrerá novamente.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
10.0 Cancelamento de nota fiscal vinculada ao SIGEN-SC  
Ao realizar o envio de uma nota fiscal para a integração com o SIGEN, o cancelamento dessa nota não pode ser feito diretamente pelo sistema. Antes, é necessário cancelar o envio realizado à integração. Para isso, acesse o caminho Processos » Receituário Agronômico » SIGEN (SC), utilize o filtro pela data de emissão da nota fiscal e localize a nota desejada. Ao identificá-la, será possível verificar que ela já possui um vínculo com a integração. Marque a checkbox correspondente à nota e clique no botão "Cancelar Envio". Após essa ação, o status de envio da nota mudará automaticamente de status para "CANCELADO". Após realizar o cancelamento do envio, a nota pode ser cancelada normalmente pela sua respectiva rotina (Processos » Movimentações Fiscais » Nota Fiscal). OBS: Notas de entrada só podem ser canceladas através do portal Sigen+.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2306
30/06/2023
Autor: Afonso Krupczak
2410
28/10/2024
Revisor: Igor José
2501
22/04/2025
Revisor: Raquel Trombeta
2505
11/07/2025
Revisor: João Ricardo dos Santos
2505
28/07/2025
Revisor: Tiago Jubelli
2601
29/01/2026
Revisor: Raquel trombeta
2602
04/02/2026
Revisor: Eduardo Krause
2608
06/08/2026
Revisor: Raquel Trombeta
