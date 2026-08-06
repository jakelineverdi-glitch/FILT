---
confluence_page_id: 4987927293
confluence_versao: 2
titulo: "Documentos Fiscais » Importação XML NF-e"
status: ativa
sincronizado_em: 2026-08-05T13:27:20
---

# Documentos Fiscais » Importação XML NF-e

Objetivo
Assegurar que os arquivos XML de Notas Fiscais Eletrônicas (NF-e) sejam corretamente interpretados e integrados ao sistema com precisão e consistência. Essa configuração é essencial devido à flexibilidade do formato XML, que permite representar uma ampla variedade de informações fiscais, variando conforme o modelo, o emitente, e os parâmetros utilizados na geração do documento. A correta parametrização garante o mapeamento adequado dos dados contidos nos arquivos, como produtos, impostos, fornecedores e totais, viabilizando sua utilização em processos internos, como entrada de mercadorias, escrituração fiscal e atualização de cadastros.
Acesso
Configurações » Documentos Fiscais » Importação XML NF-e
Índice
1.0 Pré-requisitos
Não há necessidade de outros cadastros para configurar a importação de XML.
Para acessar a rotina, basta seguir o caminho Configurações » Documentos Fiscais » Importação XML NF-e.
2.0 Seção 'Configuração Geral'
- Tributação de ICMS: Define a origem da informação que será utilizada para aplicar a tributação de ICMS durante a importação do XML da NF-e. Ao selecionar entre as opções ‘XML’ ou ‘Sistema', o sistema aplicará as regras de ICMS conforme a fonte escolhida:
- XML: a tributação será baseada nas informações fiscais presentes no arquivo da nota fiscal eletrônica.
- Sistema: a tributação será aplicada conforme os parâmetros previamente cadastrados no sistema.
Essa configuração afeta exclusivamente o ICMS. Para os tributos PIS e COFINS, o sistema sempre utilizará a tributação definida internamente, independentemente do conteúdo do XML.
- Forma Pagamento: Essa configuração determina a fonte de onde o sistema irá obter a informação sobre a forma de pagamento ao importar o XML da NF-e. A escolha da fonte impacta diretamente no modo como o título financeiro será gerado no sistema. As opções disponíveis são:
- XML: A forma de pagamento será definida com base nas informações contidas no próprio arquivo XML da nota fiscal, conforme especificado nos campos de pagamento e cobrança.
- Cadastro da Pessoa: A forma de pagamento será determinada com base na configuração padrão definida no cadastro do fornecedor ou cliente vinculado à nota fiscal.
- Manual: A forma de pagamento deverá ser informada manualmente pelo usuário após a importação do XML, permitindo controle total sobre esse parâmetro antes da finalização do processo.
- Ratear despesas por valor: Ao habilitar esta opção, o sistema distribuirá automaticamente os valores de despesas acessórias informadas no XML — como frete, seguro e outras — proporcionalmente ao valor de custo de cada item da nota fiscal. Esse rateio ajusta o custo unitário dos produtos, garantindo que o total da nota seja corretamente alocado entre os itens, conforme previsto na legislação fiscal e nos princípios de formação de custo.
- Somar IPI em Outras Despesas: Ao habilitar esta opção, o sistema incluirá o valor do IPI destacado na nota fiscal como parte do total de "Outras Despesas" durante a importação do XML. Essa funcionalidade é útil para compor corretamente o custo de aquisição dos produtos, especialmente em operações em que o IPI não é recuperável ou deve ser incorporado ao custo da mercadoria.
- Somar ICMS-ST em Outras Despesas: Quando esta opção estiver marcada, o sistema adicionará o valor de ICMS Substituição Tributária (ICMS-ST) informado na nota fiscal ao campo de "Outras Despesas", influenciando o cálculo do custo final dos produtos. Essa configuração é recomendada em cenários onde o ICMS-ST não é passível de crédito e deve ser tratado como custo adicional da mercadoria.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção 'Relacionamento CFOP'
Essa configuração permite vincular um CFOP de entrada a um correspondente de saída, e vice-versa, facilitando o tratamento fiscal em operações de retorno, remessa ou movimentações internas. Essa associação é especialmente útil para automatizar a geração de documentos fiscais relacionados, garantindo a correta escrituração e conformidade com a legislação tributária. Ao clicar em 'Adicionar' o sistema exibirá um modal onde os campos deverão ser preenchidos:
- CFOP Saída: Refere-se ao CFOP informado no XML da nota fiscal emitida pelo fornecedor. Com base nesse código, o sistema realizará a associação automática com os parâmetros definidos nesta configuração. Sempre que esse CFOP for identificado durante a importação, os campos vinculados abaixo serão preenchidos conforme os dados previamente configurados, garantindo padronização na escrituração e tratamento fiscal da operação de entrada.
- Operação Fiscal: Corresponde ao CFOP de entrada que será aplicado no sistema com base no CFOP de saída informado no XML da nota fiscal. Essa configuração define qual código de operação fiscal será utilizado na escrituração da nota de entrada, assegurando o correto tratamento tributário e contábil da movimentação conforme a natureza da operação.
- Natureza de Operação: Define o tipo de movimentação representada pelo documento fiscal a ser importado, sendo essencial para classificar corretamente a operação (compra, devolução, bonificação, etc.). A seleção da natureza de operação influencia diretamente na interpretação do XML pelo sistema, determinando regras específicas de contabilização, geração de títulos financeiros, movimentação de estoque e aplicação tributária.
Após preencher os três campos, basta clicar em adicionar para retornar à tela anterior.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Seção 'Relacionamento CST'
Assim como ocorre com o CFOP, o sistema permite a configuração de relacionamentos entre os códigos CST (Código de Situação Tributária), utilizados para determinar o tratamento fiscal de ICMS durante a importação do XML.
Essa funcionalidade possibilita mapear os CSTs recebidos no XML para os códigos correspondentes cadastrados no sistema, garantindo o correto enquadramento tributário dos itens importados.
Ao clicar em 'Adicionar', será exibido um modal onde deverão ser informados os seguintes campos para estabelecer a associação entre os CSTs do documento fiscal e os utilizados internamente pelo sistema.
- Valor IPI: Quando a nota fiscal apresentar valor de IPI destacado, este valor deverá ser alocado em uma das bases de cálculo conforme a configuração:
- Base de ICMS: O valor do IPI será incluído na base de cálculo do ICMS, impactando diretamente o cálculo do imposto devido.
- Valor Outros: O valor do IPI será registrado na base de cálculo destinada a outros impostos ou despesas, conforme critérios específicos do sistema.
- Valor Isento: O valor do IPI será classificado na base de cálculo de operações isentas, não gerando impacto tributário imediato, mas mantendo o controle fiscal adequado. O valor do IPI será classificado na base de cálculo de operações isentas, não gerando impacto tributário imediato, mas mantendo o controle fiscal adequado.
- Valor ICMS ST: O tratamento do valor do ICMS Substituição Tributária (ICMS-ST) seguirá a mesma lógica aplicada ao IPI. É necessário selecionar a base de cálculo na qual o valor do ICMS-ST será incluído, garantindo sua correta composição no cálculo tributário.
- Valor Despesas Diversas: Assim como no caso do ICMS-ST, deve-se definir a base de cálculo em que as despesas acessórias que compõem o total da nota fiscal serão classificadas. Essa configuração assegura que essas despesas sejam corretamente consideradas no cálculo fiscal e contábil.
- CST Saída: Refere-se ao Código de Situação Tributária (CST) do item informado no XML da nota fiscal emitida pelo fornecedor. Com base nesse código, o sistema efetuará a associação automática aos parâmetros configurados, garantindo o correto tratamento tributário na entrada da mercadoria.
- Origem Mercadoria: Identifica a procedência do item, auxiliando na correta classificação fiscal e tributária conforme a legislação vigente. Essa informação é fundamental para definir benefícios fiscais, alíquotas e regimes aplicáveis.
- CST Entrada: Código de Situação Tributária utilizado internamente para registrar a entrada do item, podendo ser configurado para refletir adequadamente a situação fiscal da mercadoria conforme as regras do sistema.
- Natureza de Operação: Classificação da operação fiscal que define a finalidade da movimentação (compra, devolução, bonificação etc.), influenciando a escrituração fiscal, a contabilização e o tratamento tributário no sistema.
Após preencher os três campos, basta clicar em adicionar para retornar à tela anterior.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Seção 'Relacionamento Fornecedor X Produto'
Durante a importação do XML, o sistema realiza automaticamente a associação entre os itens da nota fiscal e os produtos previamente cadastrados no sistema. Uma vez estabelecida essa correspondência, nas próximas importações com o mesmo item, o sistema aplicará automaticamente a associação registrada, eliminando a necessidade de nova configuração manual e garantindo padronização no tratamento dos dados de entrada.
Aqui será apresentado um grid dos itens já associados, e poderá ser editado ou mesmo excluído, 
[conteúdo visual omitido — ver página/tarefa original]
Conforme abaixo, é possível alterar o item, a unidade de medida, a descrição da unidade de medida, ou ainda o fator de conversão (utilizado mais comumente em notas para exportação).
[conteúdo visual omitido — ver página/tarefa original]
Após adicionar as configurações conforme desejado, basta clicar em 'Salvar' para que o sistema aplique a configuração.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2303
13/04/2023
Autor: Ana Lucia
2501
26/05/2025
Revisor: Raquel Trombeta
 
