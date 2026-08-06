---
confluence_page_id: 5595037701
confluence_versao: 1
titulo: "Base de Cálculo"
status: ativa
sincronizado_em: 2026-08-05T13:27:22
---

# Base de Cálculo

Objetivo:
Esta rotina tem como finalidade permitir que analistas fiscais e contadores configurem regras dinâmicas de base de cálculo com filtros fiscais parametrizáveis, variáveis de valores e fórmulas matemáticas. O sistema realiza automaticamente a apuração de impostos, ajustes ou indicadores fiscais conforme a legislação e regras específicas da empresa, eliminando cálculos manuais e garantindo a rastreabilidade dos valores apurados. A implementação da base de cálculo é essencial para assegurar a conformidade fiscal e a eficiência nos processos contábeis e fiscais da empresa.
Acesso:
ERP » DPU - FISCAL » Base de Cálculo
Índice:
- Objetivo 
- Acesso
- 1.0 Pré-requisitos
- 2.0 - Implementação da rotina Base de Cálculo
- 2.1 - Tela principal da rotina de Base de Cálculo
- 2.2 - Inclusão e edição de cadastro de Base de Cálculo
- 2.3 - Teste da base de cálculo configurada
-  2.4 - Comportamento do campo "N° de meses a retroagir"
- 2.5 - Configuração de Parâmetros de Cálculo por Documentos
- 2.6 - Configuração de filtros por Operações fiscais
- 2.7 - Configuração de filtros fiscais adicionais para documentos
- 2.8 Configuração dos Valores Fiscais
- 2.9 - Configuração de variáveis de contas contábeis
- 2.10 - Configuração de variáveis de cálculo
- 3.0 Versão do sistema documentado
1.0 Pré-requisitos:
Para utilizar esta rotina é necessário que o módulo fiscal do sistema esteja habilitado e que o usuário possua permissões adequadas para acessar e configurar regras de base de cálculo. Não há dependências específicas para a criação da tela principal, porém funcionalidades avançadas dependem da implementação dos filtros fiscais e variáveis de cálculo. A habilitação e configuração inicial devem ser realizadas por analistas fiscais ou administradores do sistema.
---
2.0 - Implementação da rotina Base de Cálculo:
Esta seção detalha a implementação da rotina de Base de Cálculo no módulo fiscal, abrangendo desde a criação da tela principal até a configuração detalhada de parâmetros, filtros, variáveis e fórmulas matemáticas que compõem as regras de cálculo. O processo envolve a criação de interfaces para cadastro, edição, teste e detalhamento das bases, garantindo flexibilidade e conformidade fiscal.
---
2.1 - Tela principal da rotina de Base de Cálculo
A tela principal da rotina de Base de Cálculo deve ser criada no módulo fiscal para listar, pesquisar e gerenciar as regras de cálculo cadastradas.
- Cabeçalho: Exibir o título "Base de Cálculo" no topo da tela.
- Botão "Novo": Disponibilizar para inclusão de novas bases de cálculo.
- Botão Filtro/Pesquisa: Permitir localizar cadastros existentes.
[conteúdo visual omitido — ver página/tarefa original]
4.Tabela de cadastros: Exibir os registros cadastrados com as seguintes colunas:
- - Código: Sequencial gerado automaticamente pelo sistema.
- Descrição: Identificação da base de cálculo.
- % sobre a base: Percentual aplicado na base configurada.
[conteúdo visual omitido — ver página/tarefa original]
---
2.2 Inclusão e edição de Base de Cálculo
A funcionalidade de cadastro de Base de Cálculo permite criar novas bases ou alterar bases já existentes, definindo os parâmetros que serão utilizados nos cálculos.
Ao acessar o cadastro, o usuário deverá informar os seguintes campos:
Campos obrigatórios
- Descrição: informe um nome para identificar a base de cálculo.
- % sobre o cálculo: percentual que será aplicado sobre a base de cálculo.
Campo opcional
- Nº de meses a retroagir: informe a quantidade de meses anteriores que também deverão ser considerados no cálculo.
Exemplo: ao informar 2, o sistema utilizará as informações do mês atual e dos dois meses anteriores.
Ações disponíveis
- Salvar: grava o cadastro da base de cálculo.
- Testar Base: permite simular o cálculo utilizando as configurações informadas, possibilitando validar o resultado antes da utilização.
- Voltar: retorna à tela anterior sem salvar as alterações realizadas.
Configurações da Base de Cálculo
O cadastro está organizado em dois grupos de configurações:
- Parâmetros de Cálculo: utilizados para definir os critérios e filtros dos documentos fiscais que irão compor a base de cálculo.
- Variáveis de Cálculo: permitem montar a fórmula do cálculo, combinando bases de cálculo e valores fixos conforme a necessidade.
---
2.3 Teste da Base de Cálculo
O recurso Testar Base permite validar o resultado da base de cálculo antes de utilizá-la, utilizando as configurações definidas no cadastro.
Para realizar o teste, informe:
- Estabelecimento: selecione um ou mais estabelecimentos que participarão da simulação.
- Data Inicial: informe a data de início do período.
- Data Final: informe a data final do período.
Antes da execução do cálculo, o sistema apresenta um resumo dos filtros configurados, permitindo conferir as informações que serão consideradas.
Ações disponíveis
- Calcular: realiza a simulação da base de cálculo.
- Fechar: encerra a tela de teste sem executar o cálculo.
[conteúdo visual omitido — ver página/tarefa original]
Resultado da simulação
Após a execução, o sistema apresenta:
- O valor obtido para a base de cálculo.
- O resumo dos filtros utilizados na apuração.
[conteúdo visual omitido — ver página/tarefa original]
- A opção Detalhar, que exibe os documentos fiscais considerados no cálculo.
Ao acessar o detalhamento, é apresentada uma relação dos documentos utilizados, contendo informações como estabelecimento, número da nota fiscal, série, datas, modelo, CFOP, CST, pessoa, item e valor contábil.
Observação: o teste utiliza tanto as configurações já salvas quanto as alterações realizadas durante a edição do cadastro, mesmo antes da gravação.
[conteúdo visual omitido — ver página/tarefa original]
---
2.4 Campo "Nº de meses a retroagir"
O campo Nº de meses a retroagir permite ampliar o período considerado no cálculo, incluindo informações de meses anteriores.
O preenchimento deste campo é opcional.
- Quando não informado, o cálculo considera apenas o mês correspondente ao período selecionado.
- Quando informado, o sistema considera também a quantidade de meses anteriores definida pelo usuário.
Exemplo
Período de apuração: Janeiro/2025
Nº de meses a retroagir: 2
Nesse caso, o cálculo utilizará as informações de:
- Janeiro/2025;
- Dezembro/2024;
- Novembro/2024.
O sistema realiza automaticamente o cálculo dos meses, inclusive quando houver mudança de ano.
[conteúdo visual omitido — ver página/tarefa original]
---
2.5 Configuração dos Parâmetros de Cálculo
Na aba Documentos, o usuário define quais informações dos documentos fiscais serão consideradas na composição da base de cálculo.
Os filtros estão organizados nas seguintes categorias:
- Operações
- Modelo
- Séries
- Tributações
- Classificação Tributária
- Natureza de Operação de Isenção
- Naturezas
- Itens
- NCM
- Serviços
- Pessoas
- Valores
- Cidades
- C197
Cada categoria possui a opção Configuração Ativa.
Quando essa opção estiver desmarcada, o filtro não será considerado durante o cálculo.
Ao habilitar um filtro, basta selecionar os registros desejados para que eles passem a compor a base de cálculo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
---
2.6 Filtro por Operações Fiscais
Na sub-aba Operações, é possível definir quais tipos de operações fiscais serão considerados na composição da base de cálculo.
As opções disponíveis são:
- Entrada;
- Saída;
- Normal;
- Devolução;
- Transferência;
- Serviço.
Também é possível realizar uma seleção manual dos CFOPs.
Quando nenhum dos tipos de operação estiver selecionado e a configuração permanecer ativa, o sistema disponibiliza uma lista de CFOPs para seleção individual.
Nesse caso, somente os CFOPs marcados serão utilizados durante o cálculo.
[conteúdo visual omitido — ver página/tarefa original]
---
2.7 Demais Filtros de Documentos
Além do filtro por operações, a aba Documentos disponibiliza outras categorias para restringir quais documentos serão considerados na base de cálculo.
Os principais filtros disponíveis são:
- Modelo Fiscal;
- Séries;
- Tributação ICMS;
- Tributação PIS/COFINS;
- Classificação Tributária;
- Natureza de Operação de Isenção;
- Naturezas de Operação;
- Itens;
- NCM;
- Serviços;
- Pessoas;
- Cidades;
- Ajustes fiscais (C197).
Cada filtro pode ser ativado ou desativado por meio da opção Configuração Ativa.
Quando ativado, basta selecionar os registros desejados para que eles sejam considerados no cálculo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
---
2.8 Configuração dos Valores Fiscais
Na sub-aba Valores, o usuário define quais valores fiscais e contábeis dos documentos serão utilizados na composição da base de cálculo.
Os valores estão organizados em dois grupos:
Gerais
Disponibiliza valores provenientes dos documentos fiscais, como:
- Frete;
- Descontos;
- Seguro;
- Valor Contábil;
- ICMS;
- IPI;
- PIS;
- COFINS;
- DIFAL;
- FCP;
- entre outros.
[conteúdo visual omitido — ver página/tarefa original]
IVA
Reúne os valores relacionados à Reforma Tributária, permitindo utilizar informações de:
- CBS;
- IBS.
Basta selecionar os valores desejados para que passem a compor a base de cálculo.
[conteúdo visual omitido — ver página/tarefa original]
---
2.9 Configuração de Contas Contábeis
A aba Contas Contábeis permite incluir informações contábeis na composição da base de cálculo.
Para utilizar esse recurso, habilite a opção Considerar valores por contas.
Após a habilitação, serão apresentadas as contas contábeis disponíveis para configuração.
Para cada conta é possível definir informações como:
- percentual aplicado;
- tipo de saldo utilizado;
- utilização do saldo antes ou após a transferência de resultado;
- centro de resultado, quando aplicável.
As informações configuradas serão consideradas juntamente com os demais parâmetros definidos para a base de cálculo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
---
2.10 Configuração das Variáveis de Cálculo
Na aba Variáveis de Cálculo, é possível definir a fórmula que será utilizada para compor a base de cálculo.
A fórmula pode ser criada utilizando:
- outras bases de cálculo já cadastradas;
- valores fixos informados pelo usuário;
- operadores matemáticos, como soma, subtração, multiplicação e divisão.
As variáveis podem ser adicionadas, reorganizadas ou removidas conforme a necessidade.
Caso alguma variável não possua valor durante a execução do cálculo, o sistema a considerará como zero, permitindo que a fórmula seja processada normalmente.
O resultado obtido nessa fórmula será utilizado como base para aplicação do percentual informado no cadastro da Base de Cálculo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
---
3.0 Versão do sistema documentado
Versão 
Data 
Autor/Revisor 
v.2026.07.06
07/2026 
 Jakeline Verdi
