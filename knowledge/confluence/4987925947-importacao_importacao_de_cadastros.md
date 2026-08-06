---
confluence_page_id: 4987925947
confluence_versao: 2
titulo: "Importação » Importação de Cadastros"
status: ativa
sincronizado_em: 2026-08-05T13:27:16
---

# Importação » Importação de Cadastros

Objetivo
A rotina de Importação de Cadastros tem como objetivo facilitar a ativação inicial do sistema por meio da importação de dados de pessoas e/ou itens. Essa funcionalidade permite que revendas recém-integradas migrem rapidamente suas informações básicas, reduzindo o tempo de configuração e otimizando o início da operação no sistema.
Acesso
Configurações »  Financeiro » Importação Documentos
Índice
1.0 Pré-requisitos
Não há pré-requisitos para utilização da rotina. 
2.0 Seção “Pessoa”
Ao acessar a rotina, a primeira seção apresentada é para realizar a importação do cadastro de pessoas. Nesse momento, é importante possuir a planilha modelo preenchida com os dados das pessoas que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- Aba: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- Campo: Informa a descrição do campo para preenchimento na aba correspondente; 
- Descrição: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo; 
- Tipo: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- Exemplo: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido; 
- Validação: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado; 
Existem três abas para serem preenchidas nessa planilha, sendo elas:
- Pessoa: Aba que levará as informações da pessoa, como:
- CPF/CNPJ;
- Nome/razão social;
- Data de nascimento;
- Atribuição;
- Entre outros. 
- Complemento: Aba que levará as informações gerais sobre a pessoa, como:
- Fantasia;
- Perfil tributário;
- Inscrição estadual;
- E-mail;
- Entre outros.
- Endereço: Aba que levará as informações específicas do endereço da pessoa, como:
- CEP;
- Rua;
- Número;
- Bairro;
- Entre outros. 
[conteúdo visual omitido — ver página/tarefa original]
2.1 Aba “Pessoa”
Na aba pessoa, são apresentados os seguintes campos para preenchimento:
- CODIGO_IMPORTACAO_PESSOA: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquela pessoa. Esse identificador será utilizado para atrelar as demais abas (complemento e endereço) a essa pessoa; 
- NOME: Campo de preenchimento obrigatório. Deverá ser informado o nome completo da pessoa (PF) ou a razão social da empresa (PJ);
- CODIGO_PAIS: Campo para preencher o código no BACEN do país da pessoa; 
- IDENTIFICACAO: Campo de preenchimento obrigatório. Deverá ser informado o CPF ou CNPJ da pessoa que está sendo importada;
- EH_FORNECEDOR: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja fornecedor e “1” caso a pessoa seja fornecedor; 
- EH_MOTORISTA: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja motorista e “1” caso a pessoa seja motorista; 
- EH_REVENDEDOR: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja revendedor e “1” caso a pessoa seja revendedor;  
- EH_CONTADOR: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja contador e “1” caso a pessoa seja contador; 
- INATIVO: Campo de preenchimento obrigatório. Deverá ser informado “0” caso o cadastro daquela pessoa esteja ativo e “1” caso o cadastro daquela pessoa esteja inativo;
- DATA_NASCIMENTO: Campo de preenchimento opcional. Deverá ser informada a data de nascimento da pessoa - quando a mesma for CPF - no formato dd/mm/aaaa;
- CAEPF: Campo de preenchimento opcional. Deverá ser informado o Código da Atividade Econômica da Pessoa Física (CAEPF);
- NUMERO_REGISTRO_CNH: Campo de preenchimento obrigatório caso o campo “EH_MOTORISTA” esteja marcado com “1”. Deverá ser informado o número de registro da CNH da pessoa em questão; 
- NUMERO_REGISTRO_ADAPAR: Campo de preenchimento opcional e utilizado apenas se o campo “EH_REVENDEDOR” estiver marcado com “1”. Deverá ser informado o número do Registro da ADAPAR daquele revendedor; 
- CODIGO_IBGE_CIDADE_CNH: Campo de preenchimento opcional e utilizado apenas se o campo “EH_MOTORISTA” estiver marcado com “1”. Deverá ser informado o código do município perante o IBGE da emissão da CNH; 
- DATA_VALIDADE_CNH: Campo de preenchimento obrigatório caso o campo “EH_MOTORISTA” estiver marcado com “1”. Deverá ser informada a data de validade da CNH da pessoal no formato dd/mm/aaaa;
- DATA_VALIDADE_ADAPAR: Campo de preenchimento opcional e utilizado apenas se o campo “EH_REVENDEDOR” estiver marcado com “1”. Deverá ser informada a data de validade do registro da ADAPAR daquele revendedor no formato dd/mm/aaaa;
- CATEGORIA_CNH: Campo de preenchimento obrigatório caso o campo “EH_MOTORISTA” estiver marcado com “1”. Deverá ser informada a categoria da CNH da pessoa, sendo aceito as seguintes informações:
- A;
- B;
- C;
- D;
- E;
- AB;
- AC;
- AD;
- AE;
- ACC.
- EH_RESPONSAVEL_TECNICO_REAG: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja responsável técnico que realiza a emissão dos receituários agronômicos e “1” caso a pessoa seja responsável técnico que realiza a emissão de receituários agronômicos; 
- EH_VENDEDOR: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja vendedor e “1” caso a pessoa seja vendedor; 
- EH_CLIENTE: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja cliente e “1” caso a pessoa seja cliente; 
- EH_CONSULENTE: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja consulente e “1” caso a pessoa seja consulente; 
- CREA_CFTA: Campo de preenchimento obrigatório caso o campo “EH_RESPONSAVEL_TECNICO_REAG” estiver preenchido com “1”. Deverá ser informado o número do registro do CREA (engenheiro agrônomo) ou CFTA (técnico agrícola) do responsável em questão; 
- TITULO_RESPONSAVEL_TECNICO_REAG: Campo de preenchimento obrigatório caso o campo “EH_RESPONSAVEL_TECNICO_REAG” estiver preenchido com “1”. Deverá ser informado o título do responsável técnico responsável pela emissão dos receituários. Informar, por exemplo: ENGENHEIRO_AGRONOMO ou TECNICO_AGRICOLA;
- RNTRC: Campo de preenchimento obrigatório caso o campo “EH_TRANSPORTADORA” estiver preenchido com “1”. Deverá ser informar o número do Registro Nacional de Transportadores Rodoviários e Cargas (RNTRC) da transportadora; 
- EH_TRANSPORTADORA: Campo de preenchimento obrigatório. Deverá informar “0” caso a pessoa não seja fornecedor e “1” caso a pessoa seja fornecedor; 
- CRC”: Campo de preenchimento obrigatório caso o campo “EH_CONTADOR” estiver preenchido com “1”. Deverá ser informado o número do registro do CRC do contador em questão; 
- REGIME_TRIBUTARIO: Campo de preenchimento obrigatório caso o campo “IDENTIFICACAO” estiver preenchido com um CNPJ. Deverá ser informado qual é o regime tributário daquela empresa, podendo ser informado:
- LUCRO_REAL;
- LUCRO_PRESUMIDO;
- LUCRO_SIMPLES_NACIONAL.
- OBSERVACOES_GERAIS: Campo de preenchimento opcional. Quando preenchido e o cadastro da pessoa importado, ao faturar uma NF-e ou NFC-e com essa pessoa, a observação será impressa no documento fiscal como observação complementar.
- DATA_HORA_ULTIMA_ALTERACAO: Campo de preenchimento opcional. Deverá ser informada a data da última alteração daquele cadastro, devendo ser preenchido no formato dd/mm/aaaa;
2.2 Aba “Complemento”
Na aba “Complemento” serão apresentados os seguintes campos para preenchimento: 
- CODIGO_IMPORTACAO_COMPLEMENTO:  Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele complemento. Esse identificador será utilizado para atrelar ao endereço cadastrado na próxima aba;
- CODIGO_IMPORTACAO_PESSOA: Campo de preenchimento obrigatório. Deverá ser informado o “CODIGO_IMPORTACAO_PESSOA” conforme preenchido na aba “Pessoa”, vinculando a pessoa cadastrada com seu complemento; 
- NOME_FANTASIA: Campo de preenchimento obrigatório caso o campo “IDENTIFICACAO” esteja preenchido com um CNPJ. Deverá ser informado o nome fantasia da empresa que está sendo cadastrada;
- RG: Campo de preenchimento obrigatório caso o campo “IDENTIFICACAO” esteja preenchido com um CPF. Deverá ser informado o número do RG da pessoa;
- DATA_EXPEDICAO_RG: Campo de preenchimento opcional. Poderá ser informada a data de expedição do RG da pessoa quando a mesma for CPF, deverá ser informada no formato dd/mm/aaaa;
- UF_RG: Campo de preenchimento opcional. Poderá ser informada a UF do RG da pessoa quando a mesma for CPF;
- INDICADOR_INSCRICAO_ESTADUAL: Campo de preenchimento obrigatório. Deverá ser preenchido o se a pessoa é contribuinte de ICMS ou não, aceitando as seguintes opções:
- CONTRIBUINTE;
- ISENTO;
- PRODUTOR_RURAL;
- NAO_CONTRIBUINTE;
- INSCRICAO_ESTADUAL: Campo de preenchimento obrigatório caso o campo “INDICADOR_INSCRICAO_ESTADUAL” esteja preenchido com a opção “CONTRIBUINTE”. Deverá ser informado o número da inscrição estadual daquele contribuinte; 
- INSCRICAO_MUNICIPAL: Campo de preenchimento opcional. Poderá ser preenchido o número da inscrição municipal daquela pessoa; 
- INSCRICAO_PRODUTOR: Campo de preenchimento obrigatório caso o campo “INDICADOR_INSCRICAO_ESTADUAL” esteja preenchido com a opção “PRODUTOR_RURAL”. Deverá ser informado o número da inscrição estadual daquele produtor rural; 
- OPCAO_FUNRURAL: Campo de preenchimento obrigatório caso o campo “INDICADOR_INSCRICAO_ESTADUAL” esteja preenchido com a opção “PRODUTOR_RURAL”. Deverá ser informado o tipo de recolhimento do FUNRURAL que o produtor rural realiza, aceitando as opções:
- COMERCIALIZACAO;
- FOLHA_PAGAMENTO;
- TIPO_AQUISICAO: Campo de preenchimento obrigatório caso o campo “INDICADOR_INSCRICAO_ESTADUAL” esteja preenchido com a opção “PRODUTOR_RURAL”. Deverá ser informado a forma como será realizado o cálculo das contribuições, aceitando as seguintes opções:
- FISICA_OU_SEGURADO: Aquisição de produção de produtor rural pessoa física ou segurado especial em geral. Opção disponível apenas para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF;
- FISICA_OU_SEGURADO_PAA: Aquisição de produção de produtor rural pessoa física ou segurado especial em geral por entidade do PAA. Opção disponível apenas para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF;
- JURIDICO_PAA: Aquisição de produção de produtor rural pessoa jurídica por entidade do PAA. Opção disponível apenas para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CNPJ;
- FISICA_OU_SEGURADO_ISENTA: Aquisição de produção de produtor rural pessoa física ou segurado especial em geral - Produção Isenta (Lei 13.606/2018). Opção disponível apenas para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF;
- FISICA_OU_SEGURADO_PAA_ISENTA: Aquisição de produtor rural pessoa física ou segurado especial em geral por entidade do PAA - Produção Isenta (Lei 13.606/2018). Opção disponível apenas para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF;
- JURIDICO_PAA_ISENTA: Aquisição de produção de produtor rural pessoa jurídica por entidade do PAA - Produção isenta (Lei 13.606/2018). Opção disponível apenas para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CNPJ;
- FISICA_OU_SEGURADO_EXPORTACAO: Aquisição de produtor rural pessoa física ou segurado especial para fins de exportação. Opção disponível apenas para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF; 
- INSCRICAO_SUFRAMA: Campo de preenchimento opcional. Poderá ser informado o número de identificação de permissão na Superintendência da Zona Franca de Manaus;
- EMAIL_PRINCIPAL: Campo de preenchimento obrigatório. Deverá ser informado o e-mail principal daquele complemento para a pessoa que está sendo cadastrada;
- EMAIL_DOCUMENTO_ELETRONICO: Campo de preenchimento obrigatório. Deverá ser informado o e-mail que será utilizado para enviar os documentos eletrônicos que forem emitidos para essa pessoa; 
- COMPLEMENTO_PRINCIPAL: Campo de preenchimento obrigatório. Deverá ser informado se aquele complemento é o principal ou não. Caso seja o principal deverá ser informado o valor “0” nesse campo, caso contrário deverá ser informado “1”. Só deve existir um complemento principal por pessoa; 
- AREA_PROPRIEDADE: Campo de preenchimento opcional. Poderá ser informado o tamanho da área daquele complemento na unidade de medida hectare (ha);
- ESTADO_CIVIL: Campo de preenchimento opcional. Poderá ser informado o estado civil da pessoa que está sendo cadastrada, aceitando as seguintes opções:
- SOLTEIRO;
- CASADO;
- DIVORCIOADO;
- SEPARADO;
- VIUVO;
- SIGLA_ORGAO_EMISSOR_DOCUMENTO: Campo de preenchimento opcional. Poderá ser informado o órgão emissor do RG (por exemplo: SSP);
- PERFIL_TRIBUTARIO: Campo de preenchimento obrigatório. Deverá ser informada a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de um pessoa, podendo ser preenchido com as seguintes opções:
- REVENDAS: Exclusivo para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CNPJ; 
- ATACADO: Exclusivo para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CNPJ; 
- VAREJO: Exclusivo para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CNPJ; 
- CONSUMIDOR_FINAL: Exclusivo para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF; 
- INDUSTRIA: Exclusivo para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CNPJ; 
- PRESTADOR_SERVIÇO: Exclusivo para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF; 
- PRODUTOR_RURAL: Exclusivo para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF; 
- PRODUTOR_RURAL_LIMINAR: Exclusivo para pessoas cujo campo “IDENTIFICACAO” esteja preenchido com um CPF; 
- OBSERVACOES: Campo de preenchimento opcional. Poderá ser informada alguma observação exclusiva daquela pessoa que está sendo cadastrada;
- CODIGO_CNAE: Campo de preenchimento opcional. Poderá ser informada a Classificação Nacional de Atividades Econômica (CNAE) da pessoa;
- INATIVO: Campo de preenchimento obrigatório. Deverá ser informado se aquele complemento está inativo (1) ou ativo (0);
- LATITUDE: Campo de preenchimento obrigatório. Deverá ser informada a latitude daquele complemento no formato decimal; 
- LONGITUDE: Campo de preenchimento obrigatório. Deverá ser informada a longitude daquele complemento no formato decimal; 
2.3 Aba “Endereço”
Na aba “Endereço” serão apresentados os seguintes campos para preenchimento:
- CODIGO_IMPORTACAO_ENDEREÇO: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele endereço;
- CODIGO_IMPORTACAO_COMPLEMENTO: Campo de preenchimento obrigatório. Deverá ser informado o “CODIGO_IMPORTACAO_COMPLEMENTO” conforme preenchido na aba “Complemento”, vinculando o endereço cadastrado ao seu complemento;
- TIPO_ENDERECO: Campo de preenchimento obrigatório. Deverá ser informado qual o tipo do endereço cadastrado, aceitando as seguintes opções:
- PRINCIPAL;
- COBRANCA;
- ALTERNATIVO;
- É possível ter apenas um endereço categorizado como “PRINCIPAL” em cada complemento; 
- CEP: Campo de preenchimento obrigatório. Deverá ser informado o CEP do município daquele endereço que está sendo cadastrado;
- LOGRADOURO: Campo de preenchimento obrigatório. Deverá ser informado o logradouro (Rua, Avenida, Linha, etc.) daquele endereço que está sendo cadastrado; 
- NUMERO: Campo de preenchimento obrigatório. Deverá ser informado o número referente ao logradouro informado. Caso o logradouro não possua número, poderá ser informada a sigla “SN”;
- COMPLEMENTO: Campo de preenchimento opcional. Poderá ser informado um complemento para aquele endereço, visando uma identificação mais rápida (por exemplo: número do apartamento);
- BAIRRO: Campo de preenchimento obrigatório. Deverá ser informado o bairro onde está localizado o logradouro e número informado no endereço cadastrado; 
- CODIGO_IBGE_CIDADE: Campo de preenchimento obrigatório. Deverá ser informado o código da cidade perante ao IBGE, devendo ser um número inteiro; 
- FONE_PRINCIPAL: Campo de preenchimento obrigatório. Deverá ser informado um telefone principal de contato com a pessoa que está sendo cadastrada; 
- FONE_COMERCIAL: Campo de preenchimento opcional. Poderá ser informado um telefone comercial de contato com a pessoa que está sendo cadastrada; 
- REFERENCIA: Campo de preenchimento opcional. Poderá ser informada uma descrição de referência para localização do endereço informado; 
- INATIVO: Campo de preenchimento obrigatório. Deverá ser informado se o endereço está inativo (1) ou ativo (0);
2.4 Importação dos cadastros
Após preencher todos os dados na planilha, a mesma deverá ser importada no sistema, para isso basta acionar o botão “Procurar arquivo”:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o botão, será aberto o explorador de arquivos, para localizar o arquivo e fazer a importação do mesmo. Também existe a opção de arrastar o arquivo para a área indicando, carregando o arquivo:
[conteúdo visual omitido — ver página/tarefa original]
Após carregar o arquivo, será realizada a importação dos cadastros e caso alguma informação apresente falha na importação será relatado a aba, a coluna, a linha, o valor encontrado e a mensagem de retorno, indicando o que deve ser ajustado na planilha. 
[conteúdo visual omitido — ver página/tarefa original]
Acima das mensagem apresentadas haverá o botão “Reimportar” que permitirá importar a planilha atualizada. Quando o arquivo for validado, será apresentada uma mensagem indicando o sucesso da importação dos cadastros:
[conteúdo visual omitido — ver página/tarefa original]
Também será possível verificar o histórico da importação, evidenciando a data da importação, o usuário que realizou a importação e o total de registros importados. 
[conteúdo visual omitido — ver página/tarefa original]
No histórico ainda será possível visualizar todos os cadastros importados, para isso basta acionar o ícone de olho apresentado na linha que se deseja validar as informações. Ao acionar esse botão, será aberta uma nova guia com um filtro aplicado automaticamente evidenciado todas as pessoas importadas naquela data. Também é possível baixar o arquivo que foi importado, acionando o botão de download localizado ao lado direito do botão com ícone de olho. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção “Item”
Ao acessar a rotina, a segunda seção apresentada é para realizar a importação do cadastro de itens. Nesse momento, é importante possuir a planilha modelo preenchida com os dados dos itens que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- Aba: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- Campo: Informa a descrição do campo para preenchimento na aba correspondente; 
- Descrição: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo; 
- Tipo: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- Exemplo: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido; 
- Validação: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado; 
Existem duas abas para serem preenchidas nessa planilha, sendo elas:
- Item: Aba que levará as informações gerais do item, como:
- Descrição;
- Unidade de medida;
- NCM;
- Entre outros.
- Item filial: Aba que levará as informações específicas do item, como:
- Local de estoque; 
- Grupo do item;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Aba “Item”
Na aba “Item” serão apresentados os seguintes campos para preenchimento:
- CODIGO_IMPORTACAO: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele item;
- DESCRICAO: Campo de preenchimento obrigatório. Deverá ser informada a descrição do item que será importado; 
- TIPO_ITEM: Campo de preenchimento obrigatório. Deverá ser informado qual o tipo do item que está sendo importado, aceitando as seguintes informações:
- MERCADORIA_PARA_REVENDA;
- MATERIA_PRIMA;
- EMBALAGEM;
- PRODUTO_EM_PROCESSO;
- PRODUTO_ACABADO;
- SUBPRODUTO;
- PRODUTO_INTERMEDIARIO;
- MATERIAL_DE_USO_E_CONSUMO;
- ATIVO_IMOBILIZADO;
- SERVICOS;
- OUTROS_INSUMOS;
- OUTRAS.
- UNIDADE_MEDIDA: Campo de preenchimento obrigatório, exceto quando o “TIPO_ITEM” estiver marcado com “SERVICOS” ou “OUTRAS”. Deverá ser informada a sigla da unidade de medida e a mesma deverá corresponder com as unidades de medida cadastradas na rotina Atualizações Automáticas » Estoque » Unidade de Medida; 
- CODIGO_ORIGEM_MERCADORIA: Campo de preenchimento obrigatório, exceto quando o “TIPO_ITEM” estiver marcado com “SERVICOS” ou “OUTRAS”. Deverá ser informado código de uma origem de mercadoria que possua cadastro na rotina Atualizações Automáticas » Fiscal Geral » Origem Mercadoria; 
- CODIGO_NCM: Campo de preenchimento obrigatório, exceto quando o “TIPO_ITEM” estiver marcado com “SERVICOS” ou “OUTRAS”. Deverá ser informado um código da Nomenclatura Comum do Mercosul (NCM) conforme cadastro na rotina Atualizações Automáticas » Fiscal Geral » NCM;
- CODIGO_CEST: Campo de preenchimento opcional. Poderá ser informado o Código Especificador de Substituição Tributária (CEST) conforme cadastrado na rotina Atualizações Automáticas » Fiscal Geral » CEST;
- CODIGO_SERVICO: Código de preenchimento obrigatório quando o campo “TIPO_ITEM” estiver preenchido com a opção “SERVICOS” ou “OUTRAS”. Deverá ser um código conforme cadastrado na rotina Atualizações Automáticas » Fiscal Geral » Códigos Serviços;
- TIPO_SERVICO: Campo de preenchimento obrigatório quando o campo “TIPO_ITEM” estiver preenchido com a opção “SERVICOS” ou “OUTRAS”. Deverá ser preenchido o código do serviço INSS para envio ao SPED REINF e deverá ser um código conforme cadastrado na rotina Atualizações Automáticas » Sped Reinf » Tabela 06;
- CODIGO_BARRAS: Campo de preenchimento opcional. Poderá ser informado o código de barras do item que está sendo cadastrado, caso seja informado mais de um código de barras para o mesmo item, deverá ser separado o número dos códigos por vírgula; 
- MEDICAMENTO: Campo de preenchimento obrigatório. Indica se o item cadastrado é medicamento veterinário ou não. Caso seja medicamento veterinário deverá ser preenchido com valor “1”, se não for medicamento veterinário deverá ser preenchido com valor “0”;
- MEDICAMENTO_ISENTO: Campo de preenchimento obrigatório caso o campo “MEDICAMENTO” esteja preenchido com valor igual a “1”. Deverá ser informado se o medicamento veterinário é isento de registro na ANVISA ou não. Caso seja isento deverá ser preenchido com valor “1”, se não for isento deverá ser preenchido com “0”;
- MOTIVO_MEDICAMENTO_ISENTO_ANVISA: Campo de preenchimento obrigatório caso o campo “MEDICAMENTO” esteja preenchido com valor igual a “1” e o campo “MEDICAMENTO_ISENTO” estiver marcado com valor “1”. Deverá ser informado o motivo da isenção do registro ANVISA daquele medicamento;
- REGISTRO_MEDICAMENTO_ANVISA: Campo de preenchimento obrigatório caso o campo “MEDICAMENTO” esteja preenchido com valor igual a “1” e o campo “MEDICAMENTO_ISENTO” estiver marcado com “0”. Deverá ser informado o número do registro daquele medicamento na ANVISA;
- PRECO_MAXIMO_MEDICAMENTO_CONSUMIDOR: Campo de preenchimento obrigatório caso o campo “MEDICAMENTO” esteja preenchido com valor igual a “1” e o campo “MEDICAMENTO_ISENTO” estiver marcado com “0”. Deverá ser informado o preço máximo de comercialização daquele medicamento ao consumidor conforme orientações encontradas no site . O valor deve ser:
- Informado com separador do tipo vírgula (0,00); 
- O valor mínimo aceito é 0,00;
- A quantidade máxima de dígitos inteiros aceitos é 13;
- A quantidade máximas de dígitos após a vírgula aceitos é 2.
- AGROTOXICO: Campo de preenchimento obrigatório. Deverá ser informado se o item é um defensivo agrícola ou não. Caso seja um defensivo deverá ser informado o valor “1”, caso não seja um item defensivo deverá ser informado valor “0”;
- REGISTRO_MINISTERIO_AGRICULTURA: Campo de preenchimento obrigatório caso o campo “AGROTOXICO” esteja preenchido com o valor igual a “1”. Deverá ser informado o número do registro perante do Ministério da Agricultura daquele defensivo agrícola, o número em questão pode ser consultado na bula do medicamento ou na rotina Atualizações Automáticas » Receituário Agronômico » Defensivo; 
- ID_CATEGORIA_COMPARTILHAMENTO: Campo de preenchimento opcional. Caso seja informado um código nesse campo, o mesmo código deverá existir na base no cliente na rotina Configurações » Cadastros Compartilhados » Categoria de Compartilhamento;
- ID_MARCA: Campo de preenchimento opcional. Caso seja informado um código nesse campo, o mesmo código deverá existir na base do cliente na rotina Cadastros » Itens » Marca; 
- PESO_LIQUIDO: Campo de preenchimento opcional. Poderá ser informado o peso líquido do item que está sendo cadastrado, caso seja informado o valor deverá:
- Possuir o separador por vírgula (0,00);
- O valor mínimo deverá ser 0,00;
- A quantidade máxima de dígitos inteiros aceita é 13;
- A quantidade máxima de dígitos após a vírgula é 2.
- PESO_BRUTO: Campo de preenchimento opcional. Poderá ser informado o peso bruto do item que está sendo cadastrado, caso seja informado o valor deverá:
- Possuir o separador por vírgula (0,00);
- O valor mínimo deverá ser 0,00;
- A quantidade máxima de dígitos inteiros aceita é 13;
- A quantidade máxima de dígitos após a vírgula é 2.
3.2 Aba “Item_Filial”
Na aba “Item_Filial” serão apresentados os seguintes campos para preenchimento:
- ITEM_FILIAL: Campo de preenchimento obrigatório. Deverá ser informado o mesmo código do campo “CODIGO_IMPORTACAO” na aba “Item”, esse código será responsável por fazer o vínculo entre as informações cadastradas na aba “Item” com a aba “Item_Filial”;
- CNPJ_FILIAL: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial a qual pertence o item que está sendo importado; 
- ID_LOCAL_ESTOQUE_ENTRADAS: Campo obrigatório para itens onde o campo “TIPO_ITEM” seja igual “MERCADORIA_PARA_REVENDA”, “MATERIA_PRIMA, EMBALAGEM”, “PRODUTO_EM_PROCESSO”, “PRODUTO_ACABADO”, “SUBPRODUTO”, “PRODUTO_INTERMEDIARIO”, “MATERIAL_DE_USO_E_CONSUMO” e “OUTROS_INSUMOS”. Deverá ser informado o código do local de estoque padrão para entrada daquele item conforme cadastrado na rotina Cadastros » Itens » Local de Estoque;  
- ID_LOCAL_ESTOQUE_SAIDAS: Campo de preenchimento obrigatório para itens onde o campo “TIPO_ITEM” seja igual “MERCADORIA_PARA_REVENDA”, “MATERIA_PRIMA, EMBALAGEM”, “PRODUTO_EM_PROCESSO”, “PRODUTO_ACABADO”, “SUBPRODUTO”, “PRODUTO_INTERMEDIARIO”, “MATERIAL_DE_USO_E_CONSUMO” e “OUTROS_INSUMOS”. Deverá ser informado o código do local de estoque padrão para saída daquele item conforme cadastrado na rotina Cadastros » Itens » Local de Estoque;  
- ID_GRUPO_ITEM_DETALHE: Campo de preenchimento obrigatório. Deverá ser informado o código do grupo onde ficará salvo aquele item, o código deverá ser igual a um código de grupo cadastrado na base do cliente na rotina Cadastros » Itens » Grupos; 
- TIPO_LOTE: Campo de preenchimento obrigatório. Deverá ser informado o tipo de controle de lote daquele item, aceitando as opções:
- NENHUM;
- GERAL;
- SEMENTE.
3.3 Importação dos cadastros
Após preencher todos os dados na planilha, a mesma deverá ser importada no sistema, para isso basta acionar o botão “Procurar arquivo” na seção “Item”:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o botão, será aberto o explorador de arquivos, para localizar o arquivo e fazer a importação do mesmo. Também existe a opção de arrastar o arquivo para a área indicando, carregando o arquivo:
[conteúdo visual omitido — ver página/tarefa original]
Após carregar o arquivo, será realizada a importação dos cadastros e caso alguma informação apresente falha na importação será relatado a aba, a coluna, a linha, o valor encontrado e a mensagem de retorno, indicando o que deve ser ajustado na planilha. 
[conteúdo visual omitido — ver página/tarefa original]
Acima das mensagem apresentadas haverá o botão “Reimportar” que permitirá importar a planilha atualizada. Quando o arquivo for validado, será apresentada uma mensagem indicando o sucesso da importação dos cadastros:
[conteúdo visual omitido — ver página/tarefa original]
Também será possível verificar o histórico da importação, evidenciando a data da importação, o usuário que realizou a importação e o total de registros importados. 
[conteúdo visual omitido — ver página/tarefa original]
No histórico ainda será possível visualizar todos os cadastros importados, para isso basta acionar o ícone de olho apresentado na linha que se deseja validar as informações. Ao acionar esse botão, será aberta uma nova guia com um filtro aplicado automaticamente evidenciado todos os itens importadas naquela data. Também é possível baixar o arquivo que foi importado, acionando o botão de download localizado ao lado direito do botão com ícone de olho. 
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2304
25/04/2023
Autor: Krupczak
2507
03/07/2025
Autora: Marina Cristina Pissáia
 
