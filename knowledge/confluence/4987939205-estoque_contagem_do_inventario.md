---
confluence_page_id: 4987939205
confluence_versao: 6
titulo: "Estoque » Contagem do Inventário"
status: ativa
sincronizado_em: 2026-08-05T13:28:12
---

# Estoque » Contagem do Inventário

Objetivo
A rotina de Contagem de Inventário tem como objetivo permitir o registro, conferência e controle das quantidades físicas dos itens em estoque, comparando-as com os saldos registrados no sistema. Essa funcionalidade é essencial para garantir a acuracidade das informações de estoque, corrigir divergências entre o físico e o sistêmico, e manter a integridade dos dados contábeis, fiscais e operacionais da empresa. Também atende exigências legais, auditorias internas e boas práticas de gestão de estoques.
Acesso
Processos » Estoque » Contagem Inventário
Índice
1.0 Pré-requisitos
Para utilizar esta rotina, é necessário que o usuário possua permissão de acesso à rotina Processos » Estoque » Contagem Inventário.
Além disso, para que o fechamento da contagem gere corretamente os ajustes de estoque, é necessário que as configurações do inventário estejam previamente definidas na rotina Configurações » Estoque » Inventário, com as naturezas de operação de ajuste de estoque e as contas contábeis devidamente cadastradas.
Os itens a serem contados precisam que sua tributação detalhe as naturezas de ajuste de estoque configuradas em Configurações » Estoque » Inventário.
2.0 Tela principal
Ao acessar a rotina, será exibida a listagem com todas as contagens de inventário registradas no sistema. A listagem apresenta as seguintes colunas:
- Código: código identificador da contagem de inventário, gerado automaticamente pelo sistema;
- Data da Contagem: data e hora em que a contagem foi registrada;
- Ações: permite realizar a exclusão da contagem por meio do ícone de lixeira. Essa ação está disponível apenas para contagens que ainda estão abertas.
Cada registro da listagem apresenta uma barra de identificação colorida à esquerda, que indica o status da contagem. Ao clicar na opção 'Legendas', localizada no canto inferior esquerdo da listagem, é possível visualizar o significado de cada cor.
As colunas 'Código' e 'Data da Contagem' permitem a ordenação dos registros, em ordem crescente ou decrescente, ao clicar sobre o título da coluna. Também é possível definir a quantidade de registros exibidos por página no campo 'Linhas por página'.
Para incluir uma nova contagem, deve-se clicar no botão 'Novo'.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Filtros
Ao clicar no botão de filtro, localizado no canto superior direito da tela, será exibida uma janela que permite refinar a busca das contagens de inventário registradas. Os campos disponíveis são:
- Código: permite filtrar os registros pelo código da contagem de inventário;
- Data da Contagem: permite filtrar os registros por um período de data da contagem, informando a data inicial e a data final;
- Data do Fechamento: permite filtrar os registros por um período de data de fechamento da contagem, informando a data inicial e a data final;
- Status: lista suspensa que permite filtrar as contagens conforme sua situação. É possível selecionar entre as opções disponíveis ou manter a opção 'Todos', que exibe todas as contagens, independentemente do status.
Após preencher os campos desejados, deve-se clicar no botão 'Filtrar' para aplicar o filtro. Para remover os filtros aplicados e limpar os campos, basta clicar no botão 'Limpar'.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Nova contagem
Para iniciar uma nova contagem de inventário, deve-se clicar no botão 'Novo'. Será exibida a tela de configuração da contagem, onde são definidos os parâmetros dos itens que serão contados.
3.1 Configuração da contagem
Na tela de configuração, são definidos os parâmetros dos itens que serão considerados na contagem. Os campos disponíveis são:
- Data: apresenta a data e a hora em que a contagem foi criada. Esse campo é preenchido automaticamente pelo sistema e não pode ser editado;
- Abrangência da contagem: seleção única entre as opções que definem quais itens serão considerados:
- Todos os Itens: a contagem considerará todos os itens do local de estoque informado;
- Apenas esses Itens: a contagem considerará somente os itens selecionados manualmente no campo 'Item';
- Local de Estoque: permite selecionar o local de estoque a ser considerado na contagem. O campo conta com o botão 'Adicionar todos', que inclui todos os locais de estoque de uma só vez, independentemente da abrangência selecionada. Campo de preenchimento obrigatório;
- Grupo de Itens: permite restringir a contagem aos itens de um grupo específico. Campo de preenchimento opcional;
- Item: permite selecionar os itens que serão contados. Esse campo somente é habilitado quando a abrangência selecionada for 'Apenas esses Itens' e, nesse caso, é de preenchimento obrigatório. O campo também conta com o botão 'Adicionar todos', que inclui todos os itens de uma só vez.
Após definir os parâmetros, deve-se clicar no botão 'Processar' para que o sistema carregue a grade de contagem com os itens selecionados. Para limpar os campos preenchidos e reiniciar a configuração, basta clicar no botão 'Limpar'.
[conteúdo visual omitido — ver página/tarefa original]
3.2 Grade de contagem
Na grade de contagem, são listados os itens conforme os parâmetros definidos na configuração. A listagem é organizada de forma hierárquica, agrupando os itens primeiramente por local de estoque e, dentro de cada local, por grupo de itens. Cada agrupamento pode ser expandido ou retraído ao clicar sobre a sua linha, facilitando a navegação em contagens com muitos itens.
Para cada item listado, são apresentadas as seguintes colunas:
- Item: código e descrição do item. Ao lado da descrição, é exibido um ícone que permite acessar diretamente o cadastro do item;
- Contagem 1: campo para preenchimento da primeira conferência física do item;
- Contagem 2: campo utilizado para reconferência, em caso de divergência na primeira contagem;
- Contagem 3: campo para a última contagem possível, considerada como definitiva;
- Diferença: apresenta o resultado da comparação entre a última contagem preenchida e o saldo registrado no sistema. Para facilitar a visualização, a diferença é apresentada em cores: verde para diferença positiva (sobra), vermelho para diferença negativa (falta) e cinza para diferença igual a zero;
- Saldo do Item: apresenta o saldo do item registrado no sistema.
Ao lado de cada campo de contagem, é exibida a unidade de medida do item, conforme o seu cadastro.
[conteúdo visual omitido — ver página/tarefa original]
3.3 Itens com controle de lote
Para os itens que possuem controle de lote (itens cujo campo 'Tipo Lote' esteja configurado como 'Geral' ou 'Semente' no cadastro do item), o preenchimento da contagem funciona de forma diferenciada:
- Os campos de contagem (1, 2 e 3) desses itens ficam bloqueados para digitação direta na grade principal, sendo exibidos somente para visualização;
- Ao lado de cada campo de contagem, é exibido um ícone de atalho que, ao ser acionado, abre a janela 'Seleção de Lotes', onde as quantidades são informadas individualmente por lote;
- O campo de contagem da grade principal apresenta o valor totalizador, correspondente à soma das contagens informadas nos lotes daquele item;
- Itens que não possuem controle de lote permanecem com os campos de contagem abertos para digitação direta na grade.
Adicionalmente, os itens que possuem pedidos de venda em aberto com solicitação de entrega registrada, mas ainda não faturada, apresentam um ícone de alerta na grade principal. Ao posicionar o cursor sobre o ícone, será exibida a dica: "Unidades reservadas para entrega (pendentes de faturamento)". Esse alerta orienta o operador a incluir na contagem física também os volumes já separados para entrega, uma vez que o saldo do sistema é mantido intacto, sem dedução das reservas, evitando divergências indevidas.
[conteúdo visual omitido — ver página/tarefa original]
3.4 Janela 'Seleção de Lotes'
Ao acionar o ícone de atalho ao lado de um campo de contagem de um item com controle de lote, será exibida a janela 'Seleção de Lotes', onde são informadas as quantidades físicas contadas por lote. O título da janela indica a contagem correspondente ao campo acionado (por exemplo, 'Seleção de Lotes - Contagem 1'), e cada contagem preserva seus próprios valores, de forma independente. No cabeçalho da janela, são apresentados o código e a descrição do item, além da sua unidade de medida.
A grade da janela lista todos os lotes do item com estoque positivo, apresentando as seguintes colunas:
- Fabricação: data de fabricação do lote;
- Vencimento: data de vencimento do lote;
- Lote: número de identificação do lote;
- Origem: origem do lote;
- Solicitação de entrega: campo somente para visualização, que apresenta a quantidade do lote já separada em solicitações de entrega pendentes de faturamento. Quando não houver reserva, será exibido um traço (-). Ao lado do título da coluna, há um ícone de dica com informações sobre a funcionalidade;
- Saldo do lote: campo editável, onde deve ser informada a quantidade física contada do lote.
Os lotes contam com indicadores visuais, apresentados na legenda no rodapé da grade: o indicador laranja sinaliza o lote que vence primeiro, e o indicador vermelho sinaliza os lotes vencidos.
A janela opera em modo de contagem cega: o saldo registrado no sistema não é exibido durante o preenchimento, garantindo a integridade do processo de inventário. A quantidade apresentada na coluna 'Solicitação de entrega' serve apenas como referência de apoio. O cálculo e a exibição da diferença ocorrem somente na grade principal da rotina, após a confirmação da janela.
O campo 'Saldo final', localizado no rodapé da janela, apresenta a soma das quantidades informadas, atualizada em tempo real conforme o preenchimento. Ao clicar no botão 'Confirmar', os dados são gravados e a grade principal é atualizada com o valor totalizador. Para fechar a janela sem gravar, basta clicar no botão 'Cancelar'.
Não é obrigatório informar a quantidade de todos os lotes listados. Os lotes que permanecerem sem valor informado serão ignorados na contagem, sendo contabilizadas apenas as quantidades dos lotes que tiveram algum valor preenchido.
[conteúdo visual omitido — ver página/tarefa original]
3.4.1 Adicionar lote não listado
Abaixo da grade da janela 'Seleção de Lotes', está disponível o botão '+ Adicionar lote não listado', que permite incluir na contagem lotes do item que não possuem saldo positivo em estoque. Ao acioná-lo, será exibida a janela 'Selecionar Lotes', que lista todos os lotes registrados no sistema para o item em questão, exceto os que já estão presentes na grade da janela 'Seleção de Lotes'. A listagem apresenta as seguintes colunas:
- Selecionar: caixa de seleção que permite selecionar um ou mais lotes simultaneamente, sem limite de seleção;
- Fabricação: data de fabricação do lote;
- Vencimento: data de vencimento do lote;
- Lote: número de identificação do lote;
- Origem: origem do lote;
- Quantidade Disponível: campo somente para visualização, que apresenta a quantidade disponível do lote.
Ao clicar no botão 'Confirmar', cada lote selecionado é inserido na grade da janela 'Seleção de Lotes', e a janela de seleção é fechada automaticamente. Para fechar a janela sem adicionar os lotes, basta clicar no botão 'Cancelar'.
[conteúdo visual omitido — ver página/tarefa original]
3.5 Detalhamento de lotes na grade principal
Após informar as quantidades por lote, os itens com controle de lote apresentam, na extremidade esquerda da linha, um ícone de expansão. Esse ícone somente é exibido quando o item já possui quantidade informada em ao menos um lote. Ao acioná-lo, a linha é expandida, exibindo uma sub-grade com o detalhamento das quantidades por lote. Serão listados apenas os lotes que tiveram quantidade informada na contagem; os demais lotes do item não são apresentados na expansão.
A sub-grade apresenta as seguintes colunas:
- Lote: número de identificação do lote;
- Validade: data de vencimento do lote;
- Contagem 1, Contagem 2 e Contagem 3: campos com as quantidades informadas em cada contagem, que podem ser editados diretamente na expansão;
- Diferença: apresenta a diferença entre a última contagem preenchida e o saldo do lote;
- Saldo do lote: apresenta o saldo do lote registrado no sistema.
Ao editar as quantidades diretamente na sub-grade, os totalizadores da linha do item (Contagem 1, 2, 3 e Diferença) são recalculados em tempo real, somando os valores de todos os lotes. O ícone de atalho ao lado de cada campo de contagem do item também permite abrir a janela 'Seleção de Lotes' já posicionada na contagem correspondente.
[conteúdo visual omitido — ver página/tarefa original]
3.6 Contagem Cega (impressão)
A rotina permite a impressão de um documento em formato PDF para a realização da conferência manual, sem a visualização do saldo registrado no sistema. Esse processo é chamado de Contagem Cega e serve para evitar que os usuários sejam influenciados pelos dados atuais do sistema ao preencher as quantidades físicas.
4.0 Fechar contagem de inventário
Após concluir a contagem física, deve-se clicar no botão 'Fechar' para finalizar o inventário. Ao acionar o botão, as contagens preenchidas são gravadas automaticamente antes da finalização, não sendo necessário salvá-las previamente. Ao fechar a contagem:
- O sistema gera automaticamente as notas fiscais de ajuste de estoque, de entrada ou de saída, para corrigir as diferenças encontradas, conforme as naturezas de operação e parametrizações fiscais definidas na rotina Configurações » Estoque » Inventário;
- A contagem ficará com o status 'Fechada' e não poderá mais ser editada;
- Os ajustes impactam diretamente os saldos do estoque e, dependendo da configuração, também os lançamentos contábeis.
4.1 Ajustes para itens com controle de lote
Para os itens com controle de lote, o fechamento da contagem processa as divergências de forma individualizada por lote, garantindo a rastreabilidade das movimentações e das notas fiscais geradas:
- Diferença positiva (sobra): é gerada uma nota fiscal de entrada contemplando exclusivamente os lotes que apresentaram sobra física, registrando para cada lote a quantidade exata da sua divergência;
- Diferença negativa (falta): é gerada uma nota fiscal de saída específica para os lotes que apresentaram falta física, registrando a quantidade exata da divergência de cada lote;
- Divergência mista: quando um mesmo item apresenta sobra em um lote e falta em outro, o sistema processa as divergências separadamente, gerando nota de entrada para os lotes com sobra e nota de saída para os lotes com falta. Não é realizada a compensação entre as diferenças dos lotes;
- Diferença total igual a zero: mesmo quando a diferença total do item é zero, o sistema valida o saldo individual de cada lote. Havendo divergência entre os lotes (por exemplo, sobra em um lote e falta equivalente em outro), os ajustes são gerados normalmente. O item somente é ignorado na geração das notas quando a diferença total e a diferença de todos os seus lotes forem iguais a zero;
- Lotes adicionados manualmente: lotes incluídos durante a contagem por meio da opção 'Adicionar lote não listado' têm seu saldo inicial considerado como zero. Dessa forma, a quantidade contada é tratada integralmente como diferença positiva, compondo a nota fiscal de entrada.
As informações dos lotes (número, quantidade, data de fabricação e vencimento) são registradas nas notas fiscais geradas, garantindo a rastreabilidade fiscal das movimentações. Após o processamento, os saldos do item e de seus lotes são atualizados no estoque, igualando o saldo do sistema às quantidades confirmadas na contagem física.
Versão do sistema documentado
Versão
Data
Autor/Revisor
Maio 2023
31/05/2023
Autor: Afonso Krupczak
2506
24/06/2025
Revisor: Maria Carolina
2607
15/07/2026
Autor: Eduardo Krause
 
