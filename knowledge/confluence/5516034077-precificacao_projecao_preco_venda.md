---
confluence_page_id: 5516034077
confluence_versao: 8
titulo: "Precificação  » Projeção Preço Venda"
status: ativa
sincronizado_em: 2026-08-05T13:27:48
---

# Precificação  » Projeção Preço Venda

Objetivo
a d
A rotina de Projeção Preço Venda tem como finalidade permitir que gestores comerciais calculem e projetem novos preços de venda com base no custo dos itens, garantindo uma margem adequada e um controle estratégico da rentabilidade. Essa funcionalidade é utilizada para planejar financeiramente os preços futuros, considerando projeções de custo e histórico de compras, auxiliando na tomada de decisão e no alinhamento das estratégias comerciais da empresa.
Com essa funcionalidade, gestores comerciais conseguem atuar de forma proativa, identificando oportunidades de rentabilidade e ajustando margens conforme as variações de custo previstas. O sistema garante que os dados de custo projetado sejam refletidos automaticamente no cadastro de itens, fórmulas de rentabilidade e pedidos de venda.
e Projeção Preço Venda tem como finalidade permitir que gestores comerciais calculem e 
Acesso
ERP » Processos » Precificação » Projeção Preço Venda
Pré-requisitos
- Possuir permissão de acesso à rotina
- Ter itens cadastrados no sistema
- Possuir notas fiscais de compra com dados de custo, ou seja, fórmulas de custo cadastradas e vencimentos registrados (notas fiscais com acerto financeiro a prazo)
- Ter as tabelas de preço cadastradas
- Ter parâmetros de preço configurados
Índice
1.0 Como Usar
 A rotina permite que você projete preços de venda futuros baseado no custo atual dos itens. Você pode visualizar projeções de custo e preço para diferentes períodos, além de analisar o histórico de compras. Após criar a projeção, é possível aplicar o novo preço diretamente nos cadastros da empresa ou em tabelas de preço específicas.
