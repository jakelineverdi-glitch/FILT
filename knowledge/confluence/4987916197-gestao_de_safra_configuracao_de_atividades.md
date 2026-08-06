---
confluence_page_id: 4987916197
confluence_versao: 2
titulo: "Gestão de Safra » Configuração de Atividades"
status: ativa
sincronizado_em: 2026-08-05T13:26:36
---

# Gestão de Safra » Configuração de Atividades

Objetivo
A rotina Configuração de Atividades permite cadastrar previamente os tipos de apontamentos (Campo e Bens) e associá-los às suas respectivas Naturezas de Operação.
Com isso, o sistema garante que, ao registrar atividades, as movimentações de estoque (entradas, saídas e devoluções) sejam realizadas de forma automática, padronizada e segura.
---
Acesso
Filt » Produtor Rural » Gestão de Safra » Configuração de atividade
---
Índice
---
1.0- Pré-Requisitos
- Acesso ao módulo de cadastro de operações.
- Permissão de Visualizar Configuração de Atividades.
---
2.0- Cadastrando configuração de atividade
A rotina de Configuração de Atividades serve como um ponto central onde o usuário pode visualizar as configurações já existentes, incluir novas ou inativar aquelas que não serão mais utilizadas. 
Cada configuração criada possui um código sequencial, uma descrição que identifica a atividade e a definição do tipo de apontamento, que pode ser de campo ou de bens. 
Além disso, estão associadas as naturezas de operação, que determinam como o sistema irá tratar as movimentações de estoque.
[conteúdo visual omitido — ver página/tarefa original]
No momento do cadastro, o usuário informa a descrição da configuração, define o tipo de apontamento e vincula as naturezas de operação necessárias. 
O sistema adapta automaticamente a tela conforme a escolha feita: para apontamentos de campo, existe a opção de controlar a devolução através de um checkbox “Controla devolução“. Marcando esta checkbox, são exibidos três campos (Em Aplicação, Finaliza Aplicação e Devolução). se você optar por não utilizar a rotina de devolução, o único campo que estará disponível é o “Finaliza Aplicação“.
Já para apontamentos de bens, é exibido apenas o campo Finaliza Aplicação, simplificando o processo. Essa adaptação ocorre em tempo real, garantindo que apenas as informações relevantes sejam exibidas.
[conteúdo visual omitido — ver página/tarefa original]
Na prática, essa rotina está diretamente ligada à tela Registrar Atividades. 
3.0- Conhecendo os campos da tela
- Descrição: nome dado à configuração de atividade. Deve ser preenchido de forma clara
- Categoria: Define se a atividade é do tipo Campo (atividades realizadas na lavoura, como plantio, pulverização, colheita) ou Bens (atividades relacionadas a máquinas, equipamentos e patrimônio). Essa escolha afeta diretamente os campos exibidos na seção de Naturezas de Operação.
- Controla devolução: Indica se a configuração da atividade deverá considerar a possibilidade de devolução de insumos ou produtos. Quando marcado, o sistema habilita o campo Devolução para que seja vinculada a natureza de operação específica desse processo.
- Em Aplicação: Corresponde à natureza de operação utilizada no início de uma atividade de aplicação no campo. Exemplo: quando um insumo é retirado do estoque para ser aplicado na lavoura.
- Finaliza Aplicação: É a natureza de operação que encerra a atividade. Geralmente representa a baixa definitiva do insumo ou o registro de que a operação foi concluída. Esse campo é obrigatório tanto para atividades de Campo quanto de Bens.
- Devolução: Define a natureza de operação usada quando há retorno de insumos ao estoque, ou seja, quando parte do material não foi utilizado na aplicação. Esse campo só aparece quando o tipo de apontamento é Campo e a opção Controla devolução estiver habilitada.
---
Versão
Versão do Sistema
Autor/Revisor
2509
Autor: Maria Eduarda Battisti
