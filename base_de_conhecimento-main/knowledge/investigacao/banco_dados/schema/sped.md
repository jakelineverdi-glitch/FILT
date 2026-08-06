# SPED — Ajustes de Apuração

Schema extraído do banco `CLIENTE_100731`.

## AJUSTE_APURACAO_ICMS

Tabela utilizada para armazenar os Ajustes/Benefícios/Incentivos da Apuração do ICMS

Linhas (estimativa): 193

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_AJUSTE_APURACAO_ICMS` | int | NO | PRI | Identificador sequencial do registro |
| `ID_AJUSTE_DEBITO_CREDITO` | int | NO | MUL | Identificador do cabeçalho do ajuste de débito e crédito, da tabela AJUSTE_DEBITO_CREDITO |
| `ID_CODIGO_AJUSTE_APURACAO_ICMS` | smallint | NO | MUL | Identificação do código de ajuste de ICMS, da tabela VIASOFT.CODIGO_AJUSTE_APURACAO_ICMS |
| `ID_PLANO_CONTA_ANALITICA` | smallint | YES | MUL | Identificador da analítica de ajuste de ICMS, referência PLANO_CONTA_ANALITICA |
| `TIPO_AJUSTE` | enum('OUTROS_DEBITOS','ESTORNO_CREDITOS','OUTROS_CREDITOS','ESTORNO_DEBITOS','DEDUCOES_APURADAS','DEBITO_ESPECIAL') | NO |  | Tipo de Ajuste: 1 - Outros Débitos; 2 - Estorno de Créditos; 3 - Outros Créditos; 4 - Estorno de Débitos; 5 – Deduções do imposto apurado; 6 – Débitos Especiais |
| `VALOR_AJUSTE` | decimal(15,2) | NO |  | Valor do ajuste de apuração de ICMS |
| `ID_CENTRO_RESULTADO_DETALHE` | int | YES | MUL | Identificador do centro de resultado detalhe para o ajuste da apuração de icms, referência CENTRO_RESULTADO_DETALHE  |
| `ID_TABELA_DCIP` | int | YES | MUL | Identificador dos códigos da tabela de DCIP(Demonstrativo de Créditos Informados Previamente), referência VIASOFT.TABELA_DCIP |
| `ORIGEM_CREDITO` | enum('1','16','17','18','19','3','13','14') | YES |  | Origem do crédito: 1- Autorização de Utilização de Crédito - AUC; 16  - Autorização Gerada a Partir do Envio do DCIP de Crédito de Imposto Retido; 17  - Autorização Gerada a Partir do Envio do DCIP Crédito Transferível Relativo à Exportação; 18 - Autorização Gerada a Partir do Envio do DCIP Crédito Transferível Relativo à Saída Isenta; 19 - Autorização Gerada a Partir do Envio do DCIP Crédito Transferível Relativo à Saída Isenta; 3 - Autorização Gerada a Partir do "Sistema de Apuração e Controle dos Créditos de Ressarcimento e Restituição do ICMS Retido por Substituição Tributária; 13 - Autorização Gerada a partir do Sistema de Apuração e Controle dos Créditos de Ressarcimento e Restituição do ICMS Retido por Substituição Tributária; 14 - Autorização Gerada a Partir do Envio do Demonstrativo de Crédito Informado Previamente - DCIP; |
| `NUMERO_AUTORIZACAO_ESPECIAL` | varchar(15) | YES |  | Número da autorização do crédito que o Sefaz irá disponibilizar e o usuário irá preencherá manualmente |

**Chaves estrangeiras:**

- `ID_AJUSTE_DEBITO_CREDITO` → `AJUSTE_DEBITO_CREDITO.ID_AJUSTE_DEBITO_CREDITO`
- `ID_CENTRO_RESULTADO_DETALHE` → `CENTRO_RESULTADO_DETALHE.ID_CENTRO_RESULTADO_DETALHE`
- `ID_CODIGO_AJUSTE_APURACAO_ICMS` → `CODIGO_AJUSTE_APURACAO_ICMS.ID_CODIGO_AJUSTE_APURACAO_ICMS`
- `ID_PLANO_CONTA_ANALITICA` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`
- `ID_TABELA_DCIP` → `TABELA_DCIP.ID_TABELA_DCIP`

