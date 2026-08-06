---
confluence_page_id: 4987929871
confluence_versao: 2
titulo: "Configurações » PDV"
status: ativa
sincronizado_em: 2026-08-05T13:25:47
---

# Configurações » PDV


Objetivo:
O PDV (Ponto de Venda) é o ambiente do ERP destinado ao registro de vendas rápidas, voltado para operações presenciais. Após a escolha dos produtos pelo cliente na loja, o processo de finalização ocorre no caixa, onde os itens são registrados por meio da leitura do código de barras ou inserção manual.
Em seguida, o operador de caixa realiza o recebimento do pagamento e conclui a venda com a emissão da NFC-e (Nota Fiscal de Consumidor Eletrônica).
Acesso:
ERP » Configurações » PDV
Índice:
1.0 Pré-requisitos:
Para que seja possível configurar o PDV, na base Cliente_0, é necessário que a empresa esteja com o módulo PDV habilitado.
Caso essa opção não esteja selecionada, as funcionalidades de cadastro, configuração e uso do PDV não estarão disponíveis. A habilitação dessa opção deve ser realizada previamente pela equipe Filt. Todas as demais configurações podem ser realizadas pelo próprio usuário, com o auxílio da documentação.
2.0 - Configurações de vendas:
Para que seja possível realizar vendas no PDV, precisamos realizar algumas configurações iniciais para realizar as vendas. Sendo estas:
2.1 - Configurar natureza de operação, consumidor final e definir parâmetros iniciais
Acesse o caminho: ERP » Configurações » PDV. Na seção ‘Vendas', é obrigatório configurar os seguintes parâmetros na seção “Vendas”:
- Natureza de Operação do PDV: Neste campo, deve ser selecionada a opção ‘VENDA DE MERCADORIA CONSUMIDOR FINAL - NFC-e', que já está cadastrada por padrão no sistema e é a única disponível para seleção.
[conteúdo visual omitido — ver página/tarefa original]
- Consumidor Final:  Neste campo, deve ser informado o cadastro de uma pessoa com a atribuição "Consumidor Final". Por padrão, o sistema não possui nenhum cliente com essa atribuição, sendo necessário realizar o cadastro manualmente.
- Para isso, acesse: ERP » Cadastros » Pessoas » Pessoa e crie um novo cadastro com a atribuição  e perfil  tributário "Consumidor Final".
- O campo CPF dessa pessoa deve ser 000.000.000-00, este cadastro servirá como o consumidor final padrão do sistema.
- Nas vendas, o CPF será informado na NFC-e/cupom fiscal apenas nos seguintes casos:
- Quando o cliente não for classificado como "Consumidor Final", ao selecionar um cadastro prévio com CPF ou CNPJ no sistema;
- Quando for classificado como "Consumidor Final", mas for preenchido um CPF/CNPJ manualmente no campo correspondente. 
[conteúdo visual omitido — ver página/tarefa original]
Ainda na seção vendas, temos alguns campos adicionais de configuração, sendo estes:
- Código Impressão: Campo para definir qual será o código que irá ser exibido na impressão da NFC-e, atualmente só temos um padrão, que é o código do item. Campo não editável;
- Qtd. Máx. de Itens no Cupom: Este campo define a quantidade máxima de itens que podem ser incluídos em um cupom fiscal, considerando todos os itens somados na NFC-e (Nota Fiscal de Consumidor Eletrônica).
- Valor Máximo: Este campo define o valor máximo que um cupom fiscal pode ter, variando conforme a unidade federativa onde a operação ocorre.
- Validar Estoque: Campo para definir se valida o estoque no momento da venda, atualmente só temos a opção ‘Sim’. Campo não editável;
- Qtd. Máx. por Item no Cupom: Este campo define a quantidade máxima permitida para cada item individualmente na NFC-e (Nota Fiscal de Consumidor Eletrônica).
- Obs.: O valor da Qtd. Máx. por Item no Cupom, não poderá ser superior a Qtd. Máx. de Itens no Cupom.
- exemplo: O cliente realiza uma compra contendo 4 unidades de arroz, 3 de feijão, 2 de açúcar e 2 de café. Embora nenhum dos produtos ultrapasse o limite máximo permitido por item (5 unidades), a soma total resulta em 11 itens no cupom. Como o limite configurado é de 10 itens por cupom, o sistema deve impedir a finalização da venda e exibir uma mensagem informando que a quantidade máxima de itens permitida por cupom foi excedida.
- Habilita Desconto no Item: Define se o campo de desconto por item está ativo e disponível para uso durante uma venda no PDV. CheckBox de seleção opcional;
- Habilita Desconto no Subtotal: Define se o campo de desconto no subtotal está ativo e disponível para uso durante uma venda no PDV. CheckBox de seleção opcional;
- Habilita Acréscimo no Item: Define se o campo de acréscimo por item está ativo e disponível para uso durante uma venda no PDV. CheckBox de seleção opcional;
- Habilita Acréscimo no Subtotal: Define se o campo de acréscimo no subtotal está ativo e disponível para uso durante uma venda no PDV. CheckBox de seleção opcional;
- Habilita Cancelamento de Item: Define se o cancelamento de item estará habilitado durante uma venda no PDV. CheckBox de seleção opcional;
- Habilita Cancelamento do Cupom: Define se o cancelamento do cupom estará disponível no histórico de cupom (opção de menu do PDV). CheckBox de seleção opcional;
- Habilita Troco em Dinheiro: Define se o campo de troco estará habilitado. Seleção opcional;
- Habilita alterar preço de venda: Define se será possível alterar o preço unitário do item diretamente na venda do PDV. CheckBox de seleção opcional;
[conteúdo visual omitido — ver página/tarefa original]
2.2 - Seção “Impressão”
Nesta seção será possível realizar as seguintes configurações para impressão:
- Mensagem Padrão Cupom: Texto opcional e padrão para mensagem do cupom, exemplo: ‘Volte sempre’. A mensagem será exibida na NFC-e, logo após as informações de tributação.
- Impressão Duplicata: Texto obrigatório para quando gerar impressão de duplicata.
[conteúdo visual omitido — ver página/tarefa original]
2.3 - Seção “Código de balança”
Nesta seção será possível realizar a configuração para a impressão do código de barras gerado por balança, com o seguinte campo para ser configurado:
- Formato de Código de Barras Gerado pela Balança: Neste campo deve ser informado o padrão da balança (por valor ou quantidade), conforme as orientações:

