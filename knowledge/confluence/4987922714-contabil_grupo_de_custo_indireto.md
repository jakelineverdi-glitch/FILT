---
confluence_page_id: 4987922714
confluence_versao: 6
titulo: "Contábil » Grupo de Custo Indireto"
status: ativa
sincronizado_em: 2026-08-05T13:27:04
---

# Contábil » Grupo de Custo Indireto

Objetivo
A rotina Grupo de Custo Indireto permite realizar o cadastro, consulta, edição e gerenciamento dos grupos utilizados para classificação de custos indiretos dentro do módulo Contábil do ERP. Essa funcionalidade organiza e padroniza a estrutura de contas, garantindo maior controle das operações financeiras e facilitando análises gerenciais. Além disso, contribui para manter o plano de contas alinhado às necessidades da empresa, permitindo atribuir contas contábeis específicas a cada grupo cadastrado.
Acesso
Caminho: Cadastros » Contábil » Grupo de Custo Indireto
Acesso direto à rotina:  
Índice
1.0 Pré-requisitos
Ter o modulo de produtor rural habilitado.
2.0 Cadastro de Grupos de Custo Indireto
O Cadastro de Grupos de Custo Indireto é uma rotina do sistema utilizada para organizar e gerenciar as despesas da empresa que não estão diretamente relacionadas a um produto ou serviço específico, mas que são essenciais para o funcionamento do negócio. Por meio dessa funcionalidade, o gestor pode criar e manter grupos que reúnem contas contábeis com características semelhantes, facilitando o controle, a análise e o rateio dos custos indiretos. Essa organização permite uma apuração mais precisa dos resultados, evita distorções nas informações financeiras e contribui para uma melhor tomada de decisão, garantindo maior confiabilidade e clareza no acompanhamento dos custos da empresa.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Estrutura da tela inicial
A tela apresenta os seguintes elementos:
2.1.1 Campo de informações
O campo apresenta a listagem dos grupos já cadastrados, contendo as colunas:
- Código: Número identificador do grupo de custo indireto.
- Descrição: Nome do grupo cadastrado.
- Ações:
- Inativar / Ativar: Alterna o status do grupo, permitindo o controle de uso sem necessidade de exclusão.

[conteúdo visual omitido — ver página/tarefa original]
- Excluir (ícone de lixeira): Remove definitivamente o cadastro, desde que não esteja vinculado a outras operações ou registros.

[conteúdo visual omitido — ver página/tarefa original]
Na parte inferior da página estão disponíveis:
- Paginação: Para navegar entre as páginas de registros.
- Linhas por página: Permite selecionar a quantidade de registros exibidos.
No canto superior direito:
- Botão Novo: Abre a página para cadastrar um novo grupo.
- Botão Filtro: Exibe uma página para aplicar filtros avançados.
2.2 Filtro de pesquisa
Ao clicar no botão Filtro, é aberta uma página contendo:
- Código: Campo para filtrar pelo código do grupo.
- Descrição: Campo para filtrar pelo nome do grupo.
[conteúdo visual omitido — ver página/tarefa original]
Botões disponíveis:
- Limpar: Remove os filtros aplicados.
- Filtrar: Aplica os critérios preenchidos.
- Sair: Fecha a página de filtro.
2.3 Cadastro de novo grupo
Ao selecionar o botão Novo, o sistema abre uma nova página destinada ao cadastro de um Grupo de Custo Indireto.
Esse cadastro é utilizado para agrupar contas contábeis que representam despesas indiretas da propriedade, ou seja, gastos que não estão ligados diretamente a uma cultura específica, mas que fazem parte da operação geral da fazenda.
Esses grupos serão utilizados posteriormente no processo de rateio de custos indiretos, permitindo que o sistema distribua essas despesas entre as culturas cadastradas no Planejamento de Safra, garantindo maior precisão no Relatório de Resultado de Safra.
2.3.1 Campos do cadastro
- Descrição (obrigatório):
- Campo destinado ao nome do grupo de custo indireto.
Esse campo deve ser preenchido com uma descrição clara que represente o tipo de despesa agrupada.
[conteúdo visual omitido — ver página/tarefa original]
2.3.2 Exemplos de grupos de custo indireto
Alguns exemplos comuns utilizados em propriedades rurais:
Grupo
Descrição
Combustível
Custos com diesel utilizado em máquinas agrícolas
Mão de obra
Salários e encargos de funcionários da fazenda
Manutenção de máquinas
Gastos com manutenção de tratores e implementos
Despesas administrativas
Custos com escritório, internet e gestão
Impostos e taxas
Tributos gerais da propriedade
Energia elétrica
Custos de energia utilizados na operação
Esses grupos permitem organizar melhor os gastos da propriedade, facilitando o controle financeiro e a posterior distribuição dos custos entre as culturas.
2.3.3 Contas contábeis
A seção Contas Contábeis permite vincular ao grupo as contas existentes no Plano de Contas Contábil da empresa.
Essas contas representam os registros contábeis que serão considerados como custos indiretos pelo sistema.
2.3.4 Como funciona
- No campo Adicionar conta contábil, o usuário pode pesquisar e selecionar contas já cadastradas no Plano de Contas Contábil da empresa.
- Ao digitar parte do nome ou código da conta, o sistema exibirá as opções correspondentes.
- Após selecionar a conta desejada, ela será vinculada ao grupo de custo indireto.
Caso a conta contábil necessária ainda não exista, o sistema disponibiliza um link de redirecionamento para a rotina de cadastro do plano de contas.
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os campos necessários, basta salvar o registro para adicioná-lo à listagem.
2.4 Validações da rotina
Durante o cadastro de um grupo de custo indireto, o sistema realiza algumas validações para garantir a integridade das informações:
 2.4.1 Campos obrigatórios
- O campo Descrição é obrigatório.
- Não é possível salvar o cadastro sem preencher esse campo.
 2.4.2 Registro duplicado
- O sistema não permite cadastrar dois grupos com a mesma descrição.
- Caso seja informado um nome já existente, o sistema exibirá uma mensagem informando que o grupo já está cadastrado.
 2.4.3 Associação de contas
- Somente contas existentes no Plano de Contas Contábil da empresa podem ser vinculadas ao grupo.
- Caso a conta não esteja cadastrada, será necessário criá-la previamente.
 2.4.5 Exclusão de registros
- Um grupo não poderá ser excluído caso esteja vinculado a outras rotinas ou registros do sistema.
- Nesses casos, recomenda-se utilizar a opção Inativar, evitando perda de histórico.
3.0 Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
2511
17/11/2025
Mayara Xavier Simões
