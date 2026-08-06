---
confluence_page_id: 4987938745
confluence_versao: 16
titulo: "Cereais » Pesagem"
status: ativa
sincronizado_em: 2026-08-05T13:28:10
---

# Cereais » Pesagem

Objetivo
A rotina de pesagem tem como objetivo registrar as operações de entrada e saída de grãos, vinculando informações como cliente, veículo, item, tipo de pesagem e os respectivos pesos (bruto, tara e líquido). Também permite aplicar descontos técnicos como umidade, impureza e ardidos, garantindo que o peso líquido final seja calculado corretamente. Além disso, possibilita o registro do tipo de frete e das informações de transporte diretamente no romaneio, que são automaticamente carregadas na Nota Fiscal gerada. Essa rotina é essencial para controle de estoque, faturamento, rastreabilidade e geração dos romaneios de pesagem.
Acesso
Processos » Cereais » Pesagem
Índice
1.0 Pré-requisitos
Para utilizar a rotina de pesagem, é necessário:
- Permissão de acesso liberado ao menu de pesagem.
- Possuir um tipo de pesagem previamente cadastrado e informar obrigatoriamente o produtor e o item no momento da operação. 
- Para o registro de dados de transporte, é necessário que a transportadora esteja previamente cadastrada no sistema. 
- A tabela de desconto, a cotação e a tabela de PH são opcionais, porém altamente recomendadas, pois garantem que a pesagem seja realizada de forma precisa, aplicando corretamente os descontos como umidade e impureza, além de permitir controle sobre os parâmetros de qualidade e valores para contrato ou financeiro. 
- Essas configurações asseguram o correto funcionamento da rotina, mantendo a rastreabilidade e a integridade das informações.
2.0 Pesagem
Ao acessar a rotina, o usuário é direcionado para a listagem de pesagens já registradas no sistema, exibindo as seguintes colunas:
- Código: Número sequencial que identifica o romaneio de pesagem.
- Tipo de Pesagem: Nome do tipo de pesagem vinculado ao registro, conforme cadastro prévio.
- Data: Data em que a pesagem foi realizada.
- Pessoa: Cliente ou produtor vinculado à operação.
- Placa: Placa do veículo utilizado no transporte da carga.
- Item: Produto pesado, como soja em grãos, milho, entre outros.
- Peso Líquido: Peso final da carga após a aplicação dos descontos.
- Ações: Ícones de impressão do romaneio e exclusão do registro.
Na lateral esquerda de cada linha é exibida uma cor correspondente ao status da pesagem, conforme a legenda disponível no rodapé da tela.
Para adicionar uma nova pesagem, clique no botão 'Novo' no canto superior direito.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seção 'Pesagem'
Nesta seção são informados os dados gerais da pesagem, como o tipo de operação, vínculo com a safra e informações de controle. Os campos de data e hora são preenchidos automaticamente pelo sistema após o salvamento do romaneio.
- Tipo de Pesagem: Selecione o tipo de pesagem previamente cadastrado no sistema, que será utilizado para identificar a forma como a pesagem foi realizada (Obrigatório).
- Ticket de Terceiros: Informe o número do ticket de recebimento gerado por terceiros, utilizado para controle e conferência da operação.
- Safra: Indique o período da safra ao qual a operação está relacionada, conforme o cadastro vigente no sistema.
- Data Pesagem: Registra a data em que o peso total foi capturado. Preenchida automaticamente pelo sistema no momento do salvamento do romaneio.
- Hora Pesagem: Registra o horário em que o peso total foi capturado. Preenchida automaticamente pelo sistema no momento do salvamento do romaneio.
- Data Tara: Registra a data em que o peso da tara foi capturado. Preenchida automaticamente pelo sistema no momento do salvamento do romaneio.
- Hora Tara: Registra o horário em que o peso da tara foi capturado. Preenchida automaticamente pelo sistema no momento do salvamento do romaneio.
- Observações: Campo livre para inserir informações adicionais relevantes à operação.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Seção 'Dados do motorista/transporte'
Nesta seção são informados os dados do veículo, motorista e transportadora responsáveis pelo transporte da carga.
- Placa: Placa do veículo responsável pelo transporte da carga. (Obrigatório)
- UF da Placa: Estado (UF) de registro da placa do veículo de transporte.
- Transportadora: Empresa responsável pelo transporte da carga.
- Complemento: Complemento da transportadora selecionada.
- Motorista Cadastrado: Motorista previamente cadastrado no sistema vinculado à operação.
- Motorista Terceirizado: Motorista não cadastrado no sistema responsável pelo transporte. Este campo permanece bloqueado enquanto o campo Motorista Cadastrado estiver preenchido.
- Valor do Frete: Valor total do frete referente ao transporte da carga.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Seção 'Dados do produtor de origem'
Quando se tratar de pesagem do tipo 'Entrada', esta seção é habilitada para que sejam informados os dados do depositante.
- Produtor: Nome do produtor responsável pela origem dos grãos. (Obrigatório)
- Complemento: Complemento vinculado ao produtor selecionado. É por meio do complemento que se vincula a inscrição estadual correta do produtor. (Obrigatório)
- Nº Nota Produtor: Número da Nota Fiscal emitida pelo produtor.
- Série NF Produtor: Série da Nota Fiscal emitida pelo produtor.
- Chave NF Produtor: Chave de acesso da Nota Fiscal emitida pelo produtor.
- Data NF Produtor: Data de emissão da Nota Fiscal do produtor.
- Peso de Origem: Peso de origem da carga, conforme indicado na Nota Fiscal.
[conteúdo visual omitido — ver página/tarefa original]
2.4 Seção 'Dados agrícolas'
Quando se tratar de uma pesagem própria de produtor rural, esta seção é habilitada para que sejam informados os dados referentes à colheita realizada.
- Planejamento Safra: Planejamento de safra ao qual a operação está vinculada, permitindo o controle e acompanhamento das atividades agrícolas por período. (Obrigatório)
- Fazenda: Fazenda onde a produção está localizada ou onde a operação agrícola foi realizada. (Obrigatório)
- Área/Talhão: Área ou talhão específico dentro da fazenda, utilizado para identificar a origem exata da produção. (Obrigatório)
- Cultivar: Cultivar plantado ou colhido, permitindo a identificação da variedade do produto agrícola. (Obrigatório)
- Local de Estoque: Local onde o produto está armazenado, possibilitando o controle físico e gerencial do estoque. (Obrigatório)
[conteúdo visual omitido — ver página/tarefa original]
2.5 Seção 'Dados do Item'
- Nesta seção são informados os dados do item pesado e os parâmetros de qualidade do lote.
- Item: Item referente à pesagem, como soja, milho ou outros grãos. (Obrigatório)
- PH Original: Valor do PH natural dos grãos no momento da pesagem ou da classificação, representando a densidade original do produto.
- PH Corrigido: Valor do PH após os ajustes aplicados pelo sistema ou pelo processo de classificação. Preenchido automaticamente pelo sistema.
- Falling Number: Índice utilizado para avaliar a qualidade dos grãos. Valores mais baixos indicam menor qualidade, enquanto valores mais altos indicam melhor estabilidade e aproveitamento do produto. (Obrigatório quando habilitado no Tipo de Pesagem)
- Finalidade: Resultado da classificação realizada pelo sistema com base no PH e no Falling Number, indicando a qualidade do lote, como por exemplo: muito ruim, baixa qualidade ou excelente. Preenchido automaticamente pelo sistema.
Obs: Falling Number e Finalidade são cadastrados em Cadastros » Cereais » Falling Number.
[conteúdo visual omitido — ver página/tarefa original]
2.5.1 'Classificação'
Nesta etapa, disponível após o preenchimento dos campos de peso, são informadas as porcentagens referentes à qualidade do lote de acordo com os critérios de classificação definidos no Tipo de Pesagem. As classificações exibidas na tabela são cadastradas previamente em Cadastros » Cereais » Classificação Cereais.
A seção exibe uma tabela com as seguintes colunas:
- Classificação: Tipo de classificação do grão conforme cadastrado no Tipo de Pesagem.
- % Classificação: Percentual do lote correspondente àquela classificação, informado manualmente pelo usuário.
- Quantidade (KG): Quantidade em quilogramas calculada automaticamente com base no percentual informado.
No rodapé da tabela é exibida uma barra de progresso indicando o total percentual já distribuído entre as classificações, que deve atingir 100% para que o lote esteja corretamente classificado.
[conteúdo visual omitido — ver página/tarefa original]
2.5.2 'Descontos'
Nesta seção, disponível após o preenchimento dos dados de pesagem, são informados os graus de desconto aplicados ao lote. Os tipos de desconto são cadastrados em Cadastros » Cereais » Tipo de Desconto, e as regras de aplicação por item são definidas em Cadastros » Cereais » Tabela Descontos x Itens. Caso nenhuma tabela esteja vinculada ao item da pesagem, esta seção não exibirá nenhum desconto.
A seção exibe uma tabela com as seguintes colunas:
- Desconto: Tipo de desconto aplicado ao lote, conforme os tipos cadastrados pelo usuário em Cadastros » Cereais » Tipo de Desconto.
- Grau Tabela: Valor do grau informado manualmente pelo usuário, utilizado como base para o cálculo do desconto conforme as regras definidas na Tabela de Desconto x Itens.
- % Desconto: Percentual de desconto calculado automaticamente pelo sistema com base no grau informado e nas regras da tabela de desconto.
- Quantidade Descontada: Quantidade em quilogramas descontada do peso bruto, calculada automaticamente pelo sistema.
[conteúdo visual omitido — ver página/tarefa original]
2.6 Status da Pesagem
A pesagem pode assumir diferentes status ao longo do processo, conforme os dados preenchidos e as ações realizadas:
Pendente Ocorre quando a pesagem é salva sem o preenchimento dos campos Peso Total e/ou Tara. O sistema exibe uma mensagem informando que não será possível realizar o faturamento até que essas informações sejam inseridas. No grid, a pesagem aparece sem informação de data e com peso líquido zerado. Todos os campos ficam disponíveis para edição posterior.
Cadastrada Ocorre após o preenchimento dos campos Peso Total e Tara e o salvamento do romaneio. Todos os campos ficam bloqueados para edição, exceto Descontos, PH e Falling Number, que continuam habilitados para ajustes.
Faturada Ocorre quando a pesagem gerou uma nota fiscal autorizada. Nenhum campo pode ser editado, garantindo a integridade das informações já vinculadas à nota fiscal.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.7 Campos de Peso
Para registrar a pesagem, devem ser preenchidos os seguintes campos:
- Peso Total: Peso completo do conjunto (caminhão + carga), utilizado como sinônimo de peso bruto.
- Tara: Peso do caminhão vazio, sem nenhum produto. Nas operações de entrada, o Peso Total é informado primeiro e a Tara é habilitada em seguida. Nas operações de saída, a Tara é informada primeiro e o Peso Total é habilitado em seguida.
- Peso Bruto: Calculado automaticamente pelo sistema a partir da fórmula Peso Total − Tara.
- Peso Líquido: Peso da carga após a aplicação dos descontos calculados (umidade, impurezas, etc.). Calculado automaticamente pelo sistema.
Caso o valor da Tara informado seja maior que o Peso Total, o sistema exibirá a mensagem: "O valor da Tara não pode ser maior que o Peso Total. Revise os valores e tente novamente."
Após o preenchimento de todos os dados, clique em Salvar para concluir o registro.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Integração com balança
Caso na filial logada haja uma balança cadastrada, o sistema irá aguardar o recebimento do peso após clicar no botão “Pesar” do Peso Total ou da Tara. Caso tenha mais de uma balança cadastrada, será apresentado para o usuário escolher qual deseja utilizar para comunicar:
[conteúdo visual omitido — ver página/tarefa original]
Caso ocorra algum erro, será apresentado em tela o mesmo e o usuário poderá lançar o peso manualmente, porém isso ficará registrado num histórico.
Se clicar novamente para Pesar mesmo com um peso já inserido, o sistema irá solicitar se deseja somar o novo peso ao antigo, ou atualizar o antigo:
[conteúdo visual omitido — ver página/tarefa original]
Gif do processo de integração utilizando emulador:
[conteúdo visual omitido — ver página/tarefa original]
---
4.0 Faturamento único e múltiplo de Pesagens
Após o salvamento da pesagem, o sistema pergunta se deseja faturá-la:
- Sim: Inicia o faturamento da pesagem atual, abrindo a Tela de Revisão.
- Não: Retorna para a listagem, permitindo selecionar outras pesagens para faturamento múltiplo.
Na Tela de Revisão, o usuário define como as notas fiscais serão geradas por meio do seletor de modelo de emissão:
- Notas Agrupadas: As notas são geradas agrupando pesagens que tenham o mesmo item, produtor e tipo de complemento.
- Uma nota por pesagem: O sistema gera uma nota fiscal individual para cada pesagem, sem aplicar nenhum agrupamento.
Na mesma tela é possível conferir e complementar os dados antes da emissão. Após conferir, clique em Gerar Nota Fiscal para concluir o faturamento. A nota gerada pode ser consultada em Processos » Movimentações Fiscais » Nota Fiscal.
---
4.1 Tela de Revisão
A Tela de Revisão é exibida durante o processo de faturamento e permite definir o modelo de emissão, conferir e complementar os dados antes da geração da nota fiscal. A tela é composta pelas seguintes seções:
[conteúdo visual omitido — ver página/tarefa original]
4.1.1 Seção 'Itens'
Exibe os itens vinculados à pesagem que serão incluídos na nota fiscal.
- Pesagem: Número do romaneio de origem.
- Item: Código do item pesado.
- Descrição: Descrição do item.
- Quantidade: Peso em quilogramas a ser faturado.
- Local de Estoque: Local de estoque vinculado à operação.
[conteúdo visual omitido — ver página/tarefa original]
---
4.1.2 Seção 'Frete'
Nesta seção são informados os dados de transporte que serão refletidos na nota fiscal. Os campos são carregados automaticamente com base nas informações preenchidas no romaneio, podendo ser ajustados antes da geração da nota.
- Tipo do Frete: Modalidade de frete da operação. Ao abrir a revisão, o campo vem preenchido como "Sem Ocorrência de Transporte" por padrão. Ao selecionar qualquer outra opção, os demais campos de frete são habilitados. Ao retornar para "Sem Ocorrência de Transporte", os campos são desabilitados e limpos. (Obrigatório)
- Transportadora: Empresa responsável pelo transporte da carga.
- Placa: Placa do veículo responsável pelo transporte.
- UF da Placa: Estado (UF) de registro da placa do veículo.
- Quantidade Volume: Quantidade de volumes transportados.
- Espécie Volume: Tipo ou espécie do volume transportado.
- Marca: Marca identificadora do volume transportado.
- Numeração: Numeração identificadora do volume transportado.
- Peso Bruto: Peso bruto da carga, carregado automaticamente com base no romaneio.
- Peso Líquido: Peso líquido da carga, carregado automaticamente com base no romaneio.
- Seguro: Valor do seguro relacionado ao transporte da carga. Não aceita valores negativos.
- Despesas Acessórias: Valores adicionais relacionados ao transporte, como pedágio, taxas e serviços extras. Não aceita valores negativos.
[conteúdo visual omitido — ver página/tarefa original]
---
4.1.3 Seção 'Acerto Financeiro'
Seção exibida apenas em pesagens do tipo saída, permitindo registrar acertos financeiros vinculados à operação. Caso não haja acertos, a seção exibe a mensagem "Nenhum acerto" com a opção de adicionar.
Ao clicar em Adicionar, é aberta a modal de cadastro de acerto financeiro. Após o registro, o card é atualizado automaticamente exibindo cada acerto com o ícone correspondente ao tipo (Dinheiro, Duplicata, Cheque, Transferência ou PIX), o nome da forma de acerto e o valor total em reais (R$).
[conteúdo visual omitido — ver página/tarefa original]
---
4.2 Faturamento Múltiplo 
O faturamento múltiplo funciona da mesma forma que o faturamento individual, com a diferença de que na listagem de pesagens é necessário selecionar as caixas de seleção de todas as pesagens que deseja faturar e clicar em Faturar Pesagens.
[conteúdo visual omitido — ver página/tarefa original]
4.3 Documentos referenciados (Devolução)
Nas operações de Devolução, o vínculo fiscal sempre será com a NF-e de origem (nota de entrada vinculada ao romaneio), e não com o número do romaneio. Por isso, ao iniciar o faturamento de uma pesagem de devolução, o sistema solicitará a seleção do(s) documento(s) de origem.
Quando a janela é exibida
A janela Documentos referenciados é exibida automaticamente após o usuário clicar em “Sim” na confirmação de faturamento da devolução, quando a natureza de operação exigir documento fiscal referenciado.
Mensagem fixa no topo da janela
“Selecione o romaneio de entrada correspondente à mercadoria devolvida. A nota fiscal de entrada vinculada a esse romaneio será automaticamente referenciada na nota fiscal de devolução, garantindo rastreabilidade fiscal da operação.”
Regras para listar romaneios na tabela
A tabela deve exibir apenas romaneios de entrada que atendam aos critérios:
- Romaneio vinculado a NF-e de entrada autorizada;
- Mesma pessoa do romaneio/nota de devolução;
- Mesmo item da devolução;
- Deve possuir saldo disponível para devolução, considerando devoluções já realizadas (permitindo devolução parcial quando aplicável).
Colunas exibidas
- Emissão (data de emissão da NF-e vinculada ao romaneio de entrada)
- Romaneio (número do romaneio de entrada)
- Item
- Quantidade (peso/quantidade disponível conforme regra de saldo)
- Pessoa/Estabelecimento
- Série/Número (da NF-e de entrada)
Ações e botões
- O usuário pode selecionar um ou mais romaneios.
- O botão de avançar (Confirmar/Próximo) deve permanecer desabilitado até existir ao menos um romaneio selecionado.
- Cancelar/Anterior: retorna para a etapa anterior sem salvar alterações do faturamento.
- Confirmar/Próximo: prossegue com o faturamento e o sistema referencia automaticamente a(s) NF-e(s) de entrada na nota fiscal de devolução.
Comportamentos de exceção
- Se o usuário fechar/cancelar a janela sem seleção: o faturamento é cancelado, o romaneio permanece salvo sem NF emitida, e o sistema exibe:
“Nenhum romaneio selecionado. Operação de devolução cancelada. Revise os dados e tente novamente.”
- Se não houver documentos compatíveis: exibir tabela vazia com a mensagem padrão:
“Nenhum documento compatível foi localizado para esta devolução.”
[conteúdo visual omitido — ver página/tarefa original]
4.4 seção "Romaneios Referenciados" na Tela de Revisão
A seção "Romaneios Referenciados" é implementada na Tela de Revisão da rotina de pesagem e exibe, de forma resumida, os romaneios de entrada que foram selecionados na etapa anterior (janela de documentos referenciados). Essa seção serve para garantir que o operador tenha visibilidade completa das referências fiscais que serão vinculadas à nota de devolução.
Regras de exibição da seção:
- A seção "Romaneios Referenciados" será exibida somente quando o Tipo de Pesagem for "Devolução".
- A seção será posicionada logo abaixo da seção de Itens na Tela de Revisão, seguindo o layout padrão de exibição.
Conteúdo da seção: Apresenta uma tabela de romaneios, com as seguintes colunas:
- Número do Romaneio (com link para consulta detalhada)
- Código do Item
- Descrição do Item
- Número da Nota Fiscal vinculada ao romaneio de entrada (com link para consulta)
- Quantidade disponível para ser devolvida (em kg)
- Data da Pesagem
Comportamento da seção:
- A seção é somente leitura, ou seja, não permite edição, remoção ou adição de dados.
- Em caso de devolução parcial, o sistema exibirá somente a quantidade efetivamente devolvida de cada romaneio, refletindo o valor parcial que foi devolvido.
Funcionalidades adicionais:
- Rastreabilidade: O vínculo entre os romaneios e as notas fiscais de origem será sempre registrado, garantindo integridade na rastreabilidade fiscal da devolução.
[conteúdo visual omitido — ver página/tarefa original]
4.5 Notas Geradas
Após clicar em Gerar Nota Fiscal na Tela de Revisão, o sistema avança para a etapa Notas Geradas, que apresenta o resultado da emissão das notas fiscais.
O cabeçalho da tela exibe o fluxo do processo em duas etapas: 2. Revisão e 3. Notas, com destaque na etapa atual.
A tela apresenta uma tabela com as seguintes colunas:
- Pessoa: Cliente ou produtor vinculado à nota fiscal gerada.
- Nota: Número da nota fiscal emitida. Para notas autorizadas, o número é exibido em verde com o ícone ✓. Para notas com erro, é exibido o ícone de alerta.
- Retorno Receita: Mensagem de retorno da SEFAZ referente à autorização da nota.
O botão Imprimir Nota permanece visível durante todo o processo, permitindo gerar o documento da nota fiscal.
Para encerrar o faturamento, clique em Finalizar no canto inferior direito. O sistema exibe a mensagem "Faturamento concluído com sucesso." e redireciona o usuário para a listagem da rotina de Pesagem.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Menu 3 pontos (⋮)
- Impressão do romaneio: Gera um documento digital que resume os dados da pesagem realizada. O romaneio contém informações como produtor, placa do caminhão, tipo de pesagem, peso bruto, tara, peso líquido, descontos (se houver) e dados do item. Serve como comprovante da operação realizada na balança.
- Mostrar relatório: Apresenta o registro completo de todas as movimentações do romaneio, incluindo criações, alterações, cancelamentos e desmembramentos, permitindo acompanhar toda a evolução do processo de pesagem.
- Desmembrar pesagem: Permite dividir um romaneio em dois ou mais, redistribuindo os pesos. Essa função é utilizada quando uma carga precisa ser separada, seja para atender mais de um produtor, contrato, nota, ou para controle operacional. O peso total é fracionado entre os novos romaneios, mantendo a rastreabilidade.
- Faturar Pesagem: Converte o romaneio em nota fiscal. O sistema gera o documento fiscal a partir dos dados da pesagem, considerando o tipo de operação (compra, venda, devolução, etc.) e aplicando os valores e quantidades definidos. Pode ser feito individualmente ou de forma agrupada, conforme a necessidade.
- Excluir: Remove definitivamente o romaneio da base de dados. Essa ação apaga a pesagem, liberando o saldo dos itens e cancelando qualquer vínculo que essa pesagem possa ter com contratos, notas fiscais ou financeiro.
- Cancelar pesagem: Permite cancelar a pesagem atual, mediante confirmação do usuário, invalidando o romaneio.
[conteúdo visual omitido — ver página/tarefa original]
5.1 Mostrar Relatório
O Relatório de Romaneio apresenta o histórico completo de alterações realizadas em um romaneio e suas derivações (filhos e netos), permitindo o rastreamento detalhado de todas as operações vinculadas à pesagem original.
O relatório tem como finalidade garantir a rastreabilidade e a transparência de todas as etapas relacionadas a um romaneio, desde a criação até eventuais desmembramentos ou cancelamentos.
Com ele, é possível compreender toda a cadeia de vínculos entre romaneios originais, filhos e netos, além de identificar rapidamente quem realizou cada ação e quais valores foram alterados.
[conteúdo visual omitido — ver página/tarefa original]
Campos apresentados no relatório:
- Status: Indica a situação atual do romaneio, como Cadastrada, Faturada, Cancelada, Pendente ou outro status de processo.
- Tipo de pesagem: Mostra a classificação da origem da ação:
- R0 - Romaneio original: Registro original da pesagem.
- R1 - Romaneios filho: Criado a partir do desmembramento do romaneio original.
- R1D - Desmembramento do Filho: Divisão feita a partir de um romaneio filho.
- R2 - Romaneio neto: Resultado de um desmembramento de segundo nível.
- Ação: Indica o tipo de operação realizada, como criação, alteração.
- Romaneio: Número indicador único do romaneio, permitindo rastrear cada registro de forma individual.
- Data e Hora: exibe o momento exato em que ação foi executada, garantindo rastreabilidade temporal das alterações.
- Antes / Depois: Mostra valor ou peso antes e depois da ação, facilitando a identificação de mudanças feitas durante o processo.
- Usuário: Informa o nome do usuário responsável pela operação, caso o romaneio ainda não tenha uma nota vinculada, campo exibe “Sem nota fiscal”.
5.2 Desmembrar pesagem 
O desmembramento é o procedimento que permite dividir uma pesagem (romaneio) original em duas ou mais partes, mantendo o vínculo com a operação principal. Essa funcionalidade é utilizada quando uma mesma carga precisa ser repartida entre diferentes produtores, contratos, notas fiscais ou finalidades.
Durante o desmembramento, o sistema gera novos registros com base nos dados da pesagem de origem, permitindo ajustar quantidades, produtores e informações complementares, sem perder o histórico da operação inicial. O objetivo é garantir rastreabilidade, controle individual das frações da carga e coerência nos cálculos de peso, valores e notas fiscais associadas.
Ao selecionar a opção de desmembramento, é exibida uma modal dividida em três áreas: os dados da pesagem de origem (somente leitura), os campos para registrar o novo desmembramento e a lista de desmembramentos já realizados.
Pesagem de Origem (informações exibidas para consulta):
- Produtor: Produtor responsável pela pesagem original. Logo abaixo do campo é exibido o endereço cadastrado do produtor (ou a mensagem "Endereço Não Informado", quando não houver).
- Item: Produto que foi pesado (ex: soja em grãos, trigo, milho).
- Quantidade Restante: Quantidade ainda disponível para desmembrar, exibida em quilogramas.
- Quantidade Desmembrada: Quantidade já desmembrada da pesagem original, exibida em quilogramas.
Desmembrar (campos para preenchimento):
- Produtor: Produtor que receberá a parte desmembrada. Logo abaixo do campo é exibido o endereço cadastrado do produtor selecionado. (Obrigatório)
- Complemento: Complemento vinculado ao produtor selecionado.
- Quantidade: Peso, em quilogramas (kg), que será desmembrado da pesagem principal. (Obrigatório)
- Chave NF Produtor: Chave da nota fiscal do produtor (caso exista).
- Nº Nota Produtor: Número da nota fiscal relacionada ao desmembramento. (Obrigatório)
- Série NF Produtor: Série da nota fiscal do produtor.
Ao clicar em Salvar, o desmembramento é registrado e exibido na seção Desmembramento, na lateral direita da modal, que apresenta todos os desmembramentos já realizados a partir da pesagem original. A quantidade restante é atualizada automaticamente.
Para finalizar, clique em Concluir. O sistema gera um novo registro de pesagem para cada desmembramento realizado, mantendo o vínculo com o romaneio original.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
5.3 Regras de cancelamento
Esta regra define o comportamento do sistema quanto ao cancelamento de romaneios que possuem vínculos de desmembramento, garantindo integridade de saldos e rastreabilidade entre romaneios originais, filhos e netos.
Cancelamento de Romaneio Filho com Romaneio Original Faturado
- Quando um romaneio original já estiver faturado, nenhum de seus desmembramentos (filhos) poderá ser cancelado. Essa restrição garante a consistência fiscal e impede que uma operação derivada afete um documento fiscal já emitido.
Cancelamento em Cadeia (Romaneio Original → Filho → Neto)
- O retorno de saldo sempre irá seguir a origem direta do desmembramento, respeitando a hierarquia entre romaneios.
-  Cancelamento do Romaneio Filho
- Quando o romaneio filho for cancelado, o saldo (peso, descontos e informações associadas) irão retornar automaticamente para o romaneio original que o gerou.
- O romaneio original terão seus saldos ajustados.
- Cancelamento do Romaneio Neto
- Quando um romaneio neto (criado a partir de um filho) for cancelado, o saldo deve retornar ao romaneio filho que o originou.
- Entretanto, se o romaneio filho já tiver sido cancelado anteriormente, o saldo do neto deve retornar diretamente ao romaneio original (aquele que gerou o filho).
- Esse comportamento garante consistência na movimentação dos saldos e evita que dados retornem a registros já encerrados.
6.0 Pesagem para Produtor Rural
Para realizar a pesagem do tipo produtor rural, basta escolher um tipo de pesagem previamente cadastrada com a flag “Romaneio Produtor Rural“ marcada em seu cadastro:
[conteúdo visual omitido — ver página/tarefa original]
Ao utilizar um tipo de pesagem com a flag marcada, você irá notar que a seção de “Dados Produtor Origem“ não estará mais visível, dando lugar ao seção “Dados Agrícolas“
[conteúdo visual omitido — ver página/tarefa original]
Neste seção, algumas informações podem ser adicionadas:
- Planejamento de Safra: Informe o planejamento de safra referente a essa pesagem.
- Fazenda: Informe a fazenda referente a essa pesagem.
- Área/Talhão: Informe a área ou talhão referente a essa pesagem.
- Cultivar: Informe o cultivar referente a essa pesagem.
- Local de estoque: Informe o local de estoque que esta pesagem está referenciando.
Você pode registrar no sistema a pesagem da produção, aplicando descontos por impurezas e umidade, garantindo o controle preciso da quantidade líquida recebida e o cálculo da produtividade real por hectare.
7.0 Transferência entre Filiais
A rotina de Transferência entre Filiais – Entrada por Pesagem permite registrar a entrada física de mercadorias recebidas de outra filial do mesmo grupo empresarial, utilizando a pesagem real do caminhão e vinculando essa entrada à nota fiscal de transferência emitida pela filial de origem.
Para realizar a transferência entre filiais, é necessário que a opção "Transferência de Entrada" esteja marcada no Tipo de Pesagem (Cadastros » Cereais » Tipo de Pesagem), pois é essa configuração que habilita a seleção das notas fiscais de transferência.
Para que uma nota fiscal de transferência possa ser vinculada a um romaneio, o sistema realizará as seguintes validações obrigatórias:
- A Pessoa (Razão Social) da nota fiscal deve ser a mesma pessoa informada no romaneio.
- O item da nota fiscal deve ser exatamente o mesmo item do romaneio, com o mesmo código e a mesma unidade de medida. O item pode ser compartilhado entre filiais.
- O item da nota não pode estar marcado como "Defensivo Agrícola" no cadastro, pois a transferência de defensivos é realizada por outra rotina.
- A nota fiscal não pode estar vinculada a outro romaneio ativo.
- A nota fiscal deve pertencer ao mesmo grupo empresarial da empresa logada (mesmo CNPJ raiz).
Caso alguma dessas condições não seja atendida, a nota fiscal não poderá ser selecionada para a transferência.
O fluxo da operação funciona da seguinte forma: na filial de origem, deve ser realizada uma pesagem de saída com a geração da nota fiscal de transferência emitida em nome da filial de destino. Na filial de destino, deve ser registrado um romaneio de entrada utilizando um Tipo de Pesagem configurado com a opção "Transferência de Entrada" marcada, permitindo o vínculo da pesagem com a nota fiscal emitida pela filial de origem.
A janela de seleção é exibida durante a pesagem de entrada quando o tipo de pesagem está configurado como Transferência de Entrada, tendo como finalidade vincular o romaneio à nota fiscal de transferência correspondente, garantindo rastreabilidade da origem do produto, validação da quantidade recebida e consistência fiscal e de estoque.
[conteúdo visual omitido — ver página/tarefa original]
7.1 Campos exibidos na modal
Os campos exibidos representam os dados da nota fiscal de transferência recebida:
- Emissão: Data de emissão da nota fiscal de transferência, permitindo conferência de período e alinhamento com a data do romaneio.
- Número: Número da nota fiscal de transferência. Somente notas válidas e disponíveis para vínculo são listadas.
- Estabelecimento: Estabelecimento emissor da nota fiscal de transferência, informando a origem física e fiscal da mercadoria.
- Item: Item vinculado à nota fiscal de transferência, garantindo compatibilidade com o item do romaneio e evitando vínculo incorreto de produto.
- Quantidade: Quantidade total do item constante na nota fiscal de transferência, permitindo a conferência entre a quantidade informada na nota e a quantidade efetivamente recebida no romaneio.
Botões
- Selecionar: Permite selecionar apenas uma nota fiscal de transferência por vez. O romaneio só pode ser vinculado a uma única nota de origem, garantindo rastreabilidade correta.
- Confirmar: Confirma a seleção da nota fiscal, vinculando o romaneio à nota selecionada e utilizando-a como origem oficial da carga.
- Cancelar: Cancela a operação, fechando a janela sem realizar nenhuma vinculação. O romaneio permanece sem nota de origem associada.
---
8.0 Legenda/Status das pesagens
[conteúdo visual omitido — ver página/tarefa original]
- Pendente: Para salvar uma pesagem deve ser necessário somente os campos definidos com obrigatório por default na tela e aqueles definidos no Tipo de Pesagem. Portanto, o Status Pendente só irá ocorrer quando a pesagem foi salva sem informação de Peso Total ou Tara ou ambos esses campos.
- Cadastrada: Quando a pesagem já tiver Peso Total e Tara, mas não tenha gerado notas. Pesagens desmembradas ficarão neste status.
- Faturada: Quando a pesagem gerou uma nota fiscal com status Autorizada.
- NF-e não autorizada: Quando a pesagem gerou uma nota fiscal com status diferente de Autorizada.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2508
13/08/2025
Mayara Xavier Simões
2606
07/05/2026
Autor: Eduardo Krause
 
