# Fiscal — Notas Fiscais e Tributação

Schema extraído do banco `CLIENTE_100731`.

## NOTA_FISCAL

Tabela utilizada para armazenar as notas fiscais de entrada/saída

Linhas (estimativa): 12.177

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_NOTA_FISCAL` | bigint | NO | PRI | Identificador sequencial da nota fiscal |
| `ID_FILIAL` | smallint | NO | MUL | Identificador do estabelecimento de lançamento da nota fiscal, da tabela FILIAL |
| `ID_NATUREZA_OPERACAO_FILIAL` | int | YES | MUL | Identificador da natureza de operação da filial relacionada a nota fiscal, referência NATUREZA_OPERACAO_FILIAL |
| `ENTRADA_SAIDA` | varchar(1) | NO |  | Indentifica se a nota fiscal é de entrada ou saída, de acordo com a natureza de operação |
| `DATA_EMISSAO` | date | NO |  | Data de emissão da nota fiscal |
| `HORA_EMISSAO` | time | NO |  | Hora da emissão da nota fiscal |
| `DATA_ENTRADA_SAIDA` | date | NO |  | Data de entrada/saída |
| `HORA_ENTRADA_SAIDA` | time | NO |  | Hora de entrada/saída |
| `DATA_HORA_CADASTRO` | datetime | NO |  | Data e hora em que a nota fiscal foi criada |
| `ID_MODELO_DOCUMENTO` | int | NO | MUL | Identificador do modelo de documento/especie, referência VIASOFT.MODELO_DOCUMENTO. Coluna preenchida de acordo com a Natureza de Operação informada. Caso a Natureza de Operação seja de emissão própria então esta coluna não deve ser editada |
| `SERIE` | varchar(3) | NO |  | Coluna preenchida conforme a Natureza de Operação informada. Caso a Natureza de Operação seja de emissão própria então esta coluna não deve ser editada |
| `NUMERO_DOCUMENTO` | bigint | YES | MUL | Número da NF que está sendo incluída. Caso a Natureza de Operação seja de emissão própria então essa coluna deve ser preenchido automaticamente |
| `ID_SITUACAO_DOCUMENTO` | smallint | YES | MUL | Coluna para utilizar o código referente a situação do documento que está sendo incluído, referência VIASOFT.SITUACAO_DOCUMENTO |
| `ID_PESSOA` | int | NO | MUL | Identificador da pessoa, referência PESSOA |
| `ID_PESSOA_COMPLEMENTO` | int | NO | MUL | Identificador do complemento da pessoa, referência PESSOA_COMPLEMENTO |
| `ID_PESSOA_COMPLEMENTO_EMITENTE` | int | YES | MUL | Complemento do emitente da nota fiscal |
| `ID_PESSOA_ENDERECO_PRINCIPAL` | int | NO | MUL | Identificador do endereço principal da pessoa, referência PESSOA_ENDERECO |
| `ID_PESSOA_ENDERECO_ENTREGA` | int | YES | MUL | Identificador do endereço de entrega da pessoa, da tabela PESSOA_ENDERECO |
| `ID_PESSOA_VENDEDOR` | int | YES | MUL | Identificador da pessoa vendedor, a qual será a mesma do pedido, referênces PESSOA_VENDEDOR |
| `TIPO_FRETE` | tinyint | YES |  | Utilizada para informar qual o Frete da NF: 0 – Contratação do Frete por conta do Remetente (CIF), 1 – Contratação do Frete por conta do Destinatário (FOB), 2 – Contratação do Frete por conta de Terceiros, 3 – Transporte Próprio por conta do Remetente, 4 – Transporte Próprio por conta do Destinatário e 9 – Sem Ocorrência de Transporte |
| `VALOR_TOTAL_ITEM` | decimal(15,2) | NO |  | Valor total do itens da nota fiscal |
| `VALOR_TOTAL_FRETE` | decimal(15,2) | YES |  | Valor total do frete da nota fiscal |
| `VALOR_TOTAL_FRETE_GERENCIAL` | decimal(15,2) | YES |  | Valor total do custo do frete(FRETE_GERENCIAL), incorrido nas operações de compra(Entrada) |
| `VALOR_TOTAL_DESPESA_ACESSORIA` | decimal(15,2) | YES |  | Valor total das despesas acessórias da nota fiscal |
| `VALOR_TOTAL_DESCONTO` | decimal(15,2) | YES |  | Valor total de descontos dos itens da nota fiscal |
| `VALOR_TOTAL_SEGURO` | decimal(15,2) | YES |  | Valor total de seguro da nota fiscal |
| `VALOR_TOTAL_BASE_CALCULO_ICMS` | decimal(15,2) | YES |  | Valor total da base de cálculo de ICMS da nota fiscal |
| `VALOR_TOTAL_ICMS` | decimal(15,2) | YES |  | Valor total de ICMS dos itens da nota fiscal |
| `VALOR_TOTAL_BASE_CALCULO_ICMS_ST` | decimal(15,2) | YES |  | Valor de base de cálculo de ICMS ST |
| `VALOR_TOTAL_ICMS_ST` | decimal(15,2) | YES |  | Valor total de ICMS-ST dos itens da nota fiscal |
| `VALOR_TOTAL_IPI` | decimal(15,2) | YES |  | Valor total de IPI dos itens da nota fiscal |
| `VALOR_TOTAL_PIS` | decimal(15,2) | YES |  | Valor total de PIS dos itens da nota fiscal |
| `VALOR_TOTAL_COFINS` | decimal(15,2) | YES |  | Valor total de COFINS para o itens da nota fiscal |
| `VALOR_TOTAL_BASE_CALCULO_ISS` | decimal(15,2) | YES |  | Valor total da base de cálculo de ISS dos itens da nota fiscal |
| `VALOR_TOTAL_ISS` | decimal(15,2) | YES |  | Valor total de ISS dos itens da nota fiscal |
| `VALOR_TOTAL_ISS_RETIDO` | decimal(15,2) | YES |  | Valor total de ISS retido dos itens da nota fiscal |
| `VALOR_TOTAL_CONTABIL` | decimal(15,2) | YES |  | Valor total contábil dos itens da nota fiscal |
| `NUMERO_LOTE` | bigint | YES |  | Identificador do lote na nota fiscal eletrônica |
| `QUANTIDADE_TOTAL_NAO_REFERENCIADA` | decimal(15,4) | YES |  | Saldo total(quantidade) de todos os itens da nota fiscal ainda não referenciados na tabela NOTA_ITEM_REFERENCIA |
| `VERSAO_REGISTRO` | smallint | YES |  | Versão do registro, usado para controlar concorência |
| `TIPO_RATEIO_FRETE_GERENCIAL` | enum('QUANTIDADE','VALOR','PESO_LIQUIDO','PESO_BRUTO') | YES |  | Utilizada pra dizer se o tipo de rateio de frete gerencial da nota fiscal é por: 1-QUANTIDADE, 2-VALOR, 3-PESO_LIQUIDO ou 4-PESO_BRUTO |
| `TIPO_INCLUSAO` | enum('MANUAL','AUTOMATICA') | NO |  | Nota Fiscal incluída: Manual (Digitada), Automática (Importação de XML) |
| `TIPO_COMPLEMENTO` | enum('QUANTIDADE','VALOR','IMPOSTO','VALOR_FIXACAO') | YES |  | Tipo de complemento de documentos referênciados da nota fiscal |
| `ID_LANCAMENTO` | bigint | YES | MUL | Identificador do lançamento contábil gerado para a nota fiscal, da tabela LANCAMENTO |
| `INFORMACAO_ADICIONAL` | text | YES |  | Informações adicionais referente a nota fiscal como por exemplo dados de entrega |
| `INFORMACAO_ADICIONAL_AUTOMATICA` | text | YES |  | Campo auxiliar utilizado para armazenar a informação complementar da nota gerada automaticamente |
| `INFORMACAO_ADICIONAL_EDITAVEL` | text | YES |  | Campo auxiliar utilizado para armazenar a informação complementar da nota que o usuário pode editar |
| `VALOR_TOTAL_ICMS_PARTILHA_DESTINO` | decimal(15,2) | YES |  | Valor total calculado do ICMS Interestadual para UF de Destino |
| `VALOR_TOTAL_FCP` | decimal(15,2) | YES |  | Valor total do FCP dos itens da nota fiscal; |
| `VALOR_TOTAL_FCP_ST` | decimal(15,2) | YES |  | Valor total do Fundo de Combate à Pobreza por Substituição Tributária |
| `VALOR_TOTAL_ICMS_ST_RETIDO` | decimal(15,2) | YES |  | Valor total de ICMS ST retido anteriormente |
| `VALOR_TOTAL_ICMS_EFETIVO` | decimal(15,2) | YES |  | Valor total de ICMS efetivo |
| `VALOR_TOTAL_FCP_ST_RETIDO` | decimal(15,2) | YES |  | Valor total de ICMS ST retido anteriormente por substituição tributária |
| `ID_OBSERVACAO_COMPLEMENTAR` | int | YES | MUL | Identificador da observação complementar de interesse do fisco, referência OBSERVACAO_COMPLEMENTAR |
| `ID_INFORMACAO_COMPLEMENTAR` | int | YES | MUL | Identificador da informação complementar de interesse do fisco, referência INFORMACAO_COMPLEMENTAR |
| `ID_PESSOA_TRANSPORTADORA` | int | YES | MUL | Identifica a pessoa transportadora que fará o transporte dos itens da nota fiscal, referência PESSOA |
| `CODIGO_ANTT` | varchar(20) | YES |  | Identifica o código ANTT(Agência Nacional de Transportes Terrestres) do veículo que irá transportar os itens da nota |
| `PLACA_VEICULO` | varchar(7) | YES |  | Número da placa do veículo que irá fazer a transporte |
| `ID_UF_VEICULO` | smallint | YES | MUL | Identificador da UF da Placa do veículo que irá transporta a mercadoria, referência VIASOFT.UF |
| `QUANTIDADE_VOLUME` | int | YES |  | Quantidade de volumes que serão transportados Ex. 5 (serão 5 volumes que serão transportados) |
| `ESPECIE_VOLUME` | varchar(60) | YES |  | Espécie dos volumes que serão transportados Ex. Caixa (serão transportados 5 caixas) |
| `MARCA_VOLUME` | varchar(60) | YES |  | Marca  dos volumes que serão transportados Ex. Elgin (serão transportadas 5 caixas com maquinas da elgin) |
| `NUMERACAO_VOLUME` | varchar(60) | YES |  | Numeração dos volumes que serão transportados Ex. 12,13,14,15,16 (são os números fixados nas 5 caixas) |
| `PESO_LIQUIDO_VOLUME` | decimal(12,3) | YES |  | Peso líquidos dos volumes que serão transportados |
| `PESO_BRUTO_VOLUME` | decimal(12,3) | YES |  | Peso bruto dos volumes que serão transportados |
| `VALOR_TOTAL_FINANCEIRO` | decimal(15,2) | NO |  | Valor total financeiro da nota fiscal, se existir desconto na duplicata o valor total financeiro deve ser descontado, da mesma forma que se existir Impostos dedutivos o valor total financeiro também deve ser diminuído, um exemplo de imposto dedutivo financeiro é o Funrural |
| `VALOR_TOTAL_ROYALTIES` | decimal(15,2) | YES |  | Valor total de royalties que deverá ser pago a detentora da técnologia de transgênicos |
| `VALOR_TOTAL_FIXAR` | decimal(15,2) | YES |  | Valor total da(s) nota(s) de origem (a Fixar), esse valor deve ser proporcional a quantidade fixada. Na DANFE esse valor é replicado para o campo de DESCONTO, pois como já foram pagos tributos esse valor deve ser descontado do total da notas. Total dos Produtos - Valor Nf’s Anteriores (Desconto) = Valor Total Nota |
| `VALOR_TOTAL_FUNRURAL_RAT` | decimal(15,2) | YES |  | Valor do FUNRURAL RAT para nota fiscal |
| `VALOR_TOTAL_FUNRURAL_SENAR` | decimal(15,2) | YES |  | Valor do FUNRURAL SENAR para nota fiscal |
| `VALOR_TOTAL_FUNRURAL_CP` | decimal(15,2) | YES |  | Valor do FUNRURAL CONTRIBUICAO PREVIDENCIARIA para a nota fiscal |
| `CODIGO_TIPO_ASSINANTE` | enum('COMERCIAL_INDUSTRIAL','PODER_PUBLICO','RESIDENCIAL_PESSOA_FISICA','PUBLICO','SEMI_PUBLICO','OUTROS') | YES |  | Código do Tipo de Assinante: 1 - Comercial / Industrial, 2 - Poder Público, 3 - Residencial / Pessoa Física, 4 - Público, 5 - Semi Público, 6 - Outros |
| `VALOR_TOTAL_FORNECIDO` | decimal(15,2) | YES |  | Valor total do serviço recebido ou seja, o total do produtos , mais impostos e despesas |
| `CLASSE_CONSUMO_ENERGIA` | enum('COMERCIAL','CONSUMO_PROPRIO','ILUMINACAO_PUBLICA','INDUSTRIAL','PODER_PUBLICO','RESIDENCIAL','RURAL','SERVICO_PUBLICO') | YES |  | Classes de consumo da Energia: 01 - Comercial, 02 - Consumo Próprio, 03 - Iluminação Pública, 04 - Industrial, 05 - Poder Público, 06 - Residencial, 07 - Rural, 08 - Serviço Público |
| `CODIGO_TIPO_LIGACAO` | enum('MONOFASICO','BIFASICO','TRIFASICO') | YES |  | Código Tipo de Ligação: 1 - Monofásico, 2 - Bifásico, 3 - Trifásico |
| `CODIGO_GRUPO_TENSAO` | enum('01_A1','02_A2','03_A3','04_A3A','05_A4','06_AS','07_B1','08_B1','09_B2','10_B2','11_B2','12_B3','13_B4A','14_B4B') | YES |  | 01: A1 - Alta Tensão (230kV ou mais); 02: A2 - Alta Tensão (88 a 138kV); 03: A3 - Alta Tensão (69kV); 04: A3a - Alta Tensão (30kV a 44kV); 05: A4 - Alta Tensão (2,3kV a 25kV); 06: AS - Alta Tensão Subterrâneo 06; 07: B1 - Residencial 07; 08: B1 - Residencial Baixa Renda 08; 09: B2 - Rural 09; 10: B2 - Cooperativa de Eletrificação Rural; 11: B2 - Serviço Público de Irrigação; 12: B3 - Demais Classes; 13: B4a - Iluminação Pública - rede de distribuição; 14: B4b - Iluminação Pública - bulbo de lâmpada |
| `INDICADOR_DESTINATARIO_ACESSANTE` | enum('CONTRIBUINTE_ICMS','CIICCI','NAO_CONTRIBUINTE') | YES |  | 1 – Contribuinte do ICMS; 2 – Contribuinte Isento de Inscrição no Cadastro de Contribuintes do ICMS; 3 – Não Contribuinte |
| `ID_CIDADE_DESTINATARIO_SERVICO` | int | YES | MUL | Identificador da cidade onde contém o código IBGE do municipio que recebeu o serviço de energia, referência VIASOFT.CIDADE |
| `INDICADOR_DOCUMENTO` | enum('0','1','2') | YES |  | Indicador de Documento sendo eles: 0 - Declaração de Exportação, 1 -  Declaração Simplificada de Exportação, 2 - Declaração Única de Exportação |
| `NUMERO_DECLARACAO_EXPORTACAO` | varchar(14) | YES |  | Número da declaração de exportação |
| `DATA_DECLARACAO_EXPORTACAO` | date | YES |  | Data da declaração de exportação |
| `NATUREZA_EXPORTACAO` | enum('0','1') | YES |  | Natureza da Exportação sendo elas: 0 - Exportação Direta, 1 - Exportação Indireta |
| `NUMERO_REGISTRO_EXPORTACAO` | varchar(12) | YES |  | Número do registro de exportação |
| `DATA_REGISTRO_EXPORTACAO` | date | YES |  | Data do registro de exportação |
| `DATA_AVERBACAO_DECLARACAO_EXPORTACAO` | date | YES |  | Data de Averbação da Declaração de Exportação |
| `ID_TIPO_CONHECIMENTO_FRETE` | smallint | YES | MUL | Identificador do tipo de conhecimento de frete, referência VIASOFT.TIPO_CONHECIMENTO_FRETE |
| `ID_PAIS_EXPORTACAO` | smallint | YES | MUL | Identificador do pais onde foi exportado, referência VIASOFT.PAIS |
| `DOCUMENTO_IMPORTACAO` | enum('0','1') | YES |  | Documento de importação sendo eles: 0 – Declaração de Importação; 1 – Declaração Simplificada de Importação |
| `NUMERO_DOCUMENTO_IMPORTACAO` | varchar(12) | YES |  | Número do documento de importação |
| `VALOR_PAGO_PIS_IMPORTACAO` | decimal(15,2) | YES |  | Valor do PIS pago na importação |
| `VALOR_PAGO_COFINS_IMPORTACAO` | decimal(15,2) | YES |  | Valor do COFINS pago na importação |
| `NUMERO_ATO_CONCESSIONARIO_DRAWBACK` | varchar(20) | YES |  | Número do ato Drawback |
| `ID_PEDIDO` | bigint | YES | MUL | Identificador do pedido de venda futura, exclusivo para esse fim, já que o restante dos pedidos de venda segue o fluxo de solicitação de entrega, referência PEDIDO |
| `ID_UF_EMBARQUE` | smallint | YES | MUL | Identificador da uf onde a mercadoria foi embarcada, referência VIASOFT.UF |
| `LOCAL_EXPORTACAO` | varchar(30) | YES |  | Local de exportação da mercadoria |
| `LOCAL_DESPACHO` | varchar(30) | YES |  | Local de despacho da mercadoria |
| `VALOR_TOTAL_DESCONTO_ITEM` | decimal(15,2) | YES |  | Valor total de desconto sobre o item |
| `VALOR_TOTAL_FCP_DIFERIDO` | decimal(15,2) | YES |  | Valor do FCP diferido, que se obtêm pela fórmula VALOR_BASE_CALCULO_FCP_DIFERIDO_ICMS * PERCENTUAL_FCP_DIFERIDO_ICMS |
| `VALOR_TOTAL_FCP_DIFERIDO_EFETIVO` | decimal(15,2) | YES |  | Valor do FCP diferido efetivo, que se obtêm pela fórmula VALOR_FCP_DIFERIDO * VALOR_FCP |
| `ID_RECIBO` | int | YES | MUL | Identificador do recibo gerado para a nota de origem, referência RECIBO |
| `MENSAGEM_VALIDACAO_XML` | text | YES |  | Coluna utilizada para guardar a mensagem retornada na validação do xml da nota fiscal |
| `VALOR_TOTAL_ICMS_DESONERADO` | decimal(15,2) | YES |  | Valor total do icms desonerado da nota fiscal |
| `ID_CONTROLE_SAFRA` | int | YES | MUL | Identificador da safra do pedido, referência CONTROLE_SAFRA |
| `ID_NOTA_FISCAL_IBPT` | int | YES | MUL | Identificador dos totais do IBPT da nota fiscal |
| `VALOR_TOTAL_DEPOSITO_FUNDO_REFORMA` | decimal(15,2) | YES |  | Valor total do imposto fundo de reforma. |
| `INFORMACAO_ADICIONAL_XML` | text | YES |  | Informação adicional oriunda de importação XML |
| `ID_MOEDA_DIARIA` | bigint | YES | MUL | Vincula a cotação diária de determinada moeda à nota fiscal |
| `VALOR_TOTAL_ITEM_INDEXADO` | decimal(15,2) | YES |  | Valor total das despesas acessórias da nota fiscal indexado à moeda específica |
| `VALOR_TOTAL_CONTABIL_INDEXADO` | decimal(15,2) | YES |  | Valor total contábil dos itens da nota fiscal indexado à moeda específica |
| `ID_NOTA_FISCAL_MOEDA_INDEXADORA` | bigint | YES | MUL | Identificador do snapshot da cotação da moeda indexadora utilizada |
| `VALOR_TOTAL_IBS` | decimal(15,2) | YES |  | Valor total referente ao IBS |
| `VALOR_TOTAL_CBS` | decimal(15,2) | YES |  | Valor total referente ao CBS |
| `VALOR_TOTAL_BASE_CALCULO_IBS_CBS` | decimal(15,2) | YES |  | Valor total da base de cálculo de IBS/CBS (Reforma Tributária 2026) |
| `EH_CUPOM_TEF` | bit(1) | NO |  | Indica se a origem é para cupom tef |
| `ID_TIPO_CREDITO_DEBITO_REFORMA` | int | YES | MUL | Identificador do tipo de crédito/débito de reforma |

**Chaves estrangeiras:**

- `ID_CIDADE_DESTINATARIO_SERVICO` → `CIDADE.ID_CIDADE`
- `ID_CONTROLE_SAFRA` → `CONTROLE_SAFRA.ID_CONTROLE_SAFRA`
- `ID_FILIAL` → `FILIAL.ID_FILIAL`
- `ID_NOTA_FISCAL_IBPT` → `NOTA_FISCAL_IBPT.ID_NOTA_FISCAL_IBPT`
- `ID_INFORMACAO_COMPLEMENTAR` → `INFORMACAO_COMPLEMENTAR.ID_INFORMACAO_COMPLEMENTAR`
- `ID_LANCAMENTO` → `LANCAMENTO.ID_LANCAMENTO`
- `ID_MOEDA_DIARIA` → `MOEDA_DIARIA.ID_MOEDA_DIARIA`
- `ID_NOTA_FISCAL_MOEDA_INDEXADORA` → `NOTA_FISCAL_MOEDA_INDEXADORA.ID_NOTA_FISCAL_MOEDA_INDEXADORA`
- `ID_MODELO_DOCUMENTO` → `MODELO_DOCUMENTO.ID_MODELO_DOCUMENTO`
- `ID_NATUREZA_OPERACAO_FILIAL` → `NATUREZA_OPERACAO_FILIAL.ID_NATUREZA_OPERACAO_FILIAL`
- `ID_RECIBO` → `RECIBO.ID_RECIBO`
- `ID_OBSERVACAO_COMPLEMENTAR` → `OBSERVACAO_COMPLEMENTAR.ID_OBSERVACAO_COMPLEMENTAR`
- `ID_PAIS_EXPORTACAO` → `PAIS.ID_PAIS`
- `ID_PEDIDO` → `PEDIDO.ID_PEDIDO`
- `ID_PESSOA` → `PESSOA.ID_PESSOA`
- `ID_PESSOA_COMPLEMENTO` → `PESSOA_COMPLEMENTO.ID_PESSOA_COMPLEMENTO`
- `ID_PESSOA_COMPLEMENTO_EMITENTE` → `PESSOA_COMPLEMENTO.ID_PESSOA_COMPLEMENTO`
- `ID_PESSOA_ENDERECO_PRINCIPAL` → `PESSOA_ENDERECO.ID_PESSOA_ENDERECO`
- `ID_PESSOA_ENDERECO_ENTREGA` → `PESSOA_ENDERECO.ID_PESSOA_ENDERECO`
- `ID_PESSOA_VENDEDOR` → `PESSOA_VENDEDOR.ID_PESSOA_VENDEDOR`
- `ID_SITUACAO_DOCUMENTO` → `SITUACAO_DOCUMENTO.ID_SITUACAO_DOCUMENTO`
- `ID_TIPO_CONHECIMENTO_FRETE` → `TIPO_CONHECIMENTO_FRETE.ID_TIPO_CONHECIMENTO_FRETE`
- `ID_TIPO_CREDITO_DEBITO_REFORMA` → `TIPO_CREDITO_DEBITO_REFORMA.ID_TIPO_CREDITO_DEBITO_REFORMA`
- `ID_UF_EMBARQUE` → `UF.ID_UF`
- `ID_PESSOA_TRANSPORTADORA` → `PESSOA.ID_PESSOA`
- `ID_UF_VEICULO` → `UF.ID_UF`

## NOTA_FISCAL_ITEM

Tabela utilizada para armazenar os itens da nota fiscal

Linhas (estimativa): 16.405

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_NOTA_FISCAL_ITEM` | bigint | NO | PRI | Identificador sequencial do registro do item da nota fiscal |
| `ID_NOTA_FISCAL` | bigint | NO | MUL | Identificador da nota fiscal, da tabela NOTA_FISCAL |
| `ID_ITEM_FILIAL` | int | YES | MUL | Identificador do item da filial da nota fiscal, referência ITEM_FILIAL |
| `SEQUENCIA_ITEM` | smallint | NO |  | Sequencia do item na nota fiscal |
| `ID_OPERACAO_FISCAL` | smallint | NO | MUL | Identificador da operação fiscal, da tabela OPERACAO_FISCAL |
| `QUANTIDADE_COMERCIAL` | decimal(15,4) | NO |  | Quantidade comercial do item |
| `VALOR_UNITARIO_COMERCIAL` | decimal(21,10) | NO |  | Valor unitário comercial do item |
| `QUANTIDADE_TRIBUTAVEL` | decimal(15,4) | NO |  | Quantidade tributável do item |
| `VALOR_UNITARIO_TRIBUTAVEL` | decimal(21,10) | NO |  | Valor unitário tributável do item |
| `VALOR_ITEM` | decimal(15,2) | NO |  | Valor total do item na nota fiscal |
| `VALOR_FRETE` | decimal(15,2) | YES |  | Valor do frete do item  |
| `VALOR_FRETE_GERENCIAL` | decimal(15,2) | YES |  | Valor de custo de frete (FRETE_GERENCIAL) incorrido na operação de Compra (Entrada) |
| `VALOR_DESPESA_ACESSORIA` | decimal(15,2) | YES |  | Valor das despesas acessórias do item |
| `VALOR_DESCONTO` | decimal(21,10) | YES |  | Valor do desconto para o item da nota fiscal |
| `VALOR_SEGURO` | decimal(15,2) | YES |  | Valor do seguro para o item |
| `VALOR_CONTABIL` | decimal(15,2) | YES |  | Valor do contábil do item, o qual é obtido através do cálculo “Valor Produto + Frete + Despesas Acessórias – Descontos + Seguro + ICMS ST + IPI” |
| `VALOR_CUSTO_UNITARIO` | decimal(20,8) | YES |  | Custo unitário do item da nota fiscal calculado na operação de entrada(custo da compra) e saída(CMV) |
| `VALOR_UNITARIO_ORIGEM_DIFERENCA` | decimal(21,10) | YES |  | Utilizado para solucionar problemas no cálculo de arredondamento dos valores/impostos do item com o sefaz |
| `FORMULA_CUSTO_UNITARIO_JSON` | json | YES |  | Fórmula que foi utilizada para calcular o custo unitário do item no momento da gravação da nota |
| `IMPOSTO_MANUAL` | bit(1) | NO |  | Identifica se o imposto do item da nota foi alterado de forma manual(1) ou não(0) |
| `QUANTIDADE_TOTAL_NAO_REFERENCIADA` | decimal(15,4) | YES |  | Quantidade saldo do item da nota fiscal que ainda não foi referenciado |
| `VERSAO_REGISTRO` | smallint | YES |  | Versão do registro, usado para controlar concorência |
| `ID_LOCAL_ESTOQUE` | int | YES | MUL | Identificador do local de estoque dos itens da nota fiscal(entrada ou sída), referência LOCAL_ESTOQUE |
| `ID_EMBALAGEM` | int | YES | MUL | Identificador da embalagem, da tabela EMBALAGEM |
| `ID_ITEM_CODIGO_BARRAS` | int | YES | MUL | Identificador do código de barras do item utilizado na nota fiscal, da tabela ITEM_CODIGO_BARRAS |
| `ID_CENTRO_RESULTADO_DETALHE` | int | YES | MUL | Identificador do detalhamento do centro de resultado para o item da nota fiscal, da tabela CENTRO_RESULTADO_DETALHE |
| `ID_REAG_RECEITUARIO_PADRAO` | int | YES | MUL | Identificador do receituario padrão, referéncia VIASOFT.REAG_RECEITUARIO_PADRAO |
| `ID_REAG_TIPO_APLICACAO` | int | YES | MUL | Identificador do tipo de aplicação do agrotóxico, referéncia VIASOFT.REAG_TIPO_APLICACAO |
| `ID_EMBALAGEM_AGROTOXICO` | int | YES | MUL | Identificador da embalagem do item da nota fiscal, referência EMBALAGEM |
| `ID_TABELA_PRECO` | int | YES | MUL | Identificador da tabela de preço utilizada para um determinado item da nota fiscal, referência TABELA_PRECO |
| `VALOR_CUSTO_PRESENTE` | decimal(15,2) | YES |  | Custo presente praticado, essa informação sempre será calculada utilizando o Custo Presente do Item, a Data Custo Presente e se existe percentual de Acréscimo e Desconto, este valor é o mesmo do item do pedido |
| `ID_RATEIO` | int | YES | MUL | Identificador do rateio para o item da nota fiscal, referência RATEIO |
| `QUANTIDADE_FIXACAO` | decimal(15,4) | YES |  |  |
| `PERCENTUAL_MARGEM_RENTABILIDADE` | decimal(15,2) | YES |  | Percentual margem rentabilidade calculado na inclusão do pedido, este percentual é o mesmo do item do pedido |
| `VALOR_COTACAO` | decimal(15,2) | YES |  | Valor da cotação, utilizado para determinar qual o valor que foi utilizado, já que pode-se alterar o valor cotado de fixação |
| `SALDO_BAIXAR` | decimal(15,2) | YES |  | Saldo da nota fiscal de origem, ou seja, a cada movimentação será atualizada o saldo da nota de origem, e também e utilizada para a movimentação PEPS |
| `ID_CLASSIFICACAO_ITEM` | smallint | YES | MUL | Identificador da classificação do item energia, serviço de comunicação e telecomunicação, referência VIASOFT.CLASSIFICACAO_ITEM |
| `ID_REAG_RECEITUARIO_AGRONOMICO` | bigint | YES | MUL | Identificador do receituário agronômico para o item da nota, itens diferentes podem compartilhar do mesmo receituário agronômico, referência REAG_RECEITUARIO_AGRONOMICO |
| `ID_PEDIDO_ITEM` | bigint | YES | MUL | Utilizado para Devoluções parciais de Simples Remessa e Venda Futura geradas através de pedido de venda futura, referência PEDIDO_ITEM |
| `INFORMACAO_ADICIONAL` | varchar(500) | YES |  | Informação adicional da nota por item, basicamente essa informação será carregada da informação adicional dentro do item filial, é caso o usuário altera essa informação quando estiver fazendo o faturamento do pedido de venda deve se salvar esse informação aqui é não deve alterar lá no campo adicional |
| `ID_ROMANEIO` | bigint | YES | MUL | Identificador do romaneio, sendo que somente será gerado uma nota a partir do romaneio e cada romaneio gera um item na nota, ROMANEIO |
| `ID_PESAGEM` | bigint | YES |  | id da pesagem |
| `ID_MOTIVO_RESTITUICAO_COMPLEMENTACAO_ICMS_ST` | smallint | YES | MUL | Identificador do motivo de restituição e complementação para o ressarcimento do ICMS ST, referência VIASOFT.MOTIVO_RESTITUICAO_COMPLEMENTACAO_ICMS_ST |
| `TEM_ORIGEM_LANCAMENTO_OUTRA_NATUREZA` | bit(1) | NO |  | Identifica se o item tem origem em outras movimentações |
| `ID_REGISTRO_COLHEITA_NOTA_FISCAL_ITEM` | bigint | YES |  | Identificador do registro de colheita vinculado a nota fiscal |
| `VALOR_UNITARIO_COMERCIAL_INDEXADO` | decimal(21,10) | YES |  | Valor comercial do item indexado à moeda específica |
| `VALOR_CONTABIL_INDEXADO` | decimal(15,2) | YES |  | Valor do contábil do item, o qual é obtido através do cálculo "Valor Produto indexado + Frete + Despesas Acessórias – Descontos + Seguro + ICMS ST + IPI" |
| `VALOR_ITEM_INDEXADO` | decimal(15,2) | YES |  | Valor total do item (total bruto) indexado à moeda específica |
| `VALOR_UNITARIO_TRIBUTAVEL_INDEXADO` | decimal(21,10) | YES |  | Valor unitário tributável do item indexado à moeda específica |
| `VALOR_DESCONTO_INDEXADO` | decimal(21,10) | YES |  | Valor do desconto para o item da nota fiscal indexado à moeda específica |
| `EH_IMPORTACAO_XML` | bit(1) | YES |  | Indica se o item foi importado do XML |
| `VALOR_CUSTO_ADICIONAL` | decimal(15,2) | YES |  | Valor de custos adicionais do item da nota fiscal. Não compõe os totais financeiros da NFe e é utilizado apenas no cálculo do custo unitário via fórmula. |

