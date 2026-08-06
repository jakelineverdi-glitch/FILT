---
confluence_page_id: 4987921124
confluence_versao: 9
titulo: "Precificação » Tabela de Preço"
status: ativa
sincronizado_em: 2026-08-06T14:06:40
---

# Precificação » Tabela de Preço

Objetivo
 A funcionalidade de tabela de preço permite o cadastro, parametrização e gestão de preços praticados na venda de produtos, possibilitando aplicar regras de acréscimo, desconto ou definir manualmente os preços sugeridos para os itens selecionados. Essa tabela pode ser utilizada em processos comerciais conforme os parâmetros vinculados.
Acesso
Cadastros » Precificação » Tabela de Preço
Índice
1.0 Pré-requisitos
Acesso à rotina.
2.0 Cadastro da Tabela de Preço
Ao acessar o cadastro de Tabela de Preço, é exibido uma tela com os seguintes campos:
- Descrição: campo obrigatório para identificação da tabela.
- Parâmetros de Preço: campo destinado à associação de regras previamente configuradas pela rotina de cadastros de Parâmetro de Preço, para determinar como os preços serão ajustados automaticamente.
Após o preenchimento, clique em “Salvar” no canto superior direito para registrar a tabela.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Inclusão de Produtos

Na seção Produtos, é possível definir a política de preços a ser aplicada aos itens associados. É possível escolher entre aplicar um acréscimo percentual ou um desconto percentual sobre o valor dos produtos.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Há também o campo % Desconto Máximo, que limita o percentual de desconto que poderá ser concedido posteriormente nas negociações, servindo como um controle comercial.
[conteúdo visual omitido — ver página/tarefa original]
Para adicionar itens à tabela, clique em Adicionar Itens, o que abrirá a janela de Busca de Itens. Nessa janela, os seguintes filtros estão disponíveis para refinar a pesquisa:
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Filiais (obrigatório): define de qual filial os itens serão buscados.
- Nível do Grupo: permite selecionar a hierarquia de agrupamento dos produtos.
- Grupo: filtra os itens por grupo cadastrado.
- Marca: permite buscar itens vinculados a uma determinada marca.
- Item: campo para busca direta por um item específico.
- Carregar todos os itens: se selecionado, retorna todos os itens da filial, desconsiderando os filtros anteriores.
Após selecionar os critérios desejados, clique em “Buscar”. Os itens encontrados serão exibidos para seleção e inserção na tabela.
4.0 Parâmetros de Cálculo

Após os produtos estarem listados, o sistema permite a aplicação dos valores definidos de acréscimo ou desconto. Para efetivar a aplicação, clique em “Calcular”. Os preços dos produtos serão ajustados automaticamente com base no tipo de cálculo selecionado e os percentuais informados.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Preenchimento de Preço Sugerido

