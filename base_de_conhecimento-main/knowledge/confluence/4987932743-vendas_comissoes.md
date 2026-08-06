---
confluence_page_id: 4987932743
confluence_versao: 2
titulo: "Vendas » Comissões."
status: ativa
sincronizado_em: 2026-08-05T13:27:36
---

# Vendas » Comissões.

Objetivo
Permitir o controle, cálculo e acompanhamento das comissões devidas a vendedores, representantes ou fornecedores com base nas vendas registradas no sistema. A rotina possibilita a geração das comissões por item, cliente, vendedor, grupo de produtos, entre outros critérios, conforme as regras de comissão previamente configuradas. Dessa forma, assegura-se precisão nos valores apurados e transparência em todo o processo de cálculo, conferência e pagamento.
Acesso
Processos » Vendas » Comissões
Índice
1.0 Pré-requisitos
Para realizar o lançamento de comissões, é necessário atender aos seguintes critérios:
- O vendedor, representante ou fornecedor deve estar devidamente cadastrado no sistema com todas as informações necessárias.
- As regras de comissão devem estar previamente configuradas e ativas, podendo ser definidas por item, grupo de produtos, cliente, tipo de operação, entre outros.
- O vendedor ou representante deve estar corretamente vinculado ao pedido de venda ou ao cliente, conforme as regras estabelecidas.
- As vendas devem estar finalizadas ou faturadas, garantindo que os valores das comissões sejam apurados com base em dados consolidados.
- Os itens ou serviços envolvidos devem possuir percentuais de comissão definidos nas regras comerciais.
- O usuário responsável pelo processo deve possuir as permissões adequadas para acessar e operar a rotina.
- Deve existir uma conta contábil cadastrada para lançamento de comissões, assegurando o correto vínculo financeiro e contábil no sistema.
2.0 Comissões
Ao acessar a rotina, é exibida uma tela com a listagem de todas as comissões já lançadas. Caso nenhuma comissão tenha sido gerada, a tela será exibida em branco.
Campos exibidos na tela principal:
- Código: identificação da comissão gerada.
- Gerada em: data em que a comissão foi lançada.
- Período: período de apuração da comissão.
- Vendedores: nome do vendedor vinculado à comissão.

[conteúdo visual omitido — ver página/tarefa original]
Status: identificado por cor:
- Azul: comissão em aberto;
- Vermelho: comissão fechada.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seção Comissões
Ao selecionar uma comissão já lançada, são exibidas as seguintes informações:
- Status: indica se a comissão está aberta ou fechada.
- Período: período ao qual se refere a comissão.
- Vendedor: nome do responsável pela venda.
- Valor Comissão: valor total apurado no período.
- Financeiro: número do documento financeiro gerado (adiantamento ou duplicata a pagar), conforme parametrização do cadastro do vendedor/fornecedor.
[conteúdo visual omitido — ver página/tarefa original]
Ao expandir a linha, são exibidas as notas fiscais que compõem a comissão:
- Nota: número da nota fiscal.
- Cliente: nome do cliente comprador.
- Valor Base: valor total da nota.
- Comissão Total: valor da comissão referente à nota.
[conteúdo visual omitido — ver página/tarefa original]
Ao expandir a linha da nota fiscal, são exibidos os detalhes por item:
- Item: descrição do item comercializado.
- Valor Base: valor do item na nota.
- Regra de Comissão: regra aplicada para o cálculo.
- % Comissão: percentual aplicado.
- Valor Comissão: valor da comissão gerado para o item.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Abrir ou fechar comissões
As comissões podem ser abertas ou fechadas utilizando os botões ‘Abrir’ e ‘Fechar’ no canto superior direito da tela. 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.3 Pagamento Parcial de Comissões
Dependendo da forma como as comissões são configuradas no cadastro do vendedor, o sistema pode calcular o valor da comissão com base no valor recebido das duplicatas. Para que esse comportamento seja aplicado, é necessário que a opção “De acordo com recebimento das duplicatas” esteja marcada no cadastro da pessoa vinculada como vendedor.
Com essa opção ativada, o sistema passará a considerar a baixa parcial da duplicata no momento do cálculo da comissão. Ou seja, o percentual configurado será aplicado apenas sobre o valor efetivamente recebido, e não sobre o valor total da duplicata.
Esse recurso é útil especialmente em cenários onde o recebimento ocorre em etapas, garantindo que o comissionamento do vendedor reflita exatamente o que foi pago pelo cliente até o momento. É importante ressaltar que, caso a duplicata possua valores de juros e/ou multas, esses valores precisam ser integralmente quitados em uma das baixas para que a comissão seja gerada corretamente a partir disso. Caso contrário, o sistema entenderá que o pagamento ainda está pendente, e a comissão não será calculada.
Esse comportamento garante que o comissionamento reflita os valores realmente pagos e evita distorções em cenários de recebimentos parciais ou com acréscimos financeiros.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção Novo
Para criar uma nova comissão, clique no botão ‘Novo’. Será exibida automaticamente a aba de filtros onde é necessário preencher:
[conteúdo visual omitido — ver página/tarefa original]
Será exibida automaticamente a aba de filtros onde é necessário preencher:
- Período: intervalo de datas de emissão das vendas.
- Vendedor(es): seleção dos vendedores para os quais será gerada a comissão.
[conteúdo visual omitido — ver página/tarefa original]
Após clicar em ‘Filtrar’, o sistema exibirá todas as vendas emitidas no período para os vendedores selecionados.
É necessário informar uma data de vencimento e marcar o checkbox ao lado do nome do vendedor para habilitar o botão ‘Gerar’, que efetiva a criação da comissão.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar em ‘Gerar’, a comissão será criada e o documento financeiro correspondente será gerado automaticamente.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Recálculo de comissão
Comissões já lançadas não podem ser excluídas, apenas recalculadas. Para isso:
Clique no botão ‘Novo’, selecione o mesmo período e vendedor da comissão já existente.
[conteúdo visual omitido — ver página/tarefa original]
O sistema exibirá uma mensagem informando que já existe uma comissão para esse período.
- Ao clicar em ‘Não’, a operação será cancelada.
- Ao clicar em ‘Sim’, a comissão será recalculada e atualizada conforme os dados vigentes, retornando à tela de geração de comissão.
4.0 Seção Filtros
Clicando no ícone de filtro no canto superior direito da tela, é exibida a aba lateral com os seguintes campos:
- Período: intervalo de datas da comissão.
- Data de Processamento: filtro por data de processamento.
- Vendedor: seleção de um ou mais vendedores.
- Número do Documento: permite localizar comissões associadas a notas fiscais específicas.
- Situação: opção para filtrar comissões abertas, fechadas ou ambas.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
5.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2506
18/06/2025
Autor: Maria Carolina
2510
07/08/2025
Autor: João Ricardo dos Santos
