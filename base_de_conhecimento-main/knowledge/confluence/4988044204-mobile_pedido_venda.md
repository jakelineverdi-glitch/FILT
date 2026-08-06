---
confluence_page_id: 4988044204
confluence_versao: 2
titulo: "Mobile » Pedido Venda"
status: ativa
sincronizado_em: 2026-08-05T13:26:06
---

# Mobile » Pedido Venda

Objetivo
Acesso
Índice
1.0 Pré-requisitos
Para garantir o acesso ao aplicativo “Filt - Pedido Venda” é necessário possuir algumas configurações pré-cadastradas. Essas configurações incluem:
- Cadastros » Operações » Natureza de Operação: É necessário ter naturezas de operação cadastradas para o tipo de documento ‘Pedido’;
- Cadastros » Usuários » Usuário: Possuir o usuário de acesso ao aplicativo com uma pessoa vinculada e que essa pessoa possua a atribuição “Vendedor”; 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Cadastros » Pessoas » Pessoa: Possuir ao menos um cliente vinculado ao vendedor do usuário que realizou o login no aplicativo;
[conteúdo visual omitido — ver página/tarefa original]
- Cadastros » Precificação » Parâmetro de Preço: Possuir um parâmetro de preço cadastrado e vigente para a filial que irá utilizar o aplicativo e vincular o vendedor do usuário que efetuará as vendas no parâmetro em questão; 
[conteúdo visual omitido — ver página/tarefa original]
- Cadastros » Precificação » Tabela de Preço: Possuir uma tabela de preço, itens e parâmetro de preço vinculados a mesma;
[conteúdo visual omitido — ver página/tarefa original]
Por fim, deverá ser vinculada a tabela de preço cadastrada na rotina Cadastros » Precificação » Tabela de Preço ao parâmetro de preço correspondente na rotina Cadastros » Precificação » Parâmetro de Preço:
[conteúdo visual omitido — ver página/tarefa original]
Após realizar essas configurações iniciais, será possível acessar e incluir pedidos de venda diretamente pelo aplicativo. 
2.0 Baixar aplicativo
O aplicativo “Filt Pedido Venda” encontra-se disponível para download na Play Store e na Apple Store.
2.1 Login
Após realizar o download do aplicativo, ao acessar pela primeira vez o mesmo, será apresentada a tela para realizar o login, onde deverá ser informado o CPF e a senha.
[conteúdo visual omitido — ver página/tarefa original]
Ao informar os dados, caso todas as configurações iniciais tenham sido realizadas, será realizada a importação dos dados da empresa para garantir que as informações presentes no aplicativo estejam iguais ao ERP Web.
[conteúdo visual omitido — ver página/tarefa original]
Para iniciar a inclusão dos pedidos de venda, basta acionar o botão “Continuar” na tela da importação dos dados. 
2.2 Incluir pedido de venda
Para incluir um novo pedido de venda, na aba “Pedidos” deve ser acionado o botão “+ Novo” localizado no canto inferior direito da tela. 
[conteúdo visual omitido — ver página/tarefa original]
Para incluir um novo pedido, é necessário preencher os campos:
- “Natureza de Operação”: Campo para informar uma natureza de operação do tipo “Pedido” cadastrada na rotina Cadastros » Operações » Natureza de Operação;
- “Pessoa”: Campo para selecionar o cliente que será vinculado aquele pedido de venda. Somente serão evidenciadas pessoas que estejam vinculadas com o vendedor que está logado no aplicativo; 
- “Parâmetro de preço”: Campo para selecionar um parâmetro de preço que será utilizado naquele pedido. Somente serão evidenciados os parâmetros de preço cadastrados e que possuam vínculo com o vendedor que está logado no aplicativo; 
- “Forma de Pagamento”: Campo para selecionar a forma de pagamento que será vinculada aquele pedido; 
- Caso seja selecionada a forma de pagamento “Duplicata/Boleto” serão apresentados os campos:
- “Forma de parcelamento”: Campo para selecionar a forma que aquele pedido será parcelado (30 dias, 30/60, data fixa, etc.);
- “Situação”: Campo para selecionar a situação daquele pedido, será selecionado automaticamente a opção “Carteira”, mas possui disponível outras opções, como:
- Boleto;
- Renegociação;
- Cheques devolvidos;
- Perda;
- Cheque a prazo;
- Cheque a vista;
- Bens e ativos;
- Importação contas a receber; e
- Importação contas a pagar.
- “Previsão de Entrega”: Campo para informar uma data de previsão para entregar aquele pedido; 
Na sequência, será apresentada a tela para selecionais quais itens irão compor aquele pedido. Serão apresentados apenas itens que estão vinculados a tabela de preços cadastrada. 
[conteúdo visual omitido — ver página/tarefa original]
Será evidenciado nessa tela o saldo físico e disponível do item e seu valor de venda. Para incluir o item, basta acionar o botão de carrinho apresentado ao lado direito do item:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o botão mencionado, será apresentada outra tela para informar os dados referente a particularidades daquele item, como:
- “Valor do item”: Campo para validar o valor unitário daquele item, podendo ser alterado conforme as regras da empresa; 
- “Quantidade”: Campo para informar a quantidade que será comercializada daquele produto; 
- “Receituário padrão”: Quando o item for um defensivo agrícola será apresentado esse campo para informar o receituário padrão (cultura e diagnóstico) que serão vinculados naquele item; 
- “Equipamento de aplicação”: Quando o item for um defensivo agrícola será apresentado esse campo para informar qual equipamento será utilizado para fazer a aplicação daquele produto; 
- “Desconto unitário”: Campo para informar um desconto para o item de forma percentual ou em valor monetário; 
- “Desconto pontualidade”: Campo para informar um desconto de pontualidade para o item de forma percentual ou em valor monetário.
No final da tela será apresentado o resumo, que indicará o valor total daquele item no pedido e o valor total daquele item no pedido com o desconto de pontualidade aplicado (quando for o caso). 
Para realizar a inclusão do item no pedido, deverá ser acionado o botão de carrinho localizado no final da tela no canto inferior direito. 
[conteúdo visual omitido — ver página/tarefa original]
Após o item ser adicionado ao pedido, será retornado automaticamente para a tela de inclusão de itens, para a adição de mais produtos. Caso não deseje realizar mais inclusões, basta acionar novamente o botão de carrinho localizado no canto interior direito:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será aberta uma nova tela. Nessa tela será possível adicionar os dados do frete, desconto total no pedido e resumo do pedido:
[conteúdo visual omitido — ver página/tarefa original]
Na seção “Frete” serão apresentados os campos:
- “Tipo do frete”: Campo para selecionar como será o frete daquele pedido, podendo ser selecionadas as opções:
- (CIF) Contratação do frete por conta do remetente;
- (FOB) Contratação do frete por conta do destinatário; 
- Contratação do frete por conta de terceiros;
- Transporte próprio por conta do remetente;
- Transporte próprio por conta do destinatário; e 
- Sem ocorrência de transporte. 
- “Endereço de entrega”: Campo para selecionar em qual endereço do cliente será entregue aquela mercadoria; 
- “Valor”: Permite informar um valor de frete para aquele pedido; 
Na seção “Desconto” serão apresentados os campos:
- “Desconto comercial”: Permite informar um desconto global para aquele pedido;
- “Pontualidade no total”: Permite informar um desconto de pontualidade a ser aplicado em todo o pedido; 