**Chaves estrangeiras:**

- `ID_CENTRO_RESULTADO_DETALHE` → `CENTRO_RESULTADO_DETALHE.ID_CENTRO_RESULTADO_DETALHE`
- `ID_CLASSIFICACAO_ITEM` → `CLASSIFICACAO_ITEM.ID_CLASSIFICACAO_ITEM`
- `ID_EMBALAGEM` → `EMBALAGEM.ID_EMBALAGEM`
- `ID_EMBALAGEM_AGROTOXICO` → `EMBALAGEM.ID_EMBALAGEM`
- `ID_ITEM_CODIGO_BARRAS` → `ITEM_CODIGO_BARRAS.ID_ITEM_CODIGO_BARRAS`
- `ID_ITEM_FILIAL` → `ITEM_FILIAL.ID_ITEM_FILIAL`
- `ID_LOCAL_ESTOQUE` → `LOCAL_ESTOQUE.ID_LOCAL_ESTOQUE`
- `ID_MOTIVO_RESTITUICAO_COMPLEMENTACAO_ICMS_ST` → `MOTIVO_RESTITUICAO_COMPLEMENTACAO_ICMS_ST.ID_MOTIVO_RESTITUICAO_COMPLEMENTACAO_ICMS_ST`
- `ID_NOTA_FISCAL` → `NOTA_FISCAL.ID_NOTA_FISCAL`
- `ID_OPERACAO_FISCAL` → `OPERACAO_FISCAL.ID_OPERACAO_FISCAL`
- `ID_PEDIDO_ITEM` → `PEDIDO_ITEM.ID_PEDIDO_ITEM`
- `ID_RATEIO` → `RATEIO.ID_RATEIO`
- `ID_REAG_RECEITUARIO_PADRAO` → `REAG_RECEITUARIO_PADRAO.ID_REAG_RECEITUARIO_PADRAO`
- `ID_REAG_TIPO_APLICACAO` → `REAG_TIPO_APLICACAO.ID_REAG_TIPO_APLICACAO`
- `ID_REAG_RECEITUARIO_AGRONOMICO` → `REAG_RECEITUARIO_AGRONOMICO.ID_REAG_RECEITUARIO_AGRONOMICO`
- `ID_ROMANEIO` → `ROMANEIO.ID_ROMANEIO`
- `ID_TABELA_PRECO` → `TABELA_PRECO.ID_TABELA_PRECO`

