---
confluence_page_id: 4987915313
confluence_versao: 3
titulo: "Planejar Monitoramento"
status: ativa
sincronizado_em: 2026-08-05T13:26:33
---

# Planejar Monitoramento

Objetivo
A rotina Planejar Monitoramento permite que agrônomos organizem e programem atividades de monitoramento de pragas em propriedades agrícolas, garantindo a coleta padronizada de dados para análise e tomada de decisão. Com esta ferramenta, é possível definir métodos de amostragem, prazos e áreas específicas para monitoramento, assegurando que as informações coletadas sejam consistentes e úteis para o Manejo Integrado de Pragas.
Acesso
ERP » Produtor Rural » Monitoramento de Pragas » Planejar Monitoramento
Índice
1.0 Pré-requisitos
Para utilizar esta rotina, é necessário ter os seguintes cadastros previamente realizados:
- Cadastro de Fazendas: disponível em ERP » Produtor Rural » Propriedades » Cadastro de Fazendas, é obrigatório para selecionar a propriedade onde o monitoramento será realizado.
- Cadastro de Talhões: acessível em ERP » Produtor Rural » Propriedades » Cadastro de Áreas Talhões, é necessário para definir as áreas específicas de monitoramento dentro da fazenda selecionada.
- Cadastro de Pragas: localizado em ERP » Produtor Rural » Monitoramento de Pragas » Cadastro de Pragas, é essencial para vincular as pragas que serão monitoradas durante a atividade.
2.0 Listagem Inicial
Ao acessar a rotina, será exibida uma tabela com todos os monitoramentos de pragas previamente cadastrados no sistema. A listagem apresenta as seguintes colunas:
- ‘Fazenda’: exibe o nome da propriedade rural onde o monitoramento será realizado. Por exemplo: "Fazenda Santa Maria" ou "Sítio Esperança".
- ‘Área/Talhão’: mostra a área específica dentro da fazenda que será monitorada. O sistema apresenta automaticamente os talhões vinculados à fazenda selecionada, como *"Talhão 01 - Soja"* ou "Área Norte - Milho".
- ‘Ação (Remover)’: contém o ícone de lixeira para exclusão do monitoramento cadastrado. Ao clicar neste ícone, o sistema solicitará confirmação antes de remover permanentemente o registro.
[conteúdo visual omitido — ver página/tarefa original]
- Inclusão de Novo Monitoramento:
Para criar um novo planejamento de monitoramento, acione o botão ‘Novo’, localizado no canto superior direito da tela. Esta ação abrirá uma janela com o formulário de cadastro, dividido em seções (como ‘Geral’ e ‘Planejamento’, detalhadas nos itens 3.0 e 3.1).
2.1 Detalhes dos Campos na Listagem:
- Filtros: A tabela permite filtrar os resultados por fazenda utilizando os campos de busca acima da listagem.
- Ordenação: Os dados podem ser ordenados por qualquer coluna (ex.: clicar em "Fazenda" para classificar em ordem alfabética).
- Paginação: Quando há muitos registros, a tabela exibe controles de paginação na parte inferior.
3.0 Seção "Geral"
- ‘Fazenda’ (Menu suspenso, obrigatório): exibe todas as fazendas cadastradas no sistema. Ao selecionar uma fazenda, o sistema automaticamente carrega os talhões vinculados a ela, que estarão disponíveis para seleção no campo ‘Área/Talhão’.
- ‘Área/Talhão’ (Menu suspenso, obrigatório): lista os talhões associados à fazenda selecionada. Permite ao usuário definir a área exata onde o monitoramento será realizado. Caso a fazenda não possua talhões cadastrados, o sistema não listará nenhum dado.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Seção "Planejamento"
- Lista de Planejamentos (Tabela): apresenta os planejamentos já cadastrados, com informações como data de início, data de término, descrição e status. Cada registro pode ser editado ou excluído conforme as permissões do usuário.
[conteúdo visual omitido — ver página/tarefa original]
- Botão ‘Adicionar’: localizado no canto superior direito da tela, abre uma janela para cadastrar um novo planejamento:
[conteúdo visual omitido — ver página/tarefa original]
-  Os campos obrigatórios nesta janela incluem:
- ‘Descrição’ (Campo de texto, obrigatório): utilizado para identificar o planejamento, como "Monitoramento inicial - Soja Safra 24/25".
- ‘Pontos de amostragem’ (Campo numérico, obrigatório): define a quantidade de pontos que serão avaliados no talhão, por exemplo, 10 pontos equidistantes.
- ‘Data de início’ e ‘Data de término’ (Seletor de data, obrigatório): estabelecem o período em que o monitoramento deve ser executado. O sistema alerta caso a data final seja anterior à data inicial.
- ‘Pragas monitoradas’ (Menu suspenso múltiplo, obrigatório): lista todas as pragas cadastradas no sistema, permitindo selecionar uma ou mais para inclusão no planejamento.
- Botões na Janela:
- ‘Salvar’: valida e armazena as informações do planejamento. Caso algum campo obrigatório não seja preenchido, o sistema não salvará o registro.
- ‘Cancelar’: fecha a janela sem salvar as alterações.
4.0 Versão do Sistema Documentado
Versão do Sistema
Data
Autor/Revisor
2506
30/06/2025
Adriano França
