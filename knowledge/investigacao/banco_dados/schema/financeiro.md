# Financeiro — Contas a Pagar/Receber

Schema extraído do banco `CLIENTE_100731`.

## DOCUMENTO_FINANCEIRO

Tabela utilizada para armazenar os documentos financeiros como cheque emitidos e recebidos, duplicatas a pagar e a receber entre outros

Linhas (estimativa): 20.698

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_DOCUMENTO_FINANCEIRO` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_FILIAL` | smallint | NO | MUL | Identificador da filial, da tabela FILIAL |
| `ID_PESSOA` | int | YES | MUL | Identificador da pessoa, da tabela PESSOA |
| `ID_PESSOA_COMPLEMENTO` | int | YES | MUL | Complemento da pessoa, utilizado nas cheques recebidos e emitidos, da tabela PESSOA_COMPLEMENTO |
| `NUMERO_DOCUMENTO` | varchar(60) | YES | MUL |  |
| `ID_FORMA_PAGAMENTO` | smallint | YES | MUL | Identificador da forma de pagamento utilizado para o documento, referência FORMA_PAGAMENTO |
| `DATA_VENCIMENTO` | date | YES | MUL | Data de vencimento da duplicata a pagar e/ou receber ou data "bom para" do cheque  emitido e/ou recebido |
| `DATA_DOCUMENTO` | date | YES | MUL | Data de emissão de duplicatas a receber, ou data de entrada de duplicatas a pagar, ou data de cadastro do cheque recebido, ou data de emissão do cheque emitido |
| `DATA_BASE_JURO` | date | YES |  | Data base para cálculo de juros, utilizada na duplicata a receber |
| `BOLETO_COBRANCA` | bit(1) | YES |  | Em Cobrança Bancária? "1-Sim", "0-Não", utilizado nas duplicatas a receber |
| `FATURA` | varchar(60) | YES |  |  |
| `ID_PLANO_CONTA_ANALITICA` | smallint | YES | MUL | Identificador da conta analitica,utilizada nas duplicatas a pagar, receber e cheques recebidos, da tabela PLANO_CONTA_ANALITICA |
| `ID_PLANO_CONTA_ANALITICA_PORTADOR` | smallint | YES | MUL | Identificador da conta analitica para o portador, utilizada mas duplicatas a pagar e receber, da tabela PLANO_CONTA_ANALITICA |
| `ID_PLANO_CONTA_ANALITICA_STATUS` | smallint | YES | MUL | Coluna responsável por controlar a conta contábil do cheque conforme o status em que ele se encontra, para que no momento de desfazer uma operação, ou ir para um novo status, consiga ser feito o débito ou crédito na conta correta, pois na configuração geral pode ter sido alterado e a conta contábil já existente não deve ser alterada, conforme demais documentos |
| `ID_SITUACAO_ACERTO_FINANCEIRO` | smallint | YES | MUL | Identificador da situação do acerto financeiro, utilizada mas duplicatas a pagar e receber, da tabela SITUACAO_ACERTO_FINANCEIRO |
| `ID_CENTRO_RESULTADO_DETALHE` | int | YES | MUL | Identificador do detalhamento do centro de resultado para o acerto financeiro da nota fiscal em dinheiro, da tabela CENTRO_RESULTADO_DETALHE |
| `VALOR_DOCUMENTO_FINANCEIRO` | decimal(15,2) | NO |  | Valor das duplicatas a receber, a pagar, cheques emitidos, cheques recebidos e dinheiro |
| `VALOR_JURO_PROVISIONADO` | decimal(15,2) | YES |  | Valor do juro provisionado do documento financeiro |
| `VALOR_ACRESCIMO` | decimal(15,2) | YES |  | Valor do acrescimo do documento financeiro |
| `VALOR_DESCONTO` | decimal(15,2) | YES |  | Valor do desconto nas duplicatas a receber e a pagar |
| `VALOR_FATURA` | decimal(15,2) | YES |  | Valor da fatura das duplicatas a receber e a pagar |
| `VALOR_BAIXADO` | decimal(15,2) | YES |  | Valor baixado das duplicatas a receber e a pagar |
| `SITUACAO_DOCUMENTO` | enum('ABERTO','FINALIZADO','PROVISORIO','EXCLUIDO') | YES | MUL | Situação geral de todos os documentos, no caso de um filtro de situação e status, a situação viria antes. Descrição das situações: 1-Pendente: Estado inicial do docto; 2-Quitado: Qualquer docto baixado sem ser renegociado; 3-Provisório: Para quando uma nota NÃO for autorizada pelo SEFAZ. Quando o usuário buscar uma nota não autorizada, o acerto financeiro será mantido e assim permitindo uma nova tentativa de autorização; 4-Excluído: Para casos de alteração no acerto da nota e que não seja possível excluir os doctos anteriores por já estarem baixados ou que tenham estorno de baixas; |
| `STATUS` | enum('PENDENTE','QUITADO','CANCELADO','DEPOSITADO','COMPENSADO','REPASSADO','DEVOLVIDO','QUITADO_CAIXA','RENEGOCIADO','EXCLUIDO','BAIXADO') | YES | MUL | Status específico de cada documento financeiro |
| `HISTORICO` | text | YES |  | Histórico das duplicatas a receber e a pagar |
| `INCLUIDA_MANUAL` | bit(1) | YES |  | Identifica se a duplicata a receber foi incluída de forma manual(1) ou não(0) |
| `ID_BANCO` | smallint | YES | MUL | Identificador do banco, utilizado nos cheques recebido e emitidos, da tabela VIASOFT.BANCO |
| `NUMERO_AGENCIA` | varchar(6) | YES |  | Número da agência bancária, utilizado no cheque recebido |
| `DIGITO_AGENCIA` | varchar(2) | YES |  | Dígito da agência bancária, utilizado no cheque recebido |
| `NUMERO_CONTA` | varchar(20) | YES |  | Número da conta bancária, utilizado no cheque recebido |
| `DIGITO_CONTA` | varchar(2) | YES |  | Dígito da conta bancária, utilizado no cheque recebido |
| `DATA_DEPOSITO` | date | YES |  | Data de depósito do cheque recebido |
| `DATA_CADASTRO` | date | YES |  | Data de cadastro do cheque recebido |
| `DATA_ENTRADA` | date | YES |  | Data em que o foi dado entrada no documento financeiro(duplicatas de notas de entrada), já que se pode dar entrada com datas retreoativas. A data do documento é a data em que o fornecedor gerou o mesmo e a data de cadastro é a data em que o documento foi cadastrado no sistema, então estas duas colunas não puderam ser usadas |
| `DATA_CONCILIACAO` | date | YES |  | Data de conciliação bancária do cheque recebido e emitido |
| `DATA_CANCELAMENTO` | date | YES |  | Data de cancelamento do cheque emitido |
| `JUSTIFICATIVA_CANCELAMENTO` | text | YES |  | Campo que recebe a justificativa do porque o cheque foi cancelado |
| `ID_CHEQUE_ALINEA` | smallint | YES | MUL | Identificador do cheque_alinea, que são os motivos das devoluções/cancelamento de cheques, da tabela VIASOFT.CHEQUE_ALINEA |
| `ID_CONFIGURACAO_PORTADOR` | int | YES | MUL | Identificador da configuração de analítica para o cheque recebido e emitido, da tabela PLANO_CONTA_ANALITICA |
| `ID_CONFIGURACAO_PORTADOR_TALAO_CHEQUE` | smallint | YES | MUL | Identificador do talão de cheques a qual a folha de cheque pertence, utilizado nos cheques emitidos, da tabela CONFIGURACAO_PORTADOR |
| `DATA_BAIXA` | date | YES |  | Data da baixa do cheque recebido |
| `DATA_DEVOLUCAO` | date | YES |  | Data de devolução do cheque recebido |
| `COMPLEMENTO` | varchar(160) | YES |  | Complemento do acerto financeiro em dinheiro, utilizado para ajudar a identificar do que se trata o acerto em questão |
| `TIPO_DOCUMENTO_FINANCEIRO` | enum('DINHEIRO','DUPLICATA','CHEQUE','CARTAO','PIX') | NO | MUL |  |
| `EH_CHEQUE_TERCEIRO` | bit(1) | NO |  | Identifica se o cheque é de terceiros(1) ou não(0) |
| `EH_ADIANTAMENTO_FINANCEIRO` | bit(1) | NO |  | Identifica se é um documento financeiro de adiantemento(1) ou não(0) |
| `EH_CREDITO_DEVOLUCAO` | bit(1) | NO |  | Identifica se é um documento financeiro de crédito de devolução(1) ou não(0) |
| `VERSAO_REGISTRO` | smallint | YES |  | Versão registro |
| `NOME_PESSOA` | varchar(100) | YES |  |  |
| `CNPJ_CPF` | varchar(14) | YES |  | CNPJ ou CPF utilizado para identificar pessoa ou empresa  quando o cheque recebido for de terceiros |
| `CHEQUE_HASH` | int | YES | UNI | Coluna utilizada para armazenar o hash do valor de algumas colunas utilizadas no cheque(numeroDocumento, idConfiguracaoPortador, numeroAgencia, digitoAgencia, numeroConta, digitoConta, idBanco), este valor não pode ser duplicado(não utilizado índice único(nestas colunas em específico) para não interferir em outros documentos financeiros). Este hash é um número inteiro gerado via aplicação |
| `OBSERVACAO` | text | YES |  | Observação do documento financeiro |
| `NUMERO_DOCUMENTO_ORDENACAO` | bigint | YES |  | Número do documento financeiro, utilizado somente para realizar a ordenação de forma correta dos documentos retornados, principalmente cheques |
| `EH_TROCO` | bit(1) | NO |  | Identifica se o documento financeiro é troco(1) ou não(0) |
| `ID_DOCUMENTO_FINANCEIRO_PAI` | bigint | YES | MUL | Utilizado para identificar o documento financeiro de origem, somente para os casos de adiantamentos ou créditos de devolução. Qualquer crédito ou adiantamento será um documento financeiro e quando o mesmo for utilizado para quitar uma nota fiscal e/ou lancamentos de outras naturezas, será criado um novo documento financeiro relacionado ao mesmo e consequentemente o valor será descontado do documento financeiro pai(adiantamento ou crédito) e assim saber qual o valor que cada nota fiscal e/ou lançamento de outras naturezas utilizou de determinado crédito e/ou adiantamento |
| `PAGAR_RECEBER` | enum('PAGAR','RECEBER') | NO | MUL | Coluna utilizada para identificar se o documento financeiro é: 1-A pagar ou 2-A receber |
| `ID_RECIBO` | int | YES | MUL | Esta coluna será removida em um comando futuro, NIM-4112 |
| `NSU` | varchar(20) | YES |  | NSU é a sigla para Número Sequencial Único. É um número único gerado para identificar uma transação utilizado no acerto financeiro do tipo cartão |
| `CODIGO_AUTORIZACAO` | varchar(20) | YES |  | Informar o Código de Autorização a ser digitado manualmente pelo usuário quando for maquineta de operação POS |
| `ID_CARTAO` | int | YES | MUL | Identificador do cartão de crédito ou debito, referência CARTAO |
| `ORIGEM_RENEGOCIACAO` | bit(1) | NO |  | Identifica se o documento financeiro é originado em uma renegociação, desta forma não precisa sempre voltar para a baixa ou para o documento de origem para saber se é oriundo de uma renegociação |
| `PERCENTUAL_TAXA_CARTAO` | decimal(5,2) | YES |  | Taxa de cobrança da operadora do cartão no momento em que o documento financeiro foi gerado.Esta taxa é a mesma que esta no cadastro do cartão |
| `CONFISSAO_DIVIDA` | bit(1) | NO |  | Utilizada para identificar que o cliente assume que tem uma dívida, para casos de renegociação de duplicata a receber, se estiver marcado deve-se emitir um contrato dessa confissão e anexar na duplicata/pessoa |
| `ID_PESSOA_DOCUMENTO` | int | YES | MUL | Identificador do documento da pessoa, neste caso, o contrato de confissão da dívida, referência PESSOA_DOCUMENTO |
| `NUMERO_PARCELA` | smallint | YES |  | Número da parcela, nulo em caso de documento não parcelado |
| `DOCUMENTO_ORIGEM` | bigint | YES |  | Identificador do documento que gerou o documento financeiro(nota fiscal, cte, lancamento) |
| `NUMERO_DOCUMENTO_ORIGEM` | varchar(40) | YES |  | Número do documento que gerou o documento financeiro(nota fiscal, cte, lancamento) |
| `TIPO_DOCUMENTO_ORIGEM` | enum('NOTA_FISCAL','CTE','LANCAMENTO_FINANCEIRO','DUPLICATA','ADIANTAMENTO','FATURAMENTO_EVENTO') | YES |  | Tipo do documento gerado: 1-Nota Fiscal(NOTA_FISCAL), 2-Conhecimento de Transporte Eletrônico(CTE), 3-Lançamento Financeiro(LANCAMENTO_FINANCEIRO), 4-Duplicata(DUPLICATA), 5-Adiantamento(ADIANTAMENTO), 6-Faturamento de Evento Contratual(FATURAMENTO_EVENTO) |
| `BENS_ATIVOS` | bit(1) | NO |  | Identifica se o documento financeiro é um adiantamento financeiro de bens e ativos(1) ou não(0). Depende totalmente da coluna EH_ADIANTAMENTO_FINANCEIRO |
| `ID_FORMA_PARCELAMENTO` | int | YES | MUL | Identificador da forma de parcelamento que foi utilizada os documentos financeiros(duplicata, etc...), ela também é utilizada para o cálculo de comissionamento sobre a duplicata |
| `EH_COMISSAO` | bit(1) | NO |  | Identifica se eh comissão(1) ou não(0) para o documento |
| `ID_IMPORTACAO_DOCUMENTO_FINANCEIRO` | int | YES | MUL | Identifica de qual importação determinado documento teve origem, referência IMPORTACAO_DOCUMENTO_FINANCEIRO |
| `COMISSAO_GERADA` | bit(1) | NO |  | Identifica se foi gerada a comissão do respectivo documento |
| `EH_DEVOLUCAO_ADIANTAMENTO` | bit(1) | NO |  | Identifica se é um documento financeiro de adiantemento de devolução(1) ou não(0) |
| `ASSINADA` | bit(1) | NO |  | Identifica se a duplicata mercantil foi assinada(1) ou não(0) |
| `TIPO_IMPOSTO` | enum('FUNRURAL_CP','FUNRURAL_RAT','FUNRURAL_SENAR') | YES |  | Tipo do imposto da duplicata a pagar: 1-Funrural Contribuição Previdenciaria(FUNRURAL_CP), 2-Funrural Risco Ambiental do Trabalho(FUNRURAL_RAT), 3-Funrural Serviço Nacional de Aprendizagem Rural(FUNRURAL_SENAR) |
| `ENVIADO_BOA_VISTA` | bit(1) | NO |  | Identifica se já foi enviado para o Boa Vista |
| `ID_PESSOA_VENDEDOR` | int | YES | MUL | Identificador do vendedor vinculado a duplicata |
| `TIPO_DOCUMENTO` | enum('NOTA_FISCAL','FATURA','RECIBO','CONTRATO','FOLHA_DE_PAGAMENTO','OUTROS') | YES |  |  |
| `ID_PAGAMENTO_TEF` | bigint | YES | MUL | Identificador do pagamento TEF vinculado ao documento financeiro |
| `ID_MOEDA_DIARIA` | bigint | YES | MUL | Identificador da moeda diária, referência MOEDA_DIARIA(ID_MOEDA_DIARIA) |
| `VARIACAO_CAMBIAL_POSITIVA` | decimal(15,2) | YES |  | Diferença em reais do valor pago versus o valor em reais do documento financeiro se o valor da baixa for maior que do documento financeiro |
| `VARIACAO_CAMBIAL_NEGATIVA` | decimal(15,2) | YES |  | Diferença em reais do valor pago versus o valor em reais do documento financeiro se o valor da baixa for menor que do documento financeiro |
| `VALOR_DOCUMENTO_FINANCEIRO_INDEXADO` | decimal(15,2) | YES |  | Valor indexado por moeda específica das duplicatas a receber, a pagar, cheques emitidos, cheques recebidos e dinheiro  |
| `VALOR_FATURA_INDEXADO` | decimal(15,2) | YES |  | Valor da fatura das duplicatas a receber e a pagar indexado à moeda específica |
| `EH_PAGAMENTO_TEF` | bit(1) | NO |  | Indica se o documento financeiro é proveniente de pagamento TEF |
| `ID_PESSOA_CONTA_BANCARIA` | int | YES | MUL | Identificador sequencial da conta bancária do favorecido vinculada à duplicata |
| `ID_PESSOA_CHAVE_PIX` | int | YES | MUL | Identificador sequencial da chave pix do favorecido vinculada à duplicata |
| `VALOR_BAIXADO_INDEXADO` | decimal(15,2) | YES |  | Valor baixado das duplicatas a receber e a pagar indexado à moeda específica |
| `ORIGEM_GRUPO_EMPRESARIAL` | bit(1) | YES |  | Indica que o cheque foi originado da utilização entre filiais do grupo empresarial, dispensando validação de duplicidade |