## NOTA_FISCAL_ITEM_IMPOSTO

Tabela utilizada para armazenar os impostos dos itens da nota fiscal

Linhas (estimativa): 7.194

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_NOTA_FISCAL_ITEM_IMPOSTO` | bigint | NO | PRI | Identificador   sequencial do imposto da nota fiscal |
| `ID_NOTA_FISCAL_ITEM` | bigint | NO | UNI | Identificador do item da nota fiscal, tabela NOTA_FISCAL_ITEM |
| `ID_ORIGEM_MERCADORIA` | tinyint | YES | MUL | Identificador da origem da mercadoria, referência VIASOFT.ORIGEM_MERCADORIA |
| `ID_CST_ICMS` | smallint | YES | MUL | Identificador do CST de ICMS, referência VIASOFT.CST_ICMS |
| `VALOR_BASE_CALCULO_ICMS` | decimal(17,4) | YES |  | Valor da base de cálculo de ICMS do item da nota |
| `ALIQUOTA_ICMS` | decimal(5,2) | YES |  |  |
| `VALOR_ICMS` | decimal(17,4) | YES |  | Valor do ICMS para o item da nota |
| `REDUCAO_BASE_CALCULO_ICMS` | decimal(7,4) | YES |  | Pencentual da redução de da base de cálculo de ICMS |
| `ALIQUOTA_ICMS_INTERNA_DESTINO` | decimal(5,2) | YES |  | Aliquota de ICMS interna (utilizado para o cálculo do DIFAL) |
| `VALOR_REDUCAO_BASE_CALCULO` | decimal(17,4) | YES |  | Valor redução base de cálculo de ICMS |
| `VALOR_ISENTA_NAO_TRIBUTADA` | decimal(17,4) | YES |  | Valor de Isentas ou Não Tributadas, dependendo do CST/CSOSN que será utilizado esse campo terá ou não informação |
| `VALOR_OUTRAS` | decimal(17,4) | YES |  | Valor de Outras, dependendo do CST/CSOSN que será utilizado esse campo terá ou não informação |
| `ID_MODALIDADE_ICMS_ST` | smallint | YES | MUL | Identifica o tipo de cálculo que deverá ser realizada para uma modalidade ou outra, da tabela VIASOFT.MODALIDADE_ICMS_ST |
| `VALOR_BASE_CALCULO_ICMS_ST` | decimal(15,2) | YES |  | Valor de base de cálculo de ICMS ST |
| `ALIQUOTA_ICMS_ST` | decimal(5,2) | YES |  |  |
| `VALOR_ICMS_ST` | decimal(15,2) | YES |  | Valor de ICMS-ST do item da nota |
| `DIFERENCIAL_ICMS` | decimal(5,2) | YES |  |  |
| `VALOR_DIFERENCIAL_ICMS` | decimal(15,2) | YES |  | Valor do diferencial de alíquota para o item da nota |
| `ALIQUOTA_ICMS_DIFERIDO` | decimal(7,4) | YES |  | Alíquota de ICMS diferido, mesmo da coluna DIFERIMENTO da tabela TRIBUTACAO_DETALHE_ICMS |
| `VALOR_ICMS_DIFERIDO` | decimal(15,2) | YES |  | Valor ICMS diferido para o item da nota |
| `VALOR_ICMS_DEVIDO` | decimal(15,2) | YES |  | Valor ICMS devido para o item da nota |
| `MVA` | decimal(5,2) | YES |  | Margem de valor agregado, utilizado para o cálculo do ICMS ST, origem na tabela TRIBUTACAO_DETALHE_ICMS |
| `ALIQUOTA_FCP` | decimal(5,2) | YES |  |  |
| `VALOR_FCP` | decimal(15,2) | YES |  | Valor do fundo de combate a pobreza para o item da nota |
| `VALOR_FCP_ST` | decimal(15,2) | YES |  | Valor do Fundo de Combate à Pobreza por Substituição Tributária para o item da nota |
| `PERCENTUAL_FCP_ST` | decimal(5,2) | YES |  | Percentual do Fundo de Combate à Pobreza por Substituição Tributária para o item da nota |
| `TRIBUTACAO_ICMS_JSON` | json | YES |  | Utilizada para armazenar o JSON da tributação de ICMS |
| `ID_CST_PIS_COFINS` | smallint | YES | MUL | Identificador do CST de PIS/COFINS, referência VIASOFT.CST_PIS_COFINS |
| `VALOR_BASE_CALCULO_PIS_COFINS` | decimal(15,2) | YES |  | Valor da base de cálculo de PIS/COFINS |
| `ALIQUOTA_PIS` | decimal(7,4) | YES |  | Percentual alíquota de PIS do item da nota |
| `ALIQUOTA_COFINS` | decimal(7,4) | YES |  | Percentual alíquota de COFINS do item da nota |
| `BASE_QUANTIDADE` | decimal(16,4) | YES |  | Valor da base de cálculo em quantidade (conforme Unidade de medida determinada em lei) do PIS e do COFINS para o item da nota |
| `VALOR_ALIQUOTA_PIS` | decimal(15,4) | YES |  | Valor alíquota de PIS para o item da nota |
| `VALOR_ALIQUOTA_COFINS` | decimal(15,4) | YES |  | Valor alíquota de COFINS para o item da nota |
| `VALOR_PIS` | decimal(15,2) | YES |  | Valor de PIS para o item da nota |
| `VALOR_COFINS` | decimal(15,2) | YES |  | Valor de COFINS para o item da nota |
| `ID_NATUREZA_ISENCAO` | smallint | YES | MUL | Identificador da natureza de isenção, referência VIASOFT.NATUREZA_ISENCAO |
| `TRIBUTACAO_PIS_COFINS_JSON` | json | YES |  | Utilizada para armazenar o JSON da tributação de PIS e CONFINS |
| `ID_CST_IPI` | smallint | YES | MUL | Identificador do CST de IPI, referência VIASOFT.CST_IPI |
| `VALOR_BASE_CALCULO_IPI` | decimal(15,2) | YES |  | Valor da base de cálculo de IPI para o item da nota |
| `ALIQUOTA_IPI` | decimal(5,2) | YES |  | Alíquota de IPI para o item da nota |
| `VALOR_IPI` | decimal(15,2) | YES |  | Valor de IPI do item da nota |
| `ID_ENQUADRAMENTO_IPI` | smallint | YES | MUL | Identificador do enquadramento de IPI, referência VIASOFT.ENQUADRAMENTO_IPI |
| `TRIBUTACAO_IPI_JSON` | json | YES |  | Utilizada para armazenar o JSON da tributação de IPI |
| `VALOR_BASE_CALCULO_ISS` | decimal(15,2) | YES |  | Valor da base de cálculo de ISS para o item da nota |
| `ALIQUOTA_ISS` | decimal(7,4) | YES |  | Alíquota de ISS do item da nota |
| `VALOR_ISS` | decimal(15,2) | YES |  | Valor de ISS do item da nota |
| `ISS_RETIDO` | bit(1) | YES |  | ISS retino: 1-Sim - Irá deduzir o valor do ISS do total da Nota, 0-Não - Vai tributar o imposto sem deduzir do total da nota |
| `TRIBUTACAO_ISS_JSON` | json | YES |  | Utilizada para armazenar o JSON da tributação de ISS |
| `ID_CONFIGURACAO_TIPO_CREDITO_PIS_COFINS` | int | YES | MUL | Identificador do tipo de crédito, referência CONFIGURACAO_TIPO_CREDITO_PIS_COFINS |
| `ALIQUOTA_INTERESTADUAL` | decimal(15,2) | YES |  | Alíquota referente a operação interestadual conforme tabela de partilha |
| `VALOR_ICMS_INTERESTADUAL` | decimal(15,2) | YES |  | Valor do ICMS Interestadual. (Base de Cálculo * Alíquota Interestadual / 100) |
| `VALOR_ICMS_PARTILHA_DESTINO` | decimal(15,2) | YES |  | Valor da Partilha do ICMS para a UF de Destino. (Valor ICMS – Valor ICMS Interestadual) |
| `ID_INFORMACAO_ADICIONAL_APURACAO` | int | YES | MUL | Identificador da informação adicional da apuração no momento da gravação do imposto(caso a configuração de tributação do icms para o item seja alterada), referência VIASOFT.INFORMACAO_ADICIONAL_APURACAO |
| `BASE_CALCULO_ICMS_ST_RETIDO` | decimal(15,2) | YES |  | Percentual de base de cálculo de ICMS ST retido anteriormente, utilizado no cálculo do valor de ICMS-ST Retido Anteriormente |
| `ALIQUOTA_ICMS_ST_RETIDO` | decimal(5,2) | YES |  | Alíquota de ICMS ST retido anteriormente, utilizado no cálculo do valor do ICMS-ST Retido Anteriormente |
| `VALOR_ICMS_ST_RETIDO` | decimal(15,2) | YES |  | Valor de ICMS ST retido anteriormente |
| `BASE_CALCULO_ICMS_EFETIVO` | decimal(15,2) | YES |  | Valor da base de cálculo de ICMS ST efetivo, utilizado no cálculo do valor de ICMS Efetivo |
| `ALIQUOTA_ICMS_EFETIVO` | decimal(5,2) | YES |  | Alíquota de ICMS efetivo, utilizado no cálculo do valor do ICMS Efetivo |
| `VALOR_ICMS_EFETIVO` | decimal(15,2) | YES |  | Valor de ICMS efetivo |
| `BASE_CALCULO_FCP_ST_RETIDO` | decimal(15,2) | YES |  | Percentual de base de cálculo de FCP(Fundo de combate a pobreza) retido anteriormente por substituição tributária, utilizado no cálculo do valor de FCP Retido Anteriormente por ST |
| `ALIQUOTA_FCP_ST_RETIDO` | decimal(5,2) | YES |  | Alíquota de ICMS ST retido anteriormente por substituição tributária, utilizado no cálculo do valor do FCP Retido Anteriormente por ST |
| `VALOR_FCP_ST_RETIDO` | decimal(15,2) | YES |  | Valor de ICMS ST retido anteriormente por substituição tributária |
| `IMPOSTO_MANUAL_ICMS` | bit(1) | NO |  | Identifica se a tributação do ICMS foi aplicada manualmente(1) ou não(0) |
| `IMPOSTO_MANUAL_IPI` | bit(1) | NO |  | Identifica se a tributação do IPI foi aplicada manualmente(1) ou não(0) |
| `IMPOSTO_MANUAL_PIS_COFINS` | bit(1) | NO |  | Identifica se a tributação do PIS e COFINS foi aplicada manualmente(1) ou não(0) |
| `IMPOSTO_MANUAL_ISS` | bit(1) | NO |  | Identifica se a tributação do ISS foi aplicada manualmente(1) ou não(0) |
| `IMPOSTO_MANUAL_SENAR` | bit(1) | NO |  | Identifica se a tributação do SENAR foi aplicada manualmente(1) ou não(0) |
| `IMPOSTO_MANUAL_FUNRURAL` | bit(1) | NO |  | Identifica se a tributação do FUNRURAL foi aplicada manualmente(1) ou não(0) |
| `IMPOSTO_MANUAL_RETIDO` | bit(1) | NO |  | Identifica se a tributação dos impostos retidos foi aplicada manualmente(0) ou não(1) |
| `TRIBUTACAO_FUNRURAL_JSON` | json | YES |  | Utilizada para armazenar o JSON da tributação do FUNRURAL |
| `ALIQUOTA_FUNRURAL_RAT` | decimal(5,2) | YES |  | Alíquota do FUNRURAL RAT para o item da nota |
| `VALOR_BASE_CALCULO_FUNRURAL_RAT` | decimal(15,2) | YES |  | Valor da base de cálculo do FUNRURAL RAT para o item da nota |
| `VALOR_BASE_ISENTA_FUNRURAL_RAT` | decimal(15,2) | YES |  | Valor da base isenta do FUNRURAL RAT para o item da nota |
| `VALOR_FUNRURAL_RAT` | decimal(15,2) | YES |  | Valor do FUNRURAL RAT para o item da nota |
| `VALOR_BASE_ISENTA_FUNRURAL_SENAR` | decimal(15,2) | YES |  | Valor da base isenta do FUNRURAL SENAR para o item da nota |
| `TRIBUTACAO_SENAR_JSON` | json | YES |  | Utilizada para armazenar o JSON da tributação do SENAR |
| `ALIQUOTA_FUNRURAL_SENAR` | decimal(5,2) | YES |  | Alíquota do FUNRURAL SENAR para o item da nota |
| `VALOR_BASE_CALCULO_FUNRURAL_SENAR` | decimal(15,2) | YES |  | Valor da base de cálculo do FUNRURAL SENAR para o item da nota |
| `VALOR_FUNRURAL_SENAR` | decimal(15,2) | YES |  | Valor do FUNRURAL SENAR para o item da nota |
| `VALOR_BASE_CALCULO_IRPJ_RETIDO` | decimal(15,2) | YES |  | Valor base de cálculo de IRPJ retido, o mesmo será o valor do produto aplicado ao percentual de base informado na tributação, com opção de alterar a mesma |
| `ALIQUOTA_IRPJ_RETIDO` | decimal(5,2) | YES |  | Alíquota de IRPJ retido, informada na tributação de retidos, com opção de alterar a mesma |
| `VALOR_IRPJ_RETIDO` | decimal(15,2) | YES |  | Valor de IRPJ retido, cálculo Base * Alíquota = Valor |
| `VALOR_BASE_CALCULO_IRRF_RETIDO` | decimal(15,2) | YES |  | Valor base de Cálculo IRRF, o mesmo será o valor do produto aplicado ao percentual de base informado na tributação, com opção de alterar a mesma |
| `ALIQUOTA_IRRF_RETIDO` | decimal(5,2) | YES |  | Alíquota de IRRF, informada na tributação de retidos, com opção de alterar a mesma |
| `VALOR_IRRF_RETIDO` | decimal(15,2) | YES |  | Valor IRRF, cálculo Base * Alíquota = Valor |
| `VALOR_BASE_CALCULO_INSS_RETIDO` | decimal(15,2) | YES |  | Valor base de cálculo INSS retido, valor do produto aplicado ao percentual de base informado na tributação, com opção de alterar a mesma |
| `ALIQUOTA_INSS_RETIDO` | decimal(15,2) | YES |  | Alíquota de INSS retido, buscado da tributação a alíquota informada, com opção de alterar a mesma |
| `VALOR_INSS_RETIDO` | decimal(15,2) | YES |  | Valor do INSS retido, cálculo Base * Alíquota = Valor |
| `VALOR_BASE_CALCULO_ISS_RETIDO` | decimal(15,2) | YES |  | Valor Base de Calculo INSS retido, valor do produto aplicado ao percentual de base informado na tributação, com opção de alterar a mesma |
| `ALIQUOTA_ISS_RETIDO` | decimal(17,4) | YES |  | Alíquota INSS retido, buscado da tributação a alíquota informada, com opção de alterar a mesma |
| `VALOR_ISS_RETIDO` | decimal(15,2) | YES |  | Valor INSS retido, cálculo Base * Alíquota = Valor |
| `TRIBUTACAO_RETIDO_JSON` | json | YES |  | Utilizada para armazenar o JSON da tributação de impostos retidos |
| `VALOR_BASE_CALCULO_ROYALTIES` | decimal(15,2) | YES |  | Valor base para cálculo do Royalties |
| `ALIQUOTA_ROYALTIES` | decimal(5,2) | YES |  | Percentual que será aplicado sobre a base de calculo do Funrural |
| `VALOR_ROYALTIES` | decimal(15,2) | YES |  | Valor de royalties cálculado, base*aliquota |
| `ID_NATUREZA_CREDITO` | smallint | YES | MUL | Identificador da natureza do crédito de PIS/COFINS, referência VIASOFT.NATUREZA_CREDITO |
| `VALOR_OUTRAS_ROYALTIES` | decimal(15,2) | YES |  | Valor lançado em outras de Royalties não tributados |
| `ID_OBSERVACAO_COMPLEMENTAR_C195` | int | YES | MUL | Identificador da mensagem/observação complementar, referência OBSERVACAO_COMPLEMENTAR |
| `ID_CODIGO_AJUSTE_DOCUMENTO_FISCAL_C197` | int | YES | MUL | Identificador dos ajustes por documento fiscal, do Sped ICMS, para atender os ajustes de acréscimo e redução por documento fiscal, referência VIASOFT.CODIGO_AJUSTE_DOCUMENTO_FISCAL |
| `DESCRICAO_COMPLEMENTAR_AJUSTE_C197` | varchar(200) | YES |  | Descricão complementar do ajuste por documento fiscal do Sped ICMS C197 |
| `ALIQUOTA_ICMS_C197` | decimal(5,2) | YES |  | Percentual onde será informado a alíquota de ICMS que se refere ao ajuste do Sped C197 |
| `VALOR_BASE_CALCULO_ICMS_C197` | decimal(15,2) | YES |  | Valor da base de cálculo de ICMS do Sped C197 |
| `VALOR_ICMS_C197` | decimal(15,2) | YES |  | Valor do ICMS que se obtém com o resultado do cálculo de Base * Alíquota(BASE_CALCULO_ICMS_C197 * PERCENTUAL_ALIQUOTA_ICMS_C197) |
| `VALOR_OUTROS_C197` | decimal(15,2) | YES |  | Outros valores que serão complementado pelo usuário |
| `VALOR_BASE_CALCULO_FUNRURAL_CP` | decimal(15,2) | YES |  | Valor da base de cálculo do FUNRURAL CONTRIBUICAO PREVIDENCIARIA para o item da nota |
| `ALIQUOTA_FUNRURAL_CP` | decimal(5,2) | YES |  | Alíquota do FUNRURAL CONTRIBUICAO PREVIDENCIARIA para o item da nota |
| `VALOR_BASE_ISENTA_FUNRURAL_CP` | decimal(15,2) | YES |  | Valor da base isenta do FUNRURAL CONTRIBUICAO PREVIDENCIARIA para o item da nota |
| `VALOR_FUNRURAL_CP` | decimal(15,2) | YES |  | Valor do FUNRURAL CONTRIBUICAO PREVIDENCIARIA para o item da nota |
| `VALOR_ICMS_SIMPLES_NACIONAL` | decimal(15,2) | YES |  | Valor ICMS Simples Nacional que deve ser informado para as CSOSN 102,103,202,203,300,400,500 |
| `VALOR_ADICIONAL_RETENCAO_INSS` | decimal(15,2) | YES |  | Valor adicional de retenção do INSS que o usuário irá informar o valor maior quando ocorrer adição do imposto (esse valor não deve descontar do financeiro) |
| `VALOR_TOTAL_RETENCAO` | decimal(15,2) | YES |  | Valor total da retenção que se obtêm através da soma do campo VALOR_INSS_RETIDO + VALOR_ADICIONAL_RETENCAO_INSS |
| `VALOR_SERVICO_15` | decimal(15,2) | YES |  | Valor do serviço de 15% que o cliente ganhou na justiça para diminuir na base do imposto de inss |
| `VALOR_SERVICO_20` | decimal(15,2) | YES |  | Valor do serviço de 20% que o cliente ganhou na justiça para diminuir na base do imposto de inss |
| `VALOR_SERVICO_25` | decimal(15,2) | YES |  | Valor do serviço de 25% que o cliente ganhou na justiça para diminuir na base do imposto de inss |
| `PRESTACAO_SERVICO` | enum('0','1','2') | YES |  | Indicativo de prestação de serviços: 0 - Não é obra de construção civil ou não está sujeita a matrícula de obra; 1 - É obra de construção civil, modalidade empreitada total; 2 - É obra de construção civil, modalidade empreitada parcial |
| `VALOR_BASE_CALCULO_PIS_RETIDO` | decimal(15,2) | YES |  | Valor base de cálculo PIS retido, valor do produto aplicado ao percentual de base informado na tributação, com opção de alterar a mesma |
| `ALIQUOTA_PIS_RETIDO` | decimal(15,2) | YES |  | Alíquota de PIS retido, buscado da tributação a alíquota informada, com opção de alterar a mesma |
| `FORMA_APURACAO_PIS` | enum('MENSAL','QUINZENAL') | YES |  | Forma de apuração da nota fiscal por imposto de item de PIS: 1-Mensal, 2-Quinzenal |
| `VALOR_PIS_RETIDO` | decimal(15,2) | YES |  | Valor de PIS retido, cálculo Base * Alíquota = Valor |
| `VALOR_BASE_CALCULO_COFINS_RETIDO` | decimal(15,2) | YES |  | Valor base de cálculo COFINS retido, valor do produto aplicado ao percentual de base informado na tributação, com opção de alterar a mesma |
| `ALIQUOTA_COFINS_RETIDO` | decimal(15,2) | YES |  | Alíquota de COFINS retido, buscado da tributação a alíquota informada, com opção de alterar a mesma |
| `FORMA_APURACAO_COFINS` | enum('MENSAL','QUINZENAL') | YES |  | Forma de apuração da nota fiscal por imposto de item de COFINS: 1-Mensal, 2-Quinzenal |
| `VALOR_COFINS_RETIDO` | decimal(15,2) | YES |  | Valor de COFINS retido, cálculo Base * Alíquota = Valor |
| `VALOR_BASE_CALCULO_CSLL_RETIDO` | decimal(15,2) | YES |  | Valor base de cálculo CSLL retido, valor do produto aplicado ao percentual de base informado na tributação, com opção de alterar a mesma |
| `ALIQUOTA_CSLL_RETIDO` | decimal(15,2) | YES |  | Alíquota de CSLL retido, buscado da tributação a alíquota informada, com opção de alterar a mesma |
| `FORMA_APURACAO_CSLL` | enum('MENSAL','QUINZENAL') | YES |  | Forma de apuração da nota fiscal por imposto de item de CSLL: 1-Mensal, 2-Quinzenal |
| `VALOR_CSLL_RETIDO` | decimal(15,2) | YES |  | Valor de CSLL retido, cálculo Base * Alíquota = Valor |
| `TIPO_AQUISICAO` | enum('1','2','3','4','5','6','7') | YES |  | Indicativo da aquisição(somente deve habilitar para compra de  nota de produtor rural pessoa física): 1 - Aquisição de produção de produtor rural pessoa física ou segurado especial em geral; 2 - Aquisição de produção de produtor rural pessoa física ou segurado especial em geral por entidade do PAA; 3 - Aquisição de produção de produtor rural pessoa jurídica por entidade do PAA; 4 - Aquisição de produção de produtor rural pessoa física ou segurado especial em geral - Produção isenta (Lei 13.606/2018); 5 - Aquisição de produção de produtor rural pessoa física ou segurado especial em geral por entidade do PAA - Produção isenta (Lei 13.606/2018); 6 - Aquisição de produção de produtor rural pessoa jurídica por entidade do PAA - Produção isenta (Lei 13.606/2018); 7 - Aquisição de produção de produtor rural pessoa física ou segurado especial para fins de exportação |
| `ID_SPED_REINF_PROCESSO_R1070` | int | YES | MUL | Identificador do processo judicial, somente deve aparecer quando o perfil tributário for igual a Produtor Rural Liminar, referência SPED_REINF_PROCESSO_R1070 |
| `TIPO_COMERCIALIZACAO` | enum('1','7','8','9') | YES |  | Indicativo de Comercialização(somente deve habilitar para compra de  nota de produtor rural pessoa jurídica): 1 - Comercialização da produção por produtor rural PJ/agroindústria, exceto para entidades executoras do PAA; 7 - Comercialização da produção com isenção de contribuição previdenciária, de acordo com a Lei n° 13.606/2018; 8 - Comercialização da produção para entidade do Programa de Aquisição de Alimentos - PAA; 9 - Comercialização da produção no mercado externo. |
| `FORMA_APURACAO_IRPJ` | enum('MENSAL','QUINZENAL') | YES |  | Forma de apuração da nota fiscal por imposto de item de IRPJ: 1-Mensal, 2-Quinzenal |
| `FORMA_APURACAO_IRRF` | enum('MENSAL','QUINZENAL') | YES |  | Forma de apuração da nota fiscal por imposto de item de IRRF: 1-Mensal, 2-Quinzenal |
| `FORMA_APURACAO_ISS` | enum('MENSAL','QUINZENAL') | YES |  | Forma de apuração da nota fiscal por imposto de item de ISS: 1-Mensal, 2-Quinzenal |
| `FORMA_APURACAO_INSS` | enum('MENSAL','QUINZENAL') | YES |  | Forma de apuração da nota fiscal por imposto de item de INSS: 1-Mensal, 2-Quinzenal |
| `PERCENTUAL_MVA_AJUSTE` | decimal(5,2) | YES |  | Percentual MVA de Ajuste, se obtém através do cálculo dos campos  [(1+ MVA) x (1 - ALIQUOTA_ICMS) ÷ (1- ALIQUOTA_ICMS_INTERNA_DESTINO)] -1 |
| `VALOR_INSS_NAO_RETIDO` | decimal(15,2) | YES |  | Valor de inss não retido esse campo deverá receber o valor da retenção e quando ocorrer deve automaticamente zerar os campos Base de Cálculo INSS / Alíquota INSS Retido (%) / Valor INSS Retido / Adicional Retenção INSS / Valor Serviços 15% / Valor Serviços 20% / Valor Serviços 25% / Valor Total Retenção |
| `CODIGO_CONTRIBUICAO_APURADA` | enum('01','02','03','04','31','32','51','52','53','54','70','71','72','99') | YES |  |  |
| `VALOR_PAUTA` | decimal(15,4) | YES |  | A Pauta Fiscal ou Preço Médio (valor) é um valor referencial definido pela Secretaria da Fazenda diante de pesquisas regulares de preços, para utilizá-los como base do cálculo em situações previstas pela legislação tributária. Esse cálculo tem por objetivo a busca da praticidade na orientação e controle da Pauta Fiscal oficial |
| `VALOR_BASE_CALCULO_FCP_DIFERIDO_ICMS` | decimal(15,2) | YES |  | Valor da base de cálculo de FCP diferido ICMS, vai receber o valor do produto informado no detalhamento do item |
| `PERCENTUAL_FCP_DIFERIDO_ICMS` | decimal(5,2) | YES |  | Percentual do FCP diferido de ICMS, vai buscar o percentual informado na tributação de ICMS |
| `ID_TABELA_DCIP` | int | YES | MUL | Identificador dos códigos da tabela de DCIP(Demonstrativo de Créditos Informados Previamente), referência VIASOFT.TABELA_DCIP |
| `ORIGEM_CREDITO` | enum('1','16','17','18','19','3','13','14') | YES |  | Origem do crédito: 1- Autorização de Utilização de Crédito - AUC; 16  - Autorização Gerada a Partir do Envio do DCIP de Crédito de Imposto Retido; 17  - Autorização Gerada a Partir do Envio do DCIP Crédito Transferível Relativo à Exportação; 18 - Autorização Gerada a Partir do Envio do DCIP Crédito Transferível Relativo à Saída Isenta; 19 - Autorização Gerada a Partir do Envio do DCIP Crédito Transferível Relativo à Saída Isenta; 3 - Autorização Gerada a Partir do "Sistema de Apuração e Controle dos Créditos de Ressarcimento e Restituição do ICMS Retido por Substituição Tributária; 13 - Autorização Gerada a partir do Sistema de Apuração e Controle dos Créditos de Ressarcimento e Restituição do ICMS Retido por Substituição Tributária; 14 - Autorização Gerada a Partir do Envio do Demonstrativo de Crédito Informado Previamente - DCIP; |
| `NUMERO_AUTORIZACAO_ESPECIAL` | varchar(15) | YES |  | Número da autorização do crédito que o Sefaz irá disponibilizar e o usuário irá preencherá manualmente |
| `VALOR_ICMS_DESONERADO` | decimal(15,2) | YES |  | Valor do icms desonerado para o imposto do item, o ICMS desonerado consiste em um desconto tributário correspondente ao valor do imposto dispensado nas operações isentas, não tributadas ou suspensas |
| `MOTIVO_DESONERACAO` | enum('TAXI','PRODUTOR_AGROPECUARIO','FROTISTA_LOCADORA','DIPLOMATICO_CONSULAR','AMAZONIA_LIVRE_COMERCIO','SUFRAMA','VENDA_ORGAOS_PUBLICOS','OUTROS','DEFICIENTE_CONDUTOR','DEFICIENTE_NAO_CONDUTOR','ORGAO_FOMENTO','OLIMPIADA_RIO_2016','SOLICITADO_FISCO') | YES |  | Motivo do icms desonerado: 1 - Táxi; 3 - Produtor Agropecuário; 4 - Frotista/Locadora; 5 - Diplomático/Consular; 6 - Utilitários e Motocicletas da Amazônia Ocidental e Áreas de Livre Comércio; 7 - SUFRAMA; 8 - Venda a Órgão Público; 9 - Outros; 10 - Deficiente Condutor; 11 - Deficiente Não Condutor; 12 - Órgão de fomento e desenvolvimento agropecuário; 16 - Olimpíadas Rio 2016; 90 - Solicitado pelo Fisco; |
| `ALIQUOTA_APLICAVEL_SIMPLES_NACIONAL` | decimal(5,2) | YES |  | Alíquota aplicável de cálculo de crédito do Simples Nacional |
| `VALOR_CREDITO_SIMPLES_NACIONAL` | decimal(15,2) | YES |  | Valor de crédito do Simples Nacional |
| `VALOR_DEPOSITO_FUNDO_REFORMA` | decimal(15,2) | YES |  | Valor para Depósito no Fundo de Reforma do Estado |
| `ID_OBSERVACAO_COMPLEMENTAR_FUNDO_REFORMA` | int | YES | MUL | Observação complementar referente ao fundo de reforma |
| `CALCULA_DIFAL_POR_DENTRO` | bit(1) | NO |  | Indica se o Difal deve ser calculado por dentro |
| `DESCONTA_FINANCEIRO_DESONERADO` | bit(1) | YES |  | Desconta financeiro do ICMS Desonerado |
| `ID_CONFIGURACAO_TIPO_CREDITO` | int | YES | MUL | Referencia a tabela CONFIGURACAO_TIPO_CREDITO da base VIASOFT. |
| `CST_IBS_CBS` | varchar(60) | YES |  | Código da Situação Tributária IBS/CBS |
| `ID_CLASSIFICACAO_TRIBUTARIA_IBS_CBS` | bigint | YES | MUL | FK para CLASSIFICACAO_TRIBUTARIA_IBS_CBS |
| `BASE_CALCULO_IBS` | decimal(15,2) | YES |  | Base de cálculo do IBS |
| `ALIQUOTA_IBS` | decimal(5,2) | YES |  | Alíquota do IBS em percentual |
| `VALOR_IBS` | decimal(15,2) | YES |  | Valor calculado do IBS |
| `BASE_CALCULO_CBS` | decimal(15,2) | YES |  | Base de cálculo do CBS |
| `ALIQUOTA_CBS` | decimal(5,2) | YES |  | Alíquota do CBS em percentual |
| `VALOR_CBS` | decimal(15,2) | YES |  | Valor calculado do CBS |
| `ID_TRIBUTACAO_DETALHE_ICMS_SNAPSHOT` | bigint | YES |  | FK para tabela de snapshot de tributação de ICMS |
| `ID_TRIBUTACAO_DETALHE_IPI_SNAPSHOT` | bigint | YES |  | FK para tabela de snapshot de tributação de IPI |
| `ID_TRIBUTACAO_DETALHE_PIS_COFINS_SNAPSHOT` | bigint | YES |  | FK para tabela de snapshot de tributação de ICMS |
| `ID_TRIBUTACAO_DETALHE_ISS_SNAPSHOT` | bigint | YES |  | FK para tabela de snapshot de tributação de ISS |
| `ID_TRIBUTACAO_DETALHE_FUNRURAL_SNAPSHOT` | bigint | YES |  | FK para tabela de snapshot de tributação de FUNRURAL |
| `ID_TRIBUTACAO_DETALHE_RETIDO_SNAPSHOT` | bigint | YES |  | FK para tabela de snapshot de tributação de RETIDO |
| `ORIGEM_TRIBUTACAO_IBS_CBS` | varchar(20) | YES |  | Flag para indicar origem do imposto IBS/CBS |
| `CHAVE_ACESSO_DFE_REF` | varchar(50) | YES |  | Chave de acesso do documento fiscal eletrônico referenciado |
| `SEQ_ITEM_DFE_REF` | int | YES |  | Sequência do item do documento fiscal eletrônico referenciado |
| `CREDITA_ICMS_CST_10` | bit(1) | NO |  | Valor materializado na emissao do indicador Credita ICMS? (CST 10), consumido por apuracao, SPED e relatorios. |

**Chaves estrangeiras:**

- `ID_CLASSIFICACAO_TRIBUTARIA_IBS_CBS` → `CLASSIFICACAO_TRIBUTARIA_IBS_CBS.ID_CLASSIFICACAO_TRIBUTARIA_IBS_CBS`
- `ID_CODIGO_AJUSTE_DOCUMENTO_FISCAL_C197` → `CODIGO_AJUSTE_DOCUMENTO_FISCAL.ID_CODIGO_AJUSTE_DOCUMENTO_FISCAL`
- `ID_CONFIGURACAO_TIPO_CREDITO` → `CONFIGURACAO_TIPO_CREDITO.ID_CONFIGURACAO_TIPO_CREDITO`
- `ID_CONFIGURACAO_TIPO_CREDITO_PIS_COFINS` → `CONFIGURACAO_TIPO_CREDITO_PIS_COFINS.ID_CONFIGURACAO_TIPO_CREDITO_PIS_COFINS`
- `ID_CST_ICMS` → `CST_ICMS.ID_CST_ICMS`
- `ID_CST_IPI` → `CST_IPI.ID_CST_IPI`
- `ID_CST_PIS_COFINS` → `CST_PIS_COFINS.ID_CST_PIS_COFINS`
- `ID_INFORMACAO_ADICIONAL_APURACAO` → `INFORMACAO_ADICIONAL_APURACAO.ID_INFORMACAO_ADICIONAL_APURACAO`
- `ID_ENQUADRAMENTO_IPI` → `ENQUADRAMENTO_IPI.ID_ENQUADRAMENTO_IPI`
- `ID_MODALIDADE_ICMS_ST` → `MODALIDADE_ICMS_ST.ID_MODALIDADE_ICMS_ST`
- `ID_NATUREZA_CREDITO` → `NATUREZA_CREDITO.ID_NATUREZA_CREDITO`
- `ID_NATUREZA_ISENCAO` → `NATUREZA_ISENCAO.ID_NATUREZA_ISENCAO`
- `ID_NOTA_FISCAL_ITEM` → `NOTA_FISCAL_ITEM.ID_NOTA_FISCAL_ITEM`
- `ID_OBSERVACAO_COMPLEMENTAR_FUNDO_REFORMA` → `OBSERVACAO_COMPLEMENTAR.ID_OBSERVACAO_COMPLEMENTAR`
- `ID_OBSERVACAO_COMPLEMENTAR_C195` → `OBSERVACAO_COMPLEMENTAR.ID_OBSERVACAO_COMPLEMENTAR`
- `ID_ORIGEM_MERCADORIA` → `ORIGEM_MERCADORIA.ID_ORIGEM_MERCADORIA`
- `ID_SPED_REINF_PROCESSO_R1070` → `SPED_REINF_PROCESSO_R1070.ID_SPED_REINF_PROCESSO_R1070`
- `ID_TABELA_DCIP` → `TABELA_DCIP.ID_TABELA_DCIP`

## NOTA_FISCAL_ELETRONICA

Tabela utilizada para armazenar envio da nota fiscal eletrônica para a receita federal

Linhas (estimativa): 10.269

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_NOTA_FISCAL_ELETRONICA` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_NOTA_FISCAL` | bigint | NO | UNI | Identificador da nota fiscal, da tabela NOTA_FISCAL |
| `DATA_AUTORIZACAO` | date | YES |  | Data em que a NF-e foi autorizada no servidor da receita federal |
| `HORA_AUTORIZACAO` | time | YES |  | Hora da autorização da nota fiscal no servidor da receita federal |
| `CHAVE_ACESSO` | varchar(100) | NO | MUL | Chave de acesso da NF-e |
| `STATUS` | varchar(10) | YES |  | Código do Status da NF-e disponíveis nas páginas 78 até 82 do manual |
| `DESCRICAO_STATUS` | varchar(255) | YES |  | Descrição literal do status da resposta para a NF-e |
| `DATA_CANCELAMENTO` | date | YES |  | Data do cancelamento da nota fiscal eletrônica |
| `HORA_CANCELAMENTO` | time | YES |  | hora do cancelamento da nota fiscal eletrônica |
| `MOTIVO_CANCELAMENTO` | varchar(255) | YES |  | Descrição dos Motivos disponíveis nas páginas 78 até 82 do manual |
| `AMBIENTE` | enum('PRODUCAO','HOMOLOGACAO') | NO |  | Ambiente da nota fiscal eletrônica: 1- Produção ou 2 - Homologação |
| `RECIBO` | varchar(15) | YES |  | Código do Recibo de Lote da NF-e |
| `PROTOCOLO_AUTORIZACAO` | varchar(30) | YES |  | Código de autorização da NF-e |
| `PROTOCOLO_CANCELAMENTO` | varchar(30) | YES | MUL | Protocolo de cancelamento da NF-e quando a mesma for cancelada‌ |
| `ID_USUARIO_ENVIO` | bigint | NO | MUL | Identificador do usuário que enviou a nota para a receita federal |
| `ID_MANIFESTO_DESTINATARIO` | bigint | YES | MUL | Identificador do manifesto do destinatário da nota fiscal de entrada, da table MANIFESTO_DESTINATARIO |
| `QR_CODE` | varchar(1000) | YES |  | Url QR Code gerada para impressão |

**Chaves estrangeiras:**

- `ID_MANIFESTO_DESTINATARIO` → `MANIFESTO_DESTINATARIO.ID_MANIFESTO_DESTINATARIO`
- `ID_NOTA_FISCAL` → `NOTA_FISCAL.ID_NOTA_FISCAL`
- `ID_USUARIO_ENVIO` → `USUARIO.ID_USUARIO`

## NOTA_FISCAL_REFERENCIA

Tabela utilizada para armazenar o cabeçalho das notas fiscais referenciais(complementar, a partir de, etc...)

Linhas (estimativa): 7.978

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_NOTA_FISCAL_REFERENCIA` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_NOTA_FISCAL` | bigint | NO | MUL | Identificador da nota fiscal complementar, da tabela NOTA_FISCAL |
| `ID_NOTA_FISCAL_ORIGEM` | bigint | YES | MUL | Identificador da nota fiscal de origem, da tabela NOTA_FISCAL |
| `ID_PEDIDO_SOLICITACAO_ENTREGA` | bigint | YES | MUL | Identificador da solicitação de entrega do pedido de origem, da tabela PEDIDO_SOLICITACAO_ENTREGA |
| `ID_CONTRATO` | bigint | YES | MUL | Identificador do contrato referenciado na nota fiscal no momento da baixa do mesmo, referência CONTRATO |
| `EH_MOVIMENTACAO_PEPS` | bit(1) | NO |  | Identifica se a nota referênciada e movimentada pelo PEPS(Primeiro que entra, primeiro que sai)(1) ou não(0) |
| `ID_LANCAMENTO_OUTRA_NATUREZA_ORIGEM` | int | YES | MUL | Identificador de cabeçalho de lançamentos de outra natureza, referencia LANCAMENTO_OUTRA_NATUREZA |

**Chaves estrangeiras:**

- `ID_LANCAMENTO_OUTRA_NATUREZA_ORIGEM` → `LANCAMENTO_OUTRA_NATUREZA.ID_LANCAMENTO_OUTRA_NATUREZA`
- `ID_NOTA_FISCAL` → `NOTA_FISCAL.ID_NOTA_FISCAL`
- `ID_NOTA_FISCAL_ORIGEM` → `NOTA_FISCAL.ID_NOTA_FISCAL`
- `ID_PEDIDO_SOLICITACAO_ENTREGA` → `PEDIDO_SOLICITACAO_ENTREGA.ID_PEDIDO_SOLICITACAO_ENTREGA`

## TRIBUTACAO_DETALHE

Tabela utilizada para armazenar o detalhamento de cada tributação

Linhas (estimativa): 1.275

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_TRIBUTACAO_DETALHE` | int | NO | PRI | Idendificador sequencial do registro |
| `ID_TRIBUTACAO` | int | NO | MUL | Identificador da tributação, da tabela TRIBUTACAO |
| `ORDEM` | int | NO |  | Coluna responsável pela ordenação da tributação, caso a ordem seja incluída manualmente em uma determinada posição já existente, todas as demais abaixo desta devem ser reordenadas |
| `DATA_INICIO` | date | YES |  | Será utilizada para marcar a data inicial de vigência nas mudanças de tributação de um determinado item ou regime tributário |
| `DATA_FIM` | date | YES |  | Será utilizada para marcar a data final de vigência nas mudanças de tributação de um determinado item ou regime tributário |
| `ID_PERFIL_TRIBUTARIO` | smallint | YES | MUL | Identificador do perfil tributário para o detalhe da tributação, referência VIASOFT.PERFIL_TRIBUTARIO |
| `DATA_HORA_ULTIMA_ALTERACAO` | datetime | YES |  | Data e hora da última alteração do detalhamento de cada tributação |

