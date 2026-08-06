---
confluence_page_id: 4987920681
confluence_versao: 6
titulo: "Fórmulas » Fórmula"
status: ativa
sincronizado_em: 2026-08-05T13:27:00
---

# Fórmulas » Fórmula

Objetivo
O cadastro de fórmulas de custo é utilizado para calcular e gerenciar os custos dos produtos e serviços oferecidos. Ele é importante para que a empresa possa determinar os preços de venda dos produtos de forma adequada, levando em consideração todos os custos envolvidos .
As fórmulas de custo são usadas para calcular os custos diretos e indiretos, como materiais, mão de obra, energia, depreciação de equipamentos, entre outros. 
Vale ressaltar que as fórmulas de custos são pré configuradas, porém cada empresa pode ter sua própria fórmula de custo, dependendo das particularidades do seu negócio. Ao cadastrar ou verificar as fórmulas de custo, a empresa pode ter uma visão mais clara de todas as variáveis que possuem influencia na formação do custo, podendo tomar decisões mais acertadas em relação a preços, investimentos, redução de custos e concorrência de mercado.
Acesso
Cadastros » Fórmulas » Custo
Glossário de Ícones
 
Descrição do Processo
Como mencionado anteriormente, já existe uma pré configuração de fórmulas de custo, permitindo que o usuário as utilize, crie novas ou edite as existentes.
Veja algumas das fórmulas já cadastradas:
[conteúdo visual omitido — ver página/tarefa original]
Para realizar um novo cadastro ou editar um formulário existente, o processo é o mesmo. Ao clicar em editar no lápis ou em novo, o sistema abre uma nova tela para as parametrizações, veja abaixo:
[conteúdo visual omitido — ver página/tarefa original]
Inicialmente ao criar um novo formulário, é apresentado para o usuário a seleção do tipo de formula, ou seja, o usuário irá definir entre as opções disponível, qual o tipo de custo que irá criar o formulário.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
OBS.: esta opção não é apresentada para edições de formulários, pois o mesmo já foi definido anteriormente. 
É importante ressaltar que, para cada tipo de formulário distinto serão exibidas variáveis também distintas, desta forma a criação e edição dos formulários se tornam mais intuitivos para o usuário.
Para a edição dos formulários basta clicar sobre as variáveis e a operadores, e, desta forma, a formula irá ganhar forma e ser construída.
Fórmula de Margem de Lucro do Pedido
Foi disponibilizada uma nova variável para utilização nas fórmulas do tipo Margem de Lucro do Pedido, permitindo que o cálculo da rentabilidade considere o custo projetado do item.
Variável: Valor Custo Projetado
[conteúdo visual omitido — ver página/tarefa original]
A variável Valor Custo Projetado representa o custo futuro do item, obtido a partir da rotina Projeção Preço Venda. Seu objetivo é permitir que a fórmula de rentabilidade utilize um custo previsto para a data da operação, em vez do custo atual do cadastro do item.
Ao utilizar essa variável, o sistema realiza automaticamente o seguinte processamento:
- busca a projeção cadastrada para o item;
- identifica a data base da projeção;
- aplica os acréscimos ou descontos configurados no Parâmetro de Preço, conforme a diferença entre a data base da projeção e a data de pagamento do pedido;
- utiliza o valor obtido como custo nas expressões da fórmula.
Dessa forma, o cálculo da rentabilidade passa a refletir o custo esperado para a data da negociação, proporcionando resultados mais consistentes com o cenário projetado.
Como montar a fórmula: a rentabilidade é calculada por unidade do item. Por isso, monte a fórmula usando o Valor Unitário (o preço do item, sem desconto) — e não o Valor Total Item. A montagem recomendada é: Valor Unitário − Valor Custo Projetado − Valor Desconto. Assim, o desconto é considerado uma única vez e o resultado não muda conforme a quantidade do item.
Atenção às variáveis de total: existem três valores parecidos, com finalidades diferentes — Valor Total Item (valor da linha/item), Valor Total Pedido (soma dos itens) e Valor Total Pedido Contábil (itens + impostos + frete − desconto). Para a fórmula por unidade, use o Valor Unitário.
Onde vincular a fórmula: depois de criada, vincule-a no item, no grupo de itens ou na matriz/filial. O sistema procura nesta ordem: item → grupo → matriz/filial. Item sem custo projetado tem rentabilidade 100%, e a rentabilidade total do pedido é a média ponderada dos itens.
Teste da Fórmula
Após criação e/ou edição de um formulário, o sistema possibilita ao usuário que o mesmo teste a formula construída:
[conteúdo visual omitido — ver página/tarefa original]
e também realize simulações desta formula com as variáveis e operadores pré selecionadas. 
[conteúdo visual omitido — ver página/tarefa original]
Fórmula de pesagem de Produção Agrícola
Esta rotina permite que operadores de pesagem e contadores registrem a entrada da produção agrícola utilizando o peso real e o custo estimado por quilo. Com isso, o sistema calcula automaticamente o custo médio e mantém os custos de estoque precisos e atualizados.
Foi adicionado um card novo na tela, correspondentes as variáveis utilizadas para o cálculo do custo médio:
[conteúdo visual omitido — ver página/tarefa original]
O restante da rotina permanece igual, onde você pode clicar nas variáveis e montar a fórmula da maneira esperada. Para o cálculo do custo médio, a formula setada é: (Peso Líquido do Romaneio * (Custo estimado da saca / 60)  / Peso Líquido do Romaneio)
- Peso líquido do Romaneio: É o peso real do produto, desconsiderando qualquer tipo de embalagem, tara, impurezas. Este campo é considerado na tela de pesagem (Filt » Cadastros » Cereais » Pesagem) e é campo calculado (Peso total - tara - descontos). 
- Custo estimado da Saca: O Custo Estimado por Safra é um valor inserido manualmente na tela de Planejamento de Safra(Filt » Produtor Rural » Gestão de safra » Planejamento de safra), representando a previsão de gastos com insumos, operações, mão de obra e serviços para a safra em questão; esse campo não é calculado automaticamente pelo sistema, mas serve como referência para que você compare posteriormente o valor planejado com o custo real apurado ao longo do ciclo produtivo, auxiliando no controle financeiro e na análise de rentabilidade da produção.
[conteúdo visual omitido — ver página/tarefa original]
- O “60” na fórmula é a conversão da saca, para saber o custo por kg.
- Para realizar o cálculo de custo médio, deve-se ser inserido a formula no cadastro do tipo de pesagem que for do tipo “Pesagem de Produtor Rural“ .
- O custo médio pode ser verificado pelos relatórios de “Movimentação por item“ e “ficha de estoque“.
Configurações Necessárias
Para que a rentabilidade apareça no pedido de venda, é preciso ativar a opção "Exibir a Rentabilidade no Pedido" na rotina Configurações » Vendas » Pedido de Venda.
Vídeo
Não tem
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2303
24/02/2023
Autor: Fianco
2509
03/09/2025
Maria E. Battisti
2510
27/07/2026
Toni Roger
