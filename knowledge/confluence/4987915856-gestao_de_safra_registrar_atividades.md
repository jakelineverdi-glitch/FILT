---
confluence_page_id: 4987915856
confluence_versao: 7
titulo: "Gestão de Safra » Registrar Atividades"
status: ativa
sincronizado_em: 2026-08-05T13:26:35
---

# Gestão de Safra » Registrar Atividades

Objetivo
A rotina 'Registrar Atividades' visa permitir que o produtor rural registrar precisamente as atividades realizadas em sua safra, garantindo o correto apontamento dos custos associados a cada etapa do processo produtivo. Com isso, será possível agregar os custos diretamente à safra correspondente, promovendo uma gestão eficiente e transparente das despesas relacionadas ao ciclo produtivo.
Acesso
Produtor rural » Gestão de safra » Registrar Atividades
Índice 
1.0 Pré-requisitos
- Cadastros » Itens » Safra: Esta rotina é utilizada para realizar o cadastro das safras que serão trabalhadas no sistema, permitindo a identificação do período agrícola ao qual as atividades e planejamentos estarão vinculados. A safra representa o ciclo produtivo, normalmente associado a um intervalo de datas e a uma cultura específica, servindo como base para organização das operações agrícolas.
- Cadastros » Item » Local de Estoque: Registrar os locais onde os itens serão armazenados, permitindo a organização do estoque físico.
- Cadastros » Patrimônio » Bens: Esta rotina é utilizada para realizar o cadastro dos bens patrimoniais vinculados à fazenda, como máquinas, implementos, veículos e demais equipamentos utilizados nas operações agrícolas. O cadastro dos bens permite manter o controle estruturado dos ativos da propriedade, registrando suas principais informações cadastrais e operacionais.
- Produtor Rural » Propriedades » Cadastro de Fazendas: Esta rotina permite o cadastro das fazendas vinculadas ao produtor rural, possibilitando o controle individualizado das propriedades onde as atividades agrícolas serão executadas. No cadastro da fazenda são registradas informações cadastrais e operacionais que identificam a propriedade, como localização, área total e demais dados necessários para gestão.
- Produtor Rural » Propriedades » Cadastro de áreas talhões: Esta rotina é destinada ao cadastro dos talhões pertencentes a uma fazenda previamente cadastrada. O talhão representa a subdivisão da área produtiva, permitindo um controle mais detalhado das operações agrícolas. Ao cadastrar os talhões, o usuário define as áreas específicas onde serão realizadas as atividades da safra, possibilitando planejamento, apontamento e acompanhamento técnico e produtivo por área.
- Produtor Rural » Gestão de Safra » Planejamento: Esta rotina é utilizada para realizar o planejamento das atividades que serão executadas em determinada safra, vinculando fazendas, talhões e culturas às operações previstas.
- Produtor Rural » Gestão de Safra » Configuração de atividade: Esta rotina permite configurar os tipos de atividades que poderão ser registradas na gestão da safra. Nela são definidos os parâmetros e características de cada atividade, como descrição, categoria e possíveis vínculos operacionais.
- Produtor Rural » Gestão de Safra » Cadastro de atividade: Esta rotina é responsável pelo registro efetivo das atividades realizadas durante a safra nos respectivos talhões. Por meio dela, o usuário informa os dados da operação executada, vinculando a atividade previamente configurada ao planejamento da safra, à fazenda e ao talhão correspondente.
2.0 Listagem de atividades registradas
Esta é a tela de listagem da rotina Registrar Atividades, pertencente ao módulo Produtor Rural. Ela permite visualizar, cadastrar e excluir registros de atividades realizadas na lavoura ou relacionadas a patrimônio.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Botões de ação
Localizados no canto superior direito da tela:
- Novo: permite iniciar o cadastro de uma nova atividade.
- Filtro: possibilita aplicar filtros para refinar os registros exibidos na listagem, como safra, cultura, fazenda, atividade e período.
[conteúdo visual omitido — ver página/tarefa original]
2.1.1 Filtro
O painel de filtros permite refinar os registros exibidos na tela de listagem de Registrar Atividades, facilitando a localização de atividades específicas conforme os critérios informados.
- Código: Permite filtrar os registros pelo código da atividade. Ao informar um código, o sistema retorna apenas o registro correspondente ou registros que atendam ao valor informado 
- Safra: Permite selecionar a safra vinculada às atividades. Ao escolher uma safra, a listagem será atualizada exibindo apenas as atividades registradas na safra selecionada.
- Data registro: Permite filtrar as atividades pela data de registro.
Pode ser utilizado para localizar atividades cadastradas em uma data específica ou dentro de um período, conforme comportamento padrão do sistema.
- Cultura: Permite selecionar a cultura agrícola associada à atividade, como soja, feijão, entre outras.
Ao aplicar este filtro, o sistema exibe apenas atividades vinculadas à cultura selecionada.
- Fazenda: Permite filtrar as atividades pela fazenda onde foram realizadas. A listagem será ajustada para exibir somente registros relacionados à fazenda selecionada.
- Configurações de atividades: Permite selecionar a configuração de atividade utilizada no registro. Ao aplicar o filtro, apenas as atividades que utilizam a configuração selecionada serão exibidas.
- Atividade: Permite filtrar pelo tipo de atividade executada, como adubação de cobertura, pulverização, análise de solo ou reparo. O sistema retorna apenas os registros correspondentes à atividade selecionada.
- Status da atividade: filtra atividades pelo status do registro. Ao selecionar um status, a listagem exibirá apenas as atividades que se encontram na situação escolhida.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Tabela de listagem
A tabela apresenta os registros de atividades já cadastrados no sistema.
Cada linha da tabela representa uma atividade registrada.
2.2.1 Colunas da tabela
- Código: Identificador único do registro da atividade.
- Safra: Safra vinculada à atividade registrada.
- Data registro: Data em que a atividade foi registrada no sistema.
- Cultura: Cultura agrícola associada à atividade, quando aplicável.
- Fazenda: Fazenda onde a atividade foi executada.
- Configuração de atividade: Configuração utilizada no registro da atividade, como lavoura com ou sem devolução ou apontamento de patrimônio.
- Atividade: Descrição da atividade realizada, como pulverização, adubação de cobertura, análise de solo ou reparo.
- Ações: Permite excluir o registro da atividade, conforme regras e permissões do sistema.
2.2.2 Indicadores visuais de status
À esquerda de cada linha da tabela é exibida uma barra vertical colorida que representa o status da atividade, como cadastrada, em aplicação ou concluída onde:
- cadastrada: cinza.
- em aplicação: amarelo.
- concluída: verde.
2.2.3 Paginação
Localizada no rodapé da tabela, contém:
- Indicação do intervalo de registros exibidos e do total de registros
- Controles de navegação entre páginas
- Opção de configuração da quantidade de linhas exibidas por página
3.0 Seção 'Apontamento' 
---
Ao clicar em 'Novo', o sistema abrirá uma tela onde será possível o cadastro de uma nova atividade:
- Configuração de atividade: Primeiro campo do cabeçalho e responsável por definir o comportamento dos demais campos do registro. Por meio dessa seleção, o sistema identifica o tipo da atividade que está sendo executada (Lavoura ou Patrimônio), definindo se ela será direcionada ao patrimônio ou à lavoura, bem como se haverá aplicação de insumos vinculada à operação. A configuração também estabelece como será realizada a devolutiva dos insumos ao final da aplicação, quando aplicável. A partir dela, o sistema determina, por exemplo, se o campo Planejamento será habilitado e obrigatório e se os campos Fazenda e Cultura serão preenchidos automaticamente. Campo obrigatório.
- Safra: Utilizado para selecionar a safra referente ao registro de atividades. Além de identificar o ciclo produtivo da atividade, a safra selecionada serve como filtro base para a listagem do campo Planejamento, ou seja, somente os planejamentos vinculados à safra informada serão apresentados. Ao alterar a safra, a listagem do campo Planejamento é atualizada automaticamente. Campo obrigatório.
- Planejamento: Campo destinado a vincular o registro de atividade a um planejamento de safra previamente cadastrado. Seu comportamento depende do tipo definido na Configuração de atividade:
- Quando a Configuração de atividade for do tipo Lavoura, o campo fica habilitado e obrigatório, e exibe apenas os planejamentos vinculados à safra selecionada. Ao informar o planejamento, os campos Fazenda e Cultura são preenchidos automaticamente conforme os dados do cadastro do planejamento, ficando bloqueados para edição manual a fim de preservar a integridade do vínculo.
- Quando a Configuração de atividade for do tipo Patrimônio, o campo permanece desabilitado, não obrigatório e sem permitir preenchimento.
- Ao alterar a Configuração de atividade de Lavoura para Patrimônio, eventual valor preenchido no campo Planejamento é limpo automaticamente. Ao alterar de Patrimônio para Lavoura, o campo permanece vazio até nova seleção do usuário, respeitando a safra já informada.
 Esse comportamento garante maior padronização no lançamento das atividades, reduz inconsistências no preenchimento e aumenta a confiabilidade dos dados utilizados em áreas, variedades, custos e produtividade.
