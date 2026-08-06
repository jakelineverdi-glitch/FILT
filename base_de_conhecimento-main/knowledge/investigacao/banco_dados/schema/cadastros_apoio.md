# Cadastros de Apoio

Schema extraído do banco `CLIENTE_100731`.

## PESSOA

Tabela utilizada para cadastro de pessoa física e jurídica

Linhas (estimativa): 13.679

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_PESSOA` | int | NO | PRI | Identificador sequencial do registro |
| `NOME` | varchar(100) | YES | MUL |  |
| `IDENTIFICACAO` | varchar(14) | NO | UNI | CNPJ ou CPF ou RUC para pessoa física ou jurídica, RUC é o registro único do contribuinte no Paraguai |
| `EH_PESSOA_FISICA` | bit(1) | NO |  | Identifica se é pessoa fisica(1) ou jurídica(0) |
| `EH_FORNECEDOR` | bit(1) | NO |  | Identifica se a pessoa é fornecedor ou não |
| `EH_MOTORISTA` | bit(1) | NO |  | identifica se a pessoa é motorista(1) ou não(0) |
| `EH_CONSUMIDOR_FINAL` | bit(1) | YES |  | Campo responsável por identificar uma pessoa com configuração de consumidor final. |
| `EH_ARMAZENADOR` | bit(1) | YES |  | Campo responsável por identificar uma pessoa com atribuição de armazenador. |
| `EH_MED_VETERINARIO` | bit(1) | YES |  | Campo responsável por identificar uma pessoa com atribuição de médico veterinário |
| `CRMV` | varchar(20) | YES |  | CRMV do médico veterinário associado à pessoa |
| `DATA_CADASTRO` | date | NO |  | Data de cadastro da pessoa |
| `DATA_NASCIMENTO` | date | YES |  | Data de nascimento da pessoa |
| `ID_PAIS` | smallint | NO | MUL | Identificador do país da pessoa(caso a pessoa tenha endereço em outro país, não precisará de outras informação que são obrigatórias no caso de a pessoa ser brasileira), referência VIASOFT.PAIS |
| `NUMERO_REGISTRO_CNH` | varchar(11) | YES |  | Número de registro da carteira nacional de habilitação |
| `ID_CIDADE_CNH` | int | YES | MUL | Identificador da cidade da carteira nacional de habilitação, referência VIASOFT.CIDADE |
| `DATA_VALIDADE_CNH` | date | YES |  | Data de validade da carteira nacional de habilitação |
| `CATEGORIA_CNH` | enum('A','B','C','D','E','AB','AC','AD','AE','ACC') | YES |  | Categorias da carteira nacional de habilitação |
| `DATA_REVISAO_LIMITE_CREDITO` | date | YES |  | Data da próxima revisão do limite de crédito da pessoa |
| `VALOR_LIMITE_CREDITO` | decimal(15,2) | YES |  | Valor do limite de crédito da pessoa |
| `VALOR_UTILIZADO_LIMITE_CREDITO` | decimal(15,2) | YES |  | Valor já utilizado do limite de crédito da pessoa |
| `ID_GRUPO_LIMITE_CREDITO` | int | YES | MUL | Identificador do grupo de limite de crédito, da tabela GRUPO_LIMITE_CREDITO |
| `PERCENTUAL_GRUPO_LIMITE_CREDITO` | decimal(5,2) | YES |  | Percentual que a pessoa poderá usar do limite de crédito do grupo vinculado a ela |
| `INATIVO` | bit(1) | NO |  | Pessoa ativa(0) ou inativa(1) |
| `VERSAO_REGISTRO` | smallint | YES |  | Versão do registro, usado para controlar concorência |
| `EH_RESPONSAVEL_TECNICO_REAG` | bit(1) | NO |  | Identifica se a pessoa é a responsável técnico do REAG(Engenheiro agrônomo ou Técnico agrícola)(1) ou não (0) |
| `EH_CONSULENTE` | bit(1) | NO |  |  |
| `CREA_CFTA` | varchar(15) | YES |  | Número de registro no CREA-Conselho Regional de Engenharia e Agronomia ou CFTA-Conselho Federal dos Técnicos Agrícolas |
| `TITULO_RESPONSAVEL_TECNICO_REAG` | enum('ENGENHEIRO_AGRONOMO','TECNICO_AGRICOLA') | YES |  | Identifica o título do engenheiro, 1-Engenheiro Agrônomo; 2-Técnico Agrícola |
| `RNTRC` | varchar(8) | YES |  | Registro Nacional de Transportadores Rodoviários de Carga |
| `EH_TRANSPORTADORA` | bit(1) | NO |  | Identifica se a pessoa é transportadora(1) ou não(0) |
| `EH_VENDEDOR` | bit(1) | NO |  | Identifica se a pessoa é vendedor(1) ou nâo(0) |
| `EH_CONTADOR` | bit(1) | NO |  | Identifica se a pessoa é a responsável pela empresa |
| `CRC` | varchar(15) | YES |  | Número do registro no Conselho Regional de Contabilidade |
| `ID_UF` | smallint | YES | MUL |  |
| `CODIGO_PESSOA` | int | YES |  | Identificador do codigo da pessoa vindo de outro sistema |
| `EH_EMPREGADO` | bit(1) | YES |  | Identifica se a pessoa é um empregado(1) ou não(0) |
| `REGIME_TRIBUTARIO` | enum('LUCRO_REAL','LUCRO_PRESUMIDO','LUCRO_SIMPLES_NACIONAL','LUCRO_SIMPLES_NACIONAL_SUBLIMITE','OUTROS') | YES |  |  |
| `EH_REVENDEDOR` | bit(1) | NO |  | Identifica se o cliente é revendedor ou não para que sejam aplicadas as validações da ADAPAR |
| `NUMERO_REGISTRO_ADAPAR` | varchar(10) | YES |  | Número do registro do ADAPAR para consultar as informações do cliente no site da ADAPAR |
| `DATA_VALIDADE_ADAPAR` | date | YES |  | Data de validade do registro ADAPAR |
| `CAEPF` | varchar(14) | YES |  | Cadastro de Atividade Econômica da Pessoa Física |
| `DATA_HORA_ULTIMA_ALTERACAO` | datetime | YES |  | Data e hora da última alteração da pessoa |
| `ID_FORMA_PAGAMENTO` | smallint | YES | MUL | Identificador da forma de pagamento padrão que será utilizada pelo fornecedor, referência FORMA_PAGAMENTO |
| `ID_FORMA_PARCELAMENTO` | int | YES | MUL | Identificador da forma de parcelamento padrão que será utilizada pelo fornecedor, referência FORMA_PARCELAMENTO |
| `EH_CLIENTE` | bit(1) | NO |  | Identifica se a pessoa é cliente, por padrão todos as pessoas são cliente |
| `NUMERO_CIDASC` | int | YES |  | Número do cadastro do profissional habilitado no CIDASC |
| `IDENTIFICACAO_FISCAL_SPED_REINF` | enum('BENEFICIARIO_COM_NIF','BENEFICIARIO_DISPENSA_NIF','PAIS_NAO_EXIGE_NIF') | YES |  | Identificação fiscal para SPED Reinf |
| `NUMERO_IDENTIFICACAO_FISCAL` | varchar(30) | YES |  | Número de identificação fiscal |
| `ID_FORMA_TRIBUTACAO` | int | YES | MUL | Forma de tributação |
| `ID_INFORMACOES_RELATIVAS` | int | YES | MUL | Informações relativas |
| `HASH_PRODUTOR_RURAL_MOBILE` | varchar(36) | YES | UNI | Hash identificador da pessoa utilizado no mobile |
| `NUMERO_REGISTRO_CIDASC` | varchar(50) | YES |  | Número de registro no CIDASC do responsável técnico |
| `LOGIN_SIGEN` | varchar(200) | YES |  | Login SIGEN do responsável técnico |
| `SENHA_SIGEN` | varchar(200) | YES |  | Senha SIGEN do responsável técnico |
| `ULTIMA_RECEITA_EMITIDA_NESTE_ANO` | varchar(50) | YES |  | Última receita emitida neste ano pelo responsável técnico |
| `CODIGO_PESSOA_CRM` | bigint | YES |  | Código da pessoa no CRM |
| `DATA_HORA_ATUALIZACAO_CRM` | datetime | YES |  | Data e hora da última atualização da pessoa no CRM |
| `ANONIMIZAR_DADOS` | bit(1) | YES |  | Indica se os dados da pessoa devem ser anonimizados |
| `ULTIMA_RECEITA_EMITIDA_SC` | bigint | YES |  | Ultima receita emitida para sc por responsável técnico |
| `NUMERO_ADAPAR` | varchar(30) | YES |  | Número ADAPAR |
| `VALIDADE_ADAPAR` | date | YES |  | Data ADAPAR |
| `DATA_VALIDADE_REGISTRO_CIDASC` | date | YES |  | Data de validade do registro CIDASC |
| `OBSERVACOES_GERAIS` | text | YES |  | Observações gerais |
| `EH_SEGURADORA` | tinyint(1) | YES |  | Atribuição de Seguradora da Pessoa para emissão de CTe e outros documentos |

**Chaves estrangeiras:**

- `ID_CIDADE_CNH` → `CIDADE.ID_CIDADE`
- `ID_FORMA_PAGAMENTO` → `FORMA_PAGAMENTO.ID_FORMA_PAGAMENTO`
- `ID_FORMA_PARCELAMENTO` → `FORMA_PARCELAMENTO.ID_FORMA_PARCELAMENTO`
- `ID_GRUPO_LIMITE_CREDITO` → `GRUPO_LIMITE_CREDITO.ID_GRUPO_LIMITE_CREDITO`
- `ID_FORMA_TRIBUTACAO` → `FORMA_TRIBUTACAO.ID_FORMA_TRIBUTACAO`
- `ID_INFORMACOES_RELATIVAS` → `INFORMACOES_RELATIVAS.ID_INFORMACAO_RELATIVA`
- `ID_PAIS` → `PAIS.ID_PAIS`
- `ID_UF` → `UF.ID_UF`

## ITEM

Tabela utilizada para armazenar o cadastro dos itens

Linhas (estimativa): 3.625

| Coluna | Tipo | Nulo? | Chave | Comentário |
|---|---|---|---|---|
| `ID_ITEM` | int | NO | PRI | Identificador sequencial de produto |
| `DESCRICAO` | varchar(120) | NO | MUL | Descrição do produto ou serviço |
| `ID_UNIDADE_MEDIDA` | smallint | YES | MUL | Identificador da unidade de medida, da tabela VIASOFT.UNIDADE_MEDIDA |
| `ID_TIPO_ITEM` | smallint | NO | MUL | Identificador do tipo de item, da table VIASOFT.TIPO_ITEM |
| `ID_NCM` | int | YES | MUL | Identificador do NCM, referência VIASOFT.NCM |
| `CODIGO_EXCECAO_NCM` | varchar(3) | YES |  | Código de exceção do NCM |
| `ID_CEST` | int | YES | MUL | Identificador do código específicador da substituição tributária, referência VIASOFT.CEST |
| `ID_GENERO_ITEM` | smallint | YES | MUL | Identificador do gênero do item, referência VIASOFT.GENERO_ITEM |
| `ALIQUOTA_ICMS` | decimal(5,2) | YES |  | Aliquota de ICMS padrão para o item, será enviado para o SPED |
| `ID_ORIGEM_MERCADORIA` | tinyint | YES | MUL | Identificador da origem da mercadoria, referência VIASOFT.ORIGEM_MERCADORIA |
| `ID_TRIBUTACAO_ICMS` | int | YES | MUL | Identificador do cabeçalho da tributação para ICMS, da tabela TRIBUTACAO |
| `ID_TRIBUTACAO_PIS_COFINS` | int | YES | MUL | Identificador do cabeçalho da tributação para PIS/CONFINS, da tabela TRIBUTACAO |
| `ID_TRIBUTACAO_IPI` | int | YES | MUL | Identificador do cabeçalho da tributação para IPI, da tabela TRIBUTACAO |
| `ID_TRIBUTACAO_ISS` | int | YES | MUL | Identificador do cabeçalho da tributação para ISS, da tabela TRIBUTACAO |
| `ID_TRIBUTACAO_FUNRURAL` | int | YES | MUL | Identificador do cabeçalho da tributação para FUNRURAL, referência TRIBUTACAO |
| `ID_TRIBUTACAO_RETIDOS` | int | YES | MUL | Identificador do cabeçalho da tributação para RETIDOS, da tabela TRIBUTACAO |
| `ID_TRIBUTACAO_ROYALTIES` | int | YES | MUL | Identificador da tributação de royalties, referênces TRIBUTACAO |
| `ID_CST_IBS_CBS` | bigint | YES | MUL | Identificador do CST IBS/CBS, referência VIASOFT.CST_IBS_CBS |
| `ID_CLASSIFICACAO_TRIBUTARIA_IBS_CBS` | bigint | YES | MUL | Identificador da Classificação Tributária IBS/CBS, referência VIASOFT.CLASSIFICACAO_TRIBUTARIA_IBS_CBS |
| `DATA_CADASTRO` | date | YES |  | Data de cadastro do item |
| `EH_AGROTOXICO` | bit(1) | NO |  | Define se o item é um agrotóxico |
| `ID_REAG_AGROTOXICO` | int | YES | MUL | Identificador do agrotóxico relacionado ao item, referência VIASOFT.REAG_AGROTOXICO |
| `ID_REAG_TIPO_APLICACAO` | int | YES | MUL | Identificador do tipo de aplicação do agrotóxico, referência VIASOFT.REAG_TIPO_APLICACAO |
| `ID_MARCA_ITEM` | int | YES | MUL | Identificador da marca do item, referência MARCA_ITEM |
| `ID_CODIGO_SERVICO_MUNICIPAL` | int | YES | MUL | Identificador do código de serviço municipal que será vinculado a um item, referência VIASOFT.CODIGO_SERVICO_MUNICIPAL |
| `QUANTIDADE_MULTIPLA` | decimal(15,4) | YES |  | Campo utilizado para informar a quantidade múltipla para movimentação do item |
| `TIPO_SERVICO` | enum('100000001','100000002','100000003','100000004','100000005','100000006','100000007','100000008','100000009','100000010','100000011','100000012','100000013','100000014','100000015','100000016','100000017','100000018','100000019','100000020','100000021','100000022','100000023','100000024','100000025','100000026','100000027','100000028','100000029','100000030','100000031') | YES |  | Tipo do serviço contratado o qual rendeu a retenção, tipo com final: 01 Limpeza, conservação ou zeladoria;02 Vigilância ou segurança;03 Construção civil;04 Serviços de natureza rural;05 Digitação;06 Preparação de dados para processamento;07 Acabamento;08 Embalagem;09 Acondicionamento;10 Cobrança;11 Coleta ou reciclagem de lixo ou de resíduos;12 Copa;13 Hotelaria;14 Corte ou ligação de serviços públicos;15 Distribuição;16 Treinamento e ensino;17 Entrega de contas e de documentos;18 Ligação de medidores;19 Leitura de medidores;20 Manutenção de instalações, de máquinas ou de equipamentos;21 Montagem;22 Operação de máquinas, de equipamentos e de veículos;23 Operação de pedágio ou de terminal de transporte;24 Operação de transporte de passageiros;25 Portaria, recepção ou ascensorista;26 Recepção, triagem ou movimentação de materiais;27 Promoção de vendas ou de eventos;28 Secretaria e expediente;29 Saúde;30 Telefonia ou telemarketing;31 Trabalho temporário na forma da Lei nº 6.019, de janeiro de 1974; |
| `PESO_LIQUIDO` | decimal(15,2) | YES |  | Peso líquido do item |
| `PESO_BRUTO` | decimal(15,2) | YES |  | Peso bruto do item |
| `DATA_HORA_ULTIMA_ALTERACAO` | datetime | YES |  | Data e hora da última alteração do item |
| `VERSAO_REGISTRO` | smallint | YES |  | Versão do registro, utilizado para controlar concorência |
| `EH_MEDICAMENTO` | bit(1) | NO |  | Define se um item é medicamento, utilizado na emissão da nota fiscal |
| `TIPO_MATERIAL_EMBALAGEM` | enum('ACO','ALUMINIO','PLASTICO','IBC','FLEXIVEL') | YES |  | Tipo de material da embalagem do desensivo. Descrição: 1. Aço; 2. Alumínio; 3. Plástico; 4. IBC; 5. Flexível. |
| `CARACTERISTICA_EMBALAGEM` | enum('LAVAVEL','NAO_LAVAVEL') | YES |  | Caracteristica da embalagem do desensivo. Descrição: 1. Lavável; 2. Não Lavável. |
| `ID_PRODUTO_AUTORIZADO_SISDEV` | varchar(15) | YES |  | Campo responsável por identificar o produto autorizado sisdev |
| `ID_NATUREZA_RENDIMENTOS` | int | YES | MUL | Natureza do rendimento |
| `HASH_PRODUTOR_RURAL_MOBILE` | varchar(36) | YES | UNI | Hash identificador do item utilizado no mobile |
| `COD_EMBALAGEM_SICCA` | int | YES |  | Código da embalagem do SICCA |
| `CODIGO_EMBALAGEM_SIGEN` | int | YES | MUL | Código da embalagem do SIGEN |
| `QUANTIDADE_MULTIPLA_AGROTOXICO` | decimal(15,4) | YES |  | Campo utilizado para indicar a quantidade de litros, quilos ou gramas presente em uma embalagem comercializada do item. |
| `ID_ITEM_CONFIGURACAO_TRIBUTARIA_IBS_CBS` | bigint | YES | MUL | FK para ITEM_CONFIGURACAO_TRIBUTARIA_IBS_CBS |
| `ID_SIGEN_EMBALAGEM` | int | YES | MUL | FK para VIASOFT.SIGEN_EMBALAGEM |
| `MATERIAL_EMBALAGEM_ADAPEC` | enum('PLASTICAS','METALICAS','VIDROS','CELULOSICAS','FLEXIVEIS') | YES |  | Tipo de embalagem para ADAPEC. Descrição: 1. Plásticas; 2. Metálicas; 3. Vidros; 4. Celulósicas; 5. Flexíveis. |
| `EH_SEMENTE` | bit(1) | YES |  | Define se o item é semente |
| `CAMINHO_IMAGEM` | varchar(255) | YES |  | Caminho relativo da imagem do item no storage |

**Chaves estrangeiras:**

- `ID_CEST` → `CEST.ID_CEST`
- `ID_CLASSIFICACAO_TRIBUTARIA_IBS_CBS` → `CLASSIFICACAO_TRIBUTARIA_IBS_CBS.ID_CLASSIFICACAO_TRIBUTARIA_IBS_CBS`
- `ID_CODIGO_SERVICO_MUNICIPAL` → `CODIGO_SERVICO_MUNICIPAL.ID_CODIGO_SERVICO_MUNICIPAL`
- `ID_ITEM_CONFIGURACAO_TRIBUTARIA_IBS_CBS` → `ITEM_CONFIGURACAO_TRIBUTARIA_IBS_CBS.ID_ITEM_CONFIGURACAO_TRIBUTARIA_IBS_CBS`
- `ID_CST_IBS_CBS` → `CST_IBS_CBS.ID_CST_IBS_CBS`
- `CODIGO_EMBALAGEM_SIGEN` → `SIGEN_EMBALAGEM.CODIGO_SIGEN`
- `ID_GENERO_ITEM` → `GENERO_ITEM.ID_GENERO_ITEM`
- `ID_NATUREZA_RENDIMENTOS` → `NATUREZA_RENDIMENTOS.ID_NATUREZA_RENDIMENTOS`
- `ID_SIGEN_EMBALAGEM` → `SIGEN_EMBALAGEM.ID_SIGEN_EMBALAGEM`
- `ID_MARCA_ITEM` → `MARCA_ITEM.ID_MARCA_ITEM`
- `ID_NCM` → `NCM.ID_NCM`
- `ID_ORIGEM_MERCADORIA` → `ORIGEM_MERCADORIA.ID_ORIGEM_MERCADORIA`
- `ID_REAG_AGROTOXICO` → `REAG_AGROTOXICO.ID_REAG_AGROTOXICO`
- `ID_REAG_TIPO_APLICACAO` → `REAG_TIPO_APLICACAO.ID_REAG_TIPO_APLICACAO`
- `CODIGO_EMBALAGEM_SIGEN` → `SIGEN_EMBALAGEM.CODIGO_SIGEN`
- `ID_TIPO_ITEM` → `TIPO_ITEM.ID_TIPO_ITEM`
- `ID_TRIBUTACAO_ICMS` → `TRIBUTACAO.ID_TRIBUTACAO`
- `ID_TRIBUTACAO_PIS_COFINS` → `TRIBUTACAO.ID_TRIBUTACAO`
- `ID_TRIBUTACAO_IPI` → `TRIBUTACAO.ID_TRIBUTACAO`
- `ID_TRIBUTACAO_ISS` → `TRIBUTACAO.ID_TRIBUTACAO`
- `ID_TRIBUTACAO_FUNRURAL` → `TRIBUTACAO.ID_TRIBUTACAO`
- `ID_TRIBUTACAO_RETIDOS` → `TRIBUTACAO.ID_TRIBUTACAO`
- `ID_TRIBUTACAO_ROYALTIES` → `TRIBUTACAO.ID_TRIBUTACAO`
- `ID_UNIDADE_MEDIDA` → `UNIDADE_MEDIDA.ID_UNIDADE_MEDIDA`