Acessando a Rotina e Selecionando um Item
Para iniciar uma projeção de preço:
Navegue até a rotina: ERP » Processos » Precificação » Projeção Preço Venda
A tela será dividida em três cards principais:
[conteúdo visual omitido — ver página/tarefa original]
Card "Item": Seleção do item para projeção
Card "Geração de Preços": Configuração de margem e acréscimos
Card "Projeções e Histórico": Visualização de dados calculados
Selecione um item: Use o campo de seleção no card "Item" para escolher o produto desejado
Ao selecionar um item já projetado anteriormente: Clique no botão "Carregar" para recuperar os dados da última projeção realizada. Se for a primeira projeção, os campos aparecerão vazios
Visualize informações da projeção anterior: O card "Item" exibe a data e hora da última atualização da projeção (formato: DD/MM/AAAA HH:MM:SS)
2.0 Card "Geração de Preços" - Configuração da Projeção
Este card permite que você configure os parâmetros usados no cálculo das projeções. Os principais campos são:
Campo
Descrição
Exemplo de Uso
Item
Identificação do produto (bloqueado para edição, vem do card anterior)
456 - DEFENSIVO 5L
Série/Nota Fiscal
Série e número da última nota fiscal de compra desse item selecionado (informação do histórico)
001/00123456
Fornecedor
Fornecedor da última compra registrada
ABC Distribuições LTDA
Último Vencimento
Data de vencimento da última nota fiscal (serve como data base)
30/06/2026
Margem
Percentual de margem de lucro a aplicar (pode ser em branco)
20% (para lucro de 20%)
Acréscimo Compra
Percentual de acréscimo/variação do custo ao longo do tempo
1% (custo aumenta 1% a cada 30 dias)
Acréscimo Venda
Percentual de acréscimo no preço de venda conforme o tempo passa
1% (preço sobe 1% a cada 30 dias)
Tipo de Cálculo
Escolha entre "Racional" (margem sobre preço de venda) ou "Comercial" (lucro sobre custo)
Racional ou Comercial
Custo
Valor de custo do item na última compra
R$ 145,00
3.0 Card "Projeções e Histórico" - Análise de Dados
Após preencher o card "Geração de Preços", clique em "Realizar Projeção" para visualizar os dados calculados. O card exibirá três tabelas principais:
[conteúdo visual omitido — ver página/tarefa original]
3.1 Tabela "Projeção de Custo"
Exibe como o custo do item varia ao longo de 24 meses 
(12 meses antes e 12 meses depois da data base). 
A data base sempre aparecerá no meio em negrito
- Coluna "Vencimento": Data de cada mês (DD/MM/AAAA)
- Coluna "Custo": Valor projetado do custo para aquele período
Exemplo: Se o custo atual é R$ 145,00 com acréscimo de 1%:
- 30/06/2026 (data base): R$ 145,00
- 30/07/2026 (1 mês depois): R$ 146,46
- 30/08/2026 (2 meses depois): R$ 147,94
3.2 Tabela "Projeção de Venda"
Exibe como o preço de venda sugerido varia ao longo do mesmo período de 24 meses.
- Coluna "Vencimento": Data de cada mês
- Coluna "Venda": Preço de venda sugerido para aquele período (calculado com base na margem)
Exemplo: Se a margem é 20%:
- 30/06/2026: Preço = 145,00 ÷ 0,80 = R$ 181,25
- 30/07/2026: Preço com acréscimo = R$ 183,08
- 30/08/2026: Preço com acréscimo = R$ 184,93
3.3 Tabela "Histórico de Compras"
Exibe as últimas notas de compra do item, permitindo análise comparativa com as projeções.
- Série/Nota Fiscal: Link para acessar a nota de compra original
- Fornecedor: Nome do fornecedor
- Quantidade: Quantidade comprada
- Data Entrada: Quando a compra foi registrada no sistema
- Valor Unitário: Preço pago por unidade (inclui descontos e despesas)
- Valor Total: Custo total da compra
4.0 Entendendo os Cálculos de Projeção
O sistema utiliza dois tipos de cálculo de margem. Você escolhe qual usar no card "Geração de Preços":
4.1 Tipo "Racional" (Margem sobre Preço de Venda)
A margem é calculada sobre o preço final de venda (mais comum em varejo).
Fórmula: Preço = Custo ÷ (1 - % Margem)
Exemplo Prático:
Custo: R$ 145,00
Margem desejada: 20%
Preço = 145,00 ÷ (1 - 0,20) = 145,00 ÷ 0,80 = R$ 181,25
Verificação: Lucro = 181,25 - 145,00 = 36,25
Margem = (36,25 ÷ 181,25) × 100 = 20% ✓
4.2 Tipo "Comercial" (Lucro sobre Custo)
O lucro é um valor fixo adicionado sobre o custo (mais comum em atacado).
Fórmula: Preço = Custo + (Custo × % Margem)
Exemplo Prático:
Custo: R$ 145,00
Margem desejada: 20%
Preço = 145,00 + (145,00 × 0,20) = 145,00 + 29,00 = R$ 174,00
Verificação: Lucro = 174,00 - 145,00 = 29,00
Margem sobre custo = (29,00 ÷ 145,00) × 100 = 20% ✓
4.3 Variação de Custo e Preço ao Longo do Tempo
Quando você informa "Acréscimo Compra" e "Acréscimo Venda", o sistema projeta como esses valores variam mensalmente:
- Para 12 meses no futuro: Aplica acréscimo progressivo (custo e preço aumentam)
- Para 12 meses no passado: Aplica desconto progressivo (custo e preço diminuem)
- Cada mês usa o valor anterior como base, simulando variações contínuas
5.0 Aplicando o Preço de Venda
Após criar a projeção, clique no botão "Salvar" para aplicar o novo preço. O sistema abrirá uma janela modal onde você escolherá onde aplicar o preço:
[conteúdo visual omitido — ver página/tarefa original]
Opção "Tabela de Preço"
[conteúdo visual omitido — ver página/tarefa original]
5.1 Atualiza apenas a tabela de preço selecionada.
- Selecione a tabela de preço desejada (dropdown com todas as tabelas que contêm este item)
- Selecione o período de vigência do preço (qual data de projeção deseja aplicar)
- Clique "Confirmar" para atualizar apenas essa tabela
- Se o item estiver compartilhado entre filiais, o sistema oferecerá opção de replicar o preço para as demais filiais
Opção "Item"
[conteúdo visual omitido — ver página/tarefa original]
5.2 Atualiza o preço de venda no cadastro principal do item.
- Selecione o período de vigência do preço
- Clique "Confirmar" para atualizar o preço padrão do item
- Se compartilhado entre filiais, o sistema oferecerá replicação automática
Opção "Ambos"
[conteúdo visual omitido — ver página/tarefa original]
5.3 Atualiza simultaneamente o item e a tabela de preço selecionada.
- Selecione a tabela de preço
- Selecione o período de vigência
- Clique "Confirmar"
- Uma segunda modal aparecerá para seleção das filiais de destino (se aplicável)
Aviso ao Atualizar: Se você está atualizando uma projeção já existente para o mesmo item, o sistema exibirá mensagem: "Salvar esta projeção substituirá os dados anteriores. Deseja continuar?" Escolha "Prosseguir" para confirmar ou "Cancelar" para manter os dados antigos.
6.0 Configurações Complementares do Sistema
As seções abaixo detalham como o sistema gerencia automaticamente as informações de custo projetado e rentabilidade, garantindo consistência em todo o ERP.
6.1 Campo "Custo Projetado" no Cadastro de Itens
Quando você salva uma projeção, o sistema atualiza automaticamente um campo especial no cadastro de cada item. Esse campo armazena o custo projetado para a data base da projeção mais recente.
- Localização: Cadastro do Item » Card "Preço e Custo Variáveis"
- Nome do campo: "Custo Projetado" (ao lado de "Custo Presente")
- Atualização automática: Quando você clica "Salvar" em qualquer projeção, este campo é atualizado com o valor projetado da data base
- Campo bloqueado: Você não pode editar este valor manualmente - é sempre calculado pelo sistema
- Uso no sistema: O valor é utilizado automaticamente em fórmulas de rentabilidade e cálculos de pedidos
[conteúdo visual omitido — ver página/tarefa original]
6.2 Parâmetro de Preço com Variação de Custo
Para que o sistema aplique variações de custo nos pedidos de venda conforme a data, é necessário configurar um "Parâmetro de Preço" com base para variação de custo.
Como configurar: ERP » Cadastros » Precificação » Parâmetro de Preço
[conteúdo visual omitido — ver página/tarefa original]
- Crie ou edite um parâmetro
- No card "Base para Variação (Custo)", configure:
- Base para variação: Selecione "Projeção"
- Acréscimo: Percentual de aumento do custo a cada 30 dias (ex: 1%)
- Desconto: Percentual de redução do custo a cada 30 dias (ex: 0,5%)
- Este parâmetro será utilizado automaticamente ao criar pedidos de venda
6.3 Fórmulas de Rentabilidade
A rotina trabalha com fórmulas de rentabilidade do pedido que usam o custo projetado como variável.
Como configurar: ERP » Cadastros » Fórmulas » Fórmula
[conteúdo visual omitido — ver página/tarefa original]
- Crie uma fórmula do tipo "Margem de Lucro do Pedido"
- No card "Variáveis do item", adicione a variável "Valor Custo Projetado"
- Use esta variável em suas fórmulas de cálculo de rentabilidade
- A fórmula seguirá hierarquia de aplicação: Item → Grupo → Filial/Matriz
- O resultado será exibido automaticamente no pedido de venda
7.0 Onde Selecionar a Fórmula do Custo Projetado
A fórmula de rentabilidade é responsável por definir como o sistema calcula o lucro esperado de cada item no pedido de venda. Quando você seleciona uma fórmula que inclui a variável "Valor Custo Projetado", você está instruindo o sistema a:
- Usar o custo futuro projetado (em vez do custo atual) como base para calcular a margem
- Aplicar as regras de negócio específicas da sua empresa (se a margem é sobre o preço de venda ou sobre o custo, qual percentual usar, etc.)
- Garantir consistência nos cálculos - todos os pedidos de um item, grupo ou filial seguem as mesmas regras
Sem selecionar a fórmula correta, o sistema não terá informação sobre qual método usar para calcular a rentabilidade, resultando em cálculos incorretos ou padrões que podem não refletir a realidade da sua empresa. Por isso, é importante definir a fórmula em pelo menos um dos três níveis: Item, Grupo ou Filial.
HIERARQUIA (ordem de prioridade):
1º ITEM (maior prioridade)
   Onde: ERP » Cadastros » Itens » Item
   Campo: Fórmula de Rentabilidade
   Vale para: Apenas este item
   Obs: Sobrescreve grupo e filial