**Chaves estrangeiras:**

- `ID_PERFIL_TRIBUTARIO` → `PERFIL_TRIBUTARIO.ID_PERFIL_TRIBUTARIO`
- `ID_TRIBUTACAO` → `TRIBUTACAO.ID_TRIBUTACAO`

## CONTROLE_EMISSAO_NOTA_FISCAL_PROPRIA

Tabela utilizada para armazenar o controle de emissão de notas fiscais próprias

Linhas (estimativa): 9.732

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_CONTROLE_EMISSAO_NOTA_FISCAL_PROPRIA` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_FILIAL` | smallint | NO | MUL | Identificador da filial, da tabela FILIAL |
| `ID_MODELO_DOCUMENTO_SERIE` | int | NO | MUL | Identificador do modelo do documento x série, da tabela MODELO_DOCUMENTO_SERIE |
| `NUMERO_EMITIDO` | bigint | NO |  | Último número emitido para a filial e modelo documento x série |
| `ID_NOTA_FISCAL` | bigint | NO | MUL | Identificador da nota fiscal, da tabela NOTA_FISCAL |

**Chaves estrangeiras:**

- `ID_MODELO_DOCUMENTO_SERIE` → `MODELO_DOCUMENTO_SERIE.ID_MODELO_DOCUMENTO_SERIE`
- `ID_FILIAL` → `FILIAL.ID_FILIAL`
- `ID_NOTA_FISCAL` → `NOTA_FISCAL.ID_NOTA_FISCAL`