**Chaves estrangeiras:**

- `ID_PESSOA_CHAVE_PIX` → `PESSOA_CHAVE_PIX.ID_PESSOA_CHAVE_PIX`
- `ID_PESSOA_CONTA_BANCARIA` → `PESSOA_CONTA_BANCARIA.ID_PESSOA_CONTA_BANCARIA`
- `ID_BANCO` → `BANCO.ID_BANCO`
- `ID_CARTAO` → `CARTAO.ID_CARTAO`
- `ID_CENTRO_RESULTADO_DETALHE` → `CENTRO_RESULTADO_DETALHE.ID_CENTRO_RESULTADO_DETALHE`
- `ID_CHEQUE_ALINEA` → `CHEQUE_ALINEA.ID_CHEQUE_ALINEA`
- `ID_CONFIGURACAO_PORTADOR` → `CONFIGURACAO_PORTADOR.ID_CONFIGURACAO_PORTADOR`
- `ID_CONFIGURACAO_PORTADOR_TALAO_CHEQUE` → `CONFIGURACAO_PORTADOR_TALAO_CHEQUE.ID_CONFIGURACAO_PORTADOR_TALAO_CHEQUE`
- `ID_DOCUMENTO_FINANCEIRO_PAI` → `DOCUMENTO_FINANCEIRO.ID_DOCUMENTO_FINANCEIRO`
- `ID_FILIAL` → `FILIAL.ID_FILIAL`
- `ID_FORMA_PAGAMENTO` → `FORMA_PAGAMENTO.ID_FORMA_PAGAMENTO`
- `ID_FORMA_PARCELAMENTO` → `FORMA_PARCELAMENTO.ID_FORMA_PARCELAMENTO`
- `ID_IMPORTACAO_DOCUMENTO_FINANCEIRO` → `IMPORTACAO_DOCUMENTO_FINANCEIRO.ID_IMPORTACAO_DOCUMENTO_FINANCEIRO`
- `ID_MOEDA_DIARIA` → `MOEDA_DIARIA.ID_MOEDA_DIARIA`
- `ID_PAGAMENTO_TEF` → `PAGAMENTO_TEF.ID_PAGAMENTO_TEF`
- `ID_PESSOA` → `PESSOA.ID_PESSOA`
- `ID_PESSOA_COMPLEMENTO` → `PESSOA_COMPLEMENTO.ID_PESSOA_COMPLEMENTO`
- `ID_PESSOA_DOCUMENTO` → `PESSOA_DOCUMENTO.ID_PESSOA_DOCUMENTO`
- `ID_PLANO_CONTA_ANALITICA` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`
- `ID_PLANO_CONTA_ANALITICA_PORTADOR` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`
- `ID_PLANO_CONTA_ANALITICA_STATUS` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`
- `ID_RECIBO` → `RECIBO.ID_RECIBO`
- `ID_SITUACAO_ACERTO_FINANCEIRO` → `SITUACAO_ACERTO_FINANCEIRO.ID_SITUACAO_ACERTO_FINANCEIRO`
- `ID_PESSOA_VENDEDOR` → `PESSOA_VENDEDOR.ID_PESSOA_VENDEDOR`

## DOCUMENTO_FINANCEIRO_BAIXA

Tabela utilizada para armazenar as baixas dos documentos financeiros(duplicatas a pagar e a receber, cheques, etc...)

Linhas (estimativa): 2.883

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_DOCUMENTO_FINANCEIRO_BAIXA` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_DOCUMENTO_FINANCEIRO` | bigint | NO | MUL | Identificador do documento financeiro que está sendo baixado, da tabela DOCUMENTO_FINANCEIRO |
| `ID_FILIAL_BAIXA` | smallint | NO | MUL | Identificador da filial em que a baixa foi realizada, da tabela FILIAL |
| `ID_USUARIO_BAIXA` | bigint | NO | MUL | Identificador do usuário que realizou a baixa, da tabela OAUTH.USUARIO |
| `ID_FORMA_PAGAMENTO` | smallint | YES | MUL | Identificador da forma de pagamento utilizado para o documento, referência FORMA_PAGAMENTO |
| `TIPO_BAIXA` | enum('DINHEIRO','CHEQUE','CARTAO','RENEGOCIACAO','ABATIMENTO','ADIANTAMENTO','CREDITO','BENS_ATIVOS','PIX') | NO |  | Tipos de baixa/acerto financeiro dos documentos financeiros: 1-Dinheiro(DINHEIRO), 2-Cheque(CHEQUE), 3-Cartão(CARTAO), 4-Renegociação(RENEGOCIACAO), 5-Abatimento(ABATIMENTO), 6-Adiantamento(ADIANTAMENTO), 7-Crédito(CREDITO), 8-Bens e Ativos(BENS_ATIVOS), 9-Pix(PIX) |
| `DATA_BAIXA` | date | NO | MUL | Data da baixa da do documento financeiro |
| `HORA_BAIXA` | time | NO |  | Hora da baixa do documento financeiro |
| `VALOR_DOCUMENTO_FINANCEIRO_BAIXADO` | decimal(15,2) | YES |  | Valor baixado referente a descontos |
| `VALOR_JURO_BAIXADO` | decimal(15,2) | YES |  | Valor do juro baixado |
| `VALOR_JURO_PROVISIONADO_BAIXADO` | decimal(15,2) | YES |  | Valor do juro provisionado baixado |
| `VALOR_MULTA_BAIXADO` | decimal(15,2) | YES |  | Valor baixado referente a multas |
| `VALOR_DESCONTO_BAIXADO` | decimal(15,2) | YES |  | Valor baixado referente a descontos |
| `VALOR_TROCO` | decimal(15,2) | YES |  | Valor do troco referente a baixa |
| `VALOR_JURO_ORIGINAL` | decimal(15,2) | NO |  | Valor do juro original das duplicatas, antes de ser concedido o desconto do juro |
| `VALOR_MULTA_ORIGINAL` | decimal(15,2) | NO |  | Valor da multa original das duplicatas, antes de ser concedido o desconto da multa |
| `VALOR_DESCONTO_ORIGINAL` | decimal(15,2) | YES |  | Desconto original aplicado no documento |
| `GRUPO_BAIXA` | int | YES |  | Identifica a qual grupo de baixa os documentos financeiros baixados pertencem, utilizado em caso de estorno |
| `ID_USUARIO_ESTORNO` | bigint | YES | MUL | Identificador do usuário do estorno da baixa do documento financeiro, da tabela OAUTH.USUARIO |
| `DATA_ESTORNO` | date | YES |  | Data do estorno financeiro |
| `HORA_ESTORNO` | time | YES |  | Hora do estorno financeiro |
| `ID_RECIBO` | int | YES | MUL | Identificador do recibo gerado para um determinado documento financeiro, referência RECIBO |
| `ID_PESSOA` | int | YES | MUL | Identificador da pessoa que efetuou o pagamento referente a baixa do documento, referência PESSOA |
| `ID_PESSOA_COMPLEMENTO` | int | YES | MUL | Identificador do complemento da pessoa que efetuou o pagamento referente a baixa do documento, referência PESSOA_COMPLEMENTO |
| `DATA_BASE` | date | YES |  | Data base de cálculo de multa, juro e desconto |
| `VALOR_DOCUMENTO_FINANCEIRO_BAIXADO_INDEXADO` | decimal(15,2) | YES |  | Valor baixado do documento financeiro indexado à moeda específica |
| `VARIACAO_CAMBIAL_POSITIVA` | decimal(15,2) | YES |  | Diferença em reais do valor pago versus o valor em reais do documento financeiro se o valor da baixa for maior que do documento financeiro |
| `VARIACAO_CAMBIAL_NEGATIVA` | decimal(15,2) | YES |  | Diferença em reais do valor pago versus o valor em reais do documento financeiro se o valor da baixa for menor que do documento financeiro |

**Chaves estrangeiras:**

- `ID_DOCUMENTO_FINANCEIRO` → `DOCUMENTO_FINANCEIRO.ID_DOCUMENTO_FINANCEIRO`
- `ID_FILIAL_BAIXA` → `FILIAL.ID_FILIAL`
- `ID_FORMA_PAGAMENTO` → `FORMA_PAGAMENTO.ID_FORMA_PAGAMENTO`
- `ID_USUARIO_ESTORNO` → `USUARIO.ID_USUARIO`
- `ID_PESSOA` → `PESSOA.ID_PESSOA`
- `ID_PESSOA_COMPLEMENTO` → `PESSOA_COMPLEMENTO.ID_PESSOA_COMPLEMENTO`
- `ID_RECIBO` → `RECIBO.ID_RECIBO`
- `ID_USUARIO_BAIXA` → `USUARIO.ID_USUARIO`

## DOCUMENTO_FINANCEIRO_BAIXA_ACERTO

Tabela utilizada para relacionar o novos documentos financeiros gerados a partir das baixas de outros documentos financeiros

Linhas (estimativa): 3.174

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_DOCUMENTO_FINANCEIRO_BAIXA_ACERTO` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_DOCUMENTO_FINANCEIRO_BAIXA` | bigint | NO | MUL | Identificador da baixa do documento financeiro, da tabela DOCUMENTO_FINANCEIRO_BAIXA |
| `ID_DOCUMENTO_FINANCEIRO` | bigint | NO | MUL | Identificador do documento financeiro gerado a partir da baixa realizada, da tabela DOCUMENTO_FINANCEIRO |
| `HISTORICO` | text | YES |  | Histórico da baixa e do documento financeiro gerado para a mesma baixa |

**Chaves estrangeiras:**

- `ID_DOCUMENTO_FINANCEIRO` → `DOCUMENTO_FINANCEIRO.ID_DOCUMENTO_FINANCEIRO`
- `ID_DOCUMENTO_FINANCEIRO_BAIXA` → `DOCUMENTO_FINANCEIRO_BAIXA.ID_DOCUMENTO_FINANCEIRO_BAIXA`

## DOCUMENTO_FINANCEIRO_LANCAMENTO_DETALHE

Tabela utilizada para armazenar o relacionamento entre os documentos financeiros e o detalhamento dos lançamentos contábeis

Linhas (estimativa): 19.278

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_DOCUMENTO_FINANCEIRO_LANCAMENTO_DETALHE` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_DOCUMENTO_FINANCEIRO` | bigint | NO | MUL | Identificador do documento financeiro, da tabela DOCUMENTO_FINANCEIRO |
| `ID_LANCAMENTO_DETALHE` | bigint | NO | MUL | Identificador do detalhamento do lançamento contábil |

**Chaves estrangeiras:**

- `ID_LANCAMENTO_DETALHE` → `LANCAMENTO_DETALHE.ID_LANCAMENTO_DETALHE`

## RECIBO

Tabela utilizada para armazenar os recibos gerados, estes recebidos estão relacionados aos documentos financeiros

Linhas (estimativa): 11.432

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_RECIBO` | int | NO | PRI | Identificador sequencial do registro |
| `DATA_RECIBO` | date | NO |  | Data do recibo |
| `CANCELADO` | bit(1) | NO |  | Identifica se o recibo foi cancelado((1) no caso de estorno da baixa do documento financeiro) ou não(0) |
| `TIPO_ORIGEM` | enum('NOTA_FISCAL','CONHECIMENTO_TRANSPORTE','LANCAMENTO_OUTRA_NATUREZA','DOCUMENTO_FINANCEIRO','DOCUMENTO_FINANCEIRO_BAIXA') | YES |  | Tipo do documento de origem que gerou o recibo: 1-Nota Fiscal(NOTA_FISCAL), 2-Conhecimento de Transporte Eletrônico(CONHECIMENTO_TRANSPORTE), 3-Lançamentos de Outra Natureza(LANCAMENTO_OUTRA_NATUREZA), 4-Tipo do documento originado(DOCUMENTO_FINANCEIRO), 5-Documento financeiro baixa(DOCUMENTO_FINANCEIRO_BAIXA) |

## NOTA_FISCAL_DOCUMENTO_FINANCEIRO

Tabela utilizada para armazenar os acertos financeiros da nota fiscal exceto dinheiro

Linhas (estimativa): 12.234

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_NOTA_FISCAL_DOCUMENTO_FINANCEIRO` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_NOTA_FISCAL` | bigint | NO | MUL | Identificador da nota fiscal relacionada ao acerto financeiro, da tabela NOTA_FISCAL |
| `ID_DOCUMENTO_FINANCEIRO` | bigint | NO | MUL | Identificador do documento financeiro relacionado a nota fiscal, da tabela DOCUMENTO_FINANCEIRO |

**Chaves estrangeiras:**

- `ID_DOCUMENTO_FINANCEIRO` → `DOCUMENTO_FINANCEIRO.ID_DOCUMENTO_FINANCEIRO`
- `ID_NOTA_FISCAL` → `NOTA_FISCAL.ID_NOTA_FISCAL`
