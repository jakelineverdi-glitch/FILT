---
confluence_page_id: 4987932262
confluence_versao: 2
titulo: "Vendas » Aprovação Pedido"
status: ativa
sincronizado_em: 2026-08-05T13:27:35
---

# Vendas » Aprovação Pedido

Objetivo
A rotina de aprovação de pedidos garante que cada venda siga as regras comerciais e de risco definidas pela empresa. Sempre que um pedido violar um critério configurado (por exemplo, limite de crédito, desconto acima do permitido ou preço abaixo do mínimo), ele é automaticamente direcionado para usuários aprovadores específicos, assegurando controle, rastreabilidade e conformidade do processo de vendas.
Acesso
Processos » Vendas » Aprovação Pedido
Índice
1.0 Pré-requisitos
Para utilizar a rotina de maneira efetiva, é necessário realizar previamente algumas configurações:
- Configurações  » Vendas » Regras Pedido de Venda: necessário configurar todas as regras que serão validadas para aprovação ou reprovação de um pedido;
- Configurações » Vendas » Sequência Regras: necessário configurar a sequência que as regras cadastradas seguirão na aprovação e os usuários que poderão aprovar/reprovar em caso daquela regra não ser cumprida no pedido em questão.
2.0 Aprovação Pedido
Ao acessar a rotina, a tela principal exibirá todos os pedidos pendentes para serem aprovados. Conforme as regras de aprovação, será evidenciado a seção de qual aprovação se trata, podendo ser por exemplo “Financeiro”, “Desconto”, etc., caso não existam pedidos para serem aprovados será apresentado a mensagem “Nenhum registro”. 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.1 Aprovação de pedido
Ao clicar no botão "Aprovar", uma janela será aberta com os seguintes campos:
- CPF: Preenchido automaticamente com o CPF do usuário.
- Senha: Preenchida automaticamente com a senha do usuário.
- Motivo: Campo opcional para a aprovação. Permite até 80 caracteres (letras, números e caracteres especiais como @, !, #, etc.).
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.2 Reprovação de pedido
Ao clicar no botão "Reprovar", uma janela será aberta com os seguintes campos:
- CPF: Preenchido automaticamente com o CPF do usuário.
- Senha: Preenchida automaticamente com a senha do usuário.
- Motivo: Campo obrigatório para a reprovação. Permite até 80 caracteres (letras, números e caracteres especiais como @, !, #, etc.).
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.3 Detalhes do pedido
Ao clicar na “lupa” é apresentado detalhadamente algumas informações do pedido, onde pode obter uma visão clara e antecipada das condições de pagamento antes de decidir pela sua aprovação ou reprovação. 
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o botão, é possível visualizar o seguintes dados do pedido:
- Dados da filial;
- O número do pedido;
- A data de entrega;
- A validade do pedido; 
- Dados do cliente;
- Valor;
- Desconto pontualidade por item ou no total (de acordo com a configuração aplicada);
- Margem média de lucro;
- A forma de pagamento (boleto, cartão, duplicata, etc.);
- Parcelamento;
- Primeiro vencimento;
- Último vencimento; 
- Vendedor;
- Usuário;
Também é possível visualizar as informações referente aos itens do pedido, como:
- Descrição do item;
- Quantidade comercializada;
- Valor unitário;
- Valor do desconto;
- Percentual do desconto;
- Valor total;
- Custo do produto;
- Percentual de lucro do produto; 
Ainda, é possível acessar de forma rápida o histórico financeiro do cliente, auxiliando na tomada de decisão ao optar por aprovar ou reprovar o pedido. Ao acionar o link presente no campo “Histórico financeiro” o usuário é direcionado para a tela onde é apresentado o limite de crédito, as duplicatas (a pagar e receber), as renegociações, os cheques, os adiantamentos e as compras. 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.4 Filtrar pedidos
No canto superior direito, há um botão de filtro que abre uma aba lateral para aplicar filtros aos pedidos.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Nesta aba, é possível filtrar por:
Status Pedido: existem quatro opções de status para filtrar os pedidos:
- Pendente: apresenta apenas os pedidos a serem aprovados/reprovação, essa opção está selecionada por padrão; 
[conteúdo visual omitido — ver página/tarefa original]
- Reprovado: apresenta apenas os pedidos já reprovados, organizados em seções de acordo com a data da reprovação do pedido; 
[conteúdo visual omitido — ver página/tarefa original]
- Aprovado: apresenta apenas os pedidos já aprovados. O campo "Motivo" pode ou não estar preenchido. As grades são separadas por data de aprovação.
[conteúdo visual omitido — ver página/tarefa original]
- Todos: exibe todos os pedidos, independentemente do status, separados por grades de status (Pendente, Reprovado, Aprovado) e data de aprovação/reprovação.
[conteúdo visual omitido — ver página/tarefa original]
É possível especificar ainda mais o filtro, podendo selecionar:
- Pessoa: nesse campo é possível filtrar uma pessoa específica para buscar todos os pedidos referente à mesma;
- Complemento: o campo é habilitado após selecionar um cliente no campo "Pessoa", permite filtrar por um complemento específico da pessoa selecionada; 
- Vendedor: é possível informar um vendedor específico para buscar os pedidos referente ao mesmo; 
- Data Emissão: campo para selecionar uma data específica de emissão de pedidos. 
Para realizar a filtragem de acordo com com os campos preenchidos basta clicar no botão “Filtrar”. Para remover os campos é só clicar no botão “Limpar”.
Versão do sistema documentado
Versão
Data
Autor/Revisor
2505
17/06/2025
Autor: Arthur Nedochetko dos Santos
2312
23/12/2025
Mayara Xavier Simões
