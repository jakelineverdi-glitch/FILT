# Contábil — Lançamentos e Saldos

Schema extraído do banco `CLIENTE_100731`.

## LANCAMENTO

Tabela utilizada para armazenar o cabeçalho dos lançamentos contábeis

Linhas (estimativa): 12.614

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_LANCAMENTO` | bigint | NO | PRI | Identificador sequencial do registro/lançamento contábil |
| `ID_FILIAL` | smallint | NO | MUL | Identificador da filial, da tabela FISCAL.FILIAL |
| `NUMERO_LANCAMENTO` | bigint | NO |  | Número do lançamento por filial |
| `DATA_DOCUMENTO_ORIGEM` | date | NO |  | Data que o documento que deu origem ao lançamento foi emitido |
| `ID_TIPO_LANCAMENTO` | tinyint | NO | MUL | identificador do tipo do lançamento contábil, referência VIASOFT.TIPO_LANCAMENTO |
| `ID_ORIGEM_LANCAMENTO_CONTABIL` | int | YES | MUL | Identificador da origem do lançamento, referência VIASOFT.ORIGEM_LANCAMENTO_CONTABIL |
| `CONSISTENTE` | bit(1) | NO |  | Identifica se o lançamento está consistente(1) ou com erro(0) |
| `ID_USUARIO` | bigint | NO | MUL | Identificador do usuário, da tabela USUARIO |
| `DATA_LANCAMENTO` | date | NO |  | Data de gravação do lançamento contábil |
| `HORA_LANCAMENTO` | time | NO |  | Horário da gravação do lançamento contábil |
| `NUMERO_MOVIMENTACAO_BANCARIA` | bigint | YES |  | Número da movimentação bancária que é apresentada no Extrato Bancário |
| `ID_CLASSIFICACAO_FINANCEIRA` | int | YES | MUL | Identificador da classificação financeira, da tabela FISCAL.CLASSIFICACAO_FINANCEIRA |
| `ID_LANCAMENTO_ORIGEM` | bigint | YES | MUL | Identificador do lançamento contábil de origem, utilizado para gravar o lançamento de origem em lançamentos de estorno de documentos financeiros, da tabela LANCAMENTO |
| `VALOR_TOTAL_LANCAMENTO` | decimal(15,2) | NO |  | Valor total de todo o detalhamento pertencente ao lancamento |
| `GRUPO_BAIXA_FINANCEIRO` | int | YES |  | Identifica a qual grupo de baixa o lançamento contábil pertence. Este grupo de baixa é o mesmo da tabela de baixa dos documentos financeiros(DOCUMENTO_FINANCEIRO_BAIXA) e é utilizado em casos de estorno |
| `DATA_OCORRENCIA` | date | YES |  | Data de ocorrência do lançamento contábil |
| `ID_LAYOUT_IMPORTACAO_LANCAMENTO` | int | YES | MUL | Identificador do layout utilizado na importação de lançamentos |

**Chaves estrangeiras:**

- `ID_CLASSIFICACAO_FINANCEIRA` → `CLASSIFICACAO_FINANCEIRA.ID_CLASSIFICACAO_FINANCEIRA`
- `ID_FILIAL` → `FILIAL.ID_FILIAL`
- `ID_LANCAMENTO_ORIGEM` → `LANCAMENTO.ID_LANCAMENTO`
- `ID_LAYOUT_IMPORTACAO_LANCAMENTO` → `LAYOUT_IMPORTACAO_LANCAMENTO.ID_LAYOUT_IMPORTACAO_LANCAMENTO`
- `ID_USUARIO` → `USUARIO.ID_USUARIO`
- `ID_TIPO_LANCAMENTO` → `TIPO_LANCAMENTO.ID_TIPO_LANCAMENTO`
- `ID_ORIGEM_LANCAMENTO_CONTABIL` → `ORIGEM_LANCAMENTO_CONTABIL.ID_ORIGEM_LANCAMENTO_CONTABIL`

## LANCAMENTO_DETALHE

Tabela utilizada para armazenar o detalhamento dos lançamentos contábeis

Linhas (estimativa): 53.930

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_LANCAMENTO_DETALHE` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_LANCAMENTO_ORIGEM` | bigint | NO | MUL | Identificador do cabeçalho do lançamento contábil, da tabela LANCAMENTO |
| `ID_FILIAL` | smallint | NO | MUL | Identificador da filial do detalhamento do lançamento contábil, da tabela FISCAL.FILIAL |
| `ID_PLANO_CONTA_ANALITICA_DEBITO` | smallint | YES | MUL | Identificador do plano de contas de débito, da tabela FISCAL.PLANO_CONTA_ANALITICA |
| `ID_CENTRO_RESULTADO_DETALHE_FILIAL_DEBITO` | int | YES | MUL | Identificador do centro de resultado detalhado por filial de débito, referência CENTRO_RESULTADO_DETALHE_FILIAL |
| `ID_PLANO_CONTA_ANALITICA_CREDITO` | smallint | YES | MUL | Identificador do plano de contas de crédito, da tabela FISCAL.PLANO_CONTA_ANALITICA |
| `ID_CENTRO_RESULTADO_DETALHE_FILIAL_CREDITO` | int | YES | MUL | Identificador do centro de resultado detalhado por filial de crédito, referência CENTRO_RESULTADO_DETALHE_FILIAL |
| `ID_HISTORICO_CONTABIL` | int | YES | MUL | Identificador do histórico de lançamentos contábeis, da tabela HISTORICO_CONTABIL |
| `ID_LANCAMENTO_DESTINO` | bigint | YES | MUL | Identificador do cabeçalho do lançamento contábil gerado a partir de um determinado lançamento detalhe de renegociação(de duplicatas por exemplo). Da tabela LANCAMENTO |
| `SEQUENCIA` | int | NO |  | Sequencia do lançamento |
| `COMPLEMENTO` | text | YES |  | Essa informação poderá vir da tabela Histórico de Lançamentos Contábeis do campo descrição , poderá ser montada de acordo com a movimentação que estiver sendo feita ou ainda ser apenas uma descrição informada pelo usuário. Exemplo de complemento montado pelo sistema "Vlr ref. NF 198991 - pessoa: 111031 - L.L.E. FERRAGENS LTDA., rel.devolução de mercadoria" |
| `CONCILIADO_DEBITO` | bit(1) | NO |  | Identifica se o lançamento de débito é conciliado(1) ou não(0) |
| `CONCILIADO_CREDITO` | bit(1) | NO |  | Identifica se o lançamento de crédito é conciliado(1) ou não(0) |
| `VALOR_LANCAMENTO` | decimal(15,2) | NO |  | Valor do lançamento contábil |
| `DATA_CONCILIACAO` | date | YES |  | Data da conciliação do lançamento |
| `LANCAMENTO_ESTORNO` | bit(1) | NO |  | Identifica se o detalhe do lançamento contábil é de estorno(1) ou não(0) |
| `TIPO_FINANCEIRO` | enum('DINHEIRO','CHEQUE','DUPLICATA','CARTAO','JURO','MULTA','DESCONTO','ADIANTAMENTO','CREDITO','TAXA','PIX') | YES | MUL |  |
| `AGRUPADOR_LANCAMENTO` | varchar(20) | YES | MUL | Define a expressão de agrupamento das sequências dos laçamentos, para posteriormente mostrar em tela as sequencias de forma sintética(agrupada) |
| `TIPO_LANCAMENTO` | enum('DINHEIRO','CHEQUE','DUPLICATA','CARTAO','JURO','MULTA','DESCONTO','ADIANTAMENTO','CREDITO','CMV','TAXA','ITEM','ICMS','PIS','COFINS','SENAR','FUNRURAL','ROYALTIES','FUNRURAL_CP','FUNRURAL_RAT','FUNRURAL_SENAR') | YES |  | Identifica o tipo de lançamento que originou determinado lançamento contábil, o qual pode não ser somente financeiro mas também de nota fiscal como CMV ou a parte de a fixar ou fixação que é o tipo de lançamento ITEM por exemplo |

**Chaves estrangeiras:**

- `ID_CENTRO_RESULTADO_DETALHE_FILIAL_CREDITO` → `CENTRO_RESULTADO_DETALHE_FILIAL.ID_CENTRO_RESULTADO_DETALHE_FILIAL`
- `ID_CENTRO_RESULTADO_DETALHE_FILIAL_DEBITO` → `CENTRO_RESULTADO_DETALHE_FILIAL.ID_CENTRO_RESULTADO_DETALHE_FILIAL`
- `ID_FILIAL` → `FILIAL.ID_FILIAL`
- `ID_PLANO_CONTA_ANALITICA_DEBITO` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`
- `ID_PLANO_CONTA_ANALITICA_CREDITO` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`
- `ID_HISTORICO_CONTABIL` → `HISTORICO_CONTABIL.ID_HISTORICO_CONTABIL`
- `ID_LANCAMENTO_ORIGEM` → `LANCAMENTO.ID_LANCAMENTO`
- `ID_LANCAMENTO_DESTINO` → `LANCAMENTO.ID_LANCAMENTO`

## LANCAMENTO_AUXILIAR_DETALHE

Tabela utilizada para armazenar detalhamento dos lançamentos contabeis auxiliares

Linhas (estimativa): 2.912

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_LANCAMENTO_AUXILIAR_DETALHE` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_LANCAMENTO_DETALHE` | bigint | NO | MUL | Identificador do detalhamento do lançamento contábil, da tabela LANCAMENTO_DETALHE |
| `DATA_LANCAMENTO_AUXILIAR` | date | NO |  | Data do lançamento auxiliar |
| `SEQUENCIA` | int | NO |  | Sequencia do lançamento |
| `ID_PESSOA_DEBITO` | int | YES | MUL | Identificador da pessoa do detalhamento do lançamento auxiliar de débito, da tabela PESSOA |
| `ID_PESSOA_CREDITO` | int | YES | MUL | Identificador da pessoa do detalhamento do lançamento auxiliar de crédito, da tabela PESSOA |
| `VALOR_LANCAMENTO_AUXILIAR` | decimal(15,2) | NO |  | Valor do lançamento auxiliar |
| `COMPLEMENTO` | varchar(160) | YES |  | Complemento do lançamento auxiliar |

**Chaves estrangeiras:**

- `ID_LANCAMENTO_DETALHE` → `LANCAMENTO_DETALHE.ID_LANCAMENTO_DETALHE`

## SALDO_DIA_ANALITICA

Tabela utilizada para armazenar o saldo de cada conta analítica por dia

Linhas (estimativa): 3.426

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_SALDO_DIA_ANALITICA` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_FILIAL` | smallint | NO | MUL | Identificador da filial, da tabela FISCAL.FILIAL |
| `ID_PLANO_CONTA_ANALITICA` | smallint | NO | MUL | Identificador da conta analitica, da tabela FISCAL.PLANO_CONTA_ANALITICA |
| `DATA` | date | NO | MUL | Data do saldo das contas analíticas |
| `VALOR_SALDO_INICIAL` | decimal(15,2) | NO |  | Saldo da conta utilizando o seguinte cálculo. ((Saldo Inicial + Débitos) – Créditos), Exemplo: Saldo Inicial = -1.000,00 + 100,00 -200,00. O saldo inicial a ser gravado no próximo mês é -1.100,00. Isso porque o saldo credor é de natureza negativa |
| `VALOR_DEBITO` | decimal(15,2) | NO |  | Valor debitado na conta através de lançamento contábil |
| `VALOR_CREDITO` | decimal(15,2) | NO |  | Valor creditado na conta através de lançamento contábil |
| `VALOR_RESULTADO` | decimal(15,2) | NO |  | Saldo do resultado do exercício (Apenas para contas do Resultado) Exemplo: ((Saldo Inicial + Débitos) – Créditos), imagine que o resultado atual é: - 1.000,00 + 0 – 200,00. Nesse caso o saldo atual da conta é de -1.200.00 que ao realizar a transferência de resultados será enviado para o campo Resultado |
| `VALOR_RESULTADO_DEBITO` | decimal(15,2) | NO |  | Valor da transferência de resultado do período. Por exemplo: Suponhamos que o resultado seja de -1.200,00 isso indica que o saldo é credor. Ou seja, deve ser feito um lançamento com o mesmo valor a débito, porém com o saldo invertido. 1.200,00 |
| `VALOR_RESULTADO_CREDITO` | decimal(15,2) | NO |  | Valor da transferência de resultado do período. Por exemplo: Suponhamos que o resultado seja de 1.200,00 isso indica que o saldo é devedor. Ou seja, deve ser feito um lançamento com o mesmo valor a credito, porém com o saldo invertido. -1.200,00 |

**Chaves estrangeiras:**

- `ID_FILIAL` → `FILIAL.ID_FILIAL`
- `ID_PLANO_CONTA_ANALITICA` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`

