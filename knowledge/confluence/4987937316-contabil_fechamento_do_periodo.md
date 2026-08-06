---
confluence_page_id: 4987937316
confluence_versao: 4
titulo: "Contábil » Fechamento do Período"
status: ativa
sincronizado_em: 2026-08-05T13:27:50
---

# Contábil » Fechamento do Período

Objetivo
 A rotina de Fechamento de Período tem como objetivo proteger a integridade dos dados contábeis e financeiros da empresa, bloqueando novos lançamentos e alterações em períodos já encerrados. Após a finalização da apuração e validação das movimentações mensais, essa funcionalidade impede qualquer modificação retroativa, garantindo a consistência das informações, a conformidade com as obrigações legais e a segurança nos processos de auditoria e prestação de contas.
Acesso
Processos » Contábil » Fechamento Período
Índice
1.0 Pré-requisito
Não existem pré-requisitos específicos para utilizar a rotina.
2.0 Fechamento do Período
A tela da rotina Fechamento do Período apresenta uma visão cronológica dos meses e anos disponíveis no sistema, permitindo que o usuário visualize e controle quais períodos contábeis e financeiros já foram encerrados e quais ainda estão abertos para movimentações.
[conteúdo visual omitido — ver página/tarefa original]
Campos tela de fechamento do período:
- Ano: Indica o ano correspondente ao período.
- Mês: Exibe o mês que pode ser fechado ou já foi fechado.
- Cores da linha
- Verde: indica que o período (mês/ano) já está fechado. Não é possível realizar lançamentos ou alterações nesse intervalo.
- Azul: indica que o período ainda está em aberto, ou seja, é possível registrar movimentações financeiras, contábeis e fiscais.
- Botão “Novo”: Utilizado para realizar o fechamento de um novo período. Ao clicar, o usuário escolhe o mês e o ano a ser encerrado, bloqueando automaticamente novos lançamentos nesse intervalo.
- Botão de Filtro (ícone de funil): Permite aplicar filtros por ano ou mês, facilitando a localização de períodos específicos em bases com muitos registros.
- Botão de Configuração (ícone de engrenagem): Pode disponibilizar ajustes ou ações adicionais, dependendo da configuração (por exemplo, reabertura de períodos mediante permissão).
3.0 Fechamento do período contábil
Permite que a empresa feche parcial ou totalmente um período contábil, bloqueando apenas os módulos necessários conforme o momento da apuração.
[conteúdo visual omitido — ver página/tarefa original]
- Ano *: Seleção do ano que será fechado. Campo obrigatório.
- Mês *: Escolha do mês no ano selecionado que será bloqueado para novas movimentações. Campo obrigatório.
- Status do Período: Exibido no topo da tela como “Período Contábil Aberto”. Esse status muda conforme o fechamento é processado.
Os botões:
- Bloquear Todos: Aciona o bloqueio simultâneo de todas as rotinas listadas no período selecionado. Ideal para quando o fechamento for total e consolidado.
- Processar: Finaliza e grava os bloqueios configurados no sistema. Ao clicar neste botão, o fechamento entra em vigor para o mês e ano informados.
- Novo: Abre um novo período para configuração de fechamento (por exemplo, iniciar o bloqueio de outro mês).
- Fechar (canto superior da área do período): Fecha visualmente a seção do período, não tem função de bloquear o período — apenas contrai a visualização.
É possível realizar o bloqueio apenas de algumas rotinas, não realizando o fechamento do período inteiro.
[conteúdo visual omitido — ver página/tarefa original]
Cada grupo de processo representa um conjunto de rotinas e funcionalidades que serão bloqueadas caso o fechamento do período seja aplicado sobre ele:
3.1 Faturamento da Nota Diferente do Pedido
- Nota Fiscal de Saída
- CTE de Saída
- Pedido de Venda
- Lançamento Financeiro
- Acerto Financeiro da Saída de Documento Fiscal
Bloquear este processo impedirá novas emissões ou ajustes de notas de saída, vendas e seus respectivos lançamentos financeiros.
3.2 Recebimento
- Nota Fiscal de Entrada
- CTE de Entrada
- Importação XML
- Processo de Compra
- Lançamento Financeiro
- Acerto Financeiro da Entrada de Documento Fiscal
 Impede a entrada de novas mercadorias, importação de XMLs e os registros financeiros correspondentes.
3.3 Contas a Receber
- Duplicatas
- Recebimento de Duplicatas
- Lançamentos Financeiros
- Adiantamentos
Bloqueia o registro de recebimentos, baixas de duplicatas e controle de adiantamentos de clientes.
3.4 Contas a Pagar
- Duplicatas
- Baixa de Duplicatas
- Lançamentos Financeiros
- Adiantamentos
Impede registros e baixas de pagamentos, além de qualquer movimentação relacionada a adiantamentos a fornecedores.
3.5 Patrimonial
- Cadastro de Bens
- Cadastro de Grupo de Bem
- Contabilização de Bens
Restringe a criação, alteração ou contabilização de ativos patrimoniais da empresa.
3.6 Fiscal / Apurações
- Apuração de ICMS, IPI, PIS, COFINS
- Retidos
- CIAP
- Lançamentos de Outros Débitos e Créditos
Impede novos lançamentos ou ajustes fiscais no período, garantindo que a apuração fique consolidada.
3.7 Contabilidade
- Lançamento Contábil
- Lançamentos Programados
- Implantação de Saldos
Bloqueia movimentações contábeis, evitando ajustes indevidos após o fechamento do período.
Essa visualização garante que o responsável pelo fechamento tenha total clareza sobre o impacto de cada bloqueio, podendo decidir se fará o fechamento completo ou parcial do período.
[conteúdo visual omitido — ver página/tarefa original]
Clique em “Bloquear” para restringir individualmente as rotinas desejadas, ou utilize o botão “Bloquear Todos” para aplicar o bloqueio a todas as rotinas listadas na tela. Somente os processos exibidos serão afetados pelo fechamento.
Se no mês não é mais possível realizar alterações de nenhum tipo, clique em “Fechar” e após em “Salvar”.
[conteúdo visual omitido — ver página/tarefa original]
Caso tenha fechado algum mês, mas é necessário efetuar alguma alteração ou lançamento, você pode selecionar o mês na lista e clicar em “Abrir” e após “Salvar”.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
 Maio/2023
 29/05/2023
Autor: Marianne
25/07
15/07/2025
Autor: Heloize
 