## AJUSTE_APURACAO_IPI

Tabela utilizada para armazenar os ajustes de apuração de IPI

Linhas (estimativa): 3

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_AJUSTE_APURACAO_IPI` | int | NO | PRI | Identificador sequencial do registro |
| `ID_AJUSTE_DEBITO_CREDITO` | int | NO | MUL | Identificador do ajuste de débito e crédito, referência AJUSTE_DEBITO_CREDITO |
| `ID_CODIGO_AJUSTE_APURACAO_IPI` | int | NO | MUL | Identificador do código de ajuste de apuração de IPI, referência VIASOFT.CODIGO_AJUSTE_APURACAO_IPI |
| `ID_PLANO_CONTA_ANALITICA` | smallint | YES | MUL | Identificador da analítica de ajuste de IPI, referência PLANO_CONTA_ANALITICA |
| `TIPO_AJUSTE` | enum('OUTROS_DEBITOS','ESTORNO_CREDITOS','OUTROS_CREDITOS','RESSARCIMENTO','CREDITO_PRESUMIDO') | NO |  | Tipo de Ajuste: 1 - Outros Débitos; 2 - Estorno de Créditos; 3 - Outros Créditos; 4 - Ressarcimento; 5 - Crédito Presumido; |
| `VALOR_AJUSTE` | decimal(15,2) | NO |  | Valor do ajuste de apuração de IPI |
| `ORIGEM_PROCESSO` | enum('JUDICIAL','ADMINISTRATIVO','PER_DCOMP','DOCUMENTO_FISCAL','OUTROS') | YES |  | Identificador da origem do processo: 1-Processo Judicial; 2-Processo Administrativo; 3-PER/DCOMP; 4–Documento Fiscal; 5–Outros |
| `NUMERO_PROCESSO` | varchar(9) | YES |  | Número do processo judicial, administrativo, PER/DCOMP ou outros. Quando se tratar de ajuste de documento fiscal, esta campo será nulo |
| `HISTORICO` | varchar(350) | YES |  | Histórico do ajuste de apuração do IPI |
| `ID_CENTRO_RESULTADO_DETALHE` | int | YES | MUL | Identificador do centro de resultado detalhe para o ajuste da apuração de ipi, referência CENTRO_RESULTADO_DETALHE  |

**Chaves estrangeiras:**

- `ID_AJUSTE_DEBITO_CREDITO` → `AJUSTE_DEBITO_CREDITO.ID_AJUSTE_DEBITO_CREDITO`
- `ID_CENTRO_RESULTADO_DETALHE` → `CENTRO_RESULTADO_DETALHE.ID_CENTRO_RESULTADO_DETALHE`
- `ID_CODIGO_AJUSTE_APURACAO_IPI` → `CODIGO_AJUSTE_APURACAO_IPI.ID_CODIGO_AJUSTE_APURACAO_IPI`
- `ID_PLANO_CONTA_ANALITICA` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`

## AJUSTE_APURACAO_PIS_PASEP

Tabela utilizada para armazenar os ajustes da apuração do PIS/PASEP