- Fazenda: Utilizado para identificar a fazenda vinculada ao registro de atividades. Em atividades do tipo Lavoura, quando houver Planejamento informado, o campo é preenchido automaticamente com a fazenda vinculada ao planejamento e fica bloqueado para edição manual, evitando divergência entre planejamento e fazenda. Em atividades do tipo Patrimônio, o campo não é obrigatório e permite preenchimento manual ou permanência em branco, conforme a necessidade operacional.
- Cultura: Utilizado para identificar a cultura vinculada ao registro de atividades. Em atividades do tipo Lavoura, quando houver Planejamento informado, o campo é preenchido automaticamente com a cultura do planejamento e fica bloqueado para edição manual. Em atividades do tipo Patrimônio, o campo não é obrigatório e fica disponível apenas para preenchimento opcional.
- Atividade: Campo destinado a selecionar a atividade que será aplicada, seja de Lavoura ou de Patrimônio, conforme a Configuração de atividade selecionada. O sistema exibe apenas as atividades compatíveis com a natureza de operação vinculada à configuração. Campo obrigatório.
- Data Inicial: Exibe a data inicial planejada para a execução da atividade. Para registros avulsos, este campo fica bloqueado, sendo utilizado apenas em registros vinculados a planejamento.
- Data Final: Exibe a data final planejada para a conclusão da atividade. Para registros avulsos, o campo fica bloqueado.
- Data Registro: Utilizado para inserir a data em que a atividade foi realizada. Campo obrigatório.
- N° Recomendação agronômica: Campo somente leitura, visível apenas nas atividades de campo. Será preenchido se, e somente se, a atividade tiver sido gerada através da tela de Recomendação agronômica.
- Observação: Utilizado para adicionar observações pertinentes ao planejamento ou registro da atividade. Caso haja uma observação no planejamento, ela será exibida no registro de atividade.
3.1 Seção ‘Áreas/Talhões’
- Adicionar: Este botão estará disponível e será obrigatório somente quando a natureza da operação selecionada for do tipo 'Apontamento de Safra' em um registro avulso. Em registros derivados de um planejamento, as áreas serão preenchidas automaticamente conforme o planejado. Ao acionar o botão, uma janela modal será aberta para incluir dados importantes sobre a área/talhão onde a atividade foi realizada;
- Área/Talhão: Campo obrigatório para selecionar a área/talhão da fazenda em que a atividade foi realizada;
- Cultivar: Campo obrigatório para selecionar a cultivar relacionada à cultura que foi cultivada na área/talhão selecionado;
- Percentual: Campo obrigatório para informar o percentual da área/talhão que foi cultivado com a cultivar selecionada;
- Área Utilizada (ha): ou se a fazenda for calculada em alqueire aparecerá 'Área Utilizada (alq)': Campo obrigatório que apresenta a quantidade de hectares correspondente ao percentual informado para a área/talhão;
- Área Total (ha): ou se a fazenda for calculada em alqueire aparecerá 'Área Utilizada (alq)': Campo informativo que exibe a quantidade total de hectares da área/talhão. Este campo não pode ser editado;
- Adicionar: Utilizado para incluir a área/talhão e a cultivar no registro de atividades;
- Cancelar: Cancela a inclusão da área/talhão e da cultivar no registro de atividades.
[conteúdo visual omitido — ver página/tarefa original]
3.2 Seção ‘Insumos’
- Item: Campo obrigatório para selecionar o insumo utilizado na atividade. O item selecionado deve possuir saldo disponível em estoque físico;
- Local de Estoque: Utilizado para indicar o local de estoque de onde será realizada a baixa dos insumos vinculados ao registro. O campo é preenchido automaticamente pelo sistema com um local que possua saldo disponível. Campo de preenchimento obrigatório.
- Quantidade: Campo obrigatório para informar a quantidade total do insumo utilizado na atividade. Caso o item não possua saldo suficiente em estoque, essa validação será realizada no momento do preenchimento. Nesse campo é possível validar a unidade de medida do item, que será apresentada ao selecionar o item;
- Valor Unitário: Campo obrigatório que exibe o valor unitário do insumo utilizado. Por padrão, será preenchido com o custo médio do item, porém, pode ser alterado manualmente;
- Valor Total: Campo obrigatório que calcula automaticamente o valor total do insumo utilizado, multiplicando a 'Quantidade' pelo 'Valor Unitário';
- Adicionar: Utilizado para incluir a área/talhão e a cultivar no registro de atividade;
- Cancelar: Cancela a inclusão da área/talhão e da cultivar no registro de atividades.
[conteúdo visual omitido — ver página/tarefa original]
3.3 Seção ‘Máquinas’
- Adicionar: Ao clicar neste botão, uma janela modal será aberta para incluir dados relevantes sobre a máquina utilizada na atividade;
- Patrimônio: Campo obrigatório para selecionar o bem (máquina) utilizado na atividade;
- Contador Inicial: Caso o registro de atividade for do tipo “Lavoura“, o campo é destinado a informar o valor inicial do contador da máquina utilizada na atividade, podendo ser preenchido em horas ou quilômetros, de acordo com a configuração do usuário; Já se o registro de atividade for do tipo “Patrimônio“, o campo é bloqueado e preenchido automaticamente conforme o que está registrado no cadastro da maquina( ) .
- Contador Final: Campo para informar o valor final do contador da máquina após a conclusão da atividade, também podendo ser registrado em horas ou quilômetros, conforme a utilização;
- Contador Total: Este campo apresenta automaticamente a diferença entre o 'Contador Final' e o 'Contador Inicial'. Caso esses campos não sejam preenchidos, o usuário poderá inserir o valor manualmente;
- Valor Unitário: Campo para informar o valor por hora ou quilômetro da máquina utilizada na atividade;
- Valor Total: Este campo calcula automaticamente o valor total, multiplicando o 'Contador Total' pelo 'Valor Unitário'. Caso os campos anteriores não estejam preenchidos, o valor pode ser inserido manualmente. Esse valor será somado ao custo total da atividade na safra;
- Adicionar: Utilizado para incluir a área/talhão e a cultivar no registro de atividade;
- Cancelar: Cancela a inclusão da área/talhão e da cultivar no registro de atividades.
[conteúdo visual omitido — ver página/tarefa original]
Ao fechar esta tela, serão exibidas as informações cadastradas na lista de máquinas. Em cada linha, no canto inferior direito, há dois botões de ação, por meio dos quais é possível editar os campos, cancelar as alterações ou salvar as informações.
[conteúdo visual omitido — ver página/tarefa original]
3.4 Seção ‘Serviços’
- Adicionar: Ao clicar neste botão, uma janela modal será aberta para incluir dados relevantes sobre a máquina utilizada na atividade;
- Serviço: Campo obrigatório para selecionar o serviço utilizado na atividade;
- Hectares aplicados: Campo destinado a informar a quantidade de hectares que o serviço será aplicado;
- Custo Unitário hectare: Campo para informar o valor por hectare do serviço utilizada na atividade;
- Custo total hectare: Este campo calcula automaticamente o valor total, multiplicando o 'hectares aplicados' pelo 'custo unitário hectare';
- Adicionar: Utilizado para incluir o serviço no registro de atividade;
- Cancelar: Cancela a inclusão do serviço no registro de atividades.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Registro avulso
Após concluir todos os cadastros básicos necessários para gerar um apontamento, é possível incluir um registro pela rotina Registrar Atividades. Para isso, ao acessar a rotina, clique no botão 'Novo', localizado no canto superior direito da tela.
Existem dois tipos de apontamentos possíveis de realizar:
- Apontamento de Safra: Destinado a registrar a utilização de insumos, máquinas, equipe e custos adicionais em uma atividade, proporcionando o cálculo do custo total da operação. Para atividades cuja Configuração de atividade seja do tipo Lavoura, o vínculo com um Planejamento de Safra é obrigatório, garantindo a consistência dos dados de áreas, variedades, custos e produtividade. Nesses casos, o registro não pode ser realizado de forma avulsa: ele será sempre associado a um planejamento previamente cadastrado, conforme detalhado na seção 5.0 - Registrar planejamento.
- Apontamento de Patrimônio: Focado no registro de abastecimentos, reparos e revisões realizadas em bens patrimoniais, permitindo um controle mais preciso dos custos associados à safra. Para esse tipo de apontamento, o registro avulso permanece disponível, não havendo obrigatoriedade de vínculo com Planejamento de Safra.
[conteúdo visual omitido — ver página/tarefa original]
4.1 Apontamento de safra
Atividades do tipo Lavoura exigem vínculo obrigatório com um Planejamento de Safra. Por isso, esse apontamento não pode ser feito de forma avulsa — o registro deve ser feito a partir da seção 5.0 - Registrar planejamento.
Campos obrigatórios do cabeçalho:
- Configuração de atividade (tipo "Apontamento de Lavoura")
- Safra
- Planejamento
- Atividade
- Local estoque
- Data registro
Fazenda e Cultura são preenchidas automaticamente pelo planejamento. Sem o Planejamento preenchido, não é possível incluir Áreas/Talhões, Insumos, Máquinas ou Serviços.
[conteúdo visual omitido — ver página/tarefa original]
Após o preenchimento de todos os campos mencionados, deverá ser incluída as áreas/talhões onde foi realizada a atividade. 
Dessa forma, acione o botão 'Adicionar' na seção 'Áreas/Talhões' e preencha os campos apresentados em tela. Também será necessário informar a cultivar e o percentual utilizado da área com a mesma. Caso possuam duas cultivares na mesma área, então deverá ser incluída a área novamente na tela aberta.
[conteúdo visual omitido — ver página/tarefa original]
Caso a atividade selecionada tenha utilizado insumos, os mesmos deverão ser registrados na seção ‘Insumos’. Ao acionar o botão ‘Adicionar’ na mesma, será aberta uma janela para informar o item, quantidade e valor total. 
[conteúdo visual omitido — ver página/tarefa original]
Também, é possível adicionar máquinas utilizadas na atividade. Dessa forma, ao acionar o botão ‘Adicionar’ na seção ‘Máquinas’, será aberta uma janela para informar o patrimônio, contadores e valor total. 
[conteúdo visual omitido — ver página/tarefa original]
Caso alguma pessoa tenha sido a responsável pela atividade, é possível incluir a mesma e possuir um controle preciso sobre as horas e valores pagos. Ao acionar o botão ‘Adicionar’ na seção ‘Equipe’, será aberta uma nova janela para informar a pessoa, as horas trabalhadas e o valor da hora. 
[conteúdo visual omitido — ver página/tarefa original]
Por fim, é possível incluir custos adicionais ao registro da atividade, ou seja, custos que não se enquadram em nenhuma das seções anteriores. Ao acionar o botão ‘Adicionar’ na seção ‘Custos adicionais’, será aberta uma nova janela para incluir a descrição e o valor total do custo adicional. 
[conteúdo visual omitido — ver página/tarefa original]
4.2 Apontamento de patrimônio
Para realizar um registro de patrimônio, é necessário inicialmente preencher os seguintes campos:
- Safra;
- Configuração de atividade: do tipo “Apontamento de patrimônio”;
- Atividade;
- Local estoque;
- Data registro.
[conteúdo visual omitido — ver página/tarefa original]
Caso a atividade selecionada tenha utilizado insumos, após preencher os campos acima mencionados, na seção ‘Insumos’ deverá ser acionado o botão ‘Adicionar’ na mesma, dessa forma será aberta uma janela para informar o item, quantidade e valor total. 
[conteúdo visual omitido — ver página/tarefa original]
Em apontamentos de patrimônio, é obrigatório adicionar ao menos uma máquina utilizada na atividade. Dessa forma, ao acionar o botão ‘Adicionar’ na seção ‘Máquinas’, será aberta uma janela para informar o patrimônio e os contadores. Em apontamentos de patrimônio, o custo da atividade é baseado nos insumos utilizados.
Após o registro de atividade de patrimônio ser finalizado, o contador da maquina irá ser atualizado no cadastro de bens, conforme o lançamento.
[conteúdo visual omitido — ver página/tarefa original]
Caso alguma pessoa tenha sido a responsável pela atividade, é possível incluir a mesma e possuir um controle preciso sobre as horas e valores pagos. Ao acionar o botão ‘Adicionar’ na seção ‘Equipe’, será aberta uma nova janela para informar a pessoa, as horas trabalhadas e o valor da hora. 
[conteúdo visual omitido — ver página/tarefa original]
Por fim, é possível incluir custos adicionais ao registro da atividade, ou seja, custos que não se enquadram em nenhuma das seções anteriores. Ao acionar o botão ‘Adicionar’ na seção ‘Custos adicionais’, será aberta uma nova janela para incluir a descrição e o valor total do custo adicional. 
[conteúdo visual omitido — ver página/tarefa original]
4.3 Apontamento de Serviços
Agora, imagine que você queira registrar um serviço. Ao lançar essa informação no sistema, o custo por hectare é calculado automaticamente, e o dado passa a compor os relatórios de custos de campo, ajudando gestores a tomarem decisões mais precisas.
Para isso, o sistema conta com uma seção chamada ‘Serviços’, que se adapta de acordo com o tipo de atividade.
- Quando a atividade for de lavoura, o usuário encontrará campos como: Serviço, Hectares aplicados (que já vêm preenchidos com base nas áreas selecionadas, mas podem ser ajustados), Custo por hectare e Custo total (calculado automaticamente pelo sistema).
- Já quando a atividade for de patrimônio, a seção exibirá: Serviço, Quantidade, Valor unitário e Valor total (também calculado automaticamente).
[conteúdo visual omitido — ver página/tarefa original]
Além disso, a seção traz botões para adicionar, editar ou excluir serviços, e um totalizador no rodapé, que soma todos os custos registrados.
O sistema também possui regras inteligentes para garantir que nenhum dado essencial seja esquecido. Por exemplo, se uma atividade não tiver nenhum insumo e o usuário tentar finalizar sem informar ao menos um serviço, o botão “Finalizar Aplicação” ficará bloqueado e aparecerá a mensagem: “Não é possível finalizar! Necessita que seja informado um insumo ou um serviço”. Outra regra importante é que, caso um serviço seja alterado ou excluído após a finalização, o status da atividade volta automaticamente para “Cadastrada”, evitando inconsistências.
Esses controles ajudam a manter as informações sempre corretas e seguras, além de dar mais clareza sobre os custos reais de cada operação. Com isso, tanto os aplicadores quanto os gestores têm maior confiança nos dados registrados e conseguem planejar melhor as próximas etapas da safra.
4.4 Iniciando os apontamentos
O controle de andamento da aplicação é feito exclusivamente pelos botões Iniciar aplicação e Finalizar aplicação, deixando o fluxo mais intuitivo.
4.4.1 Registro de quantidades utilizadas e devolvidas
Também é possível controlar três informações no momento de registrar insumos:
- Quantidade solicitada: o volume inicialmente retirado para a atividade (campo obrigatório).
- Quantidade devolvida: o volume que não foi usado e retornou ao estoque (campo opcional).
- Quantidade total utilizada: calculada automaticamente pelo sistema (Quantidade solicitada – Quantidade devolvida).
Isso garante que o estoque seja atualizado de forma mais precisa, considerando apenas o que realmente foi aplicado em campo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
4.4.2 Status da atividade
O sistema também conta com um fluxo de status mais simples e visual:
- Registro aberto (Cadastrado): cor cinza – quando a atividade é criada, mas ainda não iniciada.
- Em aplicação: cor amarela – quando a aplicação está em andamento.
- Concluído: cor verde – quando a aplicação foi finalizada.
Com isso, fica mais fácil identificar em que etapa está cada aplicação.
4.4.3 Botões ‘Iniciar aplicação' e 'Finalizar aplicação’
Os botões servem para facilitar o processo:
- Iniciar aplicação: disponível apenas para registros de campo, inicia a aplicação no sistema e já movimenta o estoque conforme a configuração de atividades.
- Finalizar aplicação: finaliza o registro. Caso haja devolução de insumos, o estoque é atualizado automaticamente para refletir o que foi realmente utilizado e o que retornou.
Para registros de bens (máquinas), será exibido apenas o botão Finalizar aplicação, já que não há controle de início de aplicação para esse tipo de apontamento.
4.4.4 Botão ‘Editar’
O botão fica disponível para registros que estejam no status Concluído. Ao utilizá-lo, o sistema retorna o apontamento para o status Cadastrado, permitindo a edição dos campos e desfazendo automaticamente as movimentações de estoque já realizadas. Com isso, é possível corrigir as informações sem precisar criar um novo registro, mantendo todos os dados já informados e apenas ajustando o que for necessário.
Outra funcionalidade importante é a revalidação automática dos dados obrigatórios. Isso significa que, caso algum insumo, máquina ou serviço seja excluído de um registro, o sistema vai verificar se ainda há informações mínimas obrigatórias preenchidas. Se não houver, o apontamento não poderá ser iniciado ou finalizado, e o sistema exibirá uma mensagem orientando o usuário: "Registro aberto - Inclua as informações obrigatórias para continuar." Essa validação ajuda a evitar falhas no controle de estoque e garante que as informações essenciais estejam sempre completas.
[conteúdo visual omitido — ver página/tarefa original]
O que mais é importante que você saiba:
- O campo Quantidade solicitada é obrigatório;
- O campo Quantidade devolvida é opcional;
- O campo Quantidade total utilizada é calculado automaticamente;
- Os status aparecem corretamente nas cores: cinza (Cadastrado), amarelo (Em aplicação) e verde (Concluído);
- Registros em “Em aplicação” não podem ser editados;
- Em registros de campo, o fluxo é: Iniciar → Finalizar/Devolver;
- Em registros de bens, só existe o botão Finalizar;
4.4.5 Limite de contador nos apontamentos de patrimônios
Como você pode notar, se um apontamento for do tipo “patrimônio“ o FILT facilita ainda mais a sua rotina, realizando o registro de horímetro do seu maquinário. Pensando nisso, o sistema apresenta uma validação para que o maquinário nao extrapole do seu limite diário.
Quando o contador total ultrapassa o limite de horas configurado para a máquina, o sistema exibe automaticamente esta mensagem de alerta para informar que o valor registrado excedeu o permitido. Nesse momento, o usuário deve verificar os apontamentos realizados ou ajustar o limite definido no cadastro do bem, conforme a necessidade.
[conteúdo visual omitido — ver página/tarefa original]
4.5 Baixa estoque
Ao salvar o registro avulso da atividade, será efetuada a baixa do estoque dos insumos vinculados ao mesmo. Caso o registro seja excluído, os insumos vinculados retornarão normalmente ao estoque. 
Mas, para saber o que será movimentado e como será essa movimentação, dentro do cadastro de Configuração de Atividade, você pode selecionar um tipo de operação. Para ficar melhor de entender, um exemplo é necessário: Digamos que você, produtor rural, pode preferir controlar a aplicação de produtos em campo e garantir o correto retorno de volumes não utilizados, assim mantendo o controle sobre o estoque de produtos químicos e prevenindo perdas ou desperdícios.
Se você não ativar a operação com a opção de controlar devolução, o apontamento acontece de forma simples: o sistema registra a retirada do produto e já finaliza a operação, baixando o que foi retirado do estoque.
O fluxo acontece assim:
- Retirada do produto – quando a aplicação é iniciada, o sistema executa a Natureza de Operação configurada no campo “Em Aplicação”.
- Essa Natureza de Operação, no seu cadastro, está vinculada ao Tipo de Operação “Apontamento de Safra – Saída (APS)”.
- O APS movimenta o estoque conforme suas configurações:
- Saldo Disponível: diminui
- Saldo Físico: diminui
- Dessa forma, quando você abre uma atividade, preenche os dados obrigatórios (Área, Produto, Bem, etc.) e inicia a aplicação, o sistema não baixa o produto imediatamente como numa operação convencional.
- Em vez disso, ele lança a movimentação “Em Aplicação”, reduzindo a quantidade de insumos tanto no estoque disponível quanto no físico.
Assim, a diferença principal é que com a opção Controla Devolução o sistema permite que você registre a retirada e aplicação do produto em etapas, controlando possíveis devoluções posteriormente.
Agora, quando a operação com a opção de controlar devolução for setada na configuração da atividade, o processo funciona em fases e utiliza três Naturezas de Operação diferentes.
- Em aplicação: Operação indicada como a saída do insumo.
- Finaliza aplicação: Operação que determina a ultima movimentação do estoque daquela atividade.
- Devolução: Operação que indica a 'volta' do insumo não utilizado.
Nesse caso, ao registrar uma atividade do tipo Lavoura, o fluxo é o seguinte:
1- Após cadastrar a atividade, você só insere o valor no campo “quantidade solicitada” e inicia a aplicação. Veja no GIF abaixo:
[conteúdo visual omitido — ver página/tarefa original]
Após a aplicação iniciada, caso o insumo não seja totalmente utilizado, você pode informar para o sistema que essa quantidade esta retornando. 
E então, neste momento você pode acessar o insumo(clicando nele) que será feita a devolução e informar a quantidade da devolução. Note que os outros campos da tela não estarão habilitados, visto que apenas este campo deve ser alterado com este tipo de movimentação.
[conteúdo visual omitido — ver página/tarefa original]
E por fim, finalize as movimentações da atividade através do botão ‘Finalizar atividade’.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Registrar planejamento
Após realizar um planejamento de safra e gerar o apontamento das atividades planejadas, será possível realizar o registro das mesmas. 
Ao acessar a rotina serão apresentadas as atividades que foram planejadas. Ao selecionar uma das atividades, será aberta a tela para incluir os dados do registro.
Inicialmente, será necessário preencher os campos obrigatórios do card ‘Apontamento’:
[conteúdo visual omitido — ver página/tarefa original]
A seção ‘Áreas/Talhões’ virá preenchida com as áreas planejadas para aquela atividade e não será possível excluir, editar ou incluir novas áreas.
Na seção ‘Insumos planejados’ serão apresentados todos os itens planejados para utilizar naquela atividade, bem como a quantidade e valor, sendo possível atribuir a cada insumo planejado, um ou mais itens utilizados para realizar aquela atividade. Para vincular um item do inventário ao item planejado, é necessário clicar no botão ‘+' localizado na coluna 'Ações’ do item planejado. 
Ao acionar esse botão será aberta uma nova modal, evidenciando os seguintes campos: 
- Planejado: Campo para apresentar o nome do item planejado atribuído na rotina do Planejamento de Safra;
- Item: Campo obrigatório para selecionar o insumo utilizado na atividade. O item selecionado deve possuir saldo disponível em estoque físico;
- Quantidade: Campo obrigatório para informar a quantidade total do insumo utilizado na atividade. Caso o item não possua saldo suficiente em estoque, essa validação será realizada no momento do preenchimento. Nesse campo é possível validar a unidade de medida do item, que será apresentada ao selecionar o item;
- Valor Unitário: Campo obrigatório que exibe o valor unitário do insumo utilizado. Por padrão, será preenchido com o custo de aquisição do item, porém, pode ser alterado manualmente;
- Valor Total: Campo obrigatório que calcula automaticamente o valor total do insumo utilizado, multiplicando a 'Quantidade' pelo 'Valor Unitário';
- Adicionar: Botão utilizado para incluir a área/talhão e a cultivar no registro de atividade;
- Cancelar': Botão para cancelar a inclusão da área/talhão e da cultivar no registro de atividades.
[conteúdo visual omitido — ver página/tarefa original]
Na seção ‘Insumos’ será possível incluir outros insumos que não possuem relação com o item planejado, entretanto, foram gastos durante a realização daquela atividade. Esse item não terá vinculo com o insumo planejado, mas irá compor o custo daquela atividade. 
Na seção ‘Máquinas’ é possível incluir os valores realizados para a máquina planejada ou, caso a máquina não tenha sido planejada, é possível adicionar valores referente ao uso da mesma, garantindo que todos os custos sejam corretamente atribuídos a cada atividade. Além disso, também é possível incluir outras máquinas ou implementos utilizados na atividade que não foram planejados. 
[conteúdo visual omitido — ver página/tarefa original]
Na seção ‘Equipe’ é possível incluir os valores realizados para uma equipe planejada ou, caso a equipe não tenha sido planejada, é possível adicionar valores referente a mesma, garantindo que todos os custos sejam corretamente atribuídos a cada atividade. Além disso, também é possível incluir outras pessoas que trabalharam na atividade e que não foram planejadas.
[conteúdo visual omitido — ver página/tarefa original]
Na seção ‘Custos adicionais’ é possível incluir os valores realizados para um custo planejada ou, caso surja algum custo extra na atividade que não foi planejado, é possível adicionar valores referente ao mesmo, garantindo que todos os custos sejam corretamente atribuídos a cada atividade. 
[conteúdo visual omitido — ver página/tarefa original]
5.1 Baixa do estoque
Todos os itens atribuídos ou não a um insumo planejado, ao ser salvo o registro da atividade, serão baixados do estoque da empresa, garantindo um controle eficiente do mesmo. Caso algum item seja editado ou excluído, a quantidade em estoque será atualizada conforme a nova movimentação. 
6.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2409
16/09/2024
Autor: Marina Cristina Pissáia
2508
02/10/2025
Revisão: Maria Eduarda Battisti
2605
11/05/2026
Autor: Eduardo Krause
