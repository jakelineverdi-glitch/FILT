---
confluence_page_id: 4987934062
confluence_versao: 2
titulo: "Compras » Pedido de Compra"
status: ativa
sincronizado_em: 2026-08-05T13:27:40
---

# Compras » Pedido de Compra

Objetivo
O principal objetivo dessa tela é formalizar a solicitação de compra de produtos ou serviços junto a fornecedores, de forma organizada, rastreável e integrada com o restante do sistema.
Acesso
Processos » Compras » Pedido Compra
Índice
1.0 Pré-requisitos
Para utilizar a rotina de pedidos de compra de forma eficiente, algumas configurações são obrigatórias:
- Usuário com acesso à rotina.
- Na rotina Cadastros » Operações » Natureza de Operação é necessário cadastrar uma natureza de operação para o tipo de documento ‘Pedido’;
2.0 Novo pedido de compra
Acesse a rotina Processos » Compras » Pedido Compra e clique no botão “Novo” para criar um novo pedido de compra manualmente:
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seção Pedido 
Na seção 'Pedido' é necessário inserir algumas informações essenciais para criar um novo pedido de compra.
[conteúdo visual omitido — ver página/tarefa original]
- Natureza de Operação: Natureza de operação referente ao pedido de compra. Deve ser previamente cadastrada.
- Entrada/Saída: Informa se o pedido é de entrada (compra) ou saída (venda). O campo é preenchido automaticamente assim que for informada a natureza de operação.
- Situação: Permite selecionar a situação do pedido de compra: 'A pagar' ou 'Pago'.
- Criticidade: Campo exibe o nível de prioridade ou risco envolvido na não realização ou atraso do pedido. É preenchido automaticamente como ‘Normal’.
- Título: Campo para inserir um nome para o pedido de compra.
- Nº Pedido Fornecedor: Campo para inserir o número do pedido do fornecedor.
- Data de Emissão: Data de emissão do pedido de compra. Preenchido automaticamente com a data corrente (data atual do sistema) do momento da inclusão do pedido.
- Hora de Emissão: Hora de emissão do pedido de compra. Preenchido automaticamente com a hora corrente (hora atual do sistema) do momento da inclusão do pedido.
- Data de pagamento: Data de pagamento do pedido, valido para operações com pagamento em: dinheiro, cartão, cheque e adiantamento.
- Data último pagamento: Data do ultimo pagamento do pedido, valido para operações com pagamento em: boleto/duplicata. 
- Validade do Pedido: Campo para inserir a data de validade do pedido de compra.
- Safra: Campo para selecionar a safra do pedido de compra.
- Pessoa: Campo para selecionar o fornecedor.
- Complemento: Campo para selecionar o complemento do fornecedor. Caso o cadastro de fornecedor possua apenas um complemento, o campo é preenchido automaticamente.
[conteúdo visual omitido — ver página/tarefa original]
Obs: No campo acima esta demonstrado que o campo Data de pagamento virou Data último pagamento devido ter escolhido a forma de pagamento por boleto/duplicata. 
2.2 Seção Item
A seção ‘Item’ é destinada à adicionar itens ao pedido de compra. 
Ao clicar no botão ‘Adicionar’, será aberta a janela ‘Item’:
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
A aba ‘Geral’ exibe os campos referentes aos itens:
- Item: Campo para selecionar um item.
- Unidade: Exibe a unidade cadastrada no item. Preenche automaticamente de acordo com o item informado.
- Quantidade: Campo para informar a quantidade do item.
- Valor Unitário: Campo para informar o valor unitário do item.
- Desconto: Campo para informar o desconto do item (se possuir).
- Local de Estoque: Campo para selecionar o local de estoque para qual irá o item.
- Prazo de Entrega: Campo para definir uma data de prazo para a entrega do pedido de compra.
- Totais: Exibirá os valores totais do item: Total do item, Total do imposto, Frete Rateado e Valor Total.
A aba ‘Impostos’ exibe dois campos:
- Valor ICMS ST: Campo para inserir o valor de ICMS ST aplicado ao item (caso possua).
- Valor IPI: Campo para inserir o valor de IPI aplicado ao item (caso possua).
Os valores informados nesses dois campos serão somados e contabilizados no Total do imposto e no Valor Total (aba Geral).
[conteúdo visual omitido — ver página/tarefa original]
A janela ‘Item’ também apresenta os seguintes botões:
- Cancelar: Ao clicar nesse botão, a janela de item é fechada.
- Limpar: Ao acionar esse botão, todas as informações inseridas na janela de item são limpas.
- Adicionar: Adiciona o item ao pedido.
Ao clicar em ‘Adicionar’ o item é adicionado ao pedido e a janela se mantém exibida, caso seja necessário incluir mais itens. 
Depois de adicionado, o item será exibido na seção ‘Itens’:
[conteúdo visual omitido — ver página/tarefa original]
2.4 Seção Observação
A seção ‘Observação' é um campo aberto onde podem ser inseridas informações adicionais pertinentes ao pedido de compra.
[conteúdo visual omitido — ver página/tarefa original]
2.5 Seção Totais
Nesta seção são exibidos os valores totais referente aos itens adicionados ao pedido de compra. Também é possível adicionar descontos, valor e tipo do frete e tipo de rateio de frete (se aplicado).
- Valor ICMS ST: Valor total de ICMS aplicado aos itens.
- Valor IPI: Valor total de IPI aplicado aos itens.
- Valor Total Itens: Valor total dos itens.
- Desconto: Valor de desconto aplicado aos itens.
- Desconto subtotal: Campo para preenchimento em caso de desconto de subtotal aplicado ao pedido.
- Tipo do Frete Gerencial: Campo para selecionar o tipo de frete
- Tipo Rateio de Frete Gerencial: Campo para selecionar o tipo de rateio de frete (se possuir): 'Valor' ou 'Quantidade'.
- Valor do frete: Campo para inserir o valor que será cobrado pelo frete (se possuir).
- Valor Total: Exibe o valor total do pedido de compra. 
[conteúdo visual omitido — ver página/tarefa original]
2.6 Seção Faturamento
Nesta seção são exibidas as formas de pagamento do pedido de compra.
[conteúdo visual omitido — ver página/tarefa original]
2.6.1 Dinheiro
Quando a forma de pagamento for ‘Dinheiro’ essa opção deverá ser selecionada. É exibido o valor total do pedido de compra.
[conteúdo visual omitido — ver página/tarefa original]
2.6.2 Duplicata
Quando a forma de pagamento for ‘Duplicata’ essa opção deverá ser selecionada. É exibido o valor total do pedido de compra seguido dos campos:
- Forma Parcelamento: Campo para selecionar a forma de parcelamento do pedido de compra.
- Situação: Campo para selecionar a forma de pagamento do parcelamento, se será, por exemplo, boleto, cheque, carteira etc.
[conteúdo visual omitido — ver página/tarefa original]
2.6.3 Cartão
Quando a forma de pagamento for ‘Cartão’ essa opção deverá ser selecionada. É exibido o valor total do pedido de compra seguido de dois botões para selecionar se o cartão é 'Crédito' ou 'Débito'.
[conteúdo visual omitido — ver página/tarefa original]
2.6.4 Cheque
Quando a forma de pagamento for ‘Cheque’ essa opção deverá ser selecionada. É exibido o valor total do pedido de compra.
[conteúdo visual omitido — ver página/tarefa original]
2.6.5 Adiantamento
Quando houver um adiantamento lançado para o fornecedor pela rotina ERP » Processos » Financeiro » Adiantamentos esta opção pode ser utilizada como forma de pagamento total ou parcial. 
Clique no botão ‘Buscar’
[conteúdo visual omitido — ver página/tarefa original]
Serão exibidos os adiantamentos disponíveis para esse fornecedor:
[conteúdo visual omitido — ver página/tarefa original]
- Código: Código do lançamento do adiantamento.
- Pessoa: Nome do fornecedor.
- Data: Data de emissão do adiantamento.
- Valor: Valor total do adiantamento.
- Saldo: Saldo disponível do adiantamento.
- Valor a utilizar: Informe o valor que será utilizado no adiantamento.
Clique no botão ‘Confirmar' e o pagamento em adiantamento será exibido na seção 'Faturamento’
[conteúdo visual omitido — ver página/tarefa original]
- Buscar: Botão para localizar adiantamentos lançados para o fornecedor.
- Limpar: Limpa a seleção do adiantamento.
- Salvar: Confirma a utilização do adiantamento.
2.7 Seção Solicitações de Entrega
Nessa seção são selecionadas as entregas a serem realizadas para o pedido de compra.
Clique no botão ‘Adicionar' para adicionar uma nova ordem de entrega.
[conteúdo visual omitido — ver página/tarefa original]
Será exibida uma nova janela de solicitação de entrega:
- Data de Emissão: Data de emissão do pedido de compra.
- Data de Entrega: Campo para selecionar a data de entrega do pedido de compra.
- E-mail do Fornecedor: Campo para inserir o e-mail do fornecedor. 
- Itens: Dados dos itens inseridos no pedido.
- Código: Código do item.
- Item: Nome do item.
- Unidade: Unidade do item.
- Quantidade Restante: Exibe um comparativo entre a quantidade total do item e a quantidade restante do item.
- Qtd a Entregar: Campo para  informar a quantidade do item que será entregue.
- Valor unitário: Valor unitário do item.
- Valor do Pedido: Valor total do pedido.
- Valor a Entregar: Valor da ordem de entrega.
[conteúdo visual omitido — ver página/tarefa original]
Informe a quantidade que você deseja que seja entregue e clique em ‘Solicitar’.
[conteúdo visual omitido — ver página/tarefa original]
Será exibido em tela um aviso de confirmação. Se estiver de acordo, clique em ‘Sim’. Caso não esteja de acordo, clique em ‘Não’.
[conteúdo visual omitido — ver página/tarefa original]
Após confirmado, a solicitação de entrega será exibida em tela.
[conteúdo visual omitido — ver página/tarefa original]
Se quiser solicitar a entrega total do pedido, clique em ‘Solicitar Tudo’.
[conteúdo visual omitido — ver página/tarefa original]
Será exibido um aviso em tela, solicitando a confirmação. Clique em ‘Sim’ se estiver de acordo e em ‘Não’ caso não esteja.
[conteúdo visual omitido — ver página/tarefa original]
Após confirmado, a solicitação de entrega será exibida em tela.
[conteúdo visual omitido — ver página/tarefa original]
Clique no botão ‘Salvar’ para salvar o pedido. Após salvo, o pedido ficará com o status ‘Pendente’.
[conteúdo visual omitido — ver página/tarefa original]
2.8 Seção Menu
[conteúdo visual omitido — ver página/tarefa original]
- Cancelar: Cancela o pedido de compra. Somente serão cancelados pedidos que não possuírem solicitações de entrega em aberto.
- Histórico: Exibe o histórico de alterações do pedido.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Imprimir: Imprime um arquivo .pdf com o detalhamento do pedido.
[conteúdo visual omitido — ver página/tarefa original]
- Excluir: Exclui o pedido de compra. Essa opção só será exibida caso não tenha sido feita nenhuma alteração no pedido.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Edição do pedido de compra
Todos os pedidos de compra que estiverem com o status ‘Pendente’ poderão ser editados.
Selecione o pedido que deseja editar e vá até a seção 'Item'.
Clique no botão ‘Editar’:
[conteúdo visual omitido — ver página/tarefa original]
Será aberta uma janela ‘Item’ onde será possível editar as informações do item. Após realizadas as alterações, clique no botão ‘Salvar’.
[conteúdo visual omitido — ver página/tarefa original]
Será aberta a janela ‘Justificativa’, onde é obrigatório a inserção da justificativa de alteração do pedido de compra.
Após inserida  justificativa, clique em ‘Salvar’.
[conteúdo visual omitido — ver página/tarefa original]
.
A alteração será exibida no histórico de alterações em Menu » Histórico
[conteúdo visual omitido — ver página/tarefa original]
4.0 Aprovação de solicitação de entrega
Para aprovar um pedido de compra é necessário aprovar as solicitações de entrega presentes no pedido. Para isso, selecione o pedido ao qual deseja alterar o status.
Na seção ‘Solicitações de Entrega’ clique no ícone de lupa ‘Visualizar’. Será aberta uma nova janela de solicitação de entrega.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
4.1 Aprovar
A solicitação de entrega será aprovada. Será exibido um aviso em tela informando que a solicitação de entrega foi aprovada com sucesso. 
O status do pedido será alterado para ‘Aguardando entrega’.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
4.2 Reprovar
Existem duas formas de reprovação a solicitação de entrega de um pedido de compra:
Reprovação direta: Ocorre quando a solicitação de entrega ainda não foi aprovada. 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Reprovação após aprovação: Após uma solicitação de entrega ser aprovada é possível fazer a reprovação da mesma. Selecione a solicitação de entrega aprovada e clique em ‘Reprovar’.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
É possível aprovar novamente uma solicitação que foi reprovada. Para isso, basta selecionar a solicitação de entrega reprovada e clicar em ‘'Reenviar Solicitação’'.
[conteúdo visual omitido — ver página/tarefa original]
Será criada uma nova solicitação de entrega com o status ‘Aguardando Aprovação’.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Aprovação do pedido de compra
Após ser aprovada a solicitação de entrega, o pedido já está disponível para ser faturado pela rotina ERP » Processos » Movimentações Fiscais » Nota Fiscal. Assim que faturado, o pedido é aprovado automaticamente ficando com o status de ‘Totalmente entregue’.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2307
31/07/2023
Autor: Eduarda
2505
02/05/2025
Revisor: Maria Carolina
NSA
18/12/2025
Mayara Xavier Simões
