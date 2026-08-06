---
confluence_page_id: 4987933188
confluence_versao: 2
titulo: "Receituário Agronômico » SIG@ (RS)"
status: ativa
sincronizado_em: 2026-08-05T13:27:37
---

# Receituário Agronômico » SIG@ (RS)

Objetivo
As pessoas físicas e jurídicas, sediadas no estado do Rio Grande do Sul, que comercializam defensivos e afins, deverão enviar eletronicamente à Secretaria da Agricultura, Pecuária e Irrigação, por meio do Sistema Integrado de Gestão de Agrotóxicos (SIG@), as informações constantes nas receitas agronômicas, bem como as informações referente às informações de compra e venda dos agrotóxicos e afins. Os comerciantes de defensivos ficam obrigados a enviar os arquivos referentes à compra e venda de defensivos até o último dia da semana subsequente, da emissão da nota fiscal.  Os comerciantes de defensivos também ficam obrigados a enviar os arquivos das receitas agronômicas até o último dia da semana subsequente, do recebimento da mesma. O envio das informações através do SIG@ é de inteira responsabilidade das pessoas físicas ou jurídicas que realizam o comércio de defensivos, o não atendimento do prazo estipulado acarretará em desobediência das determinações do Órgão Estadual de Defesa Sanitária Vegetal - SEAPI. 
Acesso
Processos » Receituário Agronômico » SIG@ (RS)
Índice
1.0 Pré-requisitos
Para realizar o correto envio das informações a Secretária da Agricultura, Pecuária, Produção Sustentável e Irrigação, é necessário garantir que as seguintes informações estejam corretamente preenchidas:
- Na rotina Atualizações Automáticas » Receituário Agronômico » Diagnóstico garantir que na aba “Integrações” o campo “SIG@ (RS)” deve estar preenchido com o código do diagnóstico conforme presente na tabela Pesquisa de dados para upload; 
- Na rotina Atualizações Automáticas » Receituário Agronômico » Culturas garantir que na aba “Integrações” o campo “SIG@ (RS)” deve estar preenchido com o código da cultura conforme presente na tabela Pesquisa de dados para upload; 
- Na rotina Atualizações Automáticas » Receituário Agronômico » Defensivo garantir que na aba “Integrações” o campo “SIG@ (RS)” deve estar preenchido com o código do defensivo conforme presente na tabela Pesquisa de dados para upload; 
- Na rotina Atualizações Automáticas » Receituário Agronômico » Unidade para Dose garantir que na aba “Integrações” o campo “SIG@ (RS)” deve estar preenchido com o código da unidade para dose conforme presente na tabela Pesquisa de dados para upload; 
- Na rotina Atualizações Automáticas » Receituário Agronômico » Receituário Padrão garantir que na aba “Integrações” o campo “Medida de área SIG@ (RS)” deve estar preenchido com o código da medida da área conforme presente na tabela Pesquisa de dados para upload; 
- Na rotina Cadastros » Itens » Embalagem garantir que na aba “Integrações” o campo “Embalagem SIG@” deve estar preenchido com o código da embalagem conforme presente na tabela Pesquisa de dados para upload; 
- Na rotina Configurações » Receituário Agronômico o campo “Registro SEAPI” deve estar preenchido com o número de registro da empresa no SEAPI; 
2.0 Aplicação dos filtros
Ao acessar a rotina, o usuário será encaminhado automaticamente para uma tela de filtro. Esta etapa é essencial para definir os critérios que irão determinar quais receituários serão incluídos no arquivo a ser gerado. A correta definição dos filtros impacta diretamente na exatidão e na conformidade do arquivo gerado. No filtro haverá os seguintes campos:
- “Empresa”: Refere-se à razão social ou identificação da empresa que está gerando o arquivo. Essa empresa deve estar cadastrada no sistema com CNPJ ativo e estar associada a um ou mais estabelecimentos. Campo não obrigatório;
- “Estabelecimento”: Representa a unidade da empresa responsável pela emissão dos receituários. Pode ser uma filial, matriz, entre outros. A seleção correta do estabelecimento garante que os dados do CNPJ estarão em conformidade com a geração do arquivo. Campo obrigatório;
- “Data inicial”: Informa o início do intervalo de tempo a ser considerado na geração do arquivo. Somente receituários emitidos a partir dessa data serão incluídos. Campo obrigatório;
- “Data final”: Informa o fim do intervalo de tempo considerado. Apenas receituários emitidos até essa data serão considerados para a geração. Campo obrigatório;
- “Gerar arquivo de receitas por”: Campo fundamental para definir qual será a entidade responsável no arquivo gerado:
- “CNPJ (Estabelecimento)”: Gera o arquivo com base nos dados da empresa, utilizando o CNPJ do estabelecimento selecionado. O CPF utilizado será do usuário logado no sistema;
- “CPF (Responsável técnico)”: Gera o arquivo com base nos dados do profissional agrônomo. Exige que o responsável técnico seja selecionado no campo abaixo;
- “Responsável técnico”: Quando o tipo de geração for "por CPF", é obrigatório selecionar o agrônomo ou técnico agrícola responsável pelas recomendações técnicas. O sistema validará se esse profissional está cadastrado com CPF, CREA/CFTA e registro ativo. O arquivo será gerado sob a sua responsabilidade. O campo é opcional para a opção CNPJ (Estabelecimento).
[conteúdo visual omitido — ver página/tarefa original]
2.1 Dados apresentados
Após a filtragem, será exibida uma tabela com todas as notas fiscais encontradas dentro do período e dos critérios informados, que possuem item defensivo agrícola. Essa visualização permite uma prévia completa dos dados que comporão o arquivo gerado, oferecendo segurança e transparência ao processo. Campos apresentados na tela:
- “Nota Fiscal”: Exibe o número da nota fiscal vinculada ao receituário;
- “Natureza de Operação”: Indica a natureza da operação associada à nota fiscal;
- “UF”: Unidade federativa (estado) do estabelecimento emissor;
- “Data Emissão NF”: Data de emissão da nota fiscal;
- “CNPJ Emissor”: CNPJ da empresa responsável pela emissão da nota fiscal;
- “Download Arquivos”: Realiza download do arquivos de notas e do arquivo de receitas no formato csv;
[conteúdo visual omitido — ver página/tarefa original]
2.1.1 Dados do receituário agronômico
Cada receituário listado pode ser aberto individualmente, permitindo uma visualização mais detalhada:
- “Código do Defensivo”: Código do defensivo atribuído na tabela Atualizações Automáticas » Receituário Agronômico » Defensivo;
- “Registro MA”: Número do registro no Ministério da Agricultura do defensivo comercializado;
- “Nome do Defensivo”: Nome comercial do defensivo comercializado;
- “Quantidade”: Quantidade comercializada do defensivo naquele receituário;
2.2 Download de Arquivos – Por CNPJ (Estabelecimento)
Quando o filtro estiver configurado para geração por CNPJ (Estabelecimento), o sistema permitirá baixar os seguintes arquivos:
- Arquivo mre_CPF/CNPJ_ddmmaaaahhmmss.csv (Movimento Receituário): Contém os dados dos receituários emitidos no período filtrado. O nome do arquivo será gerado com o CPF do usuário logado.
- Arquivo mlv_CNPJ_ddmmaaaahhmmss (Movimento Livro): Contém as informações de movimentação comercial (quantidades vendidas, produtos, datas). Será gerado com o CNPJ da empresa/estabelecimento selecionado no filtro.
2.3 Download de Arquivos – Por CPF (Por responsável técnico)
Quando o filtro estiver configurado para geração por CPF(Responsável técnico), o sistema permite gerar os mesmos dois arquivos, porém com responsabilidade técnica atribuída ao profissional selecionado no filtro:
- Arquivo mre_CPF/CNPJ_ddmmaaaahhmmss.csv (Movimento Receituário): Contém os dados da recomendação técnica, emitidos pelo profissional agrônomo. Gerado com o CPF do responsável técnico selecionado.
- Arquivo mlv_CNPJ_ddmmaaaahhmmss (Movimento Livro): Contém as informações de venda correspondentes aos receituários do mesmo responsável. Também gerado com o CPF do responsável técnico.
3.0 Arquivo movimento receituário
O upload do arquivo do receituário segue o seguinte formato:
- “Movimentação (receita)”: Contém os dados sobre o responsável técnico que realizou a emissão da receita agronômica;
- “Movimentação (recomendação técnica)”: Contém os dados referente ao produto receitado, cultura, diagnóstico e quantidade receitada; 
Os códigos referente aos campos “Cultura”, “Produto”, “Diagnóstico”, “Unidade da dose”, “Unidade da área a tratar”, “Unidade da quantidade a ser adquirida”, “Município” e “UF” são padronizados e estão disponíveis no link: Pesquisa de dados para upload. 
Durante o processamento do arquivo são executadas validações de padrão do arquivo como validações de regra de negócio que são diferentes para cada upload realizado. Abaixo ambas as validações:
- Validação padrão:
- Nome do arquivo: O arquivo deve estar dentro do padrão estipulado pelo sistema;
- Extensão do arquivo: Deve ser um arquivo com extensão .CSV;
- Validações de regra de negócio - cabeçalho:
- CPF do nome do arquivo deve ser do representante do estabelecimento: O representante do estabelecimento deve ser cadastrado no sistema da SEAPI, e deve representar a empresa de CNPJ inserido no cabeçalho;
- CNPJ: O CNPJ informado deve ser válido e cadastrado no sistema da SEAPI;
- Data inicial e data final (período da movimentação): Data da movimentação inicial não pode ser maior que final. Data inicial e data final (período da movimentação/cabeçalho) não podem ser maiores que a data atual; 
- Período para envio do arquivo: O tempo para envio dos arquivos, ou seja, para se processar o upload, estará disponível durante toda a semana subsequente, até às 00:00h de domingo; 
- Validações de regra de negócio - movimentação receita:
- CPF do responsável técnico: CPF válido e cadastrado no sistema da SEAPI;
- Número ART: ART válida para o emissor da receita;
- Identificação pessoa física e jurídica: Valores devem ser PF para pessoas físicas e PJ para pessoas jurídicas;
- CPF ou CNPJ: Deve ser um CPF/CNPJ válido;
- Município: Código IBGE deve ser de um município cadastrado no sistema da SEAPI;
- Tipo logradouro: Tipo cadastrado no sistema da SEAPI;
- CEP: CEP válido;
- Data de emissão: Data válida e dentro do período definido no cabeçalho;
- Validações de regra de negócio - movimentação recomendação técnica:
- Cultura: Código da cultura cadastrada no sistema da SEAPI;
- Produto: Número de registro do MAPA;
- Diagnóstico: Código do diagnóstico cadastrado no sistema da SEAPI;
- Unidade: Código da unidade cadastrada no sistema da SEAPI;
Abaixo todos os campos enviados no arquivo de movimentação dos receituários:
CAMPO
TIPO
TAMANHO
CABEÇALHO
CNPJ
Numérico
14
Período inicial movimentação
Data (dd/mm/aaaa)
10
Período final movimentação
Data (dd/mm/aaaa)
10
Total de receitas no arquivo
Numérico
10
MOVIMENTAÇÃO - RECEITA
CPF do responsável técnico
Numérico
11
Número da receita
Numérico
10
Número ART
Numérico 
10
Indicação pessoa física ou jurídica
Alfanumérico (PF ou PJ)
2
CPF
Numérico
11
CNPJ
Numérico
14
Nome
Alfanumérico
50
Razão social
Alfanumérico
50
Município (código do IBGE)
Numérico
12
Tipo logradouro
Numérico
5
Logradouro
Alfanumérico
50
Número
Numérico
5
Complemento
Alfanumérico
50
Localidade/Bairro
Alfanumérico
50
CEP
Numérico
8
Data de emissão
Data (dd/mm/aaaa)
10
Número de recomendações técnicas da receita
Numérico
5
MOVIMENTAÇÃO - RECOMENDAÇÕES TÉCNICAS 
Cultura
Numérico
7
Produto (Número de registro no MAPA)
Alfanumérico
20
Diagnóstico
Numérico
5
Dose
Numérico
100
Unidade da dose
Alfanumérico
7
Época de aplicação
Alfanumérico
3000
Área a tratar
Numérico
10,4
Unidade da área a tratar
Numérico
7
Quantidade a ser adquirida
Numérico
10,4
Unidade da quantidade a ser adquirida
Numérico
7
Intervalo de segurança
Alfanumérico
50
Modalidade de aplicação
Alfanumérico
3000
MIP/MEP
Alfanumérico
3000
Observações
Alfanumérico
3000
4.0 Arquivo movimento livro
O upload do arquivo do livro segue o seguinte formato:
- “Cabeçalho”: Contém os dados sobre a empresa que gerou as notas fiscais;
- “Movimentação”: Contém os dados referente a nota fiscal emitida; 
Para as movimentação de todos os produtos defensivos deve ser gerado em um único arquivo. Para cada produto defensivo deverá conter um novo cabeçalho e consequentemente a movimentação do produto. 
Durante o processamento do arquivo são executadas validações padrão do arquivo e validações de regra de negócio que são diferentes para cada upload realizado. Abaixo as validações:
- Validação padrão:
- Nome do arquivo: O arquivo deve estar dentro do padrão estipulado pelo sistema;
- Extensão do arquivo: Deve ser um arquivo com extensão .CSV;
- Validações de regra de negócio - cabeçalho:
- CNPJ do nome do arquivo deve ser igual ao do cabeçalho: A geração do arquivo é único para cada CNPJ, ainda que a empresa tenha filiais, deverá ser um arquivo para cada filial;
- CNPJ: O CNPJ deve ser válido e o empreendimento deve estar cadastrado no sistema da SEAPI;
- Número de registro na SEAPI: O número de registro informado no cabeçalho deve ser o mesmo que consta no certificado de registro da empresa junto a SEAPI;
- Período inicial e final da movimentação: Data da movimentação inicial que não pode ser maior que final. Ambas as datas não podem ser maiores que a data atual;
- Período para envio do arquivo: O tempo para envio dos arquivos, ou seja, para se processar o upload, estará disponível durante toda a semana subsequente, até às 00:00h do domingo;
- Validações de regra de negócio - movimentação:
- Número nota fiscal: Não é permitido nota fiscal com mesmo número para um produto vinculado naquele CNPJ (ex.: duas notas fiscais com o mesmo número para o produto Extrazin vinculado ao CNPJ 88896899000547);
- Série: Número de série da nota fiscal; 
- Data emissão nota fiscal: A data deve estar entre os intervalos do período inicial e final da movimentação; 
- Indicação pessoa física e jurídica: Valores devem ser PF para pessoa física e PJ para pessoa jurídica;
- CPF ou CNPJ: Deve ser um CPF/CNPJ válido. Essa informação deve estar de acordo com a informação contida no campo indicação de pessoa física ou jurídica;
- Tipo logradouro: Logradouro cadastrado no sistema SEAPI (consultar código);
- Logradouro: Endereço da PF ou PJ que está gerando a movimentação dos agrotóxicos (entrada ou saída);
- CEP: CEP válido;
- Município: Código IBGE;
- UF: Código IBGE;
- Indicação de entrada e saída: Valores devem ser “S” para saída e “E” para entrada;
- Número receita: Apenas movimentações de saída (S) podem possuir número de receitas; 
Abaixo relação de todos os campos enviados no arquivo de movimentação do livro de estoque:
CAMPO
TIPO
TAMANHO
OBRIGATORIEDADE
CABEÇALHO
CNPJ da empresa
Numérico
14
Obrigatório
Número do registro na SEAPI
Numérico
10
Obrigatório
Número de registro do produto no MAPA
Alfanumérico
20
Obrigatório
Volume
Numérico
8
Obrigatório
Unidade de medida da embalagem
Alfanumérico
100
Obrigatório
Período inicial movimentação 
Data (dd/mm/aaaa)
10
Obrigatório
Período final movimentação
Data (dd/mm/aaaa)
10
Obrigatório
Total de linhas de movimentação
Numérico
10
Obrigatório
MOVIMENTAÇÃO - ESTOQUE
Número da nota fiscal
Numérico
10
Obrigatório
Série
Numérico
3
Obrigatório
Data de emissão da nota fiscal
Data (dd/mm/aaaa)
10
Obrigatório
Indicação pessoa física ou jurídica 
PF ou PJ
2
Obrigatório
CPF
Numérico
11
Condicional (PF)
CNPJ 
Numérico
14
Condicional (PJ)
Nome 
Alfanumérico
50
Condicional (PF)
Razão social 
Alfanumérico
50
Condicional (PJ)
Tipo logradouro
Numérico
5
Obrigatório
Logradouro
Alfanumérico
50
Obrigatório
Número
Numérico
5
Opcional
Complemento
Alfanumérico
50
Opcional
Localidade/Bairro
Alfanumérico
50
Opcional
CEP
Numérico
8
Opcional
Município (código IBGE)
Numérico
12
Obrigatório
Estado (código IBGE)
Numérico
2
Obrigatório
Indicação de entrada ou saída
Alfanumérico (E ou S)
1
Obrigatório
Número da receita
Numérico
10
Condicional
Quantidade
Numérico
10
Obrigatório
Versão do sistema documentado
Versão
Data
Autor/Revisor
2306
07/06/2023
Autor: Ana Lucia
2505
22/04/2025
Autor: João Ricardo dos Santos
2506
16/06/2025
Autora: Marina Cristina Pissáia
