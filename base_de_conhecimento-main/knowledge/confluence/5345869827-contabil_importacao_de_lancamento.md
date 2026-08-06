---
confluence_page_id: 5345869827
confluence_versao: 7
titulo: "Contábil » Importação de Lançamento"
status: ativa
sincronizado_em: 2026-08-05T13:27:51
---

# Contábil » Importação de Lançamento

Objetivo:
Esse processo tem como objetivo importar lançamentos contábeis a partir de arquivos texto ou XLSX, permitindo que os dados sejam validados, processados e gravados no sistema com segurança, rastreabilidade e controle das informações importadas.
Acesso:
ERP » Processos » Contabilidade
Índice:
1.0 Pré-requisitos:
Para utilizar esta rotina, é necessário que o módulo Contabilidade esteja habilitado no sistema e que o usuário possua permissão de acesso ao submenu Importação de lançamentos contábeis.
Também é indispensável que os layouts de importação tenham sido previamente cadastrados no sistema, por meio do menu:
Cadastros » Layout de importação de lançamentos
[conteúdo visual omitido — ver página/tarefa original]
2.0 - Processo de importação de lançamentos contábeis:
Esta seção detalha as funcionalidades implementadas para a importação de lançamentos contábeis a partir de arquivos texto ou XLSX, incluindo a criação de campos específicos, definição de origem, interface para configuração e carregamento, processamento dos dados, validações de consistência, controle de reimportação e histórico das operações. O processo é dividido em etapas que garantem a integridade e rastreabilidade dos lançamentos importados.
[conteúdo visual omitido — ver página/tarefa original]
2.1 - Identificação do layout de importação
Durante a importação, o sistema registra automaticamente qual layout foi utilizado para gerar os lançamentos contábeis.
Essa informação é utilizada apenas para fins de controle, conferência e rastreabilidade dos dados importados. Ela não é exibida na tela de lançamentos contábeis e não pode ser alterada manualmente pelo usuário.
Para lançamentos que não foram gerados pela rotina de importação, essa identificação permanece sem preenchimento.
Essa abordagem informa o necessário, sem expor uma complexidade técnica que pode não ser relevante para quem está apenas executando a rotina.
2.2 - Nova origem “Sistemas Externos”
Foi adicionada uma nova origem para os lançamentos contábeis, identificando-os como provenientes de sistemas externos via importação.
- Origem “Sistemas Externos”: Criada na tabela VIASOFT.ORIGEM_LANCAMENTO_CONTABIL para identificar lançamentos originados por importações externas.
- Gravação da origem: Ao importar lançamentos, o sistema atribui automaticamente esta origem para os registros correspondentes.
[conteúdo visual omitido — ver página/tarefa original]
2.3 - Tela de importação de lançamentos
A tela de importação foi desenvolvida para permitir a configuração dos parâmetros necessários para o processamento dos lançamentos.
- Data Inicial: Campo obrigatório para informar a data inicial do período dos lançamentos a serem importados.
- Data Final: Campo obrigatório para informar a data final do período dos lançamentos a serem importados.
- Layout Importação: Lista suspensa para seleção de um único layout cadastrado previamente no menu Cadastros » Layout de importação de lançamentos. Campo obrigatório para definir o formato do arquivo a ser importado.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.4 - Área de carregamento do arquivo
Nesta área da tela é possível carregar o arquivo contendo os lançamentos contábeis a serem importados.
- Upload manual: Permite selecionar manualmente um arquivo texto ou XLSX para importação.
- Arrastar e soltar: Permite arrastar e soltar um único arquivo por vez na área designada.
- Validação do arquivo: O sistema valida a compatibilidade do arquivo com o layout selecionado no campo “Layout Importação”.
- Download do modelo: Disponibiliza botão para download do modelo de layout em formato XLSX, gerando um arquivo com a estrutura esperada pelo sistema.
2.5 - Processamento da importação e identificação da origem
O sistema processa o arquivo importado conforme os parâmetros informados, convertendo os dados para o formato interno e aplicando regras específicas.
- Leitura do arquivo: O arquivo é interpretado conforme o layout selecionado, considerando formatos fixos ou variáveis.
- Conversão dos dados: Os dados são convertidos para a estrutura interna de lançamentos contábeis.
- Identificação do layout utilizado: O sistema registra internamente o código do layout selecionado na importação, permitindo a conferência e a rastreabilidade dos lançamentos importados. Essa informação não é exibida na tela de lançamentos contábeis e não pode ser alterada manualmente pelo usuário.
- Origem do lançamento: O indicador “Sistemas Externos” é atribuído como origem dos lançamentos.
- Agrupamento dos lançamentos: As linhas do arquivo são agrupadas sequencialmente até que o total de débitos e créditos se igualem, gerando um lançamento para cada fechamento.
- Restrição de auxiliares: A rotina permite apenas uma associação 1 para 1 entre conta contábil e conta auxiliar por importação.
- Consistência do saldo auxiliar: O arquivo deve conter na mesma linha a conta contábil, a conta auxiliar e o valor, garantindo a consistência dos saldos após validação.
2.6 - Processo de consistência dos lançamentos
Após a leitura do arquivo, o sistema executa uma validação detalhada para garantir a integridade dos dados antes da gravação definitiva.
2.6.1 Tela de Consistência de Lançamentos: 
Exibe possíveis inconsistências, alertas e impedimentos, permitindo conferência e validação dos dados importados.
[conteúdo visual omitido — ver página/tarefa original]
2.6.2 Validação do período contábil: 
Verifica se a data do lançamento está em período contábil aberto; caso contrário, exibe mensagem de erro e impede a importação.
[conteúdo visual omitido — ver página/tarefa original]
2.6.3 Validação do estabelecimento: 
Confirma se o estabelecimento informado no arquivo corresponde ao configurado para importação; divergências geram erro e bloqueio.
[conteúdo visual omitido — ver página/tarefa original]
2.6.4 Fechamento dos saldos: 
Verifica se o saldo a débito fecha com o saldo a crédito; divergências impedem a importação.
[conteúdo visual omitido — ver página/tarefa original]
- Validação das contas: Confirma existência das contas a débito e crédito no plano de contas da empresa; contas inválidas bloqueiam a importação.
- Validação do centro de resultado: Verifica se o centro de resultado informado existe e está ativo; inconsistências impedem a importação.
- Validação do status do estabelecimento: Impede importação se o estabelecimento estiver inativo.
- Validação de saldo auxiliar: Garante que não haja conta auxiliar dissociada da conta contábil correspondente.
- Mensagens de erro: São exibidas mensagens claras para cada tipo de inconsistência detectada.
[conteúdo visual omitido — ver página/tarefa original]
2.7 - Reimportação automática do arquivo
O sistema controla a substituição dos lançamentos importados para evitar duplicidade e garantir a atualização dos dados.
- Busca dos lançamentos existentes: Após o upload, o sistema localiza lançamentos com o mesmo período, origem “Sistemas Externos” e código de layout correspondente.
- Substituição automática: Caso sejam encontrados lançamentos que atendam aos critérios, estes são excluídos automaticamente antes da importação dos novos dados.
- Registro de log: A exclusão dos lançamentos é registrada para auditoria.
- Impedimento de duplicidade: Garante que não haja lançamentos duplicados para o mesmo layout e período.
2.8 - Histórico de importações
Para garantir rastreabilidade e auditoria, a rotina inclui uma aba de histórico com informações detalhadas sobre cada importação realizada.
[conteúdo visual omitido — ver página/tarefa original]
- Coluna “Data da Importação”: Exibe data e hora exata da execução, ordenada do mais recente para o mais antigo.
- Coluna “Usuário”: Exibe o nome do usuário autenticado que realizou a importação.
- Coluna “Status Processamento”: Resume a quantidade de linhas importadas e rejeitadas, por exemplo: “150 importadas / 12 rejeitadas”.
- Coluna “Total Débito”: Soma dos valores a débito efetivamente importados, considerando apenas lançamentos válidos.
- Coluna “Total Crédito”: Soma dos valores a crédito efetivamente importados, considerando apenas lançamentos válidos.
- Botão “Visualização”: Permite listar exclusivamente os lançamentos gerados naquela execução.
- Botão “Download arquivo importado”: Permite baixar o arquivo original utilizado na importação, garantindo que seja idêntico ao processado.
[conteúdo visual omitido — ver página/tarefa original]
- Campos não editáveis: Nenhuma das colunas ou informações do histórico podem ser alteradas pelo usuário.
Versão do sistema documentado
Versão
Data
Autor/Revisor
2604
20/04/2026
Autor: Jakeline De Oliveira Verdi