## SALDO_MES_ANALITICA

Tabela utilizada para armazenar o saldo de cada conta analítica por mês/ano

Linhas (estimativa): 4.632

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_SALDO_MES_ANALITICA` | bigint | NO | PRI | Identificador sequencial do registro |
| `ID_FILIAL` | smallint | NO | MUL | Identificador da filial, da tabela FISCAL.FILIAL |
| `ID_PLANO_CONTA_ANALITICA` | smallint | NO | MUL | Identificador da conta analitica, da tabela FISCAL.PLANO_CONTA_ANALITICA |
| `ANO_MES` | int | NO |  | Ano e mês para implantação do saldo de determinada filial |
| `VALOR_SALDO_INICIAL` | decimal(15,2) | NO |  | Saldo da conta utilizando o seguinte cálculo. ((Saldo Inicial + Débitos) – Créditos), Exemplo: Saldo Inicial = -1.000,00 + 100,00 -200,00. O saldo inicial a ser gravado no próximo mês é -1.100,00. Isso porque o saldo credor é de natureza negativa |
| `VALOR_DEBITO` | decimal(15,2) | NO |  | Valor debitado na conta através de lançamento contábil |
| `VALOR_CREDITO` | decimal(15,2) | NO |  | Valor creditado na conta através de lançamento contábil |
| `VALOR_RESULTADO` | decimal(15,2) | NO |  | Saldo do resultado do exercício (Apenas para contas do Resultado) Exemplo: ((Saldo Inicial + Débitos) – Créditos), imagine que o resultado atual é: - 1.000,00 + 0 – 200,00. Nesse caso o saldo atual da conta é de -1.200.00 que ao realizar a transferência de resultados será enviado para o campo Resultado |
| `VALOR_RESULTADO_DEBITO` | decimal(15,2) | NO |  | Valor da transferência de resultado do período. Por exemplo: Suponhamos que o resultado seja de -1.200,00 isso indica que o saldo é credor. Ou seja, deve ser feito um lançamento com o mesmo valor a débito, porém com o saldo invertido. 1.200,00 |
| `VALOR_RESULTADO_CREDITO` | decimal(15,2) | NO |  | Valor da transferência de resultado do período. Por exemplo: Suponhamos que o resultado seja de 1.200,00 isso indica que o saldo é devedor. Ou seja, deve ser feito um lançamento com o mesmo valor a credito, porém com o saldo invertido. -1.200,00 |

**Chaves estrangeiras:**

- `ID_FILIAL` → `FILIAL.ID_FILIAL`
- `ID_PLANO_CONTA_ANALITICA` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`