Para cada item listado, são apresentados os seguintes dados:
- Código: identificador do item no sistema.
- Descrição: nome do item.
- Preço Atual: valor vigente do item.
- Último Custo: custo mais recente registrado para o item.
- Preço Sugerido: campo editável, onde pode-se definir manualmente o valor sugerido para comercialização.
Caso o preço sugerido seja preenchido manualmente, ele terá prioridade sobre o cálculo automático. Isso permite ajustes específicos por produto, mesmo quando há regras de acréscimo ou desconto aplicadas à tabela.
[conteúdo visual omitido — ver página/tarefa original]
6.0 Replicação de Tabela de Preço entre Filiais
Na rotina de Tabela de Preço, foi incluída a opção Replicar Tabela, localizada ao lado do botão Adicionar Itens. Essa funcionalidade permite replicar uma tabela de preço já configurada para outras filiais da empresa, evitando retrabalho e garantindo a padronização das políticas comerciais.
Ao posicionar o cursor sobre o botão, será exibido o dica:
“Replicar esta tabela de preço para outras filiais.”
Ao clicar no botão Replicar Tabela, o sistema abrirá uma janela contendo:
- Filial de Origem (obrigatório): menu suspensoque lista todas as filiais vinculadas à empresa logada.
- Filiais de Destino (obrigatório): campo multiseleção que lista todas as filiais da empresa, exceto a filial selecionada como origem.
A janela também exibirá a mensagem:
“Selecione a filial de origem e as filiais de destino para replicar esta tabela de preço”.
O botão Confirmar permanecerá desabilitado até que uma filial de origem seja selecionada e ao menos uma filial de destino seja informada.
O botão Cancelar fecha a janela sem realizar alterações.
Ao confirmar, o sistema replica integralmente a tabela selecionada (descrição, parâmetros e produtos) para todas as filiais de destino, preservando regras de cálculo e vínculos configurados. Apenas itens habilitados para compartilhamento com a filial destino devem ser replicados, não sendo incluídos itens não compartilhados entre filiais.
Antes de concluir a replicação, o sistema valida:
- Duplicidade: caso já exista uma tabela idêntica na filial destino, será exibida a mensagem:
“A tabela de preços selecionada já existe nas filiais informadas.”
- Vigência do parâmetro: caso o parâmetro de preço vinculado esteja com vigência expirada (Fim da Vigência), o processo será bloqueado e será exibida a mensagem:
“A vigência do parâmetro de preço vinculado a esta tabela está vencida. A replicação não será realizada.”
[conteúdo visual omitido — ver página/tarefa original]
7.0 Exportação da Tabela de Preço
A rotina de Tabela de Preço permite exportar os dados da tabela nos formatos PDF e XLS, por meio das opções Exportar em PDF e Exportar em XLS, disponíveis no menu de três pontos da tabela.
Ao selecionar uma das opções, o sistema exibirá uma janela de configuração da exportação, contendo:
- Filial (obrigatório): campo de multiseleção que lista todas as empresas vinculadas à tabela de preço.
- + Adicionar Todos: seleciona automaticamente todas as filiais disponíveis.
- Exibir saldo: opção desmarcada por padrão. Quando habilitada, o arquivo gerado exibirá uma coluna adicional com o saldo físico de cada item, posicionada ao lado do Preço Sugerido.
O botão Confirmar gera o arquivo conforme as configurações selecionadas — no caso do PDF, o download é realizado em uma nova aba. O botão Cancelar fecha a janela sem gerar o arquivo.
Observações sobre a opção Exibir saldo:
- O saldo físico é buscado do cadastro do item (Cadastros » Itens » Item) e apresentado com as casas decimais e a unidade de medida, conforme exibido na rotina;
- Quando a opção Exibir saldo estiver habilitada, a coluna Último Custo não será exibida no arquivo;
- Caso a opção não esteja marcada, o arquivo manterá o layout padrão, sem a coluna de saldo.
[conteúdo visual omitido — ver página/tarefa original]
8.0 Seleção de itens e cópia da tabela
8.1 Caixa de seleção dos itens
A tabela de preço passou a ter uma caixa de seleção em cada item e uma no cabeçalho:
- Caixa em cada item: marca quais itens entram no cálculo do preço sugerido.
- Caixa no cabeçalho: ao marcar, seleciona todos os itens de uma vez; ao desmarcar, desmarca todos.
- A seleção é mantida enquanto você permanecer na tela.
[conteúdo visual omitido — ver página/tarefa original]
8.2 Calcular o preço sugerido apenas dos itens selecionados
Ao informar um acréscimo ou desconto e clicar em Calcular, o preço sugerido é recalculado apenas para os itens marcados. Os itens não marcados permanecem com os valores inalterados. Se nenhum item estiver marcado, o sistema mostra a mensagem "Selecione ao menos um item da tabela para calcular o preço sugerido". O recálculo segue as mesmas regras de acréscimo e desconto que já existem na rotina.
8.3 Copiar a tabela de preço
No menu de três pontos da tabela de preço há a opção "Copiar", que cria uma nova tabela a partir de uma existente:
- Permite copiar uma tabela por vez. Ao clicar em "Copiar", aparece uma janela pedindo confirmação.
- Após confirmar, abre-se uma nova aba com a cópia, já trazendo os campos de acréscimo e desconto, todos os itens e o parâmetro vinculado da tabela original.
- O preço sugerido não é copiado — no lugar dele, o sistema usa o preço de venda cadastrado de cada item. Depois de salvar, esse preço sugerido fica fixo: não muda automaticamente se o preço de venda do item for alterado depois.
- A descrição vem preenchida como "(Cópia) <nome da tabela original>" (exemplo: "Tabela teste" → "(Cópia) Tabela teste").
- Você pode editar qualquer campo ou item antes de salvar. A cópia é um registro novo e só é salva ao clicar em Salvar. Uma mesma tabela pode ser copiada quantas vezes precisar.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
9.0 Impressão Tabela vendedor
No menu de três pontos da tabela de preço, abaixo da opção "Exportar em XLS", há a opção "Tabela vendedor". Ela gera uma versão simplificada da tabela para os vendedores, exibindo apenas as informações de negociação — sem mostrar custos ou valores internos.
[conteúdo visual omitido — ver página/tarefa original]
Ao selecionar "Tabela vendedor", abre-se uma janela para você escolher:
[conteúdo visual omitido — ver página/tarefa original]
- Parâmetro de Preço (obrigatório): lista suspensa com os parâmetros vinculados àquela tabela.
- Data: três campos de data; pelo menos um é obrigatório. Uma dica informa "Selecione até 3 datas".
A janela tem os botões Confirmar e Cancelar. Ao clicar em Confirmar, o sistema recalcula o preço sugerido conforme as datas escolhidas e a Base para Variação do parâmetro selecionado, e gera o PDF. Se nenhum campo obrigatório for preenchido, o sistema mostra um aviso e não gera o PDF.
O que o PDF traz:
- Cabeçalho: dados da revenda (nome e endereço).
- Descrição da tabela de preço; a(s) data(s) base; os parâmetros vinculados; e o(s) nome(s) da(s) filial(is).
- Para cada item: código e descrição, com uma coluna de preço para cada data selecionada.
- Rodapé (em todas as páginas): data e hora da emissão, usuário e paginação.
[conteúdo visual omitido — ver página/tarefa original]
10.0 Replicação de preços entre filiais e filtro de produtos
Quando a tabela de preço está replicada em mais de uma filial e você edita algum item na filial atual, ao clicar em "Salvar" o sistema mostra a janela "Replicar entre filiais" (caso as alterações ainda não tenham sido replicadas pelo botão "Replicar Tabela"). A mensagem é: "Deseja replicar as alterações realizadas nas demais filiais vinculadas à tabela?". Os botões são:
[conteúdo visual omitido — ver página/tarefa original]
- Replicar: aplica as alterações nas demais filiais (somente os itens alterados e compartilhados entre as filiais).
- Não replicar: mantém as alterações apenas na filial atual.
Itens que não são compartilhados entre as filiais não são replicados. A janela não aparece quando a tabela tem apenas uma filial ou quando nenhum item foi alterado.
10.1 Janela "Aviso" (conflito de item em outra tabela)
Antes de replicar, o sistema verifica se algum item compartilhado já está vinculado a outra tabela de preço vigente na filial de destino. Se houver esse conflito, é exibida a janela "Aviso", que lista a tabela, o item e a filial em conflito — o nome/código da tabela é um link para abri-la. Nesse caso, o item não é replicado. Apenas alterar o valor de um item que já existe na própria tabela da filial de destino não gera esse aviso.
[conteúdo visual omitido — ver página/tarefa original]
10.2 Replicação entre empresas/estabelecimentos
A janela de replicação passou a mostrar também empresas/estabelecimentos diferentes como destino, quando o item é compartilhado entre eles, exibindo a empresa vinculada a cada filial.
10.3 Filtro de produtos
No card Produtos, ao lado do botão "Adicionar itens", há um botão de filtro que abre uma aba lateral com os campos:
- Nível do Grupo (lista suspensa) — atalho para Cadastros » Itens » Níveis de Grupo.
- Grupo de itens (lista suspensa) — filtrado pelo nível escolhido; atalho para Cadastros » Itens » Grupos.
- Marca (seleção múltipla) — atalho para Cadastros » Itens » Marcas.
- Item (seleção múltipla) — apenas itens vinculados à tabela.
Os botões são Filtrar (aplica os critérios), Limpar (remove os critérios e volta a exibir todos os itens) e X (fecha a aba sem aplicar). O filtro afeta apenas a visualização dos produtos — não altera os dados cadastrados — e mantém o último filtro aplicado durante a sessão.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2303
24/03/2023
Autor: Krupczak
2607
06/07/2026
Autor: Eduardo Krause
2608
31/07/2026
Autor: Toni Roger
