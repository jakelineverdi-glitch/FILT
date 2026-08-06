---
confluence_page_id: 4987928740
confluence_versao: 7
titulo: "Vendas » Pedido de Venda"
status: ativa
sincronizado_em: 2026-08-06T14:06:40
---

# Vendas » Pedido de Venda

Objetivo
A rotina Configurações do Pedido de Venda tem como objetivo centralizar e parametrizar o comportamento da tela de pedidos de venda, permitindo adequar o processo comercial às regras e práticas da empresa. Por meio desse cadastro, é possível definir padrões de cliente, condições de pagamento, regras de frete, comissão, descontos, validade do pedido e outros parâmetros que impactam diretamente na emissão, no controle e no fluxo operacional dos pedidos. Essa configuração garante padronização, agilidade e redução de erros nos lançamentos.
Acesso
Configurações » Vendas » Pedido de Venda
Índice
1.0 Pré-requisitos
Acesso à rotina.
2.0 Configurações do Pedido de Venda
Ao acessar a rotina, é exibida a tela de configurações gerais de pedido de venda. Nessa tela serão realizadas as definições referente a forma como o pedido de venda trabalhará na empresa.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seção “Pedido”
Na primeira seção das configurações do pedido, será possível configurar as informações básicas do pedido de venda. Os campos para preenchimento serão:
- Cliente Consumidor Padrão: opção ara definir um cliente que será utilizado como padrão na abertura de pedidos de venda. Campo de preenchimento opcional;
- Complemento Cliente Consumidor Padrão: caso seja selecionado um consumidor padrão, será possível selecionar qual complemento desse cliente será o padrão na abertura dos pedidos de venda. Campo de preenchimento condicional; 
- Tipo Desconto Pontualidade: é possível selecionar o tipo de desconto de pontualidade será utilizado, caso a empresa deseje trabalhar com essa opção. É necessário que o desconto esteja previamente cadastrado na rotina Cadastros » Financeiro » Descontos e a opção de pagamento esteja definida como “Pontualidade”. Campo de preenchimento opcional; 
- Aplicar desconto de pontualidade: essas opções apenas estarão visíveis caso seja selecionada uma opção no campo “Tipo Desconto Pontualidade”. Esse campo define se o desconto será aplicado no valor total do pedido ou individualmente por item.
- “Valor Total”: os campos referente ao desconto por pontualidade individualmente por item serão bloqueados na tela do pedido de venda;
- “Item”: os campos referente a pontualidade no total serão bloqueados na tela do pedido de venda.
- Forma de Parcelamento: é possível selecionar qual(is) forma(s) de pagamento estarão disponíveis no pedido de venda. É possível selecionar uma ou mais forma. Campo de preenchimento opcional; 
- Tipo do Frete Padrão: é possível configurar um tipo de frete padrão que será utilizado nos pedidos (CIF, FOB, etc.). Campo de preenchimento opcional; 
- Natureza de Operação Padrão: é possível configurar uma natureza de operação que será carregada automaticamente nos novos pedidos de venda, podendo ser alterada manualmente no pedido. Campo de preenchimento opcional;
- Imprimir Automaticamente Ordem de Entrega: caso essa opção seja selecionada será realizada a emissão automática da ordem de entrega ao salvar o pedido;
- Utiliza Apenas Itens com Tabela de Preço no Pedido: caso essa opção seja selecionado será restringido a inclusão de itens no pedido de venda, sendo possível apenas vincular itens que estão relacionado a uma tabela de preço;  
- Exibir o Desconto Máximo do Item no Pedido: caso essa opção esteja selecionada, será exibido na tela de pedido o percentual de desconto máximo configurado para o item;
- Exibir a Rentabilidade no Pedido: com essa opção selecionada, a rentabilidade dos itens e geral do pedido será evidenciada na tela do pedido de venda.
- Bloquear alteração de pagamento no faturamento: ao selecionar essa opção não será possível editar o tipo de acerto financeiro no faturamento do pedido de venda.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Seção “Validade do Pedido”
- Validade do Pedido: define a validade do pedido, podendo ser configurada em dias a partir da emissão ou vinculada à data de pagamento.
- “Contagem de Dias”: define uma quantidade de dias, após a emissão do pedido, para o mesmo ser válido. Ao selecionar essa opção, será evidenciado um novo campo para preencher a quantidade de dias; 
- “Utiliza a Data de Pagamento”: com essa opção habilitada, a data de vencimento do pedido sempre será a data de pagamento do pedido em questão. Se essa opção estiver selecionada, na seção “Abertura do pedido” o campo “Data de pagamento” será sempre exibido e será obrigatório, não podendo desmarcar essa opção. 
[conteúdo visual omitido — ver página/tarefa original]
2.3 Seção “Abertura do Pedido”
Nessa seção é possível configurar quais campos serão exibidos na tela de abertura do pedido de venda e quais desses campos serão obrigatórios (caso sejam apresentados). É possível selecionar os campos: 
- Parâmetro de Preço
- Forma de Pagamento
- Data de Pagamento
- Data de Previsão de Entrega
- Vendedor
- Safra
[conteúdo visual omitido — ver página/tarefa original]
2.4 Seção "Condições"
Na seção Condições são definidos os filtros que determinam a quais pedidos a regra se aplica. Os campos disponíveis são:
- Grupo Empresarial: restringe a aplicação da regra a um grupo empresarial específico. Campo de preenchimento opcional;
- Filiais: restringe a aplicação da regra às filiais selecionadas. Campo de preenchimento opcional;
- Pessoa: restringe a aplicação da regra a clientes específicos. Campo de preenchimento opcional;
- Vendedor: restringe a aplicação da regra aos vendedores selecionados. Campo de preenchimento opcional;
- Desconsiderar formas de pagamento à vista na regra de aprovação do pedido: opção que permite liberar automaticamente pedidos que utilizem determinadas formas de pagamento, sem submetê-los ao processo de aprovação (detalhado no item 2.4.2). Campo de preenchimento opcional;
- Formas de Pagamento: campo exibido apenas quando a opção acima estiver marcada, onde são selecionadas as formas de pagamento que serão desconsideradas. Campo de preenchimento obrigatório quando exibido
[conteúdo visual omitido — ver página/tarefa original]
2.4.1 Desconsiderar formas de pagamento à vista na regra de aprovação do pedido
Objetivo: permitir configurar formas de pagamento à vista que não devem exigir aprovação, mesmo quando o pedido atender alguma regra de aprovação. Dessa forma, pedidos de baixo risco — normalmente quitados no ato — são liberados imediatamente, e o controle permanece apenas sobre as operações que realmente exigem validação.
Como funciona:
- A opção "Desconsiderar formas de pagamento à vista na regra de aprovação do pedido" fica localizada na seção Condições, logo abaixo do campo Vendedor;
- Por padrão, a opção vem desmarcada, e o campo Formas de Pagamento permanece oculto;
- Ao marcar a opção, é exibido o campo Formas de Pagamento, do tipo autocomplete e com seleção múltipla, que lista todas as formas de pagamento disponíveis nas Configurações do Pedido de Venda;
- O campo Formas de Pagamento é de preenchimento obrigatório quando a opção estiver marcada — não é possível salvar a regra sem selecionar ao menos uma forma;
- As formas já selecionadas não voltam a ser sugeridas na lista do autocomplete;
- O campo apresenta o tooltip informativo: "As formas de pagamento selecionadas neste campo não submeterão o pedido de venda ao processo de aprovação, independente das regras configuradas";
- Ao desmarcar a opção, o campo deixa de ser exibido e, ao salvar, a lista de formas de pagamento é limpa.
Comportamento na aprovação do pedido:
- Todo pedido de venda que utilizar qualquer uma das formas de pagamento selecionadas não será submetido à aprovação por essa regra, independentemente:
- das variáveis configuradas na regra;
- das condições por campo ou por rotina.
- Pedidos que utilizarem formas de pagamento não selecionadas seguem normalmente o fluxo de aprovação;
- Com a opção desmarcada, o comportamento do processo de aprovação permanece inalterado em relação ao funcionamento atual;
- Em pedidos avaliados por várias regras, apenas a regra que possui a desconsideração configurada é dispensada — as demais continuam sendo avaliadas normalmente.
Atenção: a dispensa da aprovação vale para todas as variáveis da regra, incluindo valor do pedido, % de desconto, desconto máximo, desconto de pontualidade (item e pedido), quantidade do item, valor e quantidade de títulos em atraso, dias em atraso, saldo do estoque, limite de crédito, margem mínima e margem esperada.
2.4.2 Exemplos de uso
- Desconto acima do permitido em pagamento à vista: com a forma de pagamento Dinheiro configurada para ser desconsiderada, um pedido criado com desconto acima do limite da regra não exige aprovação;
- Cliente com títulos em atraso: com a regra "valor de títulos em atraso maior que R$ 1.000,00 exige aprovação", um pedido pago em PIX (forma desconsiderada) é liberado sem aprovação;
- Múltiplas formas de pagamento: é possível selecionar, por exemplo, Dinheiro, PIX, Cartão, Cheque e Adiantamento. Pedidos com essas formas são liberados automaticamente; pedidos a prazo continuam passando pela aprovação;
- Limite de crédito: um pedido que ultrapassa o limite de crédito do cliente, mas é pago com forma desconsiderada, não é enviado para aprovação.
2.5 Seção “Regras de Comissão”
Nessa seção é possível configurar o básico referente às regras de comissão das vendas, sendo possível configurar:
- Fórmula de Comissão: define a fórmula que será aplicada para cálculo automático das comissões de vendas.
- % de Comissão: percentual da comissão que será calculado com base na fórmula definida.
- Gerar Comissão em Cheque: define em que momento será gerada a comissão em uma venda feita com pagamento em cheque.
- “Recebimento”: com essa opção selecionada, ao receber o cheque a comissão já será gerada; 
- “Compensação”: com essa opção selecionada, a comissão somente será gerada quando o cheque for de fato compensado.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2304
26/04/2023
Autor: Krupczak
2509
11/09/2025
Revisor: Maria Carolina
11/06/2026
Autor: Eduardo Krause
2510
05/08/2026
Autor: Toni Roger
 