## RATEIO

Tabela utilizada para armazenar o cabeçalho dos rateios utilizados no sistema, por exemplo: rateio do item da nota fiscal, de ICMS e dos componentes  do conhecimento de transporte, lançamentos financeiros, etc.... Esta tabela será apenas um agrupador do rateios dos itens acima e assim realizar a referência com os mesmos. O detalhamento do rateio(centro de resultados e valores) fica na tabela de detalhamento. Essa parte do rateio é desvinculado das confifurações do rateio, a única referência que pode ser realizada entre elas é pelo centro de resultados

Linhas (estimativa): 4.043

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_RATEIO` | int | NO | PRI | Identificador sequencial do registro |
| `ORIGEM_RATEIO` | enum('NF_ITEM','LANCAMENTO_FINANCEIRO','CTE_COMPONENTE') | NO |  | Origem do rateio: 1-Nota Fiscal Item(NF_ITEM), 2-Lançamento financeiro, 3-Conhecimento de transporte por componente(CTE_COMPONENTE) |
| `ID_PLANO_CONTA_ANALITICA` | smallint | YES | MUL | Identificador da conta analítica, será a mesma da configuração de rateio, referência PLANo_CONTA_ANALITICA |
| `RATEIO_MANUAL` | bit(1) | NO |  | Identifica se o rateio foi modifificado manualmente(1) ou não(0) |

**Chaves estrangeiras:**

- `ID_PLANO_CONTA_ANALITICA` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`

