---
confluence_page_id: 4987936934
confluence_versao: 2
titulo: "Contábil » Lançamentos"
status: ativa
sincronizado_em: 2026-08-05T13:27:49
---

# Contábil » Lançamentos

Objetivo
Os lançamentos contábeis têm por finalidade documentar, de maneira estruturada e acurada, todas as operações financeiras e fiscais de uma empresa (desde receitas e despesas até transferências e ajustes) garantindo não apenas a organização e a rastreabilidade dos dados, mas também a integridade do seu histórico econômico. Esses registros são essenciais para a elaboração de relatórios financeiros confiáveis (como o balanço patrimonial e a demonstração de resultados), apoiar a tomada de decisões estratégicas, atender a obrigações legais e fornecer transparência a investidores, gestores e órgãos fiscalizadores.
Acesso
Processos » Contábil » Lançamentos
Índice
1.0 Pré-requisitos
Para garantir que os lançamentos contábeis sejam feitos corretamente, é necessário que já existam alguns cadastros e configurações prévias. Os cadastros obrigatórios antes de iniciar são:
- Cadastros » Contábil » Plano de Contas: Permite criar, editar e gerenciar o Plano de Contas contábil da empresa, definindo a estrutura hierárquica das contas sintéticas e analíticas utilizadas para registro das operações financeiras e fiscais.
- Cadastros » Contábil » Centro de Resultado: Rotina destinada ao cadastro e gerenciamento de Centros de Resultado, possibilitando o controle e a apuração de receitas, despesas e resultados por área, projeto ou unidade de negócio.
- Configurações » Contábil » Configuração: Tela utilizada para definir parâmetros e regras gerais da contabilidade no sistema, como integração com outros módulos, critérios de contabilização e opções de apuração.
- Configurações » Contábil » Contabilização: Permite configurar e gerenciar as regras de contabilização das operações, vinculando eventos e transações às contas contábeis correspondentes, de forma automática e parametrizada.
2.0 Seção Lançamentos
Nesta rotina, serão exibidos todos os lançamentos contábeis gerados de forma automática pelo sistema, a partir da integração com outras operações registradas no Filt, tais como lançamentos financeiros (como pagamentos, recebimentos e adiantamentos), emissões de notas fiscais (de entrada e saída) e registros de conhecimentos de transporte eletrônico (CT-e). Cada lançamento contábil refletirá, de maneira técnica e estruturada, os impactos patrimoniais e de resultado das transações realizadas, assegurando a consistência entre os módulos operacionais e a contabilidade da organização.
Além dos lançamentos contábeis automáticos, nessa seção, é possível fazer a inclusão de lançamentos manuais. 
Para adicionar clique em “Novo”.
[conteúdo visual omitido — ver página/tarefa original]
A seguinte tela será aberta:
[conteúdo visual omitido — ver página/tarefa original]
- Número de Lançamento: Esse valor será preenchido automaticamente ao salvar o lançamento.
- Data: Informe a data em que ocorreu a movimentação contábil. 
- Origem do Lançamento: Nesse campo deve ser selecionada uma das duas opções: “Manual“ ou “Extemporâneo“. 
- Lançamento Manual: É aquele inserido diretamente pelo usuário dentro do módulo contábil, sem depender de integração com outros módulos do sistema (como financeiro ou fiscal). Ele é usado, por exemplo, para ajustes contábeis, rateios, provisões, ou qualquer movimentação que não tenha uma origem automática.
- Lançamento Extemporâneo: Refere-se a um lançamento contábil registrado fora do período de competência original da transação. Por exemplo: se uma despesa ocorreu em janeiro, mas o lançamento contábil só foi registrado em março, esse lançamento é considerado extemporâneo.
- Data Ocorrência: Quando a “Origem do Lançamento” for definida como “Extemporâneo”, este campo será habilitado para que o usuário informe a data real em que o fato contábil ocorreu, mesmo que o registro esteja sendo feito em um período posterior.
Após preencher esses campos, clique em “Adicionar” para informar os lançamentos.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Sequência do Lançamento
3.1 ´Seção Analítica´
Nesta seção, o usuário deve informar a conta contábil que será utilizada no lançamento. É importante destacar que o sistema oferece flexibilidade para diferentes tipos de lançamentos, permitindo que sejam registrados apenas valores a débito, apenas a crédito, ou ambos simultaneamente (débito e crédito), conforme a natureza da operação contábil que está sendo realizada. Essa configuração assegura o correto tratamento das movimentações contábeis, respeitando os princípios da partida dobrada e a estrutura do plano de contas da empresa.
- Código Reduzido Débito: Nesse campo, pode ser informado o código reduzido da conta contábil.
- Descrição: Aqui é possível buscar a conta contábil pela descrição.
- Código Contábil Débito: Esse campo será preenchido com o código analítico contábil automaticamente, uma vez que informada a conta pelo código reduzido ou descrição.
- Código Reduzido Crédito: Nesse campo, pode ser informado o código reduzido da conta contábil.
- Descrição: Aqui é possível buscar a conta contábil pela descrição.
- Código Contábil Crédito: Esse campo será preenchido com o código analítico contábil automaticamente, uma vez que informada a conta pelo código reduzido ou descrição.
[conteúdo visual omitido — ver página/tarefa original]
Quando a conta contábil selecionada estiver configurada para utilizar controle de contas auxiliares, o sistema habilitará automaticamente um novo card destinado à especificação da conta auxiliar correspondente. Esse recurso é comumente adotado em contas patrimoniais que exigem detalhamento por entidade, como no caso de "Fornecedores a Pagar", em que cada CNPJ com transações associadas (como notas fiscais de compra) é vinculado a uma conta auxiliar distinta. O vínculo entre a conta auxiliar e a entidade é estabelecido por meio do Cadastro de Pessoa, garantindo rastreabilidade e segregação individualizada dos saldos por fornecedor.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar em “Adicionar“ será aberta uma modal, onde será informada a conta no campo “Crédito Auxiliar“, o valor do lançamento no campo “Valor“ e no campo “Complemento“ onde é possível informar alguma descrição complementar sobre o lançamento. Após preencher os campos, basta clicar em salvar. 
[conteúdo visual omitido — ver página/tarefa original]
3.2 ´Centro de Resultados´
- Filial: Ao selecionar a filial, o sistema habilitará automaticamente o campo de seleção do centro de resultados, permitindo a alocação adequada da movimentação contábil. Caso a empresa esteja configurada com apenas um centro de resultado padrão vinculado à filial selecionada, esse valor será atribuído de forma automática ao campo, otimizando o preenchimento e garantindo a correta segmentação gerencial das informações.  Vale lembrar que o “Centro de Resultado” será habilitado conforme a conta informada, podendo ser somente crédito, somente débito ou ambos.
[conteúdo visual omitido — ver página/tarefa original]
3.3 ´Valor´
- Valor: Informar o valor do lançamento contábil. Lembrando que o valor do lançamento deve refletir o somatório dos valores informados nas contas auxiliares.
[conteúdo visual omitido — ver página/tarefa original]
3.4 ´Histórico´
- Histórico: Nesse campo (não obrigatório) é possível selecionar algum dos históricos previamente cadastros no sistema através da rotina Cadastros » Contábil » Histórico Contábil.
- Complemento: Uma vez que a seleção de um histórico não é necessária, o campo Complemento assume esse papel. Essa exigência visa assegurar que o usuário insira uma descrição adicional do lançamento, promovendo a qualidade descritiva e a rastreabilidade das informações contábeis, além de contribuir para a acuracidade e integridade dos registros no processo de escrituração.
[conteúdo visual omitido — ver página/tarefa original]
Após a inclusão de todos os lançamentos contábeis, o usuário deverá acionar o comando Salvar. O sistema validará automaticamente a integridade do lançamento, permitindo sua gravação apenas se os totais de débito e crédito estiverem equilibrados, ou seja, se o campo Diferença apresentar o valor R$ 0,00.
Uma vez salvo, o sistema irá gerar de forma automática um código único de identificação do lançamento contábil, o qual será imutável, garantindo a rastreabilidade, integridade e inviolabilidade do registro dentro da base contábil.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Lançamentos Automáticos
Quando selecionado um lançamento automático, é possível observar algumas diferenças que são apresentadas ao usuário.
- Origem do Lançamento: Em casos de lançamentos automatizados, este campo será preenchido automaticamente com a rotina de origem responsável pela geração do lançamento contábil. A origem pode ser proveniente de diferentes módulos do sistema, como o Financeiro ou o de Notas Fiscais, entre outros, permitindo a identificação precisa do processo operacional que deu origem ao registro contábil.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
4.1 ´Menu três pontos´
[conteúdo visual omitido — ver página/tarefa original]
- Documento de Origem: Ao acionar esta opção, será exibida uma janela modal contendo as informações do documento de origem que deu base à geração do lançamento contábil. Dentro dessa interface, será disponibilizado um link de referência que, ao ser acessado, redirecionará o usuário diretamente para a visualização do documento original no respectivo módulo do sistema, permitindo a rastreabilidade e a análise detalhada da transação que originou o registro.
[conteúdo visual omitido — ver página/tarefa original]
- Alterar: Ao selecionar essa opção, desde que o usuário possua as devidas permissões de acesso, será exibida uma janela modal de confirmação, com o objetivo de alertá-lo quanto à natureza do procedimento a ser realizado. Após a confirmação, o sistema permitirá a edição do lançamento contábil, possibilitando ajustes conforme necessário. A alteração somente poderá ser salva se os valores de débito e crédito estiverem balanceados, ou seja, se a diferença for igual a zero. Esta funcionalidade foi concebida para otimizar o processo de correção de lançamentos, proporcionando ao contador maior agilidade e segurança na manutenção dos registros contábeis.
[conteúdo visual omitido — ver página/tarefa original]
- Excluir: Ao selecionar essa opção, a mesma modal será exibida, a fim de alertar o usuário sobre a exclusão.
[conteúdo visual omitido — ver página/tarefa original]
É importante destacar que, atualmente, o sistema disponibiliza a funcionalidade de Recontabilização exclusivamente para documentos fiscais. Dessa forma, ao realizar alterações ou exclusões de lançamentos contábeis originados a partir de documentos financeiros, é imprescindível redobrar a atenção, uma vez que essas ações são irreversíveis no contexto da integração contábil-financeira.
A ausência de suporte à recontabilização para documentos financeiros implica que, uma vez removido ou modificado o lançamento, o vínculo entre o registro contábil e a transação financeira será permanentemente perdido, comprometendo a rastreabilidade e a integridade das informações entre os módulos.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2501
16/04/2025
Autor: Raquel Trombeta
 
