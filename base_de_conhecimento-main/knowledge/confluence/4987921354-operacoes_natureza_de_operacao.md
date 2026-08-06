---
confluence_page_id: 4987921354
confluence_versao: 18
titulo: "Operações » Natureza de Operação"
status: ativa
sincronizado_em: 2026-08-05T13:27:01
---

# Operações » Natureza de Operação

Objetivo
A rotina ‘Natureza de Operação’ tem como objetivo facilitar o gerenciamento das operações da empresa, permitindo o cadastro, consulta e manutenção das naturezas de operação utilizadas nos documentos fiscais. Através dessa rotina, é possível adequar as descrições das operações às necessidades específicas de cada empresa, assegurando maior controle e organização nas classificações internas.
Acesso
Cadastros » Operações » Natureza de Operação
Índice
1.0 Pré-requisitos
Não existem pré-requisitos específicos para utilizar a rotina.
2.0 Seção 'Natureza de Operação'
Nesta seção, é possível selecionar o tipo de documento que será utilizado na Natureza de Operação. A escolha do tipo influencia diretamente os campos exibidos abaixo no card, de acordo com as necessidades específicas de cada processo operacional.
Os tipos de documentos disponíveis são:
- Documento Fiscal
- CT-e
- Pedido
- Compra
- Contrato
- Lançamento Financeiro
- Ajuste Local Estoque
- Apontamento
- Romaneio de Produtor Rural
Além da seleção do tipo de documento, é obrigatório o preenchimento do campo Descrição, que corresponde ao nome da Natureza de Operação. Esse nome pode ser genérico ou específico, conforme a necessidade da empresa, e é utilizado para facilitar a identificação e o gerenciamento das naturezas cadastradas no sistema. 
Ao preencher a Descrição com termos como “Compra”, “Venda”, entre outros, o sistema realiza uma busca automática e exibe uma lista de naturezas semelhantes já existentes. O usuário poderá então:
- Selecionar uma natureza existente, aproveitando os dados já cadastrados; ou
- Criar uma nova natureza, clicando em ‘Cadastrar Nova’. Neste caso, todos os campos da tela serão exibidos em branco para que o novo cadastro seja realizado do zero.
Cada tipo de documento selecionado habilita campos específicos, que devem ser preenchidos conforme a operação. Esses campos serão detalhados nas próximas seções.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Documento Fiscal
2.1.1 Seção 'Geral'
Ao selecionar a opção ‘Documento Fiscal’, será habilitado a seção ‘Geral’ onde serão exibidos os seguintes campos:
- Tipo de Operação: selecione o tipo de movimentação de estoque que deve ser realizada, conforme as opções disponíveis (como entrada, saída, transferência, devolução, entre outras). Este campo trata exclusivamente da movimentação dos itens no estoque. Campo de preenchimento obrigatório.
- Tipo de Emissão: campo de preenchimento obrigatório. Selecione entre as opções:
-  Própria: indica que a natureza de operação será utilizada para documentos fiscais emitidos pela própria empresa
- Terceiros: indica que a natureza de operação será utilizada para a entrada de documentos fiscais emitidos por outras empresas.
- Tipo Rateio de Frete Gerencial: esta opção pode ser utilizada em naturezas de entrada, permitindo definir o critério de rateio do frete entre os itens da nota. É possível selecionar entre as opções Valor ou Quantidade. Ao utilizar uma natureza com essa configuração na rotina ‘Nota Fiscal’, serão habilitados os campos Tipo Rateio de Frete Gerencial — preenchido automaticamente com a opção definida no cadastro da natureza — e Frete Gerencial, onde será informado o valor a ser rateado entre os itens da nota conforme o tipo selecionado.
- Essa opção define como o valor do frete será distribuído entre os itens de uma nota de entrada quando ela estiver vinculada a um conhecimento de transporte. Ao realizar esse vínculo, o valor do transporte passa a compor o custo da mercadoria adquirida, impactando diretamente na formação do custo final do estoque. O rateio do frete poderá ser realizado conforme uma das seguintes formas:
- Valor: o valor do frete será distribuído proporcionalmente ao valor monetário de cada item da nota.
- Peso Líquido: o valor do frete será distribuído proporcionalmente ao peso líquido informado para cada item (o peso do item deve ser informado diretamente no cadastro do item).
- Peso Bruto: o valor do frete será distribuído proporcionalmente ao peso bruto informado para cada item (o peso do item deve ser informado diretamente no cadastro do item).
Caso nenhuma opção seja selecionada, o sistema mantém o comportamento padrão, que é considerar o valor para rateio do frete.
- Origem do Valor: selecione a base de preço que o sistema utilizará para sugerir automaticamente o valor unitário dos itens ao utilizar esta natureza de operação na rotina 'Nota Fiscal'. As opções disponíveis são:
- Preço de Venda: o valor será buscado do campo ‘Preço de Venda’ apresentado em cadastros » itens »item;
- Custo de Aquisição (Última Compra): o valor será o preço líquido unitário da última compra aprovada ou recebida do item na filial. Para documentos com data retroativa, será considerada a última compra realizada até a data de emissão do documento;
- Custo Médio: o valor será o custo médio do item vigente na data de emissão do documento. Para documentos retroativos, o sistema busca o custo médio válido naquela data, e não o custo atual.
Caso o campo seja mantido com a opção "Selecione", o sistema ignora esta configuração e aplica a regra de cálculo padrão da rotina. Quando não for encontrado um valor válido para a origem configurada (valor igual a R$ 0,00), o sistema exibirá um alerta informando que o valor unitário do item deve ser preenchido manualmente para prosseguir, impedindo a emissão da nota fiscal com valor zerado.
- Utiliza CIAP: marque esta opção quando a natureza de operação for utilizada para controle de ICMS do Ativo Imobilizado (CIAP). Essa marcação indica que os documentos fiscais vinculados a essa natureza devem ser considerados nos registros e apurações relacionados ao CIAP.
- Utiliza Pedido: marque esta opção caso deseje que a natureza de operação esteja disponível para seleção na rotina ‘Pedido de Venda’. Essa configuração permite associar a natureza ao processo comercial de geração do pedido.
- Movimenta Exportação: marque esta opção quando a natureza de operação envolver exportação de mercadorias. Ao utilizá-la na rotina ‘Nota Fiscal’, serão habilitados os campos específicos da operação de exportação, como Tipo de Exportação, Número do Registro de Exportação, entre outros exigidos para esse tipo de operação.
- Imprimir Vendedor: marque esta opção para que o nome do vendedor informado seja impresso automaticamente no campo de Informações Complementares da Nota Fiscal, ao utilizar esta natureza de operação.
- NFC-e Pagamento Eletrônico: Essa opção foi criada especialmente para atender a legislação do Rio Grande do Sul que, desde 1º de janeiro de 2024, determinou que os estabelecimentos passariam a ser obrigados a integrar a emissão da NFC-e (Nota Fiscal de Consumidor Eletrônica) aos meios de pagamento eletrônicos, como cartões, Pix e TEF, nas vendas realizadas de forma presencial. Essa exigência foi estabelecida pela Receita Estadual com o objetivo de ampliar a transparência das operações comerciais e reduzir práticas de sonegação fiscal. A integração ocorre por meio do sistema TEF (Transferência Eletrônica de Fundos), que garante a comunicação automática e segura entre o Ponto de Venda (PDV) do estabelecimento e as instituições financeiras responsáveis pelo processamento dos pagamentos. Essa opção só é habilitada quando o ‘Tipo de Operação' selecionado for o 'MPE - Meio de Pagamento Eletrônico’.
[conteúdo visual omitido — ver página/tarefa original]
- Restringir Visualização?: Essa caixa de seleção será exibida quando for incluído uma nova natureza de operação do tipo ‘Documento Fiscal' ou 'Lançamento Financeiro’. Ao marcá-la, o administrador do sistema poderá definir permissões de visualização para que determinadas movimentações fiscais ou financeiras fiquem restritas apenas aos usuários autorizados garantindo sigilo de informações sensíveis. Para que a restrição passe a valer, é necessário ajustar também as permissões do usuário das rotinas Processos > Movimentações Fiscais > Nota Fiscal e Processos > Financeiro > Lançamentos Financeiros.
- Como exemplo, ao criar uma natureza de lançamento financeiro chamada 'Salários a pagar' e a opção de restrição estiver marcada e o usuário não possuir permissão de visualização de naturezas restritas, ao consultar as duplicatas a pagar ou tentar acessar um lançamento financeiro com essa natureza, nada será exibido ao usuário.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Na rotina Cadastros > Usuários > Grupos de usuários, ao selecionar um grupo e adicionar as rotinas Processos > Movimentações Fiscais > Nota Fiscal e Processos > Financeiro > Lançamentos Financeiros será exibido um botão para restringir ou não esses lançamentos:
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.1.1.1 Nota de Débito e Crédito
No campo ‘Tipo de Operação', quando selecionadas as opções ‘Nota de Débito’ ou ‘Nota de Crédito’, todos os campos permanecem iguais, podendo parametrizar como necessário. A única diferença será na ’Finalidade da NF-e' que somente as opções ‘Nota de Débito' ou 'Nota de Crédito’ estarão disponíveis para seleção. 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.1.2 Seção ‘Financeiro’
Nesta seção, poderão ser vinculadas as formas de pagamento que serão utilizadas em conjunto com a natureza de operação, por meio do campo Forma de Pagamento. É possível associar uma ou mais formas, conforme necessário. As opções disponíveis incluem:
- Dinheiro
- Duplicata/Boleto
- Cartão
- Cheque
- Adiantamento
- Crédito devolução
- Abatimento
- Bens e Ativos
- Comissão
- PIX
As formas de pagamento vinculadas aqui serão exibidas automaticamente na seção Financeiro durante a saída ou entrada na rotina Nota Fiscal, facilitando o preenchimento e controle das condições de pagamento.
[conteúdo visual omitido — ver página/tarefa original]
2.1.3 Seção ‘Tributação’
Nesta seção, podem ser selecionadas algumas opções que influenciam diretamente a geração da nota fiscal. Essas configurações devem ser utilizadas conforme a necessidade da empresa e a natureza da operação.
Abaixo estão os campos disponíveis para marcação:
- CST IBS CBS: Neste campo, é possível selecionar o CST do IBS/CBS que será utilizado na emissão de uma natureza de operação específica. Dessa forma, sempre que essa natureza de operação for selecionada para a emissão da nota fiscal, a configuração do CST será aplicada automaticamente, respeitando a hierarquia de prioridades, na qual a natureza de operação prevalece.
- Classificação tributária IBS CBS: Neste campo, é possível definir a classificação tributária do IBS/CBS vinculada à natureza de operação. Essa classificação será utilizada para determinar o tratamento tributário aplicável na emissão da nota fiscal, sendo aplicada automaticamente sempre que a natureza de operação correspondente for selecionada, em conformidade com as regras fiscais vigentes.
- Altera Imposto da Nota: ao marcar esta opção, será permitido alterar manualmente os impostos diretamente nos itens da nota fiscal ao utilizar esta natureza na rotina de emissão. Essa funcionalidade é útil em casos onde é necessário ajustar a tributação, como em casos de rejeição.
- Imprime Alíquota IBPT: ao marcar esta opção, será incluída nas Informações Complementares da nota fiscal uma estimativa dos impostos incidentes na operação, conforme dados fornecidos pela tabela IBPT (Instituto Brasileiro de Planejamento e Tributação).
[conteúdo visual omitido — ver página/tarefa original]
2.1.4 Seção ‘Documento’
Nesta seção, podem ser vinculadas as informações necessárias para a emissão ou entrada de documentos fiscais que utilizam a natureza de operação. Os campos disponíveis devem ser preenchidos conforme as regras da empresa e os parâmetros fiscais exigidos:
- Série: informe a série do documento fiscal que será utilizada com esta natureza de operação. Essa série deve estar previamente cadastrada na rotina Configurações » Documentos Fiscais » Modelo/Série e deve ser compatível com o Modelo de Documento selecionado abaixo.
- Modelo de Documento: selecione o modelo do documento fiscal (por exemplo, NF-e, NFC-e) que será utilizado nas operações relacionadas a esta natureza. Esse campo é obrigatório e define o tipo de nota fiscal que será gerada ou recebida.
- Finalidade da NF-e: este campo é utilizado somente em notas fiscais de emissão própria, para indicar a finalidade da operação. As opções disponíveis são:
- NF-e Normal: utilizada para operações regulares de venda, remessa, entre outras.
- NF-e Complementar: utilizada para complementar valores ou dados de uma Nota já emitida.
- NF-e de Ajuste: utilizada para correções ou ajustes que não envolvam circulação de mercadorias.
- Devolução de Mercadoria: utilizada quando há retorno total ou parcial de produtos ao remetente.
[conteúdo visual omitido — ver página/tarefa original]
2.1.5 Seção ‘Naturezas Referenciadas’
Nesta seção, é possível configurar se a natureza de operação atual poderá ou deverá referenciar notas fiscais emitidas com outras naturezas. Essa funcionalidade é útil em casos de devolução, complementação ou ajustes de documentos anteriores.
Ao selecionar uma das opções, o sistema habilitará automaticamente, na rotina de Nota Fiscal, uma seção específica para inserção das notas referenciadas. Opções disponíveis:
- Permite Referenciar Documentos Fiscais: selecionando esta opção, o sistema permite que, ao emitir uma nota fiscal com esta natureza, o usuário possa informar documentos fiscais anteriores, quando necessário.
- Obriga Referenciar um Documento Fiscal: ao marcar esta opção, o sistema exige obrigatoriamente o preenchimento de um documento fiscal referenciado ao utilizar esta natureza na emissão da nota.
- Natureza da Operação: neste campo, deve ser informada a natureza de operação que será referenciada. Ela servirá como base para validar e controlar o vínculo entre os documentos fiscais. Campo de preenchimento obrigatório.
[conteúdo visual omitido — ver página/tarefa original]
2.1.6 Seção ‘Cereais’
Nesta seção, estão disponíveis configurações específicas para operações com grãos, permitindo controlar a integração com contratos, safras e romaneios. As opções abaixo, devem ser configuradas conforme a política da empresa e os processos adotados no recebimento e comercialização de produtos agrícolas. 
- Realiza baixa de contratos? selecione se a natureza de operação irá realizar a baixa de contratos de compra ou venda. Esta opção controla o vínculo entre a nota fiscal e contratos previamente cadastrados.
- Não: a natureza não realizará baixa de contratos.
- Sim, obrigar: a nota fiscal emitida com esta natureza deverá obrigatoriamente estar vinculada a um contrato. Ao selecionar esta opção, será habilitado o campo Naturezas de Operação, onde será obrigatório informar quais naturezas de contrato são permitidas para vínculo.
- Sim, mas não obrigar: a natureza permite o vínculo com contrato, mas não exige obrigatoriamente o preenchimento no momento da emissão.
- Obriga Safra: quando marcada, torna obrigatório o preenchimento da safra na emissão da nota fiscal.
- Obriga romaneio de origem: quando marcada, exige que seja informado o romaneio de origem relacionado à operação.
- Clona dados de frete do romaneio para NF: ao marcar esta opção, os dados de frete registrados no romaneio serão copiados automaticamente para a nota fiscal.
- Valida endereço do romaneio: marcando essa opção, habilita a validação do endereço do romaneio, garantindo que as informações estejam consistentes com os dados da nota fiscal.
- Imprime nas observações a pesagem e o romaneio: ao marcar, permite que os dados de pesagem e o número do romaneio sejam impressos automaticamente nas observações da nota fiscal.
- Validar pendências de cobrança de serviço:  ao marcar essa opção, o sistema realizará, no momento da emissão da Nota Fiscal de Saída, uma validação obrigatória para verificar se existem serviços pendentes de cobrança relacionados à pessoa (cliente ou fornecedor) envolvida na operação. Essa verificação considera serviços como armazenagem, secagem, limpeza, classificação entre outros associados às notas de entrada ou depósito vinculadas à operação.
Caso existam pendências, o sistema impedirá a emissão da nota fiscal até que a situação seja regularizada ou os serviços sejam devidamente cobrados.
[conteúdo visual omitido — ver página/tarefa original]
2.2  CT-e
Ao selecionar a opção ‘CT-e’, será obrigatório o preenchimento do campo Descrição, que corresponde ao nome da Natureza de Operação. Esse nome pode ser genérico ou específico, conforme a necessidade da empresa, e é utilizado para facilitar a identificação e o gerenciamento das naturezas cadastradas no sistema. 
Ao preencher a Descrição com termos como “Entrada”, “Saída”, entre outros, o sistema realiza uma busca automática e exibe uma lista de naturezas semelhantes já existentes. O usuário poderá então:
- Selecionar uma natureza existente, aproveitando os dados já cadastrados; ou
- Criar uma nova natureza, clicando em ‘Cadastrar Nova’. Neste caso, todos os campos da tela serão exibidos em branco para que o novo cadastro seja realizado do zero. 
2.2.1 Seção 'Geral'
Na seção ‘Geral’, estão os campos que devem ser preenchidos ao cadastrar ou editar uma natureza de operação para CT-e:
- Tipo de Operação: campo obrigatório. Selecione se essa operação será de entrada ou saída de conhecimento de transporte.
- Tipo de Serviço: campo obrigatório. Selecione a modalidade do serviço de transporte prestado, conforme as opções disponíveis:
- Normal: Emitido pela transportadora que realiza diretamente a prestação do serviço de transporte da carga.
- Subcontratação: Emitido quando uma transportadora contrata outra para executar total ou parcialmente o transporte, mantendo a responsabilidade perante o cliente.
- Redespacho: Emitido quando parte do transporte é repassada a outra transportadora para dar continuidade ao percurso da carga.
- Redespacho Intermediário: Emitido por uma transportadora que recebe a carga em redespacho e a repassa para outra transportadora antes da entrega final.
- Serviço Vinculado a Multimodal: Emitido para um transporte que integra uma operação multimodal, envolvendo dois ou mais modais sob um único contrato de transporte.
- Transporte de Pessoas: Emitido para documentar a prestação de serviço de transporte de passageiros.
- Transporte de Valores: Emitido para registrar o transporte de dinheiro, títulos, documentos ou outros bens de alto valor que exigem segurança especializada.
- Transporte de Bagagem: Emitido para documentar o transporte de bagagens, geralmente vinculado ao transporte de passageiros.
- Tipo de Ct-e: campo obrigatório. Selecione o tipo de CT-e será emitido com esta natureza de operação:
- Ct-e Normal: para operações regulares de transporte.
- Ct-e de Complemento de Valores: para complementar valores de um CT-e já emitido.
- Ct-e Substituto: para substituição de um CT-e anterior em casos específicos.
- Unidade de Medida: campo obrigatório. Informe a unidade de medida utilizada no transporte (por exemplo: Kg, Tonelada, Metro Cúbico). Selecione entre as opções disponíveis conforme a forma de cobrança ou controle do serviço prestado.
- Componentes do Valor de Prestação: campo obrigatório. Selecione um ou mais itens que compõem o valor total da prestação do serviço de transporte, como frete, pedágios, impostos, entre outros encargos. Os componentes selecionados serão utilizados na rotina Conhecimento de Transportes, para compor corretamente o valor do CT-e e garantir o correto preenchimento fiscal e financeiro do documento.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Seção 'Tributação'
Em função da Reforma Tributária, o sistema passou a exigir o preenchimento destes campos em todas as naturezas de operação vinculadas ao documento CT-e, tornando-os obrigatórios para garantir a conformidade fiscal.
- CST IBS CBS: Neste campo, é possível selecionar o CST do IBS/CBS que será utilizado na emissão de uma natureza de operação específica. Dessa forma, sempre que essa natureza de operação for selecionada para a emissão da nota fiscal, a configuração do CST será aplicada automaticamente, respeitando a hierarquia de prioridades, na qual a natureza de operação prevalece.
- Classificação tributária IBS CBS: Neste campo, é possível definir a classificação tributária do IBS/CBS vinculada à natureza de operação. Essa classificação será utilizada para determinar o tratamento tributário aplicável na emissão da nota fiscal, sendo aplicada automaticamente sempre que a natureza de operação correspondente for selecionada, em conformidade com as regras fiscais vigentes.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Seção ‘Documento’
Nesta seção, podem ser vinculadas as informações necessárias para a emissão ou entrada de conhecimentos de transporte que utilizam a natureza de operação. Os campos disponíveis devem ser preenchidos conforme as regras da empresa e os parâmetros fiscais exigidos:
- Série: informe a série do documento fiscal que será utilizada com esta natureza de operação. Essa série deve estar previamente cadastrada na rotina Configurações » Documentos Fiscais » Modelo/Série e deve ser compatível com o Modelo de Documento selecionado abaixo.
- Modelo de Documento: selecione o modelo do documento fiscal (por exemplo, CT-e) que será utilizado nas operações relacionadas a esta natureza. Esse campo é obrigatório e define o tipo de conhecimento de transporte que será gerado ou recebido. Os modelos de documento fiscal para CT-e aceitos pelo Filt são os seguintes:
- 08 - Conhecimento de Transporte Rodoviário de Cargas;
- 57 - Conhecimento de Transporte eletrônico CT-e;
- 67 - Conhecimento de Transporte Eletrônico para Outros Serviços - CT-e OS;
- Alterar Imposto do CTe: ao marcar esta opção, será permitido alterar manualmente os impostos diretamente na seção da Tributação do Conhecimento de Transporte, ao utilizar esta natureza. Essa funcionalidade é útil em casos onde é necessário ajustar a tributação, como em casos de rejeição.
[conteúdo visual omitido — ver página/tarefa original]
2.2.4 Seção ‘Naturezas Referenciadas’
Nesta seção, é possível configurar se a natureza de operação atual poderá ou deverá referenciar notas fiscais emitidas com outras naturezas. Essa funcionalidade é útil em casos de substituição, complementação ou ajustes de documentos anteriores.
Ao selecionar uma das opções abaixo, o sistema habilitará automaticamente, na rotina de Conhecimento de Transporte, uma seção específica para inserção das notas referenciadas. Opções disponíveis:
- Permite Referenciar Documentos Fiscais: selecionando esta opção, o sistema permite que, ao emitir um conhecimento de transporte com esta natureza, o usuário possa informar documentos fiscais anteriores, quando necessário. Atualmente, a referência é permitida apenas para notas fiscais eletrônicas (NF-e) emitidas pela própria empresa.
- Obriga Referenciar um Documento Fiscal: ao marcar esta opção, o sistema exige obrigatoriamente o preenchimento de um documento fiscal referenciado ao utilizar esta natureza na emissão da nota. Atualmente, a referência é permitida apenas para notas fiscais eletrônicas (NF-e) emitidas pela própria empresa.
- Natureza da Operação: neste campo, deve ser informada a natureza de operação que será referenciada. Ela servirá como base para validar e controlar o vínculo entre os documentos fiscais. Campo de preenchimento obrigatório.
[conteúdo visual omitido — ver página/tarefa original]
2.2.5 Seção ‘Financeiro’
Nesta seção, poderão ser vinculadas as formas de pagamento que serão utilizadas em conjunto com a natureza de operação, por meio do campo Forma de Pagamento. É possível associar uma ou mais formas, conforme necessário. As opções disponíveis incluem:
- Dinheiro
- Duplicata/Boleto
- Cartão
- Cheque
- Adiantamento
- Crédito devolução
- Abatimento
- Bens e Ativos
- Comissão
- PIX
As formas de pagamento vinculadas aqui serão exibidas automaticamente na seção Financeiro durante a saída ou entrada na rotina Conhecimento de Transporte, facilitando o preenchimento e controle das condições de pagamento.
[conteúdo visual omitido — ver página/tarefa original]
2.3  Pedido
Ao selecionar a opção Pedido, será obrigatório o preenchimento do campo Descrição, que corresponde ao nome da Natureza de Operação. Esse nome pode ser genérico ou específico, conforme a necessidade da empresa, e é utilizado para facilitar a identificação e o gerenciamento das naturezas cadastradas no sistema. 
Ao preencher a Descrição com termos como “Compra”, “Pedido”, entre outros, o sistema realiza uma busca automática e exibe uma lista de naturezas semelhantes já existentes. O usuário poderá então:
- Selecionar uma natureza existente, aproveitando os dados já cadastrados; ou
- Criar uma nova natureza, clicando em ‘Cadastrar Nova’. Neste caso, todos os campos da tela serão exibidos em branco para que o novo cadastro seja realizado do zero. 
2.3.1 Seção 'Geral'
Na seção ‘Geral’, estão os campos que devem ser preenchidos ao cadastrar ou editar uma natureza de operação para Pedido:
- Tipo de Operação: selecione o tipo de movimentação de estoque que deve ser realizada, conforme as opções disponíveis relacionadas a pedidos de compra e venda. Este campo trata exclusivamente da movimentação dos itens no estoque. Campo de preenchimento obrigatório.
- Natureza Operação Documento Fiscal: selecione a natureza de operação que será vinculada ao pedido, para que seja utilizada na emissão ou entrada da nota fiscal durante a etapa de faturamento. Campo de preenchimento obrigatório.
- Natureza de Operação para Consignação NF-e: selecione a natureza de operação que será utilizada na emissão da NF-e de consignação, nos casos em que os produtos forem enviados ao cliente em regime de consignação mercantil (isto é, ainda pertencem à empresa até sua efetiva venda).
- Natureza Operação Simples Remessa NF-e: selecione a natureza de operação que deverá ser usada quando o pedido gerar uma NF-e de simples remessa, como nos casos de envio para industrialização, demonstração. Esta natureza deverá estar vinculada à natureza informada no campo Natureza Operação Documento Fiscal, garantindo o controle e o vínculo correto entre os documentos.
- Mensagem no Pedido: campo do tipo caixa de texto multilinha que permite cadastrar uma mensagem padrão para ser apresentada automaticamente nos pedidos emitidos com esta natureza de operação, garantindo maior padronização das informações nos documentos comerciais. O campo aceita textos longos, sem limitação restritiva, incluindo acentuação, símbolos, pontuação e quebras de linha, preservando integralmente a formatação cadastrada. No momento da emissão/impressão do pedido, a mensagem parametrizada será apresentada no documento logo abaixo das observações do pedido, respeitando a formatação original. Caso o conteúdo ultrapasse o espaço disponível na frente do pedido, a impressão continuará automaticamente no verso do documento, garantindo que as informações sejam apresentadas integralmente, sem truncamentos. Quando o campo estiver vazio, a impressão do pedido será realizada normalmente, sem espaços em branco indevidos na área da mensagem. Campo de preenchimento facultativo.
2.3.2 Seção ‘Financeiro’
Nesta seção, poderão ser vinculadas as formas de pagamento que serão utilizadas em conjunto com a natureza de operação, por meio do campo Forma de Pagamento. É possível associar uma ou mais formas, conforme necessário. As opções disponíveis incluem:
- Dinheiro
- Duplicata/Boleto
- Cartão
- Cheque
- Adiantamento
- Crédito devolução
- Abatimento
- Bens e Ativos
- Comissão
- PIX
As formas de pagamento vinculadas aqui serão exibidas automaticamente na seção Financeiro durante a saída ou entrada na rotina Pedido de venda, facilitando o preenchimento e controle das condições de pagamento.
[conteúdo visual omitido — ver página/tarefa original]
2.4  Compra
Ao selecionar a opção Compra, será obrigatório o preenchimento do campo Descrição, que corresponde ao nome da Natureza de Operação. Esse nome pode ser genérico ou específico, conforme a necessidade da empresa, e é utilizado para facilitar a identificação e o gerenciamento das naturezas cadastradas no sistema. 
Ao preencher a Descrição com termos como “Compra”, “Pedido”, entre outros, o sistema realiza uma busca automática e exibe uma lista de naturezas semelhantes já existentes. O usuário poderá então:
- Selecionar uma natureza existente, aproveitando os dados já cadastrados; ou
- Criar uma nova natureza, clicando em ‘Cadastrar Nova’. Neste caso, todos os campos da tela serão exibidos em branco para que o novo cadastro seja realizado do zero. 
2.4.1 Seção 'Geral'
Na seção ‘Geral’, estão os campos que devem ser preenchidos ao cadastrar ou editar uma natureza de operação para Compra:
- Tipo de Operação: selecione o tipo de movimentação de estoque que deve ser realizada, conforme as opções disponíveis relacionadas a pedidos de compra. Este campo trata exclusivamente da movimentação dos itens no estoque. Campo de preenchimento obrigatório. 
- Utiliza CIAP: marque esta opção quando a natureza de operação for utilizada para controle de ICMS do Ativo Imobilizado (CIAP). Essa marcação indica que os documentos fiscais vinculados a essa natureza devem ser considerados nos registros e apurações relacionados ao CIAP.
As naturezas de operação cadastradas nesta seção serão utilizadas na rotina Processos » Compras » Pedido Compra.
[conteúdo visual omitido — ver página/tarefa original]
2.5  Contrato
Ao selecionar a opção Contrato, será obrigatório o preenchimento do campo Descrição, que corresponde ao nome da Natureza de Operação. Esse nome pode ser genérico ou específico, conforme a necessidade da empresa, e é utilizado para facilitar a identificação e o gerenciamento das naturezas cadastradas no sistema. 
Ao preencher a Descrição com termos como “Compra”, “Contrato”, entre outros, o sistema realiza uma busca automática e exibe uma lista de naturezas semelhantes já existentes. O usuário poderá então:
- Selecionar uma natureza existente, aproveitando os dados já cadastrados; ou
- Criar uma nova natureza, clicando em ‘Cadastrar Nova’. Neste caso, todos os campos da tela serão exibidos em branco para que o novo cadastro seja realizado do zero. 
Esta rotina permite configurar as naturezas de operação utilizadas em contratos de compra e venda de grãos. As definições realizadas aqui determinam o comportamento do sistema na emissão, controle e movimentação dos contratos agrícolas.
2.5.1 Seção 'Geral'
Na seção ‘Geral’, estão os campos que devem ser preenchidos ao cadastrar ou editar uma natureza de operação para Contrato:
- Tipo de Operação: selecione se a natureza será utilizada em contratos de entrada ou saída. Essa operação não movimenta estoque, apenas define o tipo de relação contratual.
- Modelo: selecione o modelo de contrato que será utilizado como padrão de impressão ao gerar novos contratos com esta natureza.
O modelo deve estar previamente cadastrado na rotina Cereais » Modelo Contrato.
2.5.2 Seção ‘Movimentação’
Nesta seção, são definidas as regras de controle de saldo e restrições de movimentação para os contratos vinculados a essa natureza:
- Movimentar contrato por:
Selecione o critério que será utilizado para validar o saldo do contrato durante sua execução. As opções são:
- Quantidade: o contrato será controlado com base na quantidade negociada (ex: sacas, toneladas).
- Valor: o contrato será controlado pelo valor financeiro previamente definido, quando aplicável.
- Bloquear movimentação pela Data de Entrega: quando esta opção estiver marcada, o sistema impede a baixa do contrato caso a data de entrega informada esteja vencida. Esse recurso é indicado para empresas que desejam garantir o cumprimento dos prazos contratuais antes de permitir qualquer movimentação.
2.5.3 Seção ‘Itens’
Nesta seção, é possível pré-definir os itens que poderão ser utilizados nos contratos vinculados a essa natureza de operação. Isso garante maior controle e padronização nas negociações.
- Para adicionar um item, clique em “Adicionar Item”.
- É possível cadastrar diversos itens, mas no momento da geração do contrato, será selecionado apenas um deles.
- Os itens cadastrados aqui devem estar previamente registrados no cadastro de produtos.
Essa configuração não movimenta estoque, mas define quais produtos podem ser contratados com base na natureza de operação.
[conteúdo visual omitido — ver página/tarefa original]
2.6  Lançamento Financeiro
Ao selecionar a opção Lançamento Financeiro, será obrigatório o preenchimento do campo Descrição, que corresponde ao nome da Natureza de Operação. Esse nome pode ser genérico ou específico, conforme a necessidade da empresa, e é utilizado para facilitar a identificação e o gerenciamento das naturezas cadastradas no sistema. 
Ao preencher a Descrição com termos como “Compra”, “Lançamento”, entre outros, o sistema realiza uma busca automática e exibe uma lista de naturezas semelhantes já existentes. O usuário poderá então:
- Selecionar uma natureza existente, aproveitando os dados já cadastrados; ou
- Criar uma nova natureza, clicando em ‘Cadastrar Nova’. Neste caso, todos os campos da tela serão exibidos em branco para que o novo cadastro seja realizado do zero. 
2.6.1 Seção 'Geral'
Na seção ‘Geral’, estão os campos que devem ser preenchidos ao cadastrar ou editar uma natureza de operação para Lançamento Financeiro:
- Tipo de Operação: selecione o tipo de movimentação financeira que será realizada, conforme as opções disponíveis:
- Outros Recebimentos – para entradas de valores (como recebimentos de clientes);
- Outros Pagamentos – para saídas de valores (como pagamentos a fornecedores).
- Para pagamentos, o sistema passa a disponibilizar uma nova caixa de seleção denominada “Não gerar provisão contábil”. Após marcada, essa opção não poderá ser desmarcada.
- Quando habilitada, permite que pagamentos com acerto financeiro do tipo “Duplicata a pagar” sejam gerados sem a criação de lançamentos contábeis. Dessa forma, o usuário pode programar despesas financeiras fixas para um período completo, deixando a geração do lançamento contábil apenas para o momento da baixa da duplicata.
[conteúdo visual omitido — ver página/tarefa original]
Este campo define a natureza da movimentação no financeiro e é de preenchimento obrigatório.
- Tipo de Emissão: este campo não é configurável e será sempre exibido como Própria, pois a emissão dos lançamentos financeiros parte da própria empresa.
2.6.2 Seção ‘SPED Reinf’
Esta seção é exibida apenas para naturezas de operação do tipo Lançamento Financeiro. Nela, são definidas as informações fiscais que serão utilizadas na apuração e transmissão dos eventos da EFD-Reinf (Escrituração Fiscal Digital de Retenções e Outras Informações Fiscais) para os lançamentos financeiros vinculados a esta natureza de operação. Todos os campos desta seção são de preenchimento facultativo.
[conteúdo visual omitido — ver página/tarefa original]
Os campos disponíveis são:
- - Natureza de Rendimento SPED Reinf: selecione a natureza de rendimento que classificará o lançamento financeiro perante o SPED Reinf, conforme a tabela de naturezas de rendimento prevista na legislação. As opções são apresentadas por código e descrição. Quando este campo é preenchido, os lançamentos financeiros vinculados a esta natureza de operação passam a entrar na apuração do EFD-Reinf e os campos de IRRF são exibidos no card Tributação da tela de Lançamento Financeiro. Quando não preenchido, os lançamentos dessa natureza nunca entram na apuração do EFD-Reinf, independentemente do preenchimento de qualquer outro campo desta seção.
- Código Receita Federal IRRF: selecione o código de recolhimento da Receita Federal referente ao Imposto de Renda Retido na Fonte (IRRF) que será aplicado aos lançamentos financeiros que utilizarem esta natureza de operação.
- Fato Gerador: selecione o evento que caracteriza o fato gerador da retenção para fins de apuração do SPED Reinf. O campo é apresentado por padrão com a opção "Pagamento" selecionada. As opções disponíveis são:
- Reconhecimento: o lançamento é listado na tela da SPED Reinf assim que ele existe no sistema, independentemente de já ter sido pago ou quitado.
- Pagamento: o lançamento só é listado na tela da SPED Reinf quando já estiver pago ou quitado.
- Tipo de Isenção: selecione o tipo de isenção aplicável ao lançamento, quando houver. Por padrão, o campo é exibido com a opção "Selecione".
2.6.3 Seção ‘Financeiro’
Nesta seção, poderão ser vinculadas as formas de pagamento que serão utilizadas em conjunto com a natureza de operação, por meio do campo Forma de Pagamento. É possível associar uma ou mais formas, conforme necessário. As opções disponíveis incluem:
- Dinheiro
- Duplicata/Boleto
- Cartão
- Cheque
- Adiantamento
- Crédito devolução
- Abatimento
- Bens e Ativos
- Comissão
- PIX
As formas de pagamento vinculadas aqui serão exibidas automaticamente na seção Acerto Financeiro na rotina Processos » Financeiro » Lançamentos Financeiros, facilitando o preenchimento e controle das condições de pagamento.
[conteúdo visual omitido — ver página/tarefa original]
2.7  Ajuste Local Estoque
Ao selecionar a opção Ajuste Local Estoque, será obrigatório o preenchimento do campo Descrição, que corresponde ao nome da Natureza de Operação. Esse nome pode ser genérico ou específico, conforme a necessidade da empresa, e é utilizado para facilitar a identificação e o gerenciamento das naturezas cadastradas no sistema. 
Ao preencher a Descrição com termos como “Compra”, “Ajuste”, entre outros, o sistema realiza uma busca automática e exibe uma lista de naturezas semelhantes já existentes. O usuário poderá então:
- Selecionar uma natureza existente, aproveitando os dados já cadastrados; ou
- Criar uma nova natureza, clicando em ‘Cadastrar Nova’. Neste caso, todos os campos da tela serão exibidos em branco para que o novo cadastro seja realizado do zero. 
2.7.1 Seção 'Geral'
Na seção ‘Geral’, estão os campos que devem ser preenchidos ao cadastrar ou editar uma natureza de operação para Ajuste Local Estoque:
- Tipo de Operação: este campo não é configurável e será sempre exibido como TES - Transferência Estoque - Saída, podendo movimentar somente o estoque definido nesse tipo de operação. Essa operação movimenta exclusivamente o estoque, permitindo a transferência de itens entre locais de estoque cadastrados na empresa.
- Local de Estoque Destino: informe o local de estoque de destino para onde os itens serão transferidos no momento do ajuste.
As naturezas cadastradas aqui serão exibidas no campo Natureza Operação na rotina Processos » Estoque » Transferência entre Locais de Estoque.
[conteúdo visual omitido — ver página/tarefa original]
2.8  Apontamento
A Natureza de Operação do tipo Apontamento serve para registrar no sistema as atividades realizadas no campo, como a aplicação de insumos, o uso de máquinas ou de mão de obra, desta forma você consegue acompanhar o que foi aplicado em cada talhão ou área, bem como consumo de produtos e recursos usados na atividade e o histórico completo das operações realizadas durante a safra.
Em resumo, o apontamento é o registro que mostra como a atividade aconteceu na prática, dando rastreabilidade e organizando as informações, sem confundir com entradas ou saídas de estoque.
Neste tipo de natureza de operação, são obrigatórios os campos:
- Descrição
- Os dois campos da seção Geral
- A seção Financeiro
- A seção Atividades
Ao selecionar o tipo de documento como ‘Apontamento’, na tela serão exibidos dois campos de seleção, onde indicam se a operação será referente a um apontamento do tipo lavoura ou do tipo apontamento de patrimônio. Apenas um deles pode ser marcado por registro, ou seja, a natureza de operação apenas pode ser do tipo “apontamento de lavoura“ ou do tipo “apontamento de patrimônio“.
[conteúdo visual omitido — ver página/tarefa original]
2.9  Romaneio De Produtor Rural
É possível cadastrar naturezas de operação com definições fiscais e de movimentação, classificando corretamente entradas, assegurando que o estoque reflita a operação real e que os relatórios atendam às normas legais e contábeis. Este cenário de romaneio para produtor rural é exclusivamente para operações do tipo ENTRADA, a natureza de operação do tipo Romaneio de Entrada no contexto do produtor rural serve para registrar a entrada física de mercadorias (produtos agrícolas) na fazenda ou no armazém sem vínculo imediato com a nota fiscal. 
2.9.1 Seção 'Geral'
- Tipo de Operação:  O tipo de operação é o que determina a finalidade da operação. Na prática desta rotina, você pode selecionar um tipo de operação que seja referente a entrada.
- Os tipos de operação que foram recomendados na rotina de romaneio para o produtor rural são: 
- Entrada de Produção Agrícola : Onde movimenta o estoque físico e o estoque disponível de um item.
Este campo permanece habilitado para seleção pelo usuário. 
Os demais campos do card continuam visíveis, porém ficam desabilitados para edição, permitindo apenas a visualização das informações já registradas.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2507
18/06/2025
Autor: Karina dos Santos
2509
13/08/2025
Revisor: Maria Eduarda Battisti
2507
24/09/2025
Revisor: Maria Eduarda Battisti
2605
27/05/2026
Revisor: Raquel Trombeta
2607
06/07/2026
Revisor: Eduardo Krause
2607
15/07/2026
Revisor: Eduardo Krause
2607
22/07/2026
Revisor: Raquel Trombeta
2608
04/08/2026
Revisor: Joice Carolina da Silva Toledo
