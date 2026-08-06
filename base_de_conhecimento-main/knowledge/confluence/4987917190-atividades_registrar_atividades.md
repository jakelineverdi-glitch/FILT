---
confluence_page_id: 4987917190
confluence_versao: 3
titulo: "Atividades » Registrar Atividades"
status: ativa
sincronizado_em: 2026-08-05T13:28:51
---

# Atividades » Registrar Atividades

Objetivo
A rotina Registrar Atividades foi desenvolvida para que o produtor rural possa planejar atividades, registrar atividades avulsas ou efetuar o registro de atividades previamente planejadas. Essa funcionalidade permite um controle mais preciso dos custos da safra, além de possibilitar, posteriormente, a geração de comparativos entre os valores planejados e os realizados.
Acesso
App » Produtor Rural » Registrar Atividades
Índice
1.0 Pré-requisitos
Para utilizar a rotina de Registrar Atividades com total precisão de estoque e custos, é essencial que os cadastros básicos abaixo estejam realizados no sistema Web:
- Configurações de Atividades: Devem estar previamente configuradas no sistema Web, definindo as regras de operação (Lavoura ou Patrimônio) para cada tipo de atividade;
- Fazenda e Áreas/Talhões: Devem estar devidamente vinculados ao Planejamento de Safra selecionado;
- Safra e Cultivar: Cadastros ativos para vinculação aos apontamentos;
- Local de Estoque: Cadastro essencial para permitir a baixa de insumos e o recebimento de devoluções;
- Natureza de Operação: Devem existir naturezas do tipo "Apontamento" configuradas, pois elas são as responsáveis por permitir a movimentação automática de estoque (Entrada e Saída).
2.0 Descrição da rotina
Ao acessar a rotina Registrar Atividades, o usuário será direcionado para a tela principal de listagem. Nesta tela, é possível visualizar todos os registros e planejamentos já realizados, organizados por seções que facilitam a identificação rápida.
Pesquisa e Visualização
- Barra de Pesquisa: Localizada no topo da tela, permite localizar atividades específicas rapidamente.
- Seções de Atividade: Cada seção exibe informações cruciais para o produtor, como o Tipo de Atividade (ex: Pulverização), Safra, Cultura, Data de Registro e o Planejamento vinculado (se houver).
- Indicador de Status: No canto superior direito de cada seção, uma etiqueta colorida indica a situação atual daquela atividade (ex: Em andamento, Cadastrada ou Finalizada).
- Ícone de (+): Permite a inclusão de uma nova atividade.
2.1 Incluir um Registro de Atividade
Ao acionar o ícone (+), será aberta a tela para inclusão da atividade. Nesta tela, o usuário deverá preencher as informações básicas da operação:
- Planejamento de Safra: Campo de busca (ícone de lupa) para selecionar um planejamento vindo do sistema Web.
- Regra: Ao selecionar um planejamento, os campos Fazenda e Cultura serão preenchidos automaticamente e bloqueados para edição.
- Safra: Informe a safra referente à atividade. (Campo obrigatório).
- Data de Registro: Campo para informar a data do lançamento.
- Fazenda: Selecione a fazenda onde a atividade será realizada. (Campo preenchido automaticamente se houver planejamento).
- Configuração de Atividade: Selecione a configuração que define as regras da operação e a movimentação de estoque. (Campo obrigatório).
- Atividade: Selecione o tipo de operação a ser registrada. (Campo obrigatório).
- Cultura: Informe a cultura vinculada ao registro. (Campo obrigatório para lavoura).
- Descrição: Campo para adicionar especificações ou observações sobre a atividade. (Campo opcional).
- Data Inicial: Informe a data e hora de início da atividade. (Campo obrigatório).
- Data Final: Informe a previsão ou data de término da atividade. (Campo obrigatório).
Complementando o registro, a parte inferior da tela apresenta as seções para detalhamento da operação: Áreas/Talhões, Insumos, Máquinas e Serviço."
2.1.1 - Seção ‘Áreas/talhões’
Na seção ‘Áreas/talhões’ será possível incluir todas as áreas que estão vinculadas na atividade em registro. Ao clicar em ‘Novo’, serão apresentados os seguintes campos para preenchimento:
- Área/talhão: campo para selecionar uma área/talhão vinculada a atividade, será possível apenas selecionar áreas vinculadas a fazenda selecionada na tela anterior. Será obrigatório incluir ao menos uma área quando o registro for referente a apontamento de lavoura;
- Cultivar: campo para selecionar qual cultivar será/está/foi plantada naquela área. Serão apresentadas apenas cultivares vinculadas a cultura selecionada na tela anterior. Campo obrigatório;
- Percentual: campo para informar o percentual da área que foi utilizado para plantar a cultivar selecionada. Campo obrigatório;
- Área (ha): campo para informar a quantidade em hectares da área que foi utilizada para plantar a cultivar selecionada. Ao preencher o campo ‘Percentual’ será feito automaticamente o cálculo da área em hectares. Campo obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
2.1.2 - Seção ‘Insumos utilizados’
Na seção ‘Insumos’ será possível incluir todos os produtos que foram utilizados naquela atividade. Ao clicar em ‘Novo’, serão apresentados os seguintes campos para preenchimento:
- Item: campo para selecionar um item em estoque para incluir no registro. Campo obrigatório;
- Local de estoque: campo para selecionar de qual estoque será realizada a baixa dos insumos. Campo obrigatório;
- Quantidade: campo para informar a quantidade total do item que foi utilizado na área. Campo obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
Não será obrigatório inserir um insumo ao registro, entretanto, caso queira adicionar, então todos os campos são de preenchimento obrigatório para salvar a informação. 
2.1.3 - Seção ‘Máquinas utilizadas'
Na seção ‘Máquinas’ será possível incluir todas as máquinas que foram utilizadas naquela atividade. Ao clicar em ‘Novo’ serão apresentados os seguintes campos para preenchimento: 
- Patrimônio: campo para selecionar qual máquina sfoi utilizada na atividade, será possível apenas selecionar nesse campo itens que estejam com a opção ‘Imobilizado’ no campo ‘Tipo do item’ em seu cadastro. Campo obrigatório;
- Contador inicial: campo para informar o contador inicial da máquina, ou seja, quando iniciou o trabalho na área. Campo não obrigatório;
- Contador final: campo para informar o contador final da máquina, ou seja, quando encerrou o trabalho na área. Campo não obrigatório;
- Contador total: campo para informar o contador total da máquina utilizado naquela atividade. Caso preencha o contador inicial e final, esse campo será preenchido automaticamente. Campo não obrigatório;
- Valor unitário: campo para informar o valor unitário do contador da máquina utilizada. Campo não obrigatório;
- Valor total: campo para informar o valor total da máquina utilizada naquela atividade. Caso seja preenchido os campos ‘Contador total’ e ‘Valor unitário’ então será realizado o cálculo automaticamente, realizando a multiplicação entre os dois campos. Campo não obrigatório;
[conteúdo visual omitido — ver página/tarefa original]
Somente será obrigatório adicionar uma máquina quando o apontamento for de patrimônio, em apontamentos de lavoura, sua inclusão é facultativa.
2.1.4 Seção: Serviços
Nesta seção, é possível registrar serviços específicos aplicados na operação. Ao clicar no botão "Adicionar", uma janela janela será aberta com os seguintes campos:
- Serviço: Seleção do tipo de serviço utilizado na atividade. (Campo obrigatório).
- Quantidade: Informe a quantidade do serviço que foi executada (ex: horas, hectares ou unidades). (Campo obrigatório).
- Valor Unitário: Informe o valor por unidade do serviço selecionado. (Campo obrigatório).
- Valor Total: Exibe o cálculo automático do custo do serviço.
- Regra: Preenchido automaticamente através da multiplicação:
Quantidade * Valor Unitário
- Salvar: Botão utilizado para confirmar e incluir o serviço no registro da atividade.
[conteúdo visual omitido — ver página/tarefa original]
Não será obrigatório inserir um serviço ao registro, entretanto, caso queira adicionar, então todos os campos são de preenchimento obrigatório para salvar a informação. 
2.1.5 - Resumo das informações
Ao clicar em ‘Avançar, então será  apresentado um resumo das informações incluídas. Caso os dados estejam corretos, será possível concluir o registro. Caso alguma informação esteja equivocada, será possível retornar a página anterior para ajustar. Ao incluir o registro, o mesmo assumirá o status conforme o campo '% realizado’:
- De 0,01% até 99,99%: status ‘Em andamento’;
- 100,00%: status ‘Concluído’.
2.2 Registrar Atividade sobre um Planejamento
Esta funcionalidade permite registrar o que foi realmente executado em uma atividade previamente planejada. Ao selecionar um planejamento na listagem, o sistema exibirá o detalhamento dos dados previstos. O fluxo de botões e ações dependerá da Configuração da Atividade.
2.2.1 Opção: Editar Atividade
Ao acionar esta opção, o sistema abre a tela de edição, que possui o mesmo comportamento da inclusão de uma atividade avulsa (item 2.1).
- Diferencial: Os campos já virão preenchidos com os dados do planejamento, permitindo ajustes rápidos antes da execução final.
2.2.2 Fluxo de Execução (Iniciar Aplicação)
Caso a configuração da atividade preveja controle de devolução de insumos, o sistema seguirá os seguintes passos:
- Botão Iniciar Aplicação: O usuário deve clicar neste botão para indicar que a operação começou. O status mudará para "Em execução".
- Sincronismo Obrigatório: Após iniciar a aplicação, é necessário realizar o sincronismo dos dados com o sistema Web. Sem essa etapa, o sistema não permitirá o próximo passo.
- Botão Finalizar: Somente após o início da aplicação, o botão "Finalizar" ficará disponível para encerrar o registro.
2.2.3 Janela: Realizar Devolução
Ao clicar em Finalizar (em atividades com configuração de devolução), o sistema abrirá a janela de decisão:
- Finalizar com Devolução: Abre a tela para informar a quantidade de insumos que retornará ao estoque.
[conteúdo visual omitido — ver página/tarefa original]
- Finalizar sem Devolução: Conclui o registro assumindo que 100% dos insumos foram utilizados.
- Editar Atividade: Retorna à tela de edição dos dados.
- Cancelar: Fecha a janela e mantém a atividade no status atual.
[conteúdo visual omitido — ver página/tarefa original]
2.2.4 Finalização da Atividade
Ao finalizar a atividade no aplicativo, o registro assume o status "Concluído".
Para que a baixa de estoque seja processada e a tarefa seja encerrada oficialmente no sistema Web, é indispensável realizar o sincronismo dos dados. A movimentação de estoque ocorre apenas após o envio dessas informações para o servidor.
2.2.5 Edição de Atividades Finalizadas
Mesmo após a finalização e o sincronismo, o sistema permite a edição de uma atividade caso seja necessário corrigir alguma informação.
- Regressão de Status: Ao confirmar a edição de uma atividade com status "Finalizada", o registro retornará automaticamente para o status "Cadastrada".
- Estorno de Movimentações: É importante destacar que todas as movimentações de estoque (baixas e devoluções) realizadas anteriormente serão revertidas.
- Novo Ciclo: Para que a atividade volte a ser finalizada e a baixa de estoque ocorra novamente, o usuário deverá seguir o fluxo de execução completo e realizar um novo sincronismo.
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2412
02/12/2024
Autor: Marina Cristina Pissáia
2401
18/12/2024
Revisor: Marina Cristina Pissáia
2511
17/11/2025
Mayara Xavier Simões
NSA
26/12/2025
Maria Eduarda Battisti
18/03/2026
Autor: Eduardo Krause