[conteúdo visual omitido — ver página/tarefa original]
2º GRUPO DE ITENS
   Onde: ERP » Cadastros » Itens » Grupo de Itens
   Campo: Fórmula de Rentabilidade
   Vale para: Todos os itens do grupo
   Obs: Usado se item não tiver fórmula própria
[conteúdo visual omitido — ver página/tarefa original]
3º FILIAL/EMPRESA (menor prioridade)
   Onde: ERP » Cadastros » Empresa
   Campo: Fórmula Padrão de Rentabilidade
   Vale para: Padrão de toda a filial
   Obs: Sobrescrita por fórmula de item ou grupo
[conteúdo visual omitido — ver página/tarefa original]
7.1 Fluxo de decisão
Quando você cria um pedido:
Tem fórmula no ITEM?
    ├─ SIM → USA ESTA ✓
    └─ NÃO
         ↓
    Tem fórmula no GRUPO?
         ├─ SIM → USA ESTA ✓
         └─ NÃO
              ↓
         Tem fórmula na FILIAL?
              ├─ SIM → USA ESTA ✓
              └─ NÃO → Usa cálculo padrão
8.0 Uso em Pedidos de Venda
Quando um vendedor cria um pedido de venda, o sistema aplicará automaticamente o custo projetado conforme a data de pagamento informada no pedido.
Como funciona:
- O vendedor seleciona um item que possui projeção de preço cadastrada
- O sistema busca o custo projetado do item (conforme parâmetro de preço configurado)
- Se a data de pagamento do pedido for diferente da data base da projeção, aplica acréscimo ou desconto proporcional
- Exemplo: Se a data base é 30/06/2026 e o pedido vence em 31/08/2026 (60 dias depois), com acréscimo de 1%, o custo aplicado será aumentado em 2%
- A rentabilidade do item no pedido é calculada usando este custo projetado ajustado
Cálculo Prático no Pedido:
Data base da projeção: 30/06/2026
Custo projetado: R$ 145,00
Parâmetro: Acréscimo de 1% a cada 30 dias
Pedido com data de pagamento: 31/08/2026 (60 dias depois)
Custo aplicado no pedido = 145,00 × (1 + (1% × 2)) = 145,00 × 1,02 = R$ 147,90
A Projeção Preço Venda permite que gestores comerciais calculem e projetem novos preços de venda com base no custo dos itens, analisando o histórico de compras e as variações futuras de custo, garantindo uma margem adequada e um controle estratégico da rentabilidade para uma melhor tomada de decisão comercial.
Versão
Versão
Data
Autor/Revisor
2607
30/06/2026
Toni Roger
