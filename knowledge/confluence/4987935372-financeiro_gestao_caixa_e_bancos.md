---
confluence_page_id: 4987935372
confluence_versao: 3
titulo: "Financeiro » Gestão Caixa e Bancos"
status: ativa
sincronizado_em: 2026-08-05T13:27:43
---

# Financeiro » Gestão Caixa e Bancos

Objetivo
A rotina Gestão Caixa e Bancos tem como objetivo principal permitir o registro, o acompanhamento e a conciliação de movimentações financeiras nas contas de caixa e contas bancárias da empresa. Essa funcionalidade proporciona uma gestão precisa e organizada dos fluxos financeiros, permitindo a emissão de relatórios, a realização de transferências e o lançamento de movimentações diversas de forma manual ou automatizada.
Acesso
Processos » Financeiro » Gestão Caixa e Bancos
Índice
1.0 Pré-requisitos
Antes de utilizar a rotina, é necessário:
- Possuir ao menos uma conta de caixa ou bancária cadastrada;
- Ter permissões de acesso à rotina e aos centros de resultado relacionados;
- Possuir cadastro de Classificação Financeira em Cadastros» Financeiro» Classificação Financeira 
- Cadastro de histórico contábil em Cadastros» Contábil» Histórico Contábil
2.0 Tela Principal
Ao acessar a rotina, será apresentada a tela principal com filtros e listagem de movimentações por conta.
2.1 Filtros
- Período: Informe o intervalo de datas que deseja visualizar.
- Conta Bancária / Caixa: Selecione a conta desejada, clicando sobre ela, para filtrar as movimentações.
Por padrão, o sistema exibe as movimentações da última semana.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.2 Ações Disponíveis
- Acessar Conciliação: Redireciona para a rotina de conciliação bancária, onde é possível realizar conciliações manuais ou via importação de arquivo OFX. A partir desta opção, o usuário poderá validar os lançamentos registrados no sistema com os extratos fornecidos pelo banco.
- Movimentação: Abre um modal para cadastrar manualmente uma movimentação financeira.
- Nova Transferência: Abre um modal para realizar transferências entre contas.
- Download PDF: Gera um relatório em PDF das movimentações exibidas na tela. Lançamentos com múltiplas baixas são separados por divisórias visuais.
- Download CSV: Gera um relatório no formato CSV das movimentações exibidas na tela.
[conteúdo visual omitido — ver página/tarefa original]
- Ocultar Estornos / Exibir Estornos: Botão localizado à esquerda da opção Movimentação. Ao clicar em Ocultar Estornos, o sistema oculta todos os lançamentos classificados como estornos da listagem de movimentações da conta. Uma vez ativada essa visualização filtrada, o botão muda automaticamente para Exibir Estornos. Ao clicar novamente, os lançamentos de estorno voltam a ser exibidos. Essa funcionalidade oferece maior controle visual ao usuário, facilitando a análise de movimentações sem interferência de registros estornados.
2.2.1 Conciliação Bancária
A conciliação permite validar os lançamentos registrados no sistema com os extratos bancários.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2.1 Conciliação Manual
- Acesse via botão Acessar Conciliação;
- Preencha os filtros: Conta Bancária, Estabelecimento, Data Inicial e Final;
- Clique em Filtrar;
- Marque os lançamentos a serem conciliados;
- Clique em Confirmar para mover os lançamentos para a aba Conciliados;
- Clique em Salvar para finalizar.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Para desfazer uma conciliação realizada, siga os passos abaixo:
- Acesse a aba Conciliados na tela de conciliação;
- Marque os lançamentos que deseja desconsiderar;
- Clique em Remover para mover os lançamentos para a aba Não Conciliados;
- Clique em Salvar para finalizar.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2.2 Conciliação por Arquivo OFX
- Clique no botão Acessar Conciliação e selecione OFX;
- Arraste e solte o arquivo OFX no campo indicado;
- O sistema carregará os dados do extrato e tentará reconciliar automaticamente;
- Se houver correspondência de valores e datas, o botão de confirmação será ativado;
- Confirme os lançamentos e clique em Salvar.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Movimentação 
Ao clicar em  Movimentação, os seguintes campos estarão disponíveis:
- Conta Bancária / Caixa: Selecione a conta origem ou destino dos valores.
- Tipo: Informe se é uma entrada (crédito) ou saída (débito).
- Classificação Financeira: Categorize a movimentação conforme plano financeiro.
- Número do Documento: Número de referência externo, como fatura ou recibo.
- Descrição: Resumo do propósito da movimentação.
- Valor: Valor monetário da transação.
- Pessoa: Entidade ou pessoa vinculada à transação.
- Data: Data de ocorrência da movimentação.
- Centro de Resultado: Área/projeto relacionado, se aplicável.
- Histórico: Descrição complementar da transação.
- Gera Lançamento já Conciliado: Marque caso a movimentação já tenha sido conciliada externamente.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Nova Transferência
Ao clicar no botão de três pontos e na opção Nova Transferência, um modal será aberto com os seguintes campos para preenchimento:
Dados Conta de Origem:
- Conta Bancária / Caixa: Selecione a conta de origem da transferência.
- Centro de Resultado: Selecione o centro de resultado relacionado à transferência.
- Gera Lançamento já Conciliado: Marque esta opção caso a movimentação já tenha sido conciliada externamente.
- Histórico: Insira uma breve descrição sobre o motivo ou finalidade da transferência.
Dados do Lançamento:
- Documento: Número de referência da transação, como fatura ou recibo.
- Data: Defina a data em que a transferência será realizada.
- Valor: Informe o valor da transferência.
Dados Conta de Destino:
- Conta Bancária / Caixa: Selecione a conta de destino da transferência.
- Centro de Resultado: Selecione o centro de resultado para o destino da transferência, se aplicável.
- Gera Lançamento já Conciliado: Marque esta opção caso a movimentação já tenha sido conciliada externamente.
- Histórico: Adicione uma descrição breve sobre o propósito da transferência.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após realizar o lançamento, a transferência será registrada no extrato da conta. Para editar ou excluir uma transferência, localize a linha da movimentação desejada e clique no ícone de lápis para edição ou no ícone de lixeira para exclusão.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Apresentação do Extrato da Conta
Ao selecionar o período e a conta desejada, o sistema exibirá o extrato com as movimentações realizadas, contendo as seguintes informações:
- Pessoa: Quando uma "Pessoa" é informada em uma movimentação, um ícone é exibido. Ao clicar nesse ícone, o sistema redireciona automaticamente para o cadastro da respectiva "Pessoa". Além disso, ao posicionar o mouse sobre o ícone, o nome completo da "Pessoa" é exibido como uma dica de ferramenta (tooltip), proporcionando mais clareza e facilidade na navegação.
- Data do Lançamento: Data em que a movimentação foi registrada.
- Situação: Indica se a movimentação está Conciliada ou Não Conciliada.
- Documento: Número de referência da transação, como fatura ou recibo.
- Descrição: Resumo ou nota sobre a finalidade da movimentação.
- Crédito: Valor de entrada na conta.
- Débito: Valor de saída da conta.
- Saldo: Saldo atualizado da conta após a movimentação.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2309
09/08/2023
Autor: Afonso Krupczak
2507
08/07/2025
Revisor: Edlaine Jovita 
2606
25/06/2026
Revisor: Raquel Trombeta
 
