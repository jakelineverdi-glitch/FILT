---
confluence_page_id: 4987928657
confluence_versao: 3
titulo: "Vendas » Regra Pedido de Venda"
status: ativa
sincronizado_em: 2026-08-05T13:27:24
---

# Vendas » Regra Pedido de Venda

Objetivo
Permitir que a empresa cadastre as regras para a aprovação de pedidos de venda, definindo as condições e variáveis mínimas necessárias para a aprovação automática de cada transação. O sistema irá permitir que a empresa defina as condições e variáveis mínimas para a aprovação automática de cada transação, com base em critérios predefinidos, como limite de crédito do cliente, entre outros.
Acesso
Configurações » Vendas » Regra Pedido de Venda
Glossário de Ícones
 
Descrição do Processo
Para cadastrar as regras do pedido de venda acessar a rotina:
[conteúdo visual omitido — ver página/tarefa original]
Operadores para a criação de fórmula:
- Igual: =
- Menor: <
- Maior: >
- Menor ou igual: <=
- Maior ou igual: >=
- Diferente: <>
As Variáveis por Campo são:
- Pedido:
- Valor do Pedido: Campo que contem o valor total do pedido.
- % Desconto Pontualidade: Campo do pedido que contém o % de desconto de pontualidade do pedido.
- Item do Pedido:
- Quantidade do item: Campo que contem a quantidade do item do pedido.
- % Desconto: Campo do pedido que contém o % de desconto do item do pedido.
- Valor de Desconto: Campo do pedido que contém o valor de desconto do item de pedido
- Financeiro:
- Valor Título em Atraso: Campo que contém o valor total dos títulos em atraso.
- Quantidade Títulos em Atraso: Campo que contém a quantidade de títulos em atraso.
- Dias em Atraso: Campo que contém a quantidade de dias do título mais atrasado.
- Dias sem Movimento: Campo que contém a quantidade de dias entre 
- Estoque:
- Saldo: Campo que contém o saldo do item. 
As variáveis por condições são: 
- Forma de Pagamento: 
- Selecionar o tipo de forma de pagamento e definir se a validação é “Quando Utilizar” ou “Quando Não Utilizar”.
- Forma Parcelamento: 
- Selecionar o tipo de forma de parcelamento e definir se a validação é “Quando Utilizar” ou “Quando Não Utilizar”.
As condições de Rotinas:
- Limite de Crédito: Quando selecionado é validado se o cliente tem limite individual ou de grupo e o valor disponível comparando com a compra.
- % Desconto Pontualidade Pedido: Faz a validação com o % de desconto de pontualidade informado no campo de Pontualidade Percentual no card Totais do pedido de venda.
- % Desconto Pontualidade Item: Faz a validação com o % de desconto de pontualidade informado no campo de Desconto Pontualidade do item no pedido de venda.
- Margem Mínima: Faz a validação da margem mínima cadastrada no item.
- Margem Esperada: Faz a validação da margem esperada cadastrada no item.
- % Desconto Máximo: Faz a validação do desconto máximo permitido configurado no cadastro de tabela de preço.
Exemplo de regras que podem ser criadas:
- Valor Mínimo Estabelecido (CONDIÇÃO) = Valor do pedido > R$ 10.000,00
- % Descontos (CONDIÇÃO)  = % Desconto > 5
- Valor Descontos (CONDIÇÃO)  = Valor Desconto > R$ 1.000,00
- Margem de Rentabilidade Miníma (CONDIÇÃO) = % Margem < 20%
- % Desconto Comercial (CONDIÇÃO) = % Descontos > % Desconto Comercial
- Dias sem Movimentações (CONDIÇÃO) = Dias Sem Movimentação > 90 dias
- Títulos em Atraso (CONDIÇÃO) = Títulos em Atraso > 1
- Forma de Pagamento (TABELA) = Cheque  Não é Permitido
- Forma de Parcelamento (TABELA) = 90 dias Não Permitido
- Limite de Crédito (ROTINA) = Executar a rotina de limite de crédito
Condições
Desconsiderar formas de pagamento à vista na regra de aprovação do pedido: caixa de seleção localizada na seção Condições, abaixo do campo Vendedor. Vem desmarcada por padrão. Serve para definir formas de pagamento que não exigem aprovação, mesmo que o pedido atenda a alguma regra.
[conteúdo visual omitido — ver página/tarefa original]
Ao marcá-la, aparece o campo Formas de Pagamento (seleção múltipla, obrigatório), que lista todas as formas de pagamento configuradas no Pedido de Venda. Uma dica explica: "As formas de pagamento selecionadas neste campo não submeterão o pedido de venda ao processo de aprovação, independente das regras configuradas".
Assim, quando o pedido usar qualquer uma das formas de pagamento escolhidas, ele não vai para aprovação por essa regra — independentemente das variáveis e condições configuradas. Ao desmarcar a caixa de seleção, o processo de aprovação volta a funcionar normalmente.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
28/04/2023
Autor: Adriano Barfknecht
2305
28/07/2026
Autor: Toni Roger
 
