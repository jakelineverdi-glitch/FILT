---
confluence_page_id: 4987938488
confluence_versao: 2
titulo: "Cereais » Lançamento de Cotação"
status: ativa
sincronizado_em: 2026-08-05T13:27:56
---

# Cereais » Lançamento de Cotação

Objetivo
Esta rotina tem como objetivo permitir que os usuários responsáveis pelo setor comercial ou de classificação cadastrem e gerenciem os períodos de vigência das cotações de produtos como grãos e insumos. O correto lançamento de cotações é fundamental para que o sistema aplique automaticamente o valor vigente nas operações de compra, venda, contratos, emissão de notas fiscais, pesagens e cálculos de cobrança de serviços. Através desta tela, é possível incluir, consultar, ordenar, filtrar e excluir lançamentos de cotação, garantindo que todas as operações do ERP reflitam sempre os preços atualizados e válidos para o período de movimentação de cada produto.
Acesso
Processos » Cereais » Lançamento de Cotação
Índice
1.0 Pré-requisitos
Para que você consiga um Lançamento de cotação no sistema, é importante garantir que o cadastro da cotação foi realizado, o cadastro pode ser feito na rotina ERP » Cadastros » Cereais » Cotação.
2.0 Lançamento de Cotação
Ao acessar a rotina mencionada acima, aparecera a seguinte tela:
[conteúdo visual omitido — ver página/tarefa original]
- Código: Identificador único da cotação no sistema (gerado automaticamente).
- Cotação: Nome ou descrição do item/serviço cotado (gerado na rotina Cadastro » Cereais » Cotação).
- Data/Hora Inicial: Data e hora em que a cotação passa a valer.
- Data/Hora Final: Data e hora em que a cotação deixa de ser válida.
- Ações: Ícone de lixeira que permite excluir a cotação cadastrada.
- Botão “Novo”: Direciona o usuário para o cadastro de uma nova cotação.
- Ícone de filtro: Permite aplicar filtros para facilitar a busca por cotações específicas.
- Ordenação de colunas: Possível ordenar por Código, Cotação, Data Inicial e Final.
- Paginação: Navegação entre páginas quando há muitos registros.
- Controle de exibição: Campo “Linhas por página” permite definir quantas cotações aparecem por vez.
No botão de filtro terão a seguinte opções:
[conteúdo visual omitido — ver página/tarefa original]
- Código: Permite pesquisar diretamente pelo código numérico da cotação. Ideal para quando o usuário já sabe o identificador exato do registro.
- Cotação: Campo do tipo combo box onde o usuário pode selecionar um item ou produto previamente cadastrado para buscar todas as cotações associadas a ele (ex: “Soja RR”, “Milho”, etc).
- Data Cotação (de → até): Permite definir um intervalo de datas para filtrar as cotações com base na sua data/hora inicial. Útil para localizar cotações ativas ou criadas dentro de um período específico.
- Botão Filtrar: Executa o filtro com os critérios preenchidos, atualizando a listagem da tela principal com os resultados encontrados.
- Botão Limpar: Apaga os valores preenchidos nos campos do filtro, retornando a tela à listagem completa de cotações.
3.0 Cadastro do Lançamento de cotação
Ao clicar no botão novo será redirecionado para a tela de cadastro de lançamento de Cotação, nela é possível registrar as condições vigentes de compra e venda de produtos, controlando o período de validade, valores e regras de tolerância de forma clara e padronizada:
[conteúdo visual omitido — ver página/tarefa original]
- Cotação: Campo de seleção obrigatória onde o usuário escolhe o item ou produto para o qual está criando a cotação (ex: Soja RR, Milho, Fertilizante).
- Data/hora inicial da cotação: Define o momento exato em que os valores da cotação começam a valer no sistema.
- Data/hora final da cotação: Determina o prazo final de validade da cotação. Após essa data, os valores deixam de ser considerados válidos.
- Valor cotado a fixar/em depósito: Valor base de referência quando o produto ainda está em depósito ou a ser fixado posteriormente.
- Valor cotado para fixação/compra do produtor: Valor utilizado para fins de compra direta do produtor, sendo aplicado na geração de notas ou contratos de aquisição.
- Valor cotado para venda: Valor usado para cálculo de venda do item ao cliente. Pode ser aplicado em operações de revenda ou fixação futura.
- Tipo tolerância: Define o tipo de tolerância que será aplicada na análise de bloqueios, podendo ser:
- Percentual (ex.: 10%)
- Valor Fixo (ex.: R$ 5,00)
- Tolerância de bloqueio: Campo numérico onde o usuário informa o limite da tolerância, conforme o tipo selecionado. Serve para controle de variações nos preços negociados, evitando desvios fora do padrão definido.
- É padrão? Campo do tipo checkbox que define se essa cotação será tratada como padrão pelo sistema. Quando marcada, essa cotação terá prioridade para seleção automática em processos operacionais.
Após realizar o preenchimento dos campos, basta clicar em “Salvar“.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2309
09/08/2023
Autor: Afonso Krupczak
2409
27/09/2024
Tiago Cenci
2507
02/07/2025
Heloize Silveira
 