Linhas (estimativa): 9

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_AJUSTE_APURACAO_PIS_PASEP` | int | NO | PRI | Identificador sequencial do registro |
| `ID_AJUSTE_DEBITO_CREDITO` | int | NO | MUL | dentificador do ajuste de débito e crédito, referência AJUSTE_DEBITO_CREDITO |
| `ID_CODIGO_AJUSTE_PIS_COFINS` | int | NO | MUL | Identificador do código de ajuste de pis/cofins, referência VIASOFT.CODIGO_AJUSTE_PIS_COFINS |
| `ID_PLANO_CONTA_ANALITICA` | smallint | YES | MUL | Identificador da analítica de ajuste de PIS/PASEP, referência PLANO_CONTA_ANALITICA |
| `TIPO_AJUSTE` | enum('REDUCAO','ACRESCIMO') | NO |  | Tipo do ajuste: 1-Débito e 2- Crédito |
| `VALOR_AJUSTE` | decimal(15,2) | NO |  | Valor do ajuste de PIS/PASEP apurado |
| `NUMERO_DOCUMENTO` | varchar(50) | YES |  | Número do documento, processo ou ato concessório ao qual o ajuste está vinculado, se houver |
| `DESCRICAO_AJUSTE` | varchar(50) | YES |  | Descrição resumida do ajuste |
| `DATA_AJUSTE` | date | YES |  | Data de referência do ajuste |
| `ID_CENTRO_RESULTADO_DETALHE` | int | YES | MUL | Identificador do centro de resultado detalhe para o ajuste da apuração de pis/pasep, referência CENTRO_RESULTADO_DETALHE  |

**Chaves estrangeiras:**

- `ID_AJUSTE_DEBITO_CREDITO` → `AJUSTE_DEBITO_CREDITO.ID_AJUSTE_DEBITO_CREDITO`
- `ID_CENTRO_RESULTADO_DETALHE` → `CENTRO_RESULTADO_DETALHE.ID_CENTRO_RESULTADO_DETALHE`
- `ID_CODIGO_AJUSTE_PIS_COFINS` → `CODIGO_AJUSTE_PIS_COFINS.ID_CODIGO_AJUSTE_PIS_COFINS`
- `ID_PLANO_CONTA_ANALITICA` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`

## AJUSTE_APURACAO_COFINS

Tabela utilizada para armazenar os ajustes da apuração do COFINS

Linhas (estimativa): 5

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_AJUSTE_APURACAO_COFINS` | int | NO | PRI | Identificador sequencial do registro |
| `ID_AJUSTE_DEBITO_CREDITO` | int | NO | MUL | dentificador do ajuste de débito e crédito, referência AJUSTE_DEBITO_CREDITO |
| `ID_CODIGO_AJUSTE_PIS_COFINS` | int | NO | MUL | Identificador do código de ajuste de PIS/COFINS, referência VIASOFT.CODIGO_AJUSTE_PIS_COFINS |
| `ID_PLANO_CONTA_ANALITICA` | smallint | YES | MUL | Identificador da analítica de ajuste de COFINS, referência PLANO_CONTA_ANALITICA |
| `TIPO_AJUSTE` | enum('REDUCAO','ACRESCIMO') | NO |  | Tipo do ajuste: 1-Débito e 2- Crédito |
| `VALOR_AJUSTE` | decimal(15,2) | NO |  | Valor do ajuste de COFINS apurado |
| `NUMERO_DOCUMENTO` | varchar(50) | YES |  | Número do documento, processo ou ato concessório ao qual o ajuste está vinculado, se houver |
| `DESCRICAO_AJUSTE` | varchar(50) | YES |  | Descrição resumida do ajuste |
| `DATA_AJUSTE` | date | YES |  | Data de referência do ajuste |
| `ID_CENTRO_RESULTADO_DETALHE` | int | YES | MUL | Identificador do centro de resultado detalhe para o ajuste da apuração de cofins, referência CENTRO_RESULTADO_DETALHE  |

**Chaves estrangeiras:**

- `ID_AJUSTE_DEBITO_CREDITO` → `AJUSTE_DEBITO_CREDITO.ID_AJUSTE_DEBITO_CREDITO`
- `ID_CENTRO_RESULTADO_DETALHE` → `CENTRO_RESULTADO_DETALHE.ID_CENTRO_RESULTADO_DETALHE`
- `ID_CODIGO_AJUSTE_PIS_COFINS` → `CODIGO_AJUSTE_PIS_COFINS.ID_CODIGO_AJUSTE_PIS_COFINS`
- `ID_PLANO_CONTA_ANALITICA` → `PLANO_CONTA_ANALITICA.ID_PLANO_CONTA_ANALITICA`
