---
confluence_page_id: 4987937105
confluence_versao: 2
titulo: "Contábil » Lançamentos Programados"
status: ativa
sincronizado_em: 2026-08-05T13:27:49
---

# Contábil » Lançamentos Programados

Objetivo
A rotina de Lançamentos Programados permite automatizar registros contábeis recorrentes, eliminando a necessidade de lançamentos manuais repetitivos. Por meio dela, o usuário configura previamente os parâmetros dos lançamentos (como contas, valores, periodicidade e datas), garantindo que o sistema os execute automaticamente nos intervalos definidos. Isso traz mais agilidade, padronização e segurança ao processo contábil.
Acesso
Processos » Contábil » Lançamentos Programados
Índice
1.0 Pré-requisito
Para utilizar a rotina de Lançamentos Programados, é necessário que alguns cadastros estejam previamente configurados no módulo contábil. Antes de iniciar a programação dos lançamentos, o usuário deve garantir que os seguintes itens estejam devidamente cadastrados: 
Cadastros » Contábil » Plano de Contas: Cadastro da estrutura de contas contábeis utilizadas pela empresa para classificar e organizar todas as movimentações financeiras e contábeis. É a base para geração de balancetes, DRE, balanço patrimonial e demais relatórios contábeis.
Cadastros » Contábil » Centro de Resultado: Cadastro das áreas, departamentos ou unidades de negócio da empresa que serão utilizadas para apuração de resultados (receitas e despesas). Permite vincular movimentações financeiras a essas áreas, facilitando análises gerenciais de lucratividade por setor.
Cadastros » Contábil » Histórico Contábil: Cadastro dos textos-padrão utilizados nos lançamentos contábeis. Define a descrição que será exibida nos diários e livros contábeis.
Configuração » Contábil » Configuração: Definição do plano de contas utilizado pela empresa e algumas contas que serão usadas por padrão nos lançamentos contábeis.
Configuração » Contábil » Contabilização: Cadastro de regras automáticas de contabilização. Permite definir como as movimentações financeiras, fiscais ou de estoque serão automaticamente refletidas na contabilidade, por vínculos com o plano de contas.
Somente após esses cadastros estarem devidamente preenchidos o sistema permitirá a criação e execução correta dos lançamentos programados. Esses pré-requisitos garantem a integridade, rastreabilidade e automação contábil da rotina.
2.0 Lançamento Programado
Rotina utilizada para configurar lançamentos contábeis automáticos que ocorrerão em períodos futuros. Essa rotina é essencial para automatizar registros recorrentes (como  provisões ou aluguéis), garantindo que sejam executados com base em regras previamente definidas.
Essa é a tela de listagem dos lançamentos programados já cadastrados no sistema. Nela, o usuário pode visualizar e gerenciar os lançamentos em andamento.
[conteúdo visual omitido — ver página/tarefa original]
- Código: Número identificador do lançamento programado.
- Conta Débito: Conta contábil onde será lançado o débito da movimentação.
- Conta Crédito: Conta contábil que receberá o crédito correspondente.
- Valor Total do Lançamento: Soma total que será lançada considerando todos os períodos programados.
- Complemento: Texto explicativo ou observacional inserido durante a configuração do lançamento.
- Ações: Ícone de lixeira para exclusão do lançamento programado, caso ainda não tenha sido processado.
- Botão “Novo”: Permite iniciar a criação de um novo lançamento programado, abrindo a tela de parâmetros, dados contábeis e geração da agenda de lançamentos.
- Botão de Filtro: Permite localizar lançamentos por conta, valor, complemento, etc.
- ícone de ajuda: Nele contem um vídeo de explicativo sobre a rotina Lançamentos Programados.
[conteúdo visual omitido — ver página/tarefa original]
- Data Base *: É a data de referência para iniciar os lançamentos programados. A partir dela, o sistema calculará as demais datas conforme a periodicidade.
- Quantidade de Lançamentos *: Define quantas vezes o lançamento será gerado (ex: 12 lançamentos para um ano de mensalidade). Esse número determina o total de repetições.
- Dia Fixo *: Informa o dia do mês em que cada lançamento deve ser gerado (ex: dia 10 de cada mês). Importante para padronizar o registro em datas específicas.
- Lançamento em Data Inválida *: Define o que fazer se o "Dia Fixo" cair em um dia inexistente no mês (ex: dia 31 em fevereiro). As opções incluem:
- Último dia do mês da data base
- 1º Dia do Mês Seguinte
- Gerar Sempre no Último Dia do Mês: Quando marcado, ignora o dia fixo e força todos os lançamentos a ocorrerem sempre no último dia de cada mês.
Rodapé de Validação
- Valor do Lançamento: Soma dos valores definidos nas partidas contábeis da programação.
- Valor Informado: Total inserido pelo usuário nos campos de valor (normalmente ligado às partidas ou centros de custo).
- Diferença: Mostra se há divergência entre o valor lançado e o valor informado. Deve ser zero para que o sistema permita salvar.
Lançamento em data inválida: 
Se marcar a caixa de seleção para “Gerar sempre no último dia do mês” sempre irá ser nessa data que irá ocorrer o lançamento.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Dados do Lançamento
Essa seção permite detalhar as informações contábeis do lançamento: quais contas serão movimentadas, para quais centros de resultado, qual o valor e a natureza do lançamento. Uma vez configurada, essa estrutura será repetida de forma automática conforme o agendamento programado.
[conteúdo visual omitido — ver página/tarefa original]
- Conta Débito *: Conta contábil que será debitada no lançamento. Ex: Despesa com aluguel.
- Conta Crédito *: Conta contábil que será creditada. Ex: Caixa, Banco, Provisão etc.
- Valor *: Valor monetário do lançamento programado. Deve ser igual entre débito e crédito.
- Centro Resultado Débito *: Departamento ou centro de custo vinculado ao débito (quem gera a despesa, por exemplo).
- Centro Resultado Crédito *: Departamento ou centro de custo vinculado ao crédito (quem financia ou absorve o crédito).
- Histórico Contábil *: Registro padronizado que descreve a operação contábil, como “Provisão de Despesa”, “Transferência Interna”, etc.
- Complemento *: Campo livre para observações adicionais, como o motivo do lançamento ou identificação específica da despesa/receita.
Botão “Gerar”: Após preencher todos os campos obrigatórios, o botão Gerar adiciona essa estrutura ao conjunto de lançamentos programados que serão executados automaticamente.
[conteúdo visual omitido — ver página/tarefa original]
Em “Detalhes” será visualizado o usuário e a data que efetuou essa programação de maneira automática:
[conteúdo visual omitido — ver página/tarefa original]
Clique em “Gerar”
2.2 Lançamentos
Essa tabela permite visualizar, revisar e ajustar os lançamentos que o sistema programará conforme a configuração realizada. Ela funciona como uma prévia automática, garantindo transparência antes da efetiva gravação dos dados no sistema contábil.
[conteúdo visual omitido — ver página/tarefa original]
- # (Número sequencial): Indica a ordem do lançamento dentro da série programada.
- Data Lançamento: Exibe a data em que o lançamento será gerado automaticamente. Essa data é calculada com base na data base, quantidade de lançamentos e dia fixo definidos.
- Conta Débito: Conta contábil que será debitada. Todos os lançamentos utilizam a conta configurada anteriormente.
- Conta Crédito: Conta contábil que será creditada no lançamento.
- Complemento: Texto adicional fornecido na configuração do lançamento, que será repetido em todos os registros gerados.
- Valor: Valor individual de cada lançamento. O sistema permite alterar manualmente os valores nessa etapa, se necessário, desde que mantenha a consistência com o total geral informado.
Os valores podem ser alterados manualmente caso desejar, mas a soma deles deve ser o valor total do lançamento, senão irá informar uma diferença na barra no rodapé da página:
[conteúdo visual omitido — ver página/tarefa original]
Essa tela é a etapa final antes da efetivação do agendamento. Ao clicar em Salvar, os lançamentos serão registrados como programados, prontos para serem executados automaticamente nos períodos definidos.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
 Maio/2023
 29/05/2023
Autor: Marianne
Julho/2025
15/07/2025
Autor: Heloize
