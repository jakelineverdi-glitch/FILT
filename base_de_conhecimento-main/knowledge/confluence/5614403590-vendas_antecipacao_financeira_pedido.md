---
confluence_page_id: 5614403590
confluence_versao: 1
titulo: "Vendas » Antecipação Financeira Pedido"
status: ativa
sincronizado_em: 2026-08-05T13:27:36
---

# Vendas » Antecipação Financeira Pedido

Objetivo
A rotina de Antecipação Financeira de Pedido permite ao setor financeiro vincular os adiantamentos realizados pelos clientes aos seus pedidos de venda. Dessa forma, os valores recebidos antecipadamente ficam corretamente associados às vendas, garantindo a baixa financeira adequada e um controle claro de quanto de cada pedido já foi antecipado.
Acesso
ERP » Processos » Vendas » Antecipação Financeira Pedido
(A rotina fica logo abaixo do menu "Pedido Venda".)
Índice
Pré-Requisitos
Ter permissão de acesso à rotina Processos » Vendas » Antecipação Financeira Pedido.
Ter o módulo de Vendas liberado e pedidos de venda com situação Aprovado, Parcialmente entregue ou Pendente (somente esses entram na rotina).
Ter os adiantamentos do cliente já registrados no financeiro, para poder vinculá-los aos pedidos.
2.0 Buscar pedidos para antecipar
A tela é de processamento (não tem uma lista fixa) e é dividida em duas seções: Antecipação financeira (os filtros) e Pedido de venda (o resultado). No canto superior direito fica o botão Salvar. Enquanto você não clicar em Carregar, a seção "Pedido de venda" mostra uma mensagem inicial, sem dados.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seção "Antecipação financeira" (filtros)
Preencha os campos e clique em Carregar para buscar os pedidos:
Campo
Obrigatório
O que fazer
Estabelecimento
Sim
Seleção múltipla das lojas cujos pedidos você quer buscar. Já vem preenchido com a loja em que você está. Abaixo há a opção Adicionar todos, que inclui todas as filiais da empresa. Atalho para ERP » Cadastros » Empresas » Matriz/Filial.
Data inicial
Não
Filtra os pedidos pela data de emissão (início do período).
Data final
Não
Filtra os pedidos pela data de emissão (fim do período). Não pode ser anterior à data inicial.
Pessoa
Sim
Cliente para o qual os pedidos serão carregados. Atalho para ERP » Cadastros » Pessoas » Pessoa.
Carregar
—
Busca os pedidos conforme os filtros informados.
Os filtros e os resultados são mantidos ao voltar para a rotina.
2.2 Seção "Pedido de venda" (lista de pedidos)
Ao clicar em Carregar, são listados os pedidos da pessoa e das lojas escolhidas (apenas nas situações Aprovado, Parcialmente entregue ou Pendente). Cada pedido aparece em uma linha que pode ser expandida para mostrar os itens. As colunas são:
- Estabelecimento: código e nome fantasia da loja do pedido (permite ordenar).
- Código pedido: número do pedido de venda.
- Data emissão / Data pagamento: datas do pedido (permitem ordenar).
- Natureza de operação e Situação: natureza fiscal e situação do pedido (permitem ordenar).
- Valor total: valor total do pedido.
- Valor baixado: valor já baixado — corresponde às ordens de entrega do pedido que já possuem nota fiscal. Exibe "R$ 0,00" quando não há.
- Descontos: total de descontos do pedido ("R$ 0,00" quando não há).
- Valor frete: frete do pedido ("R$ 0,00" quando não há).
- Saldo financeiro: valor pendente do pedido = Valor total − Valor baixado − Descontos + Frete.
- Valor a baixar: campo editável com o valor a antecipar naquele pedido. Já vem preenchido com o saldo financeiro.
- Ações: dois botões —
- Histórico (ícone de relógio): habilitado apenas quando o pedido já tem adiantamentos vinculados.
- Gerar antecipações (ícone de arquivos): habilitado apenas quando o pedido ainda tem saldo a antecipar.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Itens do pedido
Ao expandir a linha de um pedido, são exibidos os itens vinculados, com as colunas:
- Item: código e descrição completa do item.
- Quantidade: quantidade do item no pedido.
- Quantidade cancelada e Quantidade entregue: exibidas em branco quando não houver.
- Valor unitário: valor unitário do item.
- Valor desconto unitário e Valor desconto total: descontos do item ("R$ 0,00" quando não houver).
- Valor total: valor total do item.
- Valor entregue: valor já entregue = corresponde às ordens de entrega do pedido que possuem nota fiscal ("R$ 0,00" quando não houver).
- Saldo financeiro: saldo pendente do item = Valor total − Valor entregue.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Gerar as antecipações
Ao acionar o botão Gerar antecipações de um pedido, abre-se uma janela com os adiantamentos disponíveis do cliente, para vincular ao pedido. A lista tem filtro por coluna e permite ordenar. As colunas são:
- Caixa de seleção: marca quais adiantamentos serão usados.
- Adiantamento: código do adiantamento.
- Estabelecimento: código e nome fantasia da loja do adiantamento.
- Pessoa: código e nome do cliente do adiantamento.
- Data: data de inclusão do adiantamento.
- Valor: valor do adiantamento · Saldo: saldo disponível do adiantamento.
- Valor a utilizar: quanto usar daquele adiantamento (editável apenas nos adiantamentos marcados).
- Total: na última linha, a soma dos valores a utilizar dos adiantamentos marcados.
Quais adiantamentos aparecem: apenas os com situação Disponível, das lojas do grupo empresarial em que você está. Se o cliente pertencer a um grupo de crédito, também aparecem os adiantamentos das demais pessoas do mesmo grupo. Adiantamentos totalmente reservados ou utilizados não aparecem.
Regras do "Valor a utilizar":
- Vem preenchido automaticamente com o menor valor entre o saldo do adiantamento e o saldo que falta do pedido.
- Ao marcar mais adiantamentos, o sistema recalcula para não passar do saldo do pedido (ex.: pedido com R$ 1.500,00; ao marcar adiantamentos de R$ 700 e R$ 500, o terceiro de R$ 1.000 já vem com R$ 300).
- Não é possível informar um valor maior que o saldo do adiantamento nem que o saldo restante do pedido — o sistema ajusta sozinho.
Botões da janela:
- Salvar: cria o vínculo entre o pedido e os adiantamentos marcados. Só fica disponível quando o Total for exatamente igual ao saldo a antecipar do pedido.
- Cancelar: fecha a janela sem alterar nada.
- Criar adiantamento: abre a rotina Processos » Financeiro » Adiantamentos em uma nova aba, para cadastrar um novo adiantamento.
- Recarregar adiantamentos: atualiza a lista (útil após cadastrar um novo adiantamento).
Ao salvar, o valor usado de cada adiantamento fica registrado como "Valor reservado" no card "Vínculos com pedidos" da rotina de Adiantamentos, reduzindo o saldo disponível do adiantamento. Se o pedido já estiver totalmente antecipado, o sistema avisa e não abre a janela.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Histórico e desvinculação de adiantamentos
O botão Histórico (habilitado apenas quando o pedido já tem adiantamentos vinculados) abre a janela "Histórico dos Adiantamentos", que lista os adiantamentos vinculados ao pedido. As colunas são:
- Adiantamento: código do adiantamento.
- Estabelecimento: código e nome fantasia da loja do adiantamento.
- Pessoa: código e nome do cliente.
- Data: data de inclusão do adiantamento.
- Valor reservado: valor reservado daquele adiantamento para o pedido.
- Valor utilizado: coluna exibida apenas quando o adiantamento já tem valor utilizado.
- Ações: ícone de lixeira (Desvincular adiantamento).
Desvincular: ao clicar na lixeira, o sistema pede confirmação — "Tem certeza que deseja desvincular esse adiantamento do pedido?" — com os botões Desvincular e Cancelar. Ao confirmar, o vínculo é removido, o saldo do adiantamento é restituído e o adiantamento e o pedido ficam livres para novos vínculos.
Importante: não é possível desvincular um adiantamento que já tem valor utilizado no faturamento do pedido — nesse caso o sistema exibe um aviso e mantém o vínculo.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Card de vínculo com pedidos (tela dos adiantamentos)
Na rotina ERP » Processos » Financeiro » Adiantamento, o card "Vínculos com pedidos" (que mostra os pedidos vinculados àquele adiantamento) recebeu melhorias:
- A coluna Pedido passou a permitir ordenação, e o número do pedido é um link que abre o pedido em uma nova aba.
- A opção de excluir o vínculo foi removida desta tela — a desvinculação passa a ser feita apenas pela rotina de Antecipação Financeira Pedido (seção 4.0).
- Cada pedido agora pode ser expandido: ao expandir, aparecem as notas fiscais geradas a partir daquele pedido que usaram adiantamento, com as colunas Data, Tipo de Baixa, Documento (número da nota como link), Valor e Usuário da Baixa. Se não houver notas, é exibida uma mensagem de vazio.
- O card de Histórico do adiantamento passou a mostrar apenas os documentos sem vínculo com pedido — as notas ligadas a um pedido aparecem no card de vínculos, e não mais no histórico.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
6.0 Edição de pedidos vinculados a uma antecipação
Foi criada uma permissão específica e uma regra de valor para a edição de pedidos que possuem antecipação vinculada.
Permissão "Editar pedidos com antecipação vinculada":
- Fica disponível na rotina Pedido de Venda, dentro de ERP » Cadastros » Usuários » Grupo de Usuários e também nas permissões customizadas em ERP » Cadastros » Usuários » Usuário.
- Nos grupos que já têm acesso à rotina Pedido de Venda, ela vem marcada por padrão. Ao adicionar a rotina a um novo grupo, ela vem desmarcada.
- Comportamento: para um pedido que tem antecipação vinculada, o botão Editar só fica disponível para quem tem essa permissão. Sem a permissão, ao tentar editar, o sistema mostra o aviso "Usuário sem permissão para editar pedidos com antecipação financeira.". A permissão customizada do usuário tem prioridade sobre a do grupo. Pedidos sem antecipação vinculada não são afetados por essa permissão.
Bloqueio de valor inferior à antecipação:
- Mesmo com permissão, não é possível editar o pedido deixando o valor total abaixo do total das antecipações vinculadas. Ao tentar Salvar ou Concluir, o sistema mostra o aviso "Não é possível editar o pedido para um valor inferior ao da antecipação vinculada." e não conclui a edição.
- Se o valor for aumentado (acima da antecipação), a diferença é somada à forma de pagamento. No faturamento, o acerto financeiro mostra o valor do adiantamento e o restante em duplicata/parcelas (ex.: pedido que passou de R$ 1.000 para R$ 1.500 fica com R$ 1.000 de adiantamento e R$ 500 em duplicatas).
- O vínculo do pedido com a antecipação é preservado durante toda a edição.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
7.0 Cancelamento de pedidos com antecipações vinculadas
Quando um pedido possui antecipação vinculada, o sistema bloqueia o cancelamento para evitar inconsistências nos saldos. A exceção é para pedidos com status "Parcialmente entregue", que podem ter o saldo restante cancelado e o valor não utilizado devolvido automaticamente ao adiantamento.
Bloqueio de cancelamento:
Para pedidos com status diferente de "Parcialmente entregue", ao tentar cancelar um pedido com antecipação vinculada, o sistema exibe o aviso: "Não é possível cancelar pedidos com antecipação vinculada. Desvincule a antecipação para continuar.". Após desvincular a antecipação pela rotina de Antecipação Financeira Pedido, o cancelamento fica disponível.
Cancelamento de saldo restante (Parcialmente entregue):
Pedidos com status "Parcialmente entregue" permitem cancelar o saldo remanescente sem exibir aviso de bloqueio. Neste caso, o sistema estorna automaticamente o valor não utilizado para o adiantamento, exibindo a mensagem: "Pedido com antecipações vinculadas, o valor cancelado será estornado para o saldo do adiantamento correspondente." O status do pedido passa para "Parcialmente entregue/Cancelado".
Cancelamento de nota fiscal de entrega futura:
Ao cancelar uma nota de venda entrega futura vinculada a um pedido com antecipação, o pedido é automaticamente cancelado. O sistema estorna o saldo utilizado e exclui os vínculos de antecipação, evitando reservas órfãs (valores reservados sem pedido vinculado).
[conteúdo visual omitido — ver página/tarefa original]
8.0 Faturamento de pedidos com antecipações financeiras
O sistema reconhece automaticamente quando um pedido possui antecipações vinculadas e gerencia a baixa financeira de forma correta, distribua o saldo remanescente entre as demais formas de pagamento.
Faturamento individual:
Ao iniciar o faturamento de um pedido com antecipação, a tela de acerto financeiro abre automaticamente e exibe o aviso: "Pedido contém antecipações cadastradas." O resumo do acerto mostra os adiantamentos como forma de pagamento (não editável) e distribui o saldo restante do pedido nas parcelas das demais formas, proporcionalmente.
Exemplo: pedido de R$ 1.000,00 com adiantamento de R$ 700,00 e duplicata parcelada em 30/60 dias. O acerto exibe o adiantamento de R$ 700,00 e a duplicata com parcelas de R$ 150,00 cada.
Restrições no acerto:
Os adiantamentos não podem ser editados ou removidos no acerto financeiro. Apenas as demais formas de pagamento podem ser alteradas. O botão "Voltar" fica bloqueado até que o acerto seja concluído, exibindo a mensagem: "Conclua o acerto financeiro para continuar."
Faturamento múltiplo:
Quando há múltiplos pedidos e alguns possuem antecipações, o sistema exibe: "Existem pedidos com antecipações cadastradas." Os acertos dos pedidos com adiantamento abrem em sequência para revisão.
Nota de venda entrega futura:
O mesmo comportamento ocorre ao gerar notas de venda futura. O acerto abre automaticamente com o aviso e o adiantamento como forma de pagamento não editável.
[conteúdo visual omitido — ver página/tarefa original]
9.0 Baixa do saldo do adiantamento nas notas de venda para entrega futura
Ao gerar uma nota de venda entrega futura vinculada a um pedido que possui antecipação, o saldo do adiantamento passa automaticamente de reservado para utilizado, refletindo que o valor foi efetivamente consumido pela nota.
Transferência automática:
A transferência ocorre apenas na primeira gravação da nota, evitando duplicação em resalvamentos posteriores. Se a nota for cancelada, o saldo retorna para disponível, permitindo reutilização.
Bloqueio de reutilização:
Enquanto o saldo está reservado para um pedido, ele não pode ser utilizado em outras movimentações financeiras do cliente. Apenas após a geração da nota o saldo passa para utilizado, confirmando o comprometimento.
10.0 Fim da opção de adiantamento dentro do pedido de venda
A forma de pagamento "Adiantamento" foi removida das opções disponíveis para novos pedidos de venda. O vínculo entre adiantamentos e pedidos passa a ser feito exclusivamente pela rotina de Antecipação Financeira Pedido.
Apenas para novos pedidos:
Pedidos já existentes que utilizam "Adiantamento" como forma de pagamento continuam funcionando normalmente. A mudança afeta apenas novos lançamentos. Nas naturezas de operação do tipo "Pedido", a opção "Adiantamento" não aparece mais, mesmo que a natureza fiscal vinculada a possua configurada.
Migração de dados:
Uma migration SQL remove automaticamente o vínculo de "Adiantamento" das naturezas de operação do tipo "Pedido", sem afetar pedidos históricos já criados.
11.0 Relatório de antecipações dos pedidos de venda
Novo relatório acessível em ERP » Relatórios » Vendas » Antecipação Financeira Pedidos que consolida uma visão geral de todas as antecipações vinculadas aos pedidos, mostrando saldos, movimentações e pedidos relacionados.
Acesso e filtros:
O relatório abre com um filtro lateral automático contendo:
- Empresa (obrigatório, pré-selecionado com a empresa logada)
- Estabelecimento (seleção múltipla com opção "Adicionar todos")
- Período (Data inicial — primeiro dia do mês / Data final — data atual)
- Grupo de crédito ou Pessoa (mutuamente exclusivos)
- Tipo de listagem: Somente saldo, Somente movimentação, ou Ambos
Após preencher e clicar "Filtrar", os dados carregam.
Visualização dos dados:
Os resultados exibem cards expansíveis por pessoa, listando os adiantamentos vinculados a cada uma. Cada adiantamento mostra: Estabelecimento, Código, Data lançamento, Valor reservado, Valor utilizado e Saldo utilizável. Ao expandir um adiantamento, aparecem os pedidos vinculados com Estabelecimento, Data emissão, Código do pedido e Pessoa.
Totalizador:
Ao final dos adiantamentos de cada pessoa, o relatório exibe um totalizador com:
- Saldo inicial: somatória dos saldos disponíveis anteriores ao filtro
- Créditos: soma do valor reservado + utilizado + saldo utilizável
- Débitos: soma do valor reservado + utilizado
- Saldo final: saldo inicial + créditos − débitos
Geração de relatórios:
O relatório pode ser exportado em PDF (com logo, cabeçalho, período, dados agrupados por pessoa e rodapé com data/hora e usuário) e XLSX (com estrutura análoga, sem cabeçalho/rodapé formatado). Ambos refletem os filtros aplicados e os totalizadores por pessoa.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data 
Autor/Revisor
1.0
05/08/2026
Toni Roger
