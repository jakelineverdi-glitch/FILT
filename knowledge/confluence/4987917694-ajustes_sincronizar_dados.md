---
confluence_page_id: 4987917694
confluence_versao: 2
titulo: "Ajustes » Sincronizar Dados"
status: ativa
sincronizado_em: 2026-08-05T13:28:52
---

# Ajustes » Sincronizar Dados

Objetivo
A rotina Sincronizar dados foi desenvolvida para garantir a integração entre o aplicativo e o sistema web, permitindo que todas as informações registradas no aplicativo sejam enviadas e atualizadas no sistema online. Essa funcionalidade assegura que dados como cadastros, planejamentos e registros de atividades estejam sempre consistentes entre as duas plataformas, evitando perdas de informação, divergências de dados e retrabalho. Além disso, a sincronização possibilita que o produtor utilize o aplicativo mesmo sem internet e, posteriormente, ao sincronizar, tenha todos os dados corretamente refletidos no sistema web para acompanhamento e análises.
Acesso
App » Produtor Rural » Ajustes » Sincronizar dados
Índice
1.0 Pré-requisitos
Para poder realizar a sincronização, é necessário que tenha algum cadastro dentro do aplicativo, como por exemplo:
- Cadastro de Registro de atividade;
- Cadastro de pluviômetro;
2.0 Descrição da rotina
A aba Sincronizar Dados tem como finalidade garantir a integração e a consistência das informações entre o aplicativo móvel do Produtor Rural e a plataforma Web. Por meio desta rotina, os dados registrados no aplicativo — como cadastros, apontamentos e demais informações operacionais — são enviados para o servidor central, assegurando que todas as informações estejam atualizadas e disponíveis em ambos os ambientes.
A sincronização é especialmente importante em cenários de uso offline, permitindo que o produtor realize registros em campo sem conexão com a internet e, posteriormente, efetue o envio dessas informações assim que houver conectividade. Durante o processo, o sistema valida os dados pendentes, realiza a transmissão segura das informações e atualiza o status de sincronização, informando ao usuário a conclusão ou eventuais inconsistências.
Essa rotina contribui para a confiabilidade dos dados, evita perdas de informação e garante que os registros realizados no aplicativo reflitam corretamente nos relatórios, consultas e controles disponíveis na versão Web do sistema.
2.1 Conhecendo a aba
Ao abrir o aplicativo do produtor rural, você será redirecionado para a tela inicial. Na parte inferior da tela, existem duas abas: Home e Ajustes.
Para sincronizar ou verificar sincronizações pendentes, você deve acessar a aba “Ajustes”, e clicar em “Sincronizar dados“:
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.2 Quando não existem dados a ser sincronizados
Se nesta aba nao existir nenhum registro, significa que tudo que foi lançado no aplicativo já foi enviado para o web também. O visual dessa tela é intuitivo e apresenta a mensagem de nada a ser sincronizado.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Quando existem dados a ser sincronizados
Você saberá que existem dados apenas no aplicativo quando:
- Notificar no sininho 
- Aba de ajustes ficar com marcação vermelha
[conteúdo visual omitido — ver página/tarefa original]
Ao acessar a aba de Ajustes e clicar em “Sincronizar Dados“ a tela que você encontrará é uma tela de listagem, separadas também por abas na parte superior. Na tela, também se encontra um botão para sincronizar.
[conteúdo visual omitido — ver página/tarefa original]
2.3.1 Conhecendo a tela de listagem de sincronização
Primeiramente, na parte superior da tela apresenta o nome “Sincronização“ e um botão de sincronizar tudo de uma só vez.
[conteúdo visual omitido — ver página/tarefa original]
Essa funcionalidade facilita a sincronização de muitos registros de uma só vez, otimizando o tempo gasto no aplicativo. Nesta etapa, não possui a possibilidade de selecionar registros específicos, a sincronização será feita em todos os registros sem sincronização.
Ao clicar no botão, uma tela de confirmação é aberta e você poderá sincronizar tudo de uma vez.
[conteúdo visual omitido — ver página/tarefa original]
Seguindo na tela, o aplicativo lista os registros a serem sincronizados por meio de tipo de registro, ou seja, se o registro for uma atividade haverá uma aba apenas para registros de atividade, se for um pluviômetro haverá uma aba apenas para os pluviômetros a serem sincronizados.
[conteúdo visual omitido — ver página/tarefa original]
Ja um pouco mais abaixo, tempos a informação de quantos registros estão selecionados, a opção de selecionar todos os registros daquele tipo e também o botão de limpar as caixas de seleção.
[conteúdo visual omitido — ver página/tarefa original]
Ja abaixo, temos a listagem de todos os registros daquele tipo que necessitam de sincronização, juntamente com a caixa de seleção do registro para sincronizar.
Seguindo, o botão de sincronizar também se encontra na parte inferior da tela.
2.3.2 Sincronizando os registros
Para sincronizar um ou mais registro específicos, basta selecionar o(s) registro(s) e clicar em “Sincronizar“.
[conteúdo visual omitido — ver página/tarefa original]
Após sincronizado, se o registro não houver nenhuma inconsistência em relação as validações especificas como estoque disponível, a mensagem de sucesso aparece em tela. Após isso, o aplicativo estará disponível para que você continue utilizando e registrando informações.
Caso houver alguma inconsistência, o sistema emitirá uma mensagem de erro referente ao problema encontrado e a sincronização não será concluída.
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
NSA
26/12/2025
Autor: Maria Eduarda Battisti
