---
confluence_page_id: 4987931494
confluence_versao: 6
titulo: "Movimentações Fiscais » MDF-e"
status: ativa
sincronizado_em: 2026-08-05T13:27:34
---

# Movimentações Fiscais » MDF-e

Objetivo
O objetivo da emissão do MDF-e (Manifesto de Documentos Fiscais Eletrônicos) é consolidar e formalizar as informações sobre o transporte de cargas, com o intuito de facilitar o controle fiscal e a fiscalização das operações de transporte de mercadorias no Brasil. Ele serve como um documento eletrônico que reúne dados de diversos documentos fiscais, como nota fiscal eletrônica (NF-e), conhecimento de transporte eletrônico (CT-e) e outros, emitidos durante o transporte. Esse manifesto é obrigatório para empresas que realizam o transporte de mercadorias e deve ser emitido eletronicamente antes da viagem, para que o motorista possa apresentar durante a fiscalização.
Acesso
Movimentações Fiscais » MDF-e 
Índice
1.0 Pré-requisitos
Cadastros » Pessoas » Pessoa: Permite o cadastro de clientes, fornecedores, transportadoras e colaboradores. Aqui você define informações como nome, CNPJ/CPF, endereço, telefone, e dados complementares da pessoa física ou jurídica que irá interagir com o sistema. É essencial que uma pessoa possua a atribuição como 'Motorista' a fim de informar na emissão do MDF-e.
Cadastros » Transportes » Veículos: Esta rotina permite o cadastro e gerenciamento dos veículos utilizados no transporte de mercadorias, incluindo informações como modelo, placa e outros dados relevantes para a operação logística e fiscal da empresa.
Cadastros » Transportes » Seguro de Carga: Aqui é possível cadastrar o seguro da carga que será transportada.
Configuração » Documentos Fiscais » DF-e: Para o correto funcionamento da rotina de Emissão de MDF-e, é obrigatório que o certificado digital esteja previamente vinculado ao sistema. Nesta rotina, é necessário selecionar o certificado digital que será utilizado para a comunicação com a Sefaz. Juntamente com o certificado, na aba MDF-e o Tipo de Emissão precisa estar selecionada como '0-Normal'.
Configuração » Documentos Fiscais » Modelo/Série: Esta rotina permite configurar os modelos e séries dos documentos fiscais, incluindo a definição das séries específicas para a emissão do MDF-e, assegurando que as informações estejam organizadas e de acordo com as exigências fiscais para o correto processamento e emissão dos documentos eletrônicos.
Processos » Movimentação Fiscal » Nota Fiscal: Esta rotina permite a emissão e gestão das notas fiscais eletrônicas (NF-e), sendo possível realizar o registro de vendas, compras e outros documentos fiscais relacionados às operações da empresa, garantindo o cumprimento das obrigações tributárias e fiscais.
Processos » Movimentação Fiscal » Conhecimento de Transporte Eletrônico: Esta rotina possibilita a emissão e o gerenciamento do Conhecimento de Transporte Eletrônico (CT-e), que é utilizado para documentar e formalizar a prestação de serviços de transporte de cargas, garantindo a conformidade fiscal e facilitando o processo de fiscalização das operações de transporte.
2.0 Primeiros passos
Ao acessar a rotina Processos » Movimentação Fiscal » MDF-e, o sistema apresentará uma tela com todos os MDF-e’s emitidos, indiferente do seu status.
2.1  Seção 'Filtros'
- Número do Documento: Corresponde ao número gerado do MDF-e.
- Série: Número de série conforme definido na configuração.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar em 'Novo' o sistema abrirá uma tela onde será possível realizar a emissão do MDF-e.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção 'Manifesto Documento Fiscal Eletrônico'
- Número: Este campo será preenchido automaticamente pelo sistema no momento da emissão do MDF-e, garantindo que o documento tenha um número sequencial único, conforme a série e o modelo definidos. Não é necessário inserir manualmente o número, pois ele é gerado de forma automática para garantir a conformidade e rastreabilidade.
- Série: A série será preenchida automaticamente com base nas configurações previamente definidas na rotina Configuração » Documentos Fiscais » Modelo/Série. A série é utilizada para organizar e identificar os documentos fiscais emitidos, sendo fundamental para a gestão e controle dos registros fiscais.
- Tipo Emitente: Este campo permite selecionar o tipo de emitente do MDF-e, com as seguintes opções:
- Prestador de Serviço de Transporte: Selecionar esta opção quando o emitente for uma empresa que presta serviços de transporte de mercadorias, como transportadoras. Quando selecionado essa opção, o sistema habilitará o campo 'Tipo Transporte'.
- Carga Própria: Selecionar quando o emitente for uma empresa que realiza o transporte de suas próprias mercadorias utilizando frota própria.
- Tipo Carga: Aqui, você deve informar o tipo de carga que será transportada. Este campo deve ser preenchido com a categoria da carga (como, por exemplo, carga geral, produtos perecíveis, etc.) para garantir que o transporte esteja de acordo com as normas e exigências fiscais.
- UF Descarregamento: Este campo deve ser preenchido com o código da unidade federativa (UF) onde a mercadoria será descarregada. Ele é essencial para determinar a jurisdição e garantir o cumprimento das obrigações fiscais em diferentes estados. Caso o MDF-e referencie notas fiscais de terceiros, esse campo é de preenchimento obrigatório para habilitar a opção 'Vincular NF-e Terceiros'.
- Tipo Transportador: Esse campo só é habilitado quando o Tipo Emitente seleciona a opção 'Prestador de Serviço de Transporte' é selecionado. É necessário selecionar o tipo de transportador responsável pela carga. As opções podem incluir transportadoras registradas ou outras entidades responsáveis pelo transporte, conforme a natureza do serviço prestado.
- ETC - Empresa de Transporte de Cargas: Refere-se a uma empresa registrada legalmente que oferece serviços de transporte de mercadorias. Essas empresas possuem frota própria e estruturada, além de cumprir com as exigências fiscais e regulamentações específicas para realizar o transporte de cargas de terceiros.
- TAC - Transportador Autônomo de Cargas: Trata-se de um profissional autônomo que realiza o transporte de cargas por conta própria. O TAC utiliza um veículo próprio ou alugado para realizar o serviço de transporte e é responsável pela execução do transporte, sem vínculo empregatício com uma empresa transportadora.
- CTC - Cooperativa de Transporte de Cargas: Refere-se a uma cooperativa formada por transportadores autônomos ou pequenas empresas de transporte. A cooperativa organiza a operação de transporte de cargas, permitindo que seus membros (transportadores) compartilhem recursos e benefícios, como a otimização de rotas, redução de custos operacionais e acesso a um volume maior de cargas para transporte.
- Produto Predominante: Neste campo, é necessário informar o código do produto que será transportado e que predomina na carga. Esse campo é importante para fins de classificação fiscal e para assegurar a conformidade com a legislação tributária relacionada ao transporte de mercadorias.
- Contratante: Campo utilizado para identificar quem contratou o transporte da carga. Deve ser informado o cliente ou empresa responsável pela contratação do frete, conforme definido na operação de transporte. Caso o contratante seja a própria empresa que está emitindo o MDF-e, esse campo deve ser deixado em branco.
- Seguro de Carga: Permite selecionar uma das apólices de seguro cadastradas no sistema. Quando o MDF-e for da categoria 'Prestador de serviço de transporte', esse campo se torna obrigatório e devem ser informados os dados da seguradora e da apólice, garantindo a rastreabilidade e conformidade com as exigências legais do transporte. O cadastro do seguro pode ser feito na rotina Cadastros » Transportes » Seguro de Carga.
- CIOT: É um código gerado por instituições autorizadas pela ANTT, utilizado para registrar e controlar operações de transporte rodoviário de cargas, especialmente nos casos de contratação de Transportador Autônomo de Cargas (TAC) ou equiparado. Quando exigido, o código deve ser informado no MDF-e para validação da operação. Atualmente, sempre que o campo possuir um valor válido, o sistema gera o XML com essa informação, independentemente da modalidade do MDF-e.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Seção 'Vale Pedágio'
Campo utilizado para informar o número do cartão de vale-pedágio vinculado à viagem. O vale-pedágio é obrigatório nas operações em que o contratante do transporte é responsável pelo pagamento antecipado dos pedágios da rota.
- CNPJ do Fornecedor: Número do Cadastro Nacional da Pessoa Jurídica da empresa responsável pela emissão do vale-pedágio ou vinculada à operação informada no documento.
- Número do comprovante: Número do comprovante de aquisição ou liberação do vale-pedágio, utilizado para comprovar que o pagamento dos pedágios da viagem foi realizado conforme a legislação.
- Valor do vale-pedágio: Valor total destinado ao pagamento dos pedágios da rota da viagem. Esse valor deve corresponder ao montante disponibilizado no cartão ou comprovante de vale-pedágio para o percurso informado no MDF-e.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Seção 'Conhecimentos Transporte Eletrônico'
Essa seção é habilitada somente quando o usuário seleciona o campo 'Prestador de Serviço de Transporte'. Dessa forma, deverá ser vinculado ao MDF-e um Conhecimento de Transporte.
Para vincular um Conhecimento de Transporte, clique em ‘+ Adicionar'. Será aberta uma tela listando todos os CT-e’s emitidos. Para selecionar um, basta clicar na caixa de seleção do lado esquerdo, e após isso, clicar em '+ Adicionar E Concluir'.
[conteúdo visual omitido — ver página/tarefa original]
5.1 Botão 'Filtrar'
Ao clicar nesse botão, será aberta uma tela de seleção, onde é possível filtrar os conhecimentos de transporte por número do documento e/ou Data Emissão. Ao informar os filtros desejados, basta clicar em filtrar.
[conteúdo visual omitido — ver página/tarefa original]
6.0 Seção 'Notas Fiscais Vinculadas'
Caso o campo ‘Tipo Emitente' esteja selecionado ‘Carga própria’, a sessão 'Notas Fiscais Vinculadas’ será habilitado. Aqui deve ser informado a nota fiscal eletrônica que acompanhará o transporte dessa mercadoria.
Para selecionar uma nota fiscal, clique em 'Adicionar':
[conteúdo visual omitido — ver página/tarefa original]
Da mesma forma que no conhecimento de transporte, aqui serão exibidas as notas fiscais de emissão própria. Para selecionar uma, basta clicar na caixa de seleção do lado esquerdo e clicar em 'Confirmar'.
6.1 Botão 'Filtrar'
Como se trata de Notas Ficais, os campos para filtragem são mais abrangentes, incluindo campos como:
- Código: Informe o código da nota fiscal para utilizar esse filtro. Esse código é único e fica localizado no cadastro da nota fiscal no canto superior direito.
[conteúdo visual omitido — ver página/tarefa original]
- UF: UF de origem da nota fiscal.
- Natureza de Operação: Aqui é possível selecionar todas as notas emitidas para uma natureza de operação específica. 
- Entrada/Saída: Selecione ‘E' para entrada ou 'S’ para saída.
- Data Emissão: Data da emissão da nota fiscal, ou seja quando ela foi emitida.
- Data Entrada/Saída: Data da entrada ou saída da nota fiscal, ou seja, quando ela foi escriturada no Filt. 
- Número Documento: Número da nota fiscal.
- Pessoa: Pessoa/Cliente para quem a nota fiscal foi emitida.
- Tipo do Frete: Modalidade de frete usado na emissão da nota fiscal.
- Pedido: Caso a nota fiscal seja de origem de um pedido de venda, é possível informar o pedido de venda e fazer a filtragem.
7.0 Opção 'Vincular NF-e Terceiros'
Após preencher o campo ‘UF Descarregamento', o botão 'Vincular NF-e Terceiros’ é habilitado. Ao clicar nele, uma janela nova é aberta, onde será possível inserir os dados da nota fiscal que deseja vincular.
[conteúdo visual omitido — ver página/tarefa original]
- Chave de Acesso: Deve ser informada a chave de acesso da Nota Fiscal Eletrônica (NF-e) vinculada ao manifesto. O documento informado deve obrigatoriamente ser do modelo 55, conforme exigência da SEFAZ.
- Cidade de descarga: Indica o município onde ocorrerá a entrega da mercadoria. A unidade federativa (UF) informada deve ser a mesma selecionada no campo “UF de Descarregamento”. Embora o sistema permita a inclusão de uma UF diferente, essa divergência resultará em rejeição do MDF-e durante a validação junto à SEFAZ.
- Peso líquido total: Corresponde ao peso líquido total da carga. Deve ser informado conforme os dados constantes na NF-e ou, quando não disponível, uma estimativa compatível com o conteúdo transportado.
- Peso bruto total: Refere-se ao peso bruto total da carga transportada, incluindo embalagem e acondicionamento. O valor deve seguir o informado na NF-e ou, na ausência dessa informação, uma estimativa aproximada do peso real.
- Valor Total: Representa o valor total das mercadorias relacionadas à nota fiscal vinculada. Deve ser informado conforme o valor constante na NF-e.
Mesmo não sendo obrigatórios, os campos Peso Líquido, Peso Bruto e Valor Total devem ser preenchidos sempre que possível, para garantir que todas as informações relevantes sejam encaminhadas corretamente ao fisco.
Quando preenchidos os campos, basta clicar em 'Adicionar' que a NF-e será vinculada ao MDF-e. Aas notas vinculadas serão apresentadas num grid conforme abaixo demonstrando os totalizadores. 
Lembrando que quando está sendo emitido essa modalidade de MDF-e (Carga própria), é possível vincular tanto NF-e de emissão própria, quanto de terceiros.
[conteúdo visual omitido — ver página/tarefa original]
Depois disso, basta preencher os demais campos, clicar em salvar e enfim, transmitir o MDF-e.
8.0 Seção 'Veículos'
Nesta seção, deve ser selecionado o veículo responsável pelo transporte da mercadoria. Ao clicar na caixa de seleção, o sistema exibirá todos os veículos previamente cadastrados na rotina Cadastros » Transportes » Veículos. Este campo é obrigatório para a emissão do MDF-e, garantindo que o veículo utilizado seja devidamente registrado e validado no sistema.
[conteúdo visual omitido — ver página/tarefa original]
9.0 Seção 'Veículos de Reboque'
Nesta seção, devem ser informados os veículos de reboque que acompanharão o transporte da carga. Caso haja reboque envolvido, o sistema permitirá selecionar os veículos cadastrados para essa função. Essa informação é essencial para garantir a conformidade do transporte, especialmente quando o percurso exige o uso de mais de um veículo para o transporte da carga.
[conteúdo visual omitido — ver página/tarefa original]
10.0 Seção 'Condutores'
Ao Clicar em adicionar, na janela aberta, será possível vincular um condutor específico a qual irá levar a carga. Lembrando que a pessoa cadastrada, obrigatoriamente, precisa ter a atribuição 'Motorista' no cadastro.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
11.0 Seção 'Cidades Carregamento'
Aqui deve ser selecionada a cidade onde iniciará o transporte.
[conteúdo visual omitido — ver página/tarefa original]
12.0 Seção 'Percurso'
Quando o transporte envolver um percurso interestadual, é necessário informar todos os estados pelos quais a mercadoria irá transitar. Isso deve ser feito de forma detalhada, incluindo cada unidade federativa (UF) que será atravessada durante o trajeto, garantindo o correto registro e cumprimento das obrigações fiscais e tributárias relacionadas ao transporte entre diferentes estados.
Por exemplo, uma mercadoria que sairá de Pato Branco - PR com destino a Cabo Frio - RJ, então deve ser informado o estado de SP (estado onde a mercadoria circulará, mas não há obrigação fiscal).
[conteúdo visual omitido — ver página/tarefa original]
13.0 Emitindo MDF-e
Após o preenchimento dos campos, é necessário clicar em 'Salvar'. Logo em seguida, é possível fazer a transmissão do documento.
[conteúdo visual omitido — ver página/tarefa original]
Uma vez transmitido, o MDF-e ficará com o status 'Autorizado o uso do MDF-e'. Agora já é possível imprimir o MDF-e. Ao clicar no botão três pontos, basta clicar na opção Imprimir DAMDFE.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
13.1 Encerrando MDF-e
O encerramento do MDF-e após sua emissão é necessário para garantir a validade e conformidade do documento fiscal. Quando o MDF-e é emitido, ele precisa ser formalmente encerrado para confirmar que o transporte foi concluído e que o registro está finalizado para fins fiscais e de auditoria.
Para encerrar o MDF-e no Filt, basta selecioná-lo e no canto superior direito, clicar no botão 'Encerrar'. Ao clicar no botão, uma nova janela será aberta, onde deve ser informado o município em que terminou o transporte. Informe o município e clique em encerrar.
[conteúdo visual omitido — ver página/tarefa original]
Agora, encerrado, o MDF-e ficará com o status 'ENCERRAMENTO DE MDF-E HOMOLOGADO'.
[conteúdo visual omitido — ver página/tarefa original]
14.0 Menu 'Três pontos’
Uma vez que o MDF-e foi emitido, no menu 'Três pontos' é habilitado e algumas opções ficam disponíveis ao usuário:
[conteúdo visual omitido — ver página/tarefa original]
- Imprimir DAMDFE: Permite a impressão do documento auxiliar do manifesto eletrônico de documentos fiscais (DAMDFE),, garantindo que o usuário possa gerar uma via impressa ou em PDF conforme exigência de transporte e fiscalização.
- Download XML: A opção de download do XML disponibiliza ao usuário o arquivo eletrônico completo do Manifesto de Documentos Fiscais, conforme estrutura oficial da SEFAZ. Essa funcionalidade permite salvar o XML do MDF-e autorizado para armazenamento local ou compartilhamento com outros sistemas fiscais. O arquivo contém todas as informações do manifesto, incluindo dados de identificação, veículos, condutores, documentos vinculados e eventos associados, garantindo a rastreabilidade e a integridade das informações fiscais.
- Incluir Condutor: A funcionalidade de inclusão de condutor possibilita registrar motoristas adicionais vinculados ao manifesto de carga, assegurando que todos os responsáveis pelo transporte estejam devidamente identificados. O usuário pode selecionar condutores já cadastrados ou inserir novos, informando nome e CPF, os quais são validados pelo sistema antes da gravação. As informações dos condutores são incorporadas ao XML do MDF-e, atendendo às exigências legais de identificação dos profissionais envolvidos na operação de transporte.
- Cancelar: A função de cancelamento permite ao usuário anular um MDF-e autorizado, desde que dentro do prazo legal estabelecido pela SEFAZ e sem que tenha ocorrido o início do transporte. Ao realizar o cancelamento, o sistema transmite o evento correspondente para a SEFAZ, atualiza automaticamente o status do manifesto para “Cancelado” e armazena o XML do evento, mantendo o histórico da operação. Essa ação garante conformidade fiscal e evita inconsistências no controle de documentos de transporte.
Uma vez encerrado, não é possível mais o cancelamento do MDF-e, então apenas as opções de ‘Imprimir DAMDFE' e 'Download XML’ são disponibilizadas.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2307
27/07/2023
Autor: Marianne
2506
16/06/2025
Revisor: Wyllian Rodrigues
2605
27/05/2026
Revisor: Raquel Trombeta
