---
confluence_page_id: 4987926085
confluence_versao: 2
titulo: "Importação » Importação de Saldos"
status: ativa
sincronizado_em: 2026-08-05T13:27:16
---

# Importação » Importação de Saldos

Objetivo
A rotina "Importação de Saldos" tem como objetivo permitir a migração eficiente dos saldos iniciais para o sistema ERP Filt, garantindo que os dados financeiros e de estoque sejam importados corretamente durante a implantação do sistema. A rotina possibilita a importação de saldos de diferentes tipos, incluindo adiantamentos de clientes e fornecedores, duplicatas a receber e a pagar, cheques recebidos e emitidos, bem como saldos relacionados a estoque, pedidos e notas fiscais em aberto. Além disso, a rotina garante a precisão dos dados para saldos do produtor e outras informações essenciais, assegurando uma transição suave e sem perdas de dados para o novo sistema.
Acesso
ERP » Cadastros » Importação » Importação de saldos
Índice
1.0 Pré-requisitos
Não há pré-requisitos para utilização da rotina.
2.0 Seção “Adiantamento Cliente”
Ao acessar a rotina, a primeira seção apresentada é para realizar a importação de dados referente aos adiantamentos de cliente. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Documento financeiro”: Aba que deverá as informações referente aos dados dos adiantamentos realizados para clientes, contendo dados como:
- Identificação da pessoa;
- Data do documento;
- Valor do documento;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Aba “Documento_Financeiro”
Na aba “Documento_Financeiro”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele documento que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “IDENTIFICACAO_PESSOA”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ ou CPF da pessoa que está vinculada aquele adiantamento; 
- “DATA_DOCUMENTO”: Campo de preenchimento obrigatório. Deverá ser informada a data que foi realizado o adiantamento. Não será possível gerar lançamentos em dias posteriores à data atual; 
- “VALOR_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser preenchido o valor do adiantamento fornecido ao cliente, o valor informado deverá:
- Possuir separador por vírgula;
- Ser no mínimo de 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 15;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “OBSERVACAO”: Campo de preenchimento opcional. Poderá ser informada uma observação referente aquele adiantamento fornecido ao cliente.
3.0 Seção “Adiantamento Fornecedor”
A segunda seção apresentada é para realizar a importação de dados referente aos adiantamentos a fornecedores. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Documento financeiro”: Aba que deverá as informações referente aos dados dos adiantamentos realizados para clientes, contendo dados como:
- Identificação da pessoa;
- Data do documento;
- Valor do documento;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Aba “Documento_Financeiro”
Na aba “Documento_Financeiro”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele documento que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “IDENTIFICACAO_PESSOA”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ ou CPF da pessoa que está vinculada aquele adiantamento; 
- “DATA_DOCUMENTO”: Campo de preenchimento obrigatório. Deverá ser informada a data que foi realizado o adiantamento. Não será possível gerar lançamentos em dias posteriores à data atual; 
- “VALOR_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser preenchido o valor do adiantamento fornecido ao cliente, o valor informado deverá:
- Possuir separador por vírgula;
- Ser no mínimo de 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 15;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “OBSERVACAO”: Campo de preenchimento opcional. Poderá ser informada uma observação referente aquele adiantamento fornecido ao cliente.
4.0 Seção “Duplicatas a Receber”
A terceira seção apresentada é para realizar a importação de dados referente as duplicatas a receber. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existem duas abas para preenchimento na planilha, sendo elas: 
- “Documento financeiro”: Aba que deverá as informações referente aos dados dos adiantamentos realizados para clientes, contendo dados como:
- Identificação da pessoa;
- Data de vencimento;
- Valor do documento;
- Entre outros.
- “Histórico boleto”: Aba que levará as informações referente ao boleto, contendo dados como:
- Código de barras;
- Nosso número;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
4.1 Aba “Documento_Financeiro”
Na aba “Documento_Financeiro”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele documento que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “IDENTIFICACAO_PESSOA”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ ou CPF da pessoa que está vinculada aquele adiantamento; 
- “NUMERO_DOCUMENTO”: Campo de preenchimento obrigatório. Deverá ser informado o número do documento daquela duplicata;
- “NUMERO_PARCELA”: Campo de preenchimento obrigatório. Deverá ser informado o número da parcela que aquela duplicata corresponde;
- “FATURA”: Campo de preenchimento opcional. Poderá ser informado o número da fatura referente aquela duplicata; 
- “DATA_DOCUMENTO”: Campo de preenchimento obrigatório. Deverá ser informada a data de geração daquela duplicata, não poderá ser informada uma data posterior a data atual;
- “DATA_VENCIMENTO”: Campo de preenchimento obrigatório. Deverá ser informada a data de vencimento daquela duplicata;
- “CODIGO_REDUZIDO_PLANO_CONTA_CONTABIL”: Campo de preenchimento opcional, porém, caso não seja preenchido será utilizado o plano de conta contábil padrão cadastrado previamente na empresa. Poderá ser informado um plano de contas contábil específico para esse lançamento, entretanto, o mesmo precisa estar cadastrado previamente;
- “CODIGO_REDUZIDO_PLANO_CONTA_BANCARIA”: Campo de preenchimento opcional, porém, caso não seja preenchido, será utilizado o plano de conta bancária/caixa padrão cadastrado previamente na empresa. Poderá ser informado um plano de contas bancária/caixa específico para esse lançamento, entretanto, o mesmo precisa estar cadastrado previamente; 
- “VALOR_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o valor do documento que está sendo importado. Caso a duplicata provenha de um valor parcelado, nesse campo será informado o valor da parcela correspondente. O valor informado deverá:
- Possuir separador por vírgula;
- Ser no mínimo de 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 15;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “VALOR_FATURA”: Campo de preenchimento opcional. Caso a duplicata seja parcelada, nesse campo poderá ser preenchido o valor total daquele lançamento, uma vez que o valor de cada parcela é lançado no campo “VALOR_DOCUMENTO_FINANCEIRO”. O valor informado deverá:
- Possuir separador por vírgula;
- Ser no mínimo de 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 15;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “ID_SITUACAO_ACERTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o código da situação do acerto financeiro daquela duplicata, essa informação deverá estar previamente cadastrada na rotina Cadastros » Financeiro » Situação de Baixa; 
- “HISTORICO”: Campo de preenchimento opcional. Poderá ser informado um histórico para aquela duplicata que está sendo importada; 
4.2 Aba “Historico_Boleto”
Na aba “Historico_Boleto”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele documento que será importado; 
- “CODIGO_BARRAS”: Campo de preenchimento opcional. Poderá ser informado o código de barras do boleto que está vinculado a duplicata; 
- “NOSSO_NUMERO”: Campo de preenchimento obrigatório. Deverá ser informado a numeração do campo “Nosso número” presente no boleto que está vinculado a duplicata; 
- “NOSSO_NUMERO_IMPRESSO”: Campo de preenchimento opcional. Poderá ser informado a numeração do campo “Nosso número”
- “ID_CONTA_BANCARIA_CAIXA”: Campo de preenchimento obrigatório. Deverá ser informado o identificador da conta bancária/caixa conforme cadastrado previamente feito na rotina Cadastros » Financeiro » Conta Bancária/Caixa.
5.0 Seção “Duplicatas a Pagar”
A quarta seção apresentada é para realizar a importação de dados referente as duplicatas a pagar. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Documento financeiro”: Aba que deverá as informações referente aos dados dos adiantamentos realizados para clientes, contendo dados como:
- Identificação da pessoa;
- Data de vencimento;
- Valor do documento;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
5.1 Aba “Documento_Financeiro”
Na aba “Documento_Financeiro”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele documento que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “IDENTIFICACAO_PESSOA”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ ou CPF da pessoa que está vinculada aquele adiantamento; 
- “NUMERO_DOCUMENTO”: Campo de preenchimento obrigatório. Deverá ser informado o número do documento daquela duplicata;
- “NUMERO_PARCELA”: Campo de preenchimento obrigatório. Deverá ser informado o número da parcela que aquela duplicata corresponde;
- “FATURA”: Campo de preenchimento opcional. Poderá ser informado o número da fatura referente aquela duplicata; 
- “DATA_DOCUMENTO”: Campo de preenchimento obrigatório. Deverá ser informada a data de geração daquela duplicata, não poderá ser informada uma data posterior a data atual;
- “DATA_VENCIMENTO”: Campo de preenchimento obrigatório. Deverá ser informada a data de vencimento daquela duplicata;
- “CODIGO_REDUZIDO_PLANO_CONTA_CONTABIL”: Campo de preenchimento opcional, porém, caso não seja preenchido será utilizado o plano de conta contábil padrão cadastrado previamente na empresa. Poderá ser informado um plano de contas contábil específico para esse lançamento, entretanto, o mesmo precisa estar cadastrado previamente;
- “CODIGO_REDUZIDO_PLANO_CONTA_BANCARIA”: Campo de preenchimento opcional, porém, caso não seja preenchido, será utilizado o plano de conta bancária/caixa padrão cadastrado previamente na empresa. Poderá ser informado um plano de contas bancária/caixa específico para esse lançamento, entretanto, o mesmo precisa estar cadastrado previamente; 
- “VALOR_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o valor do documento que está sendo importado. Caso a duplicata provenha de um valor parcelado, nesse campo será informado o valor da parcela correspondente. O valor informado deverá:
- Possuir separador por vírgula;
- Ser no mínimo de 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 15;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “VALOR_FATURA”: Campo de preenchimento opcional. Caso a duplicata seja parcelada, nesse campo poderá ser preenchido o valor total daquele lançamento, uma vez que o valor de cada parcela é lançado no campo “VALOR_DOCUMENTO_FINANCEIRO”. O valor informado deverá:
- Possuir separador por vírgula;
- Ser no mínimo de 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 15;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “ID_SITUACAO_ACERTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o código da situação do acerto financeiro daquela duplicata, essa informação deverá estar previamente cadastrada na rotina Cadastros » Financeiro » Situação de Baixa; 
- “HISTORICO”: Campo de preenchimento opcional. Poderá ser informado um histórico para aquela duplicata que está sendo importada; 
6.0 Seção “Cheques Recebidos”
A quinta seção apresentada é para realizar a importação de dados referente aos cheques recebidos. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Documento financeiro”: Aba que deverá as informações referente aos dados dos adiantamentos realizados para clientes, contendo dados como:
- Identificação da pessoa;
- Dados da agência;
- Dados do cheque
- Valor do documento;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
6.1 Aba “Documento_Financeiro”
Na aba “Documento_Financeiro”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele documento que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “IDENTIFICACAO_PESSOA”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ ou CPF da pessoa que está vinculada aquele adiantamento; 
- “CODIGO_COMPENSACAO_BANCO”: Campo de preenchimento obrigatório. Deverá ser informado o código do banco, que poderá ser consultado no site:  ;
- “NUMERO_AGENCIA”: Campo de preenchimento obrigatório. Deverá ser informado o número da agência bancária do cheque que está sendo importado;
- “DIGITO_AGENCIA”: Campo de preenchimento opcional. Poderá ser informado o número do dígito da agência bancária do cheque que está sendo importado; 
- “NUMERO_CONTA”: Campo de preenchimento obrigatório. Deverá ser informado o número da conta da pessoa vinculada ao cheque que está sendo importado;
- “DIGITO_CONTA”: Campo de preenchimento obrigatório. Deverá ser informado o dígito da conta da pessoa vinculada ao cheque que está sendo importado;
- “NUMERO_CHEQUE”: Campo de preenchimento obrigatório. Deverá ser informado o número do cheque que está sendo importado;
- “NOME_TERCEIRO”: Campo de preenchimento opcional. Poderá ser informado o nome ou razão social utilizado para identificar a pessoa ou a empresa quando o cheque for recebido de terceiros; 
- “CNPJ_CPF_TERCEIRO”: Campo de preenchimento opcional. Poderá ser informado o CNPJ ou CPF utilizado para identificar a pessoa ou a empresa quando o cheque for recebido de terceiros;
- “DATA_DOCUMENTO”: Campo de preenchimento obrigatório. Deverá ser informado a data de recebimento do cheque que está sendo importado, não poderá ser informada uma data posterior a data atual. O formato da data a ser preenchida é dd/mm/aaaa:
- “DATA_BOM_PARA”: Campo de preenchimento opcional. Poderá ser preenchida a data de “Bom para” do cheque recebido e deverá ser uma data posterior a data atual. O formato da data a ser preenchida é dd/mm/aaaa; 
- “VALOR_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o valor do cheque recebido, o valor deverá:
- Possuir separador por vírgula;
- Ser no mínimo de 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 15;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
7.0 Seção “Cheques Emitidos”
A sexta seção apresentada é para realizar a importação de dados referente aos cheques emitidos. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Documento financeiro”: Aba que deverá as informações referente aos dados dos adiantamentos realizados para clientes, contendo dados como:
- Identificação da pessoa;
- Dados da agência;
- Dados do cheque
- Valor do documento;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
7.1 Aba “Documento_Financeiro”
Na aba “Documento_Financeiro”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele documento que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “IDENTIFICACAO_PESSOA”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ ou CPF da pessoa que está vinculada aquele adiantamento; 
- “CODIGO_COMPENSACAO_BANCO”: Campo de preenchimento obrigatório. Deverá ser informado o código do banco, que poderá ser consultado no site:  ;
- “NUMERO_AGENCIA”: Campo de preenchimento obrigatório. Deverá ser informado o número da agência bancária do cheque que está sendo importado;
- “DIGITO_AGENCIA”: Campo de preenchimento opcional. Poderá ser informado o número do dígito da agência bancária do cheque que está sendo importado; 
- “NUMERO_CONTA”: Campo de preenchimento obrigatório. Deverá ser informado o número da conta da pessoa vinculada ao cheque que está sendo importado;
- “DIGITO_CONTA”: Campo de preenchimento obrigatório. Deverá ser informado o dígito da conta da pessoa vinculada ao cheque que está sendo importado;
- “NUMERO_CHEQUE”: Campo de preenchimento obrigatório. Deverá ser informado o número do cheque que está sendo importado;
- “DATA_DOCUMENTO”: Campo de preenchimento obrigatório. Deverá ser informado a data de recebimento do cheque que está sendo importado, não poderá ser informada uma data posterior a data atual. O formato da data a ser preenchida é dd/mm/aaaa:
- “DATA_BOM_PARA”: Campo de preenchimento opcional. Poderá ser preenchida a data de “Bom para” do cheque recebido e deverá ser uma data posterior a data atual. O formato da data a ser preenchida é dd/mm/aaaa; 
- “VALOR_DOCUMENTO_FINANCEIRO”: Campo de preenchimento obrigatório. Deverá ser informado o valor do cheque recebido, o valor deverá:
- Possuir separador por vírgula;
- Ser no mínimo de 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 15;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “ID_CONTA_BANCARIA_CAIXA”: Campo de preenchimento obrigatório. Deverá ser informado o identificador da conta bancária/caixa conforme cadastrado previamente feito na rotina Cadastros » Financeiro » Conta Bancária/Caixa.
8.0 Seção “Lote”
A sétima seção apresentada é para realizar a importação de dados referente aos lotes dos itens. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Lote”: Aba que deverá as informações referente aos dados dos lotes vinculado a itens, contendo dados como:
- Lote;
- Data de fabricação
- Data validade;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
8.1 Aba “Lote”
Na aba “Lote”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_LOTE”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele lote que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “CODIGO_IMPORTACAO_ITEM”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único do item que será vinculado com aquele lote que está sendo importado; 
- “LOTE”: Campo de preenchimento obrigatório. Deverá ser informado a descrição do lote que está sendo importado;
- “TIPO_LOTE”: Campo de preenchimento obrigatório. Deverá ser informado o tipo do lote que está sendo importando, aceitando as opções;
- GERAL: Utilizado para itens como defensivos agrícolas, medicamentos, fertilizantes, entre outros;
- SEMENTE: Utilizado exclusivamente para sementes.
- “SEQUENCIA”: Campo de preenchimento opcional. Poderá ser informado o sequencial responsável por controlar se existir o mesmo lote com informações diferentes; 
- “ORIGEM”: Campo de preenchimento obrigatório. Deverá ser informada a origem daquele lote, aceitando as seguintes opções:
- PROPRIA;
- TERCEIROS;
- CONSIGNADO.
- “DATA_FABRICACAO”: Campo de preenchimento obrigatório. Deverá ser informado a data de fabricação daquele lote. O formato da data preenchida deverá ser dd/mm/aaaa;
- “DATA_VALIDADE”: Campo de preenchimento obrigatório. Deverá ser informado a data de validade daquele lote, essa data não poderá ser anterior a data de fabricação do produto. O formato da data preenchida deverá ser dd/mm/aaaa;
- “FABRICANTE”: Campo de preenchimento opcional. Poderá ser informado o nome do fabricante daquele lote que está sendo importado:
- “REGISTRO_PRODUTO”: Campo de preenchimento opcional. Poderá ser informado o número de registro daquele produto em órgãos regulamentadores;
- “REGISTRO_FABRICANTE”: Campo de preenchimento opcional. Poderá ser informado o número do registro do fabricante perante os órgãos regulamentadores;
- “GARANTIA”: Campo de preenchimento opcional. Poderá ser informada a garantia daquele produto, as garantias são muito utilizadas em fertilizantes, onde são informados os percentuais de cada macro e micronutriente presente naquele fertilizante;
- “NUMERO_FCI”: Campo de preenchimento opcional. Poderá ser informado o número da ficha de importação, quando a origem da mercadoria for de importação;
- “QUANTIDADE_SALDO”: Campo de preenchimento obrigatório. Deverá ser informado a quantidade em saldo daquele lote naquele produto. O valor deverá:
- Possuir o máximo 11 dígitos inteiros;
- Possuir no máximo 4 dígitos após a vírgula.
- “CODIGO_AGREGADO”: Campo de preenchimento opcional. Poderá ser informado o código agregado daquele lote; 
- “ID_CULTIVAR”: Campo de preenchimento opcional - e quando o tipo de lote for semente. Poderá ser informado o código da cultivar vinculada aquele lote que está sendo cadastrado. A cultivar precisará estar cadastrada na empresa na rotina Cadastros » Itens » Cultivar; 
- “ID_CONTROLE_SAFRA”: Campo de preenchimento obrigatório quando o tipo do lote for semente. Deverá ser informado o código da safra que estará vinculada aquele lote. A safra precisará estar cadastrada na empresa na rotina Cadastros » Itens » Safra; 
- “SEMENTE_CATEGORIA”: Campo de preenchimento obrigatório quando o tipo do lote for semente. Deverá ser informada categoria da semente, que serve para indicar seu processo de produção e pureza genética. Poderá ser informado as seguintes categorias:
- Genética: É a origem das demais categorias;
- Básica: Derivada da semente genética, com garantia de identicidade e pureza varietal; 
- C1: Produzida a partir da semente básica ou genética, com controle rigoroso de qualidade e rastreabilidade. C1 é a primeira geração; 
- C2: Produzida a partir da semente básica ou genética, com controle rigoroso de qualidade e rastreabilidade. C2 é a segunda geração; 
- S1: Produzida sob padrões mínimos, com menor controle de pureza genética e rastreabilidade. S1 é a primeira geração; 
- S2: Produzida sob padrões mínimos, com menor controle de pureza genética e rastreabilidade. S2 é a segunda geração.
- “SEMENTE_ESPECIE”: Campo de preenchimento obrigatório quando o tipo do lote for semente. Deverá ser informada a descrição da espécie do produto, essa informação é impressa no complemento do item juntamente com o lote da nota fiscal; 
- “SEMENTE_RENASEM”: Campo de preenchimento obrigatório quando o tipo do lote for semente. Deverá ser informado o número do fabricante com o órgão regulamentador da produção de sementes;
- “SEMENTE_PESO_POR_EMBALAGEM”: Campo de preenchimento opcional - e somente necessário quando o tipo do lote for semente. Poderá ser informado o peso por embalagem em quilos do lote de sementes para auxiliar na classificação da semente. O valor deverá:
- Possuir separador por vírgula;
- A quantidade máxima de dígitos inteiros deverá ser 5;
- A quantidade máxima de dígitos após a vírgula deverá ser 4.
- “SEMENTE_TIPO_LAUDO”: Campo de preenchimento obrigatório quando o tipo do lote for semente. Deverá ser preenchido o tipo de laudo emitido para certificar a semente, aceitando as seguintes opções:
- 1 - Atestado (ATESTADO);
- 2 - Certificado (CERTIFICADO);
- 3 - Termo de conformidade (TERMO_CONFORMIDADE).
- “SEMENTE_NUMERO_LAUDO”: Campo de preenchimento obrigatório quando o tipo do lote for semente. Deverá ser preenchido o número do laudo que foi impresso certificando a semente, esse campo será impresso nos dados complementares do item juntamente ao lote;
- “SEMENTE_DATA_LAUDO”: Campo de preenchimento opcional - e somente necessário quando o tipo do lote for semente. Poderá ser preenchida a data em que o laudo que certifica a semente foi emitido. Aceitará a data no formato dd/mm/aaaa;
- “SEMENTE_NUMERO_BOLETIM”: Campo de preenchimento opcional - e somente necessário quando o tipo do lote for semente. Poderá ser preenchido o número do boletim que foi emitido junto ao laudo, comprovando os testes realizados; 
- “SEMENTE_PERCENTUAL_PUREZA”: Campo de preenchimento obrigatório quando o tipo do lote for semente. Deverá ser preenchido o grau de pureza daquela semente. O valor deverá:
- Possuir separador por vírgula;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “SEMENTE_PERCENTUAL_GERMINACAO”: Campo de preenchimento obrigatório quando o tipo do lote for semente. Deverá ser preenchido o grau de germinação daquela semente. O valor deverá:
- Possuir separador por vírgula;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
9.0 Seção “Local de Estoque”
A oitava seção apresentada é para realizar a importação de dados referente aos locais de estoque. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Local estoque”: Aba que deverá as informações referente aos dados dos locais de estoque, contendo dados como:
- Descrição;
- CEP;
- Endereço;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
9.1 Aba “Local_Estoque”
Na aba “Local_Estoque”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele local de estoque que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “DESCRICAO”: Campo de preenchimento obrigatório. Deverá ser informada a descrição daquele local de estoque; 
- “CEP”: Campo de preenchimento opcional. Poderá ser informado o CEP onde está localizado aquele local de estoque;
- “CODIGO_IBGE_CIDADE”: Campo de preenchimento opcional. Poderá ser preenchido o código do IBGE da cidade onde está localizado aquele local de estoque;
- “ENDEREÇO”: Campo de preenchimento opcional. Poderá ser informado o endereço onde está localizado aquele local de estoque; 
- “NUMERO”: Campo de preenchimento opcional. Poderá ser informado o número do endereço onde está localizado aquele local de estoque;
- “COMPLEMENTO”: Campo de preenchimento opcional. Poderá ser informado um complemento do endereço onde está localizado aquele local de estoque;
- “BAIRRO”: Campo de preenchimento opcional. Poderá ser informado o bairro do endereço onde está localizado aquele local de estoque.
10.0 Seção “Estoque e Custo Médio”
A nona seção apresentada é para realizar a importação de dados referente estoque e custo médio dos itens. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Implantação estoque”: Aba que deverá as informações referente ao saldo e custo do item, contendo dados como:
- Saldo inicial;
- Custo;
- Preço venda;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
10.1 Aba “Implantação_Estoque”
Na aba “Implantação_Estoque”, são apresentados os seguintes campos para preenchimento:
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “CODIGO_ITEM”: Campo de preenchimento obrigatório. Deverá ser preenchido o código identificador do item, sendo que o mesmo deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Item; 
- “DATA_MOVIMENTACAO”: Campo de preenchimento obrigatório. Deverá ser informada a data da última movimentação daquele item. A data deverá ser preenchida no formato dd/mm/aaaa; 
- “SALDO_INICIAL”: Campo de preenchimento obrigatório. Deverá ser informado o saldo inicial daquele item. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “SALDO_INICIAL_DE_TERCEIROS”: Campo de preenchimento opcional. Poderá ser informado o saldo inicial de terceiros daquele item. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “SALDO_INICIAL_EM_TERCEIROS”: Campo de preenchimento opcional. Poderá ser informado o saldo inicial em terceiros daquele item. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “ID_LOCAL_ESTOQUE”: Campo de preenchimento obrigatório quando o item não for do tipo SERVIÇO ou OUTRAS. Deverá ser informado o código identificador do local de estoque onde será importado o saldo inicial do estoque. O local de estoque deverá estar previamente preenchido na rotina Cadastros » Itens » Local de Estoque; 
- “CUSTO”: Campo de preenchimento opcional. Poderá ser informado o custo daquele item. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “PRECO_VENDA”: Campo de preenchimento opcional. Poderá ser informado o preço de venda daquele item. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
11.0 Seção “Pedido de Venda”
A décima seção apresentada é para realizar a importação de dados referente ao pedido de venda. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existem duas abas para preenchimento na planilha, sendo elas: 
- “Pedido venda”: Aba que levará as informações referente ao pedido, contendo dados como:
- Identificação do cliente;
- Identificação do vendedor;
- Tipo do pagamento;
- Entre outros.
- “Pedido item”: Aba que levará as informações referente ao item do pedido, contendo dados como:
- Código do item;
- Quantidade; 
- Valor unitário;
- Entre outros. 
[conteúdo visual omitido — ver página/tarefa original]
11.1 Aba “Pedido_Venda”
Na aba “Pedido_Venda”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele pedido de venda que será importado; 
- “IDENTIFICACAO_CLIENTE”: Campo de preenchimento obrigatório. Deverá ser informado o código de identificação único daquele cliente que está vinculado ao pedido de venda. A pessoa precisa estar previamente cadastrada na empresa na rotina Cadastros » Pessoas » Pessoa; 
- “IDENTIFICACAO_VENDEDOR”: Campo de preenchimento obrigatório. Deverá ser informado o código de identificação único do vendedor que está vinculado ao pedido de venda. A pessoa precisa estar previamente cadastrada na empresa na rotina Cadastros » Pessoas » Pessoa; 
- “IDENTIFICACAO_RESP_TECNICO”: Campo de preenchimento obrigatório se o pedido possuir item que seja defensivo agrícola. Deverá ser informado o código de identificação único do vendedor que está vinculado ao pedido de venda. A pessoa precisa estar previamente cadastrada na empresa na rotina Cadastros » Pessoas » Pessoa; 
- “EH_VENDA_FUTURA”: Campo de preenchimento obrigatório. Deverá ser informado se aquele pedido corresponde a uma venda para entrega futura. Onde:
- 1 - Verdadeiro: É uma venda entrega futura;
- 0 - Falso: Não é uma venda entrega futura.
- “DATA_EMISSAO”: Campo de preenchimento obrigatório. Deverá ser informada a data de emissão do pedido de venda. A data deverá obedecer o formato dd/mm/aaaa;
- “HORA_EMISSAO”: Campo de preenchimento obrigatório. Deverá ser informada a hora de emissão do pedido de venda. A hora deverá obedecer o formato HH:MM:SS;
- “DATA_PREVISAO_ENTREGA”: Campo de preenchimento opcional. Poderá ser informada a data de previsão da entrega daquele pedido. A data deverá obedecer o formato dd/mm/aaaa e deverá ser maior ou igual a data de emissão;
- “DATA_PAGAMENTO”: Campo de preenchimento opcional. Poderá ser informada a data de pagamento daquele pedido. A data deverá obedecer o formato dd/mm/aaaa e deverá ser maior ou igual a data de emissão;
- “DATA_VALIDADE”: Campo de preenchimento opcional. Poderá ser informada a data de validade daquele pedido. A data deverá obedecer o formato dd/mm/aaaa e deverá ser maior ou igual a data de emissão;
- “TIPO_FRETE”: Campo de preenchimento obrigatório. Deverá ser informado o tipo de frete daquele pedido, podendo ser:
- 0 - Contratação do frete por conta do remetente (CIF);
- 1 - Contratação do frete por conta do destinatário (FOB);
- 2 - Contratação do frete por conta de terceiros;
- 3 - Transporte próprio por conta do remetente;
- 4 - Transporte próprio por conta do destinatário; 
- 9 - Sem ocorrência de transporte. 
- “OBSERVACAO_ENTREGA”: Campo de preenchimento opcional. Poderá ser informado uma observação para a entrega daquele pedido; 
- “VALOR_SEGURO”: Campo de preenchimento opcional. Poderá ser informado o valor do seguro do frete daquele pedido. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “VALOR_OUTRAS_DESPESAS”: Campo de preenchimento opcional. Poderá ser informado o valor referente a outras despesas daquele pedido. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “VALOR_DESCONTO_INCONDICIONAL”: Campo de preenchimento opcional. Poderá ser informado o valor do desconto incondicional daquele pedido. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “VALOR_TOTAL_FRETE”: Campo de preenchimento opcional. Poderá ser informado o valor do frete daquele pedido. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “OBSERVACAO_PEDIDO”: Campo de preenchimento opcional. Poderá ser informado uma observação para aquele pedido que está sendo importado; 
- “OBSERVACAO_NOTA_FISCAL”: Campo de preenchimento opcional. Poderá ser informado uma observação para a nota fiscal que será gerada a partir daquele pedido;
- “TIPO_PAGAMENTO”: Campo de preenchimento opcional. Poderá ser informado o tipo de pagamento daquele pedido, podendo ser:
- Dinheiro;
- Duplicata;
- Cartão;
- Cheque.
- “TIPO_CARTAO”: Campo de preenchimento obrigatória caso o tipo de pagamento selecionado seja “Cartão”. Deverá ser informado o tipo do cartão que será utilizado no pagamento do pedido, aceitando as opções:
- Crédito;
- Débito.
- “NUMERO_PARCELAS_CARTAO”: Campo de preenchimento obrigatória caso o tipo de pagamento selecionado seja “Cartão” e o tipo de cartão seja “Crédito”. Deverá ser informada a quantidade de parcelas aplicáveis ao cartão de crédito; 
- “ID_FORMA_PAGAMENTO”: Campo de preenchimento obrigatório caso o tipo de pagamento selecionado seja “Duplicata”. Deverá ser informado o código identificador único da forma de pagamento que será vinculada aquele pedido. A forma de pagamento deverá estar previamente cadastrada na empresa na rotina Cadastros » Financeiro » Forma Parcelamento; 
11.2 Aba “Pedido_Item”
Na aba “Pedido_Item”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_PEDIDO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele pedido de venda que será importado. Deverá ser o mesmo valor preenchido no campo “CODIGO_IMPORTACAO” informado na aba “PEDIDO_VENDA”; 
- “CODIGO_IMPORTACAO_ITEM”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para o pedido que está vinculado ao pedido de venda. O item deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Item; 
- “QUANTIDADE”: Campo de preenchimento obrigatório. Deverá ser informada a quantidade do item vinculada aquele pedido de venda. O valor deverá: 
-  Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,0000;
- A quantidade máxima de dígitos inteiros deverá ser 11;
- A quantidade máxima de dígitos após a vírgula deverá ser 4.
- “QUANTIDADE_SALDO”: Campo de preenchimento opcional. Poderá ser informada a quantidade do saldo a receber. O valor deverá: 
- Possuir o valor mínimo igual a 0,00;
- “VALOR_UNITARIO”: Campo de preenchimento obrigatório. Deverá ser informado o valor unitário daquele item no pedido. O valor deverá:
-   Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,0000000000;
- A quantidade máxima de dígitos inteiros deverá ser 11;
- A quantidade máxima de dígitos após a vírgula deverá ser 10.
- “VALOR_UNITARIO_DESCONTO”: Campo de preenchimento opcional. Poderá ser informado o valor unitário de desconto daquele item no pedido. O valor deverá:
-   Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,0000000000;
- A quantidade máxima de dígitos inteiros deverá ser 11;
- A quantidade máxima de dígitos após a vírgula deverá ser 10.
- “ID_LOCAL_ESTOQUE”: Campo de preenchimento opcional. Poderá ser informado o código de identificação único do local de estoque que estará vinculado ao saldo do item vinculado ao pedido. O local de estoque deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Local Estoque. 
12.0 Seção “Pedido de Compra”
A décima primeira seção apresentada é para realizar a importação de dados referente ao pedido de compra. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existem duas abas para preenchimento na planilha, sendo elas: 
- “Pedido compra”: Aba que levará as informações referente ao pedido, contendo dados como:
- Identificação do fornecedor;
- Data de pagamento;
- Tipo do pagamento;
- Entre outros.
- “Pedido item”: Aba que levará as informações referente ao item do pedido, contendo dados como:
- Código do item;
- Quantidade; 
- Valor unitário;
- Entre outros. 
[conteúdo visual omitido — ver página/tarefa original]
12.1 Aba “Pedido_Compra”
Na aba “Pedido_Compra”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_PEDIDO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele pedido de compra que será importado; 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “IDENTIFICACAO_FORNECEDOR”: Campo de preenchimento obrigatório. Deverá ser informado o código de identificação único daquele fornecedor que está vinculado ao pedido de venda. A pessoa precisa estar previamente cadastrada na empresa na rotina Cadastros » Pessoas » Pessoa; 
- “DATA_EMISSAO”: Campo de preenchimento obrigatório. Deverá ser informada a data de emissão do pedido de compra. A data deverá obedecer o formato dd/mm/aaaa;
- “HORA_EMISSAO”: Campo de preenchimento obrigatório. Deverá ser informada a hora de emissão do pedido de compra. A hora deverá obedecer o formato HH:MM:SS;
- “DATA_PREVISAO_ENTREGA”: Campo de preenchimento opcional. Poderá ser informada a data de previsão da entrega daquele pedido. A data deverá obedecer o formato dd/mm/aaaa e deverá ser maior ou igual a data de emissão;
- “DATA_PAGAMENTO”: Campo de preenchimento opcional. Poderá ser informada a data de pagamento daquele pedido. A data deverá obedecer o formato dd/mm/aaaa e deverá ser maior ou igual a data de emissão;
- “DATA_VALIDADE”: Campo de preenchimento opcional. Poderá ser informada a data de validade daquele pedido. A data deverá obedecer o formato dd/mm/aaaa e deverá ser maior ou igual a data de emissão;
- “TIPO_FRETE”: Campo de preenchimento obrigatório. Deverá ser informado o tipo de frete daquele pedido, podendo ser:
- 0 - Contratação do frete por conta do remetente (CIF);
- 1 - Contratação do frete por conta do destinatário (FOB);
- 2 - Contratação do frete por conta de terceiros;
- 3 - Transporte próprio por conta do remetente;
- 4 - Transporte próprio por conta do destinatário; 
- 9 - Sem ocorrência de transporte. 
- “VALOR_DESCONTO_INCONDICIONAL”: Campo de preenchimento opcional. Poderá ser informado o valor do desconto incondicional daquele pedido. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “VALOR_TOTAL_FRETE”: Campo de preenchimento opcional. Poderá ser informado o valor do frete daquele pedido. O valor deverá:
- Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “OBSERVACAO_PEDIDO”: Campo de preenchimento opcional. Poderá ser informado uma observação para aquele pedido que está sendo importado; 
- “TITULO_PEDIDO”: Campo de preenchimento opcional. Poderá ser informado um titulo para aquele pedido de compra; 
- “NUMERO_PEDIDO_FORNECEDOR”: Campo de preenchimento opcional. Poderá ser informado o número daquele pedido no fornecedor; 
- “TIPO_RATEIO_FRETE_GERENCIAL”: Campo de preenchimento opcional. Poderá ser informado como será feito o rateio do frete daquele pedido, podendo ser:
- Valor;
- Quantidade.
- “TIPO_PAGAMENTO”: Campo de preenchimento opcional. Poderá ser informado o tipo de pagamento daquele pedido, podendo ser:
- Dinheiro;
- Duplicata;
- Cartão;
- Cheque.
- “TIPO_CARTAO”: Campo de preenchimento obrigatória caso o tipo de pagamento selecionado seja “Cartão”. Deverá ser informado o tipo do cartão que será utilizado no pagamento do pedido, aceitando as opções:
- Crédito;
- Débito.
- “NUMERO_PARCELAS_CARTAO”: Campo de preenchimento obrigatória caso o tipo de pagamento selecionado seja “Cartão” e o tipo de cartão seja “Crédito”. Deverá ser informada a quantidade de parcelas aplicáveis ao cartão de crédito; 
- “ID_FORMA_PAGAMENTO”: Campo de preenchimento obrigatório caso o tipo de pagamento selecionado seja “Duplicata”. Deverá ser informado o código identificador único da forma de pagamento que será vinculada aquele pedido. A forma de pagamento deverá estar previamente cadastrada na empresa na rotina Cadastros » Financeiro » Forma Parcelamento; 
12.2 Aba “Pedido_Item”
Na aba “Pedido_Item”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_PEDIDO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquele pedido de venda que será importado. Deverá ser o mesmo valor preenchido no campo “CODIGO_IMPORTACAO” informado na aba “PEDIDO_COMPRA”; 
- “CODIGO_IMPORTACAO_ITEM”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para o pedido que está vinculado ao pedido de venda. O item deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Item; 
- “QUANTIDADE”: Campo de preenchimento obrigatório. Deverá ser informada a quantidade do item vinculada aquele pedido de venda. O valor deverá: 
-  Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,0000;
- A quantidade máxima de dígitos inteiros deverá ser 11;
- A quantidade máxima de dígitos após a vírgula deverá ser 4.
- “QUANTIDADE_SALDO”: Campo de preenchimento opcional. Poderá ser informada a quantidade do saldo a receber. O valor deverá: 
- Possuir o valor mínimo igual a 0,00;
- “VALOR_UNITARIO”: Campo de preenchimento obrigatório. Deverá ser informado o valor unitário daquele item no pedido. O valor deverá:
-   Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,0000000000;
- A quantidade máxima de dígitos inteiros deverá ser 11;
- A quantidade máxima de dígitos após a vírgula deverá ser 10.
- “VALOR_UNITARIO_DESCONTO”: Campo de preenchimento opcional. Poderá ser informado o valor unitário de desconto daquele item no pedido. O valor deverá:
-   Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,0000000000;
- A quantidade máxima de dígitos inteiros deverá ser 11;
- A quantidade máxima de dígitos após a vírgula deverá ser 10.
- “VALOR_ICMS_ST”: Campo de preenchimento opcional. Poderá ser informado o valor referente ao ICMS-ST daquele item no pedido. O valor deverá:
-   Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “VALOR_IPI”: Campo de preenchimento opcional. Poderá ser informado o valor referente ao IPI daquele item no pedido. O valor deverá:
-   Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,00;
- A quantidade máxima de dígitos inteiros deverá ser 13;
- A quantidade máxima de dígitos após a vírgula deverá ser 2.
- “DATA_PREVISAO_ENTREGA”: Campo de preenchimento opcional. Poderá ser informada a data de previsão de entrega daquele pedido. A data deve obedecer o formato dd/mm/aaaa e deverá ser maior ou igual a data de emissão do pedido; 
- “ID_LOCAL_ESTOQUE”: Campo de preenchimento opcional. Poderá ser informado o código de identificação único do local de estoque que estará vinculado ao saldo do item vinculado ao pedido. O local de estoque deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Local Estoque. 
13.0 Seção “Nota Fiscal em Aberto”
A décima segunda seção apresentada é para realizar a importação de dados referente as notas fiscais em aberto. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existem duas abas para preenchimento na planilha, sendo elas: 
- “Nota fiscal”: Aba que levará as informações referente a nota fiscal, contendo dados como:
- Chave da NF-e;
- Identificação da pessoa;
- Natureza de operação;
- Entre outros.
- “Item”: Aba que levará as informações referente ao item da nota fiscal, contendo dados como:
- Código do item;
- Quantidade; 
- Valor unitário;
- Entre outros. 
[conteúdo visual omitido — ver página/tarefa original]
12.1 Aba “Nota_Fiscal”
Na aba “Nota_Fiscal”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_NOTA_FISCAL”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para aquela nota fiscal que será importada; 
- “CHAVE_NFE”: Campo de preenchimento obrigatório. Deverá ser informada a chave de acesso da nota fiscal, contendo no mínimo e no máximo 44 caracteres; 
- “DATA_LANCAMENTO”: Campo de preenchimento opcional. Poderá ser informada a data de lançamento daquela nota fiscal. A data deverá obedecer o formato dd/mm/aaaa;
- “IDENTIFICACAO_PESSOA”: Campo de preenchimento obrigatório. Deverá ser informado o identificador do registro da pessoa (CPF ou CNPJ); 
- “CNPJ_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o CNPJ da filial onde aquele documento será importado. O CNPJ deverá estar previamente cadastrado na base onde será realizada a importação da planilha;
- “ID_NATUREZA_OPERACAO”: Campo de preenchimento obrigatório. Deverá ser informado o código identificador único da natureza de operação que será vinculada aquela nota fiscal. A natureza de operação deverá estar previamente cadastrada na empresa na rotina Cadastros » Operações » Natureza de Operação. 
12.2 Aba “Item”
Na aba “Item”, são apresentados os seguintes campos para preenchimento:
- “CODIGO_IMPORTACAO_NOTA_FISCAL”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para a nota fiscal que estará vinculada ao item. Deverá ser o mesmo valor preenchido no campo “CODIGO_IMPORTACAO_NOTA_FISCAL” informado na aba “NOTA_FISCAL”; 
- “CODIGO_IMPORTACAO_ITEM”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para o pedido que está vinculado ao pedido de venda. O item deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Item; 
- “ID_LOCAL_ESTOQUE”: Campo de preenchimento opcional. Poderá ser informado o código de identificação único do local de estoque que estará vinculado ao saldo do item vinculado ao pedido. O local de estoque deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Local Estoque;
- “QUANTIDADE”: Campo de preenchimento obrigatório. Deverá ser informada a quantidade do item vinculada aquele pedido de venda. O valor deverá: 
-  Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,0000;
- A quantidade máxima de dígitos inteiros deverá ser 11;
- A quantidade máxima de dígitos após a vírgula deverá ser 4.
- “VALOR_UNITARIO”: Campo de preenchimento obrigatório. Deverá ser informado o valor unitário daquele item no pedido. O valor deverá:
-   Possuir separador por vírgula;
- Possuir o valor mínimo igual a 0,0000000000;
- A quantidade máxima de dígitos inteiros deverá ser 11;
- A quantidade máxima de dígitos após a vírgula deverá ser 10.
14.0 Seção “Nota Fiscal em Aberto”
A décima terceira seção apresentada é para realizar a importação de dados referente ao saldo do produtor. Nesse momento, é importante possuir a planilha modelo preenchida com os dados que serão importadas no sistema. Para isso, basta acionar o botão “Baixar modelo .XLSX” na seção mencionada:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar esse botão, será realizado o download da planilha modelo para ser preenchida e posteriormente importada no sistema. O arquivo estará no formato .xlsx, que permitirá editar a planilha com os dados necessários. Na primeira aba da planilha, constam todas as instruções de preenchimento:
- “Aba”: Informa o nome da aba onde constará o campo que deverá ser preenchida;
- “Campo”: Informa a descrição do campo para preenchimento na aba correspondente;
- “Descrição”: Traz uma breve descrição do campo, com a informação do que deverá ser preenchido no mesmo;
- “Tipo”: Apresenta o formato que deve ser preenchido o campo em questão (texto, data e hora, número inteiro, decimal, etc.);
- “Exemplo”: Em campos de maior complexidade de preenchimento, é apresentado um exemplo de como o campo deverá ser preenchido;
- “Validação”: Traz a informação se o campo é obrigatório ou não e também dados extras referente ao campo citado;
Existe apenas uma aba para preenchimento na planilha, sendo ela: 
- “Implantação saldo produtor”: Aba que levará as informações referente aos saldos, contendo dados como:
- Item;
- Pessoa;
- Saldo;
- Entre outros.
[conteúdo visual omitido — ver página/tarefa original]
14.1 Aba “Implantacao_Saldo_Produtor”
Na aba “Implantacao_Saldo_Produtor”, são apresentados os seguintes campos para preenchimento:
- “ID_FILIAL”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para a filial que será vinculado aquele saldo. A filial deverá estar previamente cadastrada na empresa na rotina Cadastros » Empresas » Matriz/Filial; 
- “ID_LOCAL_ESTOQUE”: Campo de preenchimento obrigatório. Deverá ser informado o código de identificação único do local de estoque que estará vinculado ao saldo do item. O local de estoque deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Local Estoque;
- “ID_ITEM”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para o item que possui saldo. O item deverá estar previamente cadastrado na empresa na rotina Cadastros » Itens » Item; 
- “ID_TIPO_SALDO_ESTOQUE”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para o tipo de saldo que está sendo importado, podendo ser preenchido os valores:
- 9 - Em depósito;
- 10 - A fixar.
- “ID_PESSOA”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para a pessoa que possui saldo daquele item. A pessoa deverá estar previamente cadastrada na empresa na rotina Cadastros » Pessoas » Pessoa; 
- “COMPLEMENTO”: Campo de preenchimento obrigatório. Deverá ser informado o identificador único para o complemento daquela pessoa que possui saldo daquele item. A pessoa deverá estar previamente cadastrada na empresa na rotina Cadastros » Pessoas » Pessoa; 
- “DATA”: Campo de preenchimento obrigatório. Deverá ser preenchida a data do saldo, podendo ser a data atual ou a data da nota de depósito que movimentou esse saldo pela última vez. A data deverá obedecer o formato dd/mm/aaaa;
- “SALDO”: Campo de preenchimento obrigatório. Deverá ser preenchida a quantidade de saldo em quilos do produtor para o item no estabelecimento. Deverá ser um valor inteiro. 
15.0 Importação dos saldos 
Após preencher todos os dados na planilha - conforme as informações que serão improntadas, a mesma deverá ser carregadas no sistema, para isso basta acionar o botão “Procurar arquivo” presente em qualquer uma das seções apresentadas em tela:
[conteúdo visual omitido — ver página/tarefa original]
Ao acionar o botão, será aberto o explorador de arquivos, para localizar o arquivo e fazer a importação do mesmo. Também existe a opção de arrastar o arquivo para a área indicando, carregando o arquivo:
[conteúdo visual omitido — ver página/tarefa original]
Após carregar o arquivo, será realizada a importação dos cadastros e caso alguma informação apresente falha na importação será relatado a aba, a coluna, a linha, o valor encontrado e a mensagem de retorno, indicando o que deve ser ajustado na planilha.
[conteúdo visual omitido — ver página/tarefa original]
Acima das mensagem apresentadas haverá o botão “Reimportar” que permitirá importar a planilha atualizada. Quando o arquivo for validado, será apresentada uma mensagem indicando o sucesso da importação dos saldos.
[conteúdo visual omitido — ver página/tarefa original]
Também será possível verificar o histórico da importação, evidenciando a data da importação, o usuário que realizou a importação e o total de registros importados.
[conteúdo visual omitido — ver página/tarefa original]
No histórico ainda será possível baixar o arquivo que foi importado, acionando o botão de download localizado ao lado direito do botão com ícone de olho.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2410
13/11/2024
Autor: Igor José
2507
15/07/2025
Autora: Marina Cristina Pissáia
 