## RATEIO_DETALHE

Tabela utilizada para armazenar o detalhamento dos rateios utilizados no sistema, por exemplo: rateio do item da nota fiscal, de ICMS e dos componentes  do conhecimento de transporte, lançamentos financeiros, etc....Essa parte do rateio é desvinculado das configurações do rateio, a única referência que pode ser realizada entre elas é pelo centro de resultados

Linhas (estimativa): 10.913

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_RATEIO_DETALHE` | int | NO | PRI | Identificador sequencial do registro |
| `ID_RATEIO` | int | NO | MUL | Identificador do rateio para o detalhe, referência RATEIO |
| `ID_CENTRO_RESULTADO_DETALHE_FILIAL` | int | YES | MUL | Identificador do centro de resultado detalhado por filial, referência CENTRO_RESULTADO_DETALHE_FILIAL |
| `PERCENTUAL_RATEIO` | decimal(5,2) | YES |  | Percentual de rateio |
| `VALOR_RATEIO` | decimal(15,2) | YES |  | Valor que será rateado para determinado centro de resultado |

**Chaves estrangeiras:**

- `ID_CENTRO_RESULTADO_DETALHE_FILIAL` → `CENTRO_RESULTADO_DETALHE_FILIAL.ID_CENTRO_RESULTADO_DETALHE_FILIAL`
- `ID_RATEIO` → `RATEIO.ID_RATEIO`