2 - Dígito fixo. Ex.: 2
C - Código do item. Ex 12345
V - Valor total do item com duas decimais. Ex: 000999 = R$9,99
Q - Quantidade total do item, Pode ser em Unidade(Un) ou Quantidade(Kg). Ex: 002500 = 2,500Kg
D - Dígito verificador calculado pelo padrão EAN-13
0 - (Zero) Espaço não utilizado
Exemplo código de valor = 2CCCCCCVVVVVD, 2CCCCC0VVVVVD
Exemplo código de quantidade = 2CCCCCQQQQQQD, 2CCCCC0QQQQQQD
[conteúdo visual omitido — ver página/tarefa original]
2.4 - Seção “Logo PDV”
Nesta seção, é possível definir qual logo será exibida na tela de vendas do PDV. A logo ficará visível durante o processo de venda, proporcionando uma personalização visual para a interface de vendas.
- Incluir Logo:
- Para adicionar ou alterar a logo, clique na opção ‘Incluir Logo’.
- Ao clicar, será possível selecionar a logo desejada a partir do computador do usuário.
- Resolução recomendada: 1920 x 1080 pixels, garantindo uma exibição nítida e sem distorções na tela do PDV.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2504_NMTZ
14/05/2025
Autor:  Rodrigo Rosa de Oliveira
2510
01/10/2025
Autor: Lucas Keoma Pasquali
2511
10/10/2025
Autor: Mayara Xavier Simões
