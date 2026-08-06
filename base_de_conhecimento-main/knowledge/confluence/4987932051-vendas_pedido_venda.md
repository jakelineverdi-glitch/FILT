---
confluence_page_id: 4987932051
confluence_versao: 12
titulo: "Vendas » Pedido Venda"
status: ativa
sincronizado_em: 2026-08-06T14:06:41
---

# Vendas » Pedido Venda

Objetivo
O "Pedido Venda" tem como objetivo permitir o registro, a gestão e o acompanhamento de pedidos de venda, facilitando o controle de estoque, a emissão de notas fiscais e a integração com as áreas de logística e financeiro.
Acesso
Processos » Vendas » Pedido de Venda
Índice
1.0 Pré-requisitos
Para utilizar a rotina de pedidos de venda de forma eficiente, algumas configurações são obrigatórias:
- Cadastros » Operações » Natureza de Operação: é necessário ter naturezas de operação cadastradas para o tipo de documento ‘Pedido’;
- Cadastros » Pessoas » Pessoa: para realizar uma venda, é necessário que o cliente esteja previamente cadastrado no sistema. Para venda de defensivo, o cliente deverá ser atribuído como ‘Consulente’ e os campos ‘Latitude’, ‘Longitude’ e ‘RG’ devem, obrigatoriamente, estar preenchidos;
- Cadastros » Usuários » Usuários: para que um vendedor possa ser vinculado a um pedido de venda, é necessário selecioná-lo como ‘Pessoa’ no cadastro de usuário;
- Cadastros » Itens » Item: permite o cadastro das informações dos itens, como mercadorias para revenda, embalagens, entre outros. Para que um item possa ser incluído em um pedido de venda, é necessário que ele esteja previamente cadastrado com o preço de venda devidamente preenchido. O controle de lote será aplicado quando o item estiver cadastrado com o tipo de lote.
- Configurações » Vendas » Regra Pedido de Venda: nessa rotina, é possível configurar as regras que serão utilizadas para a aprovação do pedido de venda;
- Configurações » Vendas » Sequência Regras: nessa rotina é possível configurar a ordem em que as regras serão aprovadas e definir quem serão os aprovadores;
- Configurações » Vendas » Pedido de Venda: nessa rotina, é possível definir o comportamento da tela do pedido de venda, determinar quais campos serão obrigatórios, escolher as formas de parcelamento, entre outras configurações;
- Configurações » Vendas » Regras Comissão: nessa rotina, é possível configurar as regras de comissão para os vendedores;
- Processos » Precificação » Formação de Preço: nessa rotina, é possível cadastrar o preço de venda dos itens. Apenas produtos com precificação cadastrada serão listados no pedido de venda.
Para realizar a venda de itens do tipo ‘Defensivo’ é necessário possuir os seguintes cadastros/configurações:
- Cadastros » Pessoas » Pessoa: deverá haver uma pessoa cadastrada com a atribuição ‘Responsável técnico’;
- Cadastros » Receituário Agronômico » Responsabilidade Técnica: deve existir uma responsabilidade técnica em aberto para o responsável técnico;
- Configurações » Receituário Agronômico: deve estar configurado um receituário agronômico para a filial;
Embora não sejam obrigatórias, existem outras configurações que podem ser úteis para a inclusão de um pedido de venda:
- Cadastros » Precificação » Tabela de Preço: é possível criar tabelas de preço específicas para os itens a serem comercializados. Essa rotina permite o cadastro dessas tabelas;
- Cadastros » Precificação » Parâmetro de Preço: parâmetros de preço específicos podem ser adicionados e vinculados a uma ou mais tabelas de preço;
- Cadastros » Itens » Safra: permite o cadastro das informações de safra, que identificam o período ao qual o pedido de venda está relacionado. 
2.0 Condições de venda
Após concluir todas as configurações necessárias, é possível incluir novos pedidos de venda. Ao acessar a rotina, serão exibidos os pedidos nas situações "em aberto" e "em faturamento".
Pedidos em aberto são todos que ainda não foram faturados e pedidos de venda de entrega futura.
Já os pedidos em faturamento são exclusivamente aqueles que possuem ao menos uma ordem de entrega marcada como "entregue", seja parcial ou integral, que estão prontos para o faturamento.
[conteúdo visual omitido — ver página/tarefa original]
Para incluir um novo pedido, basta acionar o botão ‘Novo’, uma nova tela será exibida para o preenchimento das informações de venda. Os campos disponíveis para preenchimento são:
- Natureza de operação: permite selecionar a natureza de operação vinculada ao pedido. Somente naturezas de operação cadastradas no tipo de documento ‘Pedido’ estarão disponíveis para seleção. Campo obrigatório;
- Cliente: permite selecionar o cliente ao qual o pedido será emitido. Campo obrigatório;
- Complemento: permite selecionar o complemento do cliente para o qual o pedido será emitido. Caso o cliente tenha apenas um complemento, ele será selecionado automaticamente. Campo obrigatório;
- Vendedor: permite selecionar a pessoa responsável pela venda. Este campo somente será exibido e será obrigatório apenas se configurado como tal em Configurações » Vendas » Pedido de Venda;
- Parâmetro de preço: permite selecionar o parâmetro de preço a ser utilizado no pedido. Este campo será exibido e será obrigatório somente se configurado como tal em Configurações » Vendas » Pedido de Venda;
- Forma de pagamento: permite selecionar a forma de pagamento do pedido. Este campo será exibido e será obrigatório somente se configurado como tal em Configurações » Vendas » Pedido de Venda;
- Forma de Parcelamento: quando a forma de pagamento escolhida for Cartão ou Cheque, o sistema passa a exibir também o campo Forma de Parcelamento. Nesses casos o campo não é obrigatório e lista apenas as formas de parcelamento do tipo "Normal" configuradas em Configurações » Vendas » Pedido de Venda. Ao trocar a forma de pagamento, esse campo é limpo automaticamente. Para Duplicata/Boleto, o comportamento permanece o mesmo de antes.
- Data pagamento: permite selecionar a data de pagamento do pedido. Este campo será exibido e será obrigatório somente se configurado como tal em Configurações » Vendas » Pedido de Venda;
- Data previsão entrega: permite selecionar a data estimada de entrega do pedido ao cliente. Este campo será exibido e será obrigatório somente se configurado como tal em Configurações » Vendas » Pedido de Venda;
- Safra: permite selecionar a safra associada ao pedido de venda. Serão exibidas neste campo apenas as safras cadastradas que estiverem vigentes no período em que o pedido está sendo realizado. Será exibido e obrigatório somente se configurado como tal em Configurações » Vendas » Pedido de Venda;
[conteúdo visual omitido — ver página/tarefa original]
Após preencher todos os campos obrigatórios, será possível adicionar os itens ao pedido de venda. Para isso, basta clicar em ‘Confirmar’ localizado na tela. Uma nova tela será exibida, permitindo a pesquisa dos itens por código ou nome.
2.1 Inclusão de itens
Nesta tela, é possível pesquisar e adicionar itens ao carrinho. A busca pode ser feita pelo código ou pelo nome do item, oferecendo agilidade na seleção. Além disso, serão exibidas informações importantes para auxiliar na tomada de decisão, como:
- Quantidade em estoque no local de estoque padrão: exibe o saldo disponível no local principal associado ao item; 
Essa informação permite uma visão completa da disponibilidade do item, garantindo maior precisão ao criar o pedido de venda.
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o botão ‘Adicionar’ ao lado do item, ele será incluso no pedido. No entanto, uma nova tela será aberta para configurar detalhes específicos do item, com os seguintes campos:
- Valor do item: exibe o valor configurado na precificação do item. Este valor pode ser alterado, caso necessário;
- Desconto unitário: permite aplicar um desconto ao item, que pode ser inserido em percentual ou em valor monetário;
- Equipamento de aplicação: este campo será exibido caso o item selecionado seja um defensivo agrícola. Ele permite selecionar o equipamento que será utilizado na aplicação. Este campo será obrigatório apenas se, na rotina Configurações » Receituário Agronômico, a opção ‘Obriga equipamento de aplicação?’ estiver habilitada;
- Receituário padrão: também exibido para itens defensivos, este campo permite selecionar a cultura e o diagnóstico aos quais o defensivo será aplicado. Este campo é obrigatório para itens defensivos agrícolas;
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após realizar as alterações na tela do item, ao clicar no botão ‘Confirmar’, a janela será fechada e o item será adicionado ao carrinho. Caso o botão ‘Remover item’ for acionado, o item será excluído do pedido. Após adicionar todos os itens desejados ao pedido, ao acionar o botão ‘Carrinho', localizado no canto superior direito da tela, será possível prosseguir com o pedido e realizar os próximos passos.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Carrinho
Ao clicar no botão ‘Carrinho’, será exibida uma nova tela contendo todos os dados do pedido, que poderão ser revisados e ajustados antes do faturamento. Nesta tela, será possível visualizar e editar informações conforme necessário.
Caso o pedido de venda contenha itens classificados como defensivos agrícolas, será obrigatório informar o responsável técnico. Essa definição será necessária se:
- O responsável técnico não estiver configurado previamente na rotina Configurações » Receituário Agronômico; ou
- Houver a necessidade de alterar o responsável técnico selecionado automaticamente;
Esta funcionalidade garante a conformidade com as exigências para defensivos e permite ajustes personalizados para cada pedido.
É possível editar o responsável técnico apenas em pedidos que estejam com os status "parcialmente entregue", "aprovado", "em análise", "pendente" ou "reprovado". Nos demais status, a edição desta informação não é permitida.
[conteúdo visual omitido — ver página/tarefa original]
Nesta tela, também é possível adicionar novos itens aos pedido, caso necessário. Para isso, basta clicar no botão ‘Item’, que redirecionará para a tela de seleção de itens, permitindo a inclusão de produtos adicionais.
[conteúdo visual omitido — ver página/tarefa original]
Se todos os dados estiverem corretos, o pedido poderá ser salvo ou concluído:
- Salvar: essa opção é ideal para situações em que o cliente solicita um orçamento, mas ainda não confirma a compra. Nesta etapa, o usuário tem autonomia para editar as condições de venda, desde que todos os campos obrigatórios estejam preenchidos. Para acessar a funcionalidade de edição, é necessário acionar o botão de três pontos no campo superior direito e selecionar ‘Condições de venda’. Caso uma tabela de preços com correção por prazo esteja sendo utilizada, ao alterar a data de pagamento, o sistema recalculará os valores do pedido, exigindo um novo ajuste financeiro, se necessário.
- Concluir pedido: ao acionar essa opção, a operação de venda é efetivada. Nesse momento, o sistema verificará as regras configuradas na sequência de regras. Se houver qualquer condição que exceda as regras estabelecidas — como um desconto acima do permitido — o pedido será marcado com status ‘Análise’, impedindo o faturamento até a aprovação por um supervisor. Após a aprovação, o sistema atualizará o status do pedido para ‘Aprovado’, permitindo a continuidade do processo.
[conteúdo visual omitido — ver página/tarefa original]
Para que o pedido possa ser faturado, é necessário incluir uma ordem de entrega. Durante esse processo, será realizado o controle de lotes para itens que possuem essa característica e quais já tenham sido informados os dados de lote na entrada da nota fiscal. O sistema selecionará automaticamente o lote com o vencimento mais próximo, mas será possível alterar essa seleção conforme a necessidade.
Ao clicar no botão ‘Adicionar’, será possível:
- Informar a quantidade a ser entregue, permitindo o registro de entregas parciais;
- Selecionar outros lotes disponíveis, caso deseje alterar a escolha feita automaticamente pelo sistema.
Esta funcionalidade garante flexibilidade no gerenciamento de lotes e precisão no faturamento do pedido.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar nos botões ‘Faturar’ ou ‘Faturar totalmente’, será exibida uma nova tela onde será possível realizar o faturamento do pedido.
- Faturar: permite faturar apenas parte do pedido, quando realizada ordem de entrega parcial;
- Faturar totalmente: realiza o faturamento completo do pedido, considerando todos os itens e quantidades incluídos.
Ao clicar no botão ‘Faturar’ é possível realizar o faturamento dos itens entregues do pedido, quando parcial.
Ao clicar em ‘Faturamento Total’ é possível realizar o faturamento de todos os itens do pedido.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Esta etapa finaliza o processo de venda e permite a emissão dos documentos fiscais correspondentes.
2.3 Faturar pedido
Para faturar o pedido, será exibida uma tela em formato de passos, permitindo a confirmação dos dados antes de gerar a nota fiscal. Os dados apresentados serão:
- Itens: revisão dos itens incluídos no pedido, com possibilidade de ajustes, se necessário;
- Assinatura digital: etapa para realizar a assinatura digital de receituários agronômicos, quando for o caso;
- Faturamento: verificação das informações de entrega do pedido e financeiras;
- Notas: geração da nota fiscal e outros documentos fiscais, finalizando o processo de faturamento.
Esses passos asseguram que todas as informações estejam corretas antes da conclusão do faturamento.
2.3.1 Itens
Neste passo, será possível visualizar todos os itens adicionados ao pedido que está sendo faturado, incluindo informações como quantidade, valor unitário e valor total. Caso o item possua lote, ao clicar no botão para expandir a linha, serão exibidos os dados do lote selecionado, permitindo a verificação das informações relacionadas a ele.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.3.2 Assinatura digital
Este passo será exibido somente se o pedido contiver itens classificados como defensivos agrícolas e o responsável técnico selecionar possuir um certificado digital vinculado em seu cadastro, na rotina Cadastros » Pessoas » Pessoa.
Nesta etapa, será possível visualizar todos os receituários que serão gerados a partir do pedido de venda, incluindo os seguintes dados:
- Defensivo
- Quantidade
- Cultura
- Diagnóstico
Uma caixa de seleção estará disponível para indicar se o receituário deverá ser assinado digitalmente. Caso a caixa de seleção esteja desmarcada, o(s) receituário(s) não serão assinados digitalmente, mesmo que o responsável técnico possua um certificado digital válido.
Além disso, será possível visualizar uma prévia dos receituários que serão gerados. Essa prévia não possui valor fiscal e não consome receitas agronômicas, ela serve apenas para que o responsável técnico valide as informações antes da assinatura digital. Essa etapa é importante para evitar erros, já que receituários assinados digitalmente não podem ser editados após a emissão.
[conteúdo visual omitido — ver página/tarefa original]
2.3.3 Faturamento
Neste passo, será possível revisar os dados referentes à entrega, frete e pagamento do pedido de venda, além de realizar alterações, se necessário.
Na seção ‘Faturamento’, será possível alterar o complemento e o endereço de entrega, além de adicionar observações específicas na nota fiscal. Já na seção ‘Frete’, será possível incluir informações sobre a transportadora e dados específicos relacionados aos produtos entregues, como:
- Valor do frete
- Código ANTT
- UF do veículo
- Placa do veículo
- Quantidade de volumes
- Espécie de volumes
- Marca dos volumes
- Numeração dos volumes
- Peso líquido do volume
- Peso bruto do volume
Todos esses campos serão de preenchimento facultativo.
Na seção ‘Forma de pagamento’, será possível editar a forma selecionada no momento da inclusão do pedido. Para isso, basta acionar o botão ‘Adicionar’ e realizar as alterações necessárias.
Agora, a tela de faturamento conta com o botão 'Pré-visualizar'. Ao clicar nele, será gerada uma pré-visualização do documento fiscal, permitindo conferir as informações e verificar como a nota ficará antes da emissão definitiva.
[conteúdo visual omitido — ver página/tarefa original]
2.3.3.1 Seção “Acerto Financeiro”
Na seção Forma de Pagamento, dentro do passo 2.3.3 – Faturamento, será apresentado o Acerto Financeiro previamente definido no momento da inclusão do Pedido de Venda.
Nesta etapa, o usuário poderá editar, excluir ou complementar as formas de pagamento já informadas, conforme necessidade da operação.
Ao acionar o botão “Adicionar”, será possível incluir uma nova modalidade de acerto financeiro, respeitando as configurações da Natureza de Operação.
Após realizar os ajustes necessários, o usuário deverá Salvar as alterações para que o faturamento possa ser concluído corretamente.
---
2.3.3.1.1 Dinheiro
Ao selecionar a modalidade Dinheiro na seção de Acerto Financeiro, o sistema permitirá realizar a baixa do valor informado diretamente no portador escolhido, sem geração de parcelas.
Campos Disponíveis
- Valor: Informar o valor a ser baixado no portador informado.
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão, o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Preenchido automaticamente com detalhes do lançamento.
- Complemento: Não é um campo obrigatório. Permite a inclusão de informações adicionais sobre o lançamento.
---
2.3.3.1.2 Duplicata
Ao selecionar a modalidade Duplicata, o sistema permitirá realizar o acerto financeiro a prazo, possibilitando a geração de parcelas conforme a forma de parcelamento definida.
Campos Disponíveis
- Valor: Informar o valor a ser baixado no portador selecionado.
- Conta Contábil: Definir a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão, o sistema considera o primeiro registro cadastrado.
- Situação: Campo obrigatório onde o usuário define como o crédito será tratado (emissão de boleto, cheque ou renegociação da parcela).
- Vencimento: Escolher entre “Conforme Parcelamento”, utilizando forma previamente cadastrada, ou “Personalizado”, onde o usuário informa manualmente a data de vencimento e a quantidade de parcelas.
- Forma Parcelamento: As opções devem estar previamente cadastradas em Cadastros » Financeiro » Forma Parcelamento.
- Histórico Fixo: Preenchido automaticamente com detalhes do lançamento.
- Histórico Complementar: Não é um campo obrigatório. Permite a inclusão de informações adicionais sobre o lançamento.
Após o preenchimento dos campos obrigatórios, o usuário deverá clicar em “Gerar” para criação das parcelas.
Após a geração, será possível editar a conta financeira individualmente para cada parcela.
Para finalizar, clicar em “Salvar” e, em seguida, em “Concluir”.
---
2.3.3.1.3 Cartão
A modalidade Cartão deverá ser utilizada exclusivamente para recebimento de valores.
Campos Disponíveis
- Operação: Selecionar se a operação é Débito ou Crédito.
- Valor: Informar o valor a ser baixado na modalidade selecionada.
- Número de Parcelas: Campo habilitado somente quando a modalidade “Crédito” for selecionada.
- Operadora: Selecionar a operadora do cartão. As opções já vêm cadastradas automaticamente no sistema.
- Bandeira: Selecionar a bandeira do cartão. As opções também já vêm cadastradas automaticamente no sistema.
- NSU: Número Sequencial Único informado na filipeta do cartão, utilizado para identificação da transação.
- Código de Autorização: Código de autorização da transação informado na filipeta do cartão.
- Conta Contábil: Definir a conta contábil responsável pela provisão e pelo posterior recebimento.
Forma de Parcelamento: exibido para o Cartão (antes do campo "Operação"), mantendo a forma de parcelamento escolhida na abertura do pedido. Ao selecioná-la:
- se estiver marcada como "À vista", a opção "À vista" já vem selecionada no acerto financeiro;
- se não estiver, vem selecionada a opção "Parcelado", o campo "Número de Parcelas" é preenchido automaticamente conforme o cadastro da forma de parcelamento, e as datas de vencimento são calculadas pelo dia de carência da primeira parcela e pelos dias entre parcelas (definidos no cadastro da forma de parcelamento).
---
2.3.3.1.4 PIX
Ao selecionar a modalidade PIX, o sistema permitirá registrar o recebimento por meio de transferência instantânea.
Campos Disponíveis
- Valor: Informar o valor a ser baixado no portador informado.
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão, o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Preenchido automaticamente com detalhes do lançamento.
---
2.3.3.1.5 Cheque
Ao selecionar a modalidade Cheque, o usuário poderá selecionar um cheque previamente incluído no sistema e ainda não compensado, ou cadastrar um novo cheque.
Campos Disponíveis (Novo Cheque)
- Cheque de Terceiros: Ao marcar essa opção, o sistema habilita o campo Pessoa e os campos Terceiro e CPF/CNPJ para preenchimento.
- Banco: Selecionar a instituição financeira do cheque.
- Agência: Informar o número da agência da conta bancária.
- Conta: Informar o número da conta bancária.
- Número do Cheque: Informar o número sequencial do cheque.
- Data de Emissão: Informar a data de emissão do cheque.
- Pessoa: Se o cheque for próprio, o campo será preenchido automaticamente conforme cadastro vinculado à conta bancária.
- Complemento: Selecionar o complemento do cadastro da pessoa. Caso exista apenas um, será preenchido automaticamente.
- Manter Dados: Quando marcado, o sistema mantém alguns dados previamente preenchidos para facilitar lançamentos sequenciais.
- Valor Cheque: Informar o valor a ser baixado nesse cheque.
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão, o sistema considera o primeiro registro cadastrado.
- Conta Contábil: Definir a conta contábil responsável pela provisão e posterior compensação.
- Forma de Parcelamento: exibido e salvo normalmente para o Cheque, porém sem alteração no acerto financeiro — não há cálculo automático de parcelas.
2.3.4 Notas
Ao finalizar o passo Faturamento, o sistema apresentará todos os documentos gerados a partir do pedido de venda. Nesta etapa, será possível visualizar e imprimir individualmente cada documento, ou ainda realizar a impressão conjunta de todos.
- Nota: Aqui é possível imprimir a nota fiscal gerada desse pedido de venda diretamente ou ao clicar em cima do número dela, o sistema o redirecionará para a nota fiscal onde é possível editar em caso de rejeição, conferir a tributação e conferir as demais opções atreladas à nota.
- Receituário Agronômico: Impressão do receituário agronômico, quando ocorre venda de defensivos em que a emissão do receituário é obrigatória.
- Ficha de Emergência: Na rotina Configurações » Receituário Agronômico há uma opção, onde, se marcada, o sistema imprimirá a ficha de emergência separada do receituário, se não estiver marcada, a impressão ocorre junto do receituário, no mesmo botão.
- Retorno Receita: Aqui mostra o status da nota fiscal gerada, caso tenha sido autorizada (deu tudo certo), rejeitada (necessária alguma correção pontual) ou denegada (irregularidade fiscal).
- Duplicatas/Recibo: De acordo com o acerto financeiro, aqui poderá ser impresso os comprovantes da opção. Recibo para os pagamentos à vista e/ou impressão de duplicatas ou dos boletos.
[conteúdo visual omitido — ver página/tarefa original]
- Imprimir todos: Ao clicar nessa opção, será disponibilizado um arquivo único de todos os documentos listados acima de forma conjunta, otimizando o processo operacional.
[conteúdo visual omitido — ver página/tarefa original]
2.3.5 Edição de pedido 
A edição do pedido pode ser necessária, seja por vencimento ou por alteração na negociação. Essa ação retorna o pedido para aprovação, quando configurado nas regras do pedido de venda. 
Para um pedido concluído, a edição pode ser acessada clicando no botão ‘Editar’ e, em seguida, o botão de três pontos no campo superior direito e selecionar ‘Condições de venda’, onde é possível alterar data de pagamento e validade do pedido. 
Para um pedido salvo, mas não concluído, a edição pode ser feita diretamente pelo botão de três pontos no campo superior direito, selecionando ‘Condições de venda’, onde é possível alterar data de pagamento e data de validade do pedido.
A edição do pedido não é permitida em pedidos que já foram faturados parcialmente.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Para alterar somente a data de vencimento do pedido, sem demais alterações, utilize o botão de três pontos no campo superior direito e selecione a opção ‘Alterar Validade do Pedido’.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.3.6 Moeda Indexadora - Valor Indexado
Quando um pedido de venda é realizado em moeda indexadora (como dólar ou euro), o sistema permite visualizar os valores convertidos durante o faturamento, facilitando negociações com multinacionais e oferecendo maior controle e transparência sobre os valores convertidos.
Funcionalidade
A moeda indexadora oferece a visualização do valor indexado em duas telas principais do faturamento:
- Tela de Grid do Faturamento (Lista de Pedidos)
- Uma nova coluna denominada "Valor Indexado" será exibida na tela principal de listagem dos pedidos
- Exibe o valor total do pedido já convertido pela moeda indexadora
- O valor indexado será apresentado com o símbolo da moeda correspondente (US$, €, £, etc.)
- Será exibido apenas para pedidos que possuem a moeda indexadora informada
- A coluna permite ordenação para classificar os pedidos pelo valor indexado
[conteúdo visual omitido — ver página/tarefa original]
- Tela de Itens do Faturamento (Detalhes)
Ao acessar os itens de um pedido faturado com moeda indexadora, serão exibidos dois campos adicionais:
- Valor Unitário Indexado: Posicionado ao lado do campo "Valor Unitário"
- Valor Total Indexado: Posicionado ao lado do campo "Valor Total"
[conteúdo visual omitido — ver página/tarefa original]
Estes valores são calculados automaticamente conforme a taxa da moeda indexadora informada no pedido de venda.
Quando é Exibido
Os campos de valor indexado serão exibidos:
- Apenas em pedidos que possuem moeda indexadora informada
- Durante o faturamento parcial ou total do pedido
- Na visualização de pedidos faturados anteriormente
Os valores permanecem consistentes com os dados do pedido de origem.
2.4 Venda entrega futura
Quando for realizada uma venda com entrega futura, será necessário emitir duas notas fiscais: uma gerando financeiro e outra realizando a baixa nos estoques e lotes (quando aplicável).
Dessa forma, ao realizar um pedido de venda para entrega futura, será necessário, primeiramente, gerar a nota de venda para entrega futura, para só então ser possível incluir a ordem de entrega. Após salvar o pedido, o botão ‘Gerar nota’ estará disponível. Ao acioná-lo, gera gerada a nota de venda para entrega futura.
[conteúdo visual omitido — ver página/tarefa original]
2.5 Cancelamento parcial do pedido
Caso um pedido já tenha sido faturado parcialmente, é possível cancelar o restante da entrega. Para isso, basta acessar o pedido faturado parcialmente, acionar o ícone de três pontos e selecionar a opção “Cancelar”:
[conteúdo visual omitido — ver página/tarefa original]
Quando a opção “Cancelar” for acionada, será apresentada uma modal para indicar qual(is) item(ns) será(ão) cancelado(s) e qual(is) a(s) quantidade(s):
[conteúdo visual omitido — ver página/tarefa original]
No campo “Quantidade à Cancelar” será possível informar a quantidade daquele item que deseja cancelar no pedido em questão. É possível informar um valor igual ou inferior ao valor apresentado no campo “Saldo”, que é a quantidade que ainda está pendente de entregar. Após informar a quantidade a cancelar, deverá ser detalhado o motivo do cancelamento daquele saldo e posteriormente acionado o botão “Processar”, que fará o cancelamento parcial daquele item naquele pedido. 
Na tela apresentada também possui a opção “Cancelar todos” que irá cancelar todos os itens com saldo pendente de entrega daquele pedido que foi parcialmente faturado. 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Ao realizar o cancelamento, seja de apenas um item ou seja de todos os itens pendentes, o pedido terá seu status alterado para “Parcialmente entregue/cancelado”.
[conteúdo visual omitido — ver página/tarefa original]
2.6 Emissão de receituário para consulente de Santa Catarina
Quando for realizado um pedido de venda com item defensivo que gera receituário para um consulente localizado no estado de Santa Catarina, haverá uma validação no momento de faturar parcialmente ou totalmente o pedido. 
O responsável técnico, nesses casos, deverá possuir o campo “Número registro CIDASC” preenchido em seu cadastro na rotina Cadastros » Pessoas » Pessoa: 
[conteúdo visual omitido — ver página/tarefa original]
Caso contrário, será evidenciada uma mensagem informando a necessidade do preenchimento deste campo:
[conteúdo visual omitido — ver página/tarefa original]
Esse campo é necessário pois em Santa Catarina existe uma numeração específica para as receitas, que é composta por:
- UF: Os dois primeiros dígitos são referente ao código do IBGE para o estado de Santa Catarina, fixo sempre 42;
- Ano exercício: Do terceiro ao quarto dígito se refere ao ano em exercício, com dois dígitos, alterado anualmente; 
- Registro CIDASC: Do quinto ao novo dígito se refere ao número de cadastro do profissional emissor da receita agronômica junto ao Sistema Informatizado da CIDASC, gerado ao solicitar o perfil de usuário do responsável técnico. Essa informação é retornada do campo “Número registro CIDASC” no cadastro do responsável técnico na rotina Cadastros » Pessoas » Pessoa; 
- Sequência numérica: Do décimo ao décimo quarto dígito se refere a sequência numérica e contínua para emissão das receitas agronômicas, reiniciado anualmente no dia 1º de janeiro. 
Para faturamento de múltiplos pedidos, em que a situação acima citada também ocorra, será evidenciada a mesma mensagem indicando a necessidade de preenchimento do campo em questão. 
2.7 Validações regras SIAGRO
Quando na rotina Configurações » Receituário Agronômico o campo “Valida regras SIAGRO” estiver marcado com as opções “Avisar” ou “Bloquear”, então ao realizar um pedido de venda com item defensivo, serão validadas algumas informações que são utilizadas para gerar corretamente o arquivo que será enviado ao órgão fiscalizador do estado do Paraná. 
As validações existem para garantir que a nota fiscal e o receituário que serão gerados estejam com todas as informações obrigatórias para envio do arquivo, evitando erros no momento de realizar o upload no site da ADAPAR.
As seguintes validações são realizadas:
- A pessoa [ID - Nome da pessoa] não possui a informação de “Latitude” cadastrada. Acesse o cadastro desse consulente e preencha o campo correspondente com o dado necessário.
- Para ajustar essa validação basta acessar o cadastro da pessoa na rotina Cadastros » Pessoas » Pessoa e preencher com um valor válido o campo “Latitude” no complemento utilizado no pedido. É importante cadastrar a coordenada correta, pois no site da ADAPAR ocorre novamente a validação.
- A pessoa [ID - Nome da pessoa] não possui a informação de “Longitude” cadastrada. Acesse o cadastro desse consulente e preencha o campo correspondente com o dado necessário.
- Para ajustar essa validação basta acessar o cadastro da pessoa na rotina Cadastros » Pessoas » Pessoa e preencher com um valor válido o campo “Longitude” no complemento utilizado no pedido. É importante cadastrar a coordenada correta, pois no site da ADAPAR ocorre novamente a validação.
- O item [ID - Descrição item] não possui a informação “Tipo de material” cadastrada. Acesse o cadastro desse item e preencha o campo correspondente com o dado necessário.
- Para ajustar essa validação bata acessar o cadastro do item na rotina Cadastros » Itens » Item e preencher o campo “Tipo material” na aba “SIAGRO (PR)” na seção “Defensivo”.
- O item [ID - Descrição item] não possui a informação da “Característica” cadastrada. Acesse o cadastro desse item e preencha o campo correspondente com o dado necessário.
- Para ajustar essa validação bata acessar o cadastro do item na rotina Cadastros » Itens » Item e preencher o campo “Característica” na aba “SIAGRO (PR)” na seção “Defensivo”.
- A cultura [ID - Descrição cultura] não possui o código SIAGRO cadastrado. Acesse o cadastro dessa cultura e, na aba 'Integrações', valide o código correspondente.
- Para ajustar essa validação é necessário entrar em contato com a VIASOFT através do Movidesk e solicitar o ajuste da informação presente no campo corresponde.
- O diagnóstico [ID - Descrição diagnóstico] não possui o código SIAGRO cadastrado. Acesse o cadastro dessa diagnóstico e, na aba 'Integrações', valide o código correspondente.
- Para ajustar essa validação é necessário entrar em contato com a VIASOFT através do Movidesk e solicitar o ajuste da informação presente no campo corresponde.
2.8 Imprimir ordens de entrega e totalizador de peso
Na aba Faturamento da tela inicial do Pedido de Venda (onde ficam os pedidos prontos para faturar), além do botão Faturar, agora existem o botão Imprimir e os totalizadores de peso.
- Botão Imprimir: fica ao lado do botão Faturar e só fica disponível quando ao menos um pedido é selecionado. Ao acioná-lo, o sistema gera e baixa um único PDF (arquivo Ordens_de_Entrega.pdf) com as ordens de entrega de todos os pedidos selecionados, na mesma ordem em que foram marcados.
- Totalizadores de Peso Bruto e Peso Líquido: ao selecionar os pedidos, o sistema mostra os totais de Peso Bruto e Peso Líquido das ordens escolhidas, em KG, com duas casas decimais. Os valores são atualizados automaticamente conforme você marca ou desmarca pedidos, e deixam de aparecer quando nenhum pedido está selecionado.
[conteúdo visual omitido — ver página/tarefa original]
O que o PDF traz:
- Cabeçalho: dados da empresa (razão social, endereço, CNPJ e inscrição estadual) e a logo, se estiver cadastrada em Configurações » Documentos Fiscais » DF-e. O título é "Ordem de Entrega" quando há um pedido e "Ordens de Entrega" quando há dois ou mais.
[conteúdo visual omitido — ver página/tarefa original]
- Por ordem de entrega: dados do cliente (nome e endereço), data de emissão, data de validade, previsão de retirada, vendedor e número do pedido; a lista de itens (código e descrição — com nome do lote e validade, quando houver —, unidade, quantidade, peso líquido, peso bruto, valor unitário, desconto e valor total); e os totalizadores daquela ordem. Traz também os campos em branco Data, Assinatura do cliente e Observações, para preenchimento manual.
[conteúdo visual omitido — ver página/tarefa original]
- Última página — Resumo por item: consolida todos os itens de todas as ordens (com os totais por lote, quando houver). Sai sozinho na última folha, para facilitar imprimir apenas esse resumo.
- Rodapé: data e hora de emissão, usuário e paginação.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2305
31/05/2023
Autor: Eduarda
2603
04/03/2026
Revisor: Raquel Trombeta
2604
27/07/2026
Revisor: Toni Roger
