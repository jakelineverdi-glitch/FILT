---
confluence_page_id: 4987915713
confluence_versao: 2
titulo: "Recomendação Agronômica » Processar Recomendação Agronômica"
status: ativa
sincronizado_em: 2026-08-05T13:26:35
---

# Recomendação Agronômica » Processar Recomendação Agronômica

Objetivo
A rotina Processar Recomendação Agronômica tem como objetivo disponibilizar aos técnicos agrícolas uma interface específica para execução das recomendações agronômicas planejadas pelos agrônomos. Essa funcionalidade permite que o técnico visualize as recomendações agrupadas por status (Cadastrada, Em Aplicação, Concluída ou Cancelada), consulte informações detalhadas, registre a retirada de produtos do estoque, processe atividades de aplicação por talhão, informe o uso de máquinas e equipes, e, quando necessário, registre devoluções de insumos. A rotina organiza o fluxo operacional da aplicação agronômica, garantindo rastreabilidade, segurança na execução e integração com o controle de estoque.
---
Acesso
Filt » Produtor Rural » Recomendação Agronômica » Processar Recomendação Agronômica
---
Índice
- Objetivo
- Acesso
- Índice
- 1.0- Pré-Requisitos
- 2.0 - Tela Inicial da Rotina
- 2.1 - Submenu “Processar Recomendação Agronômica”
- 2.2 - Grid de Visualização
- 2.3 - Filtro de Busca
- 2.4 - Tela de Registro da Recomendação
- 3.0 Funcionalidade Geral 
- 3.1 Fluxo em Aplicação
- 3.2 Encerramento da aplicação
- 4.0 Cancelar atividade
- Versão
---
1.0 Pré-requisitos
- Existir pelo menos uma recomendação agronômica cadastrada com status "Cadastrada";
- O técnico agrícola deve possuir permissão de acesso ao módulo "Produtor Rural";
- Os produtos e serviços informados na recomendação devem estar disponíveis em estoque.
---
2.0 Tela Inicial da Rotina
2.1 Submenu "Processar Recomendacão Agronômica"
Foi criado o submenu "Processar Recomendação Agronômica" posicionado abaixo de "Recomendação Agronômica" no menu principal. O acesso é restrito aos usuários com permissão ao módulo "Produtor Rural". Ao clicar, o sistema direciona o usuário para a tela de visualização e processamento de recomendações.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Grid de Visualização
A grade apresenta as recomendações com informações similares àquelas cadastradas pelos agrônomos, porém com visão restrita e sem possibilidade de edição. As recomendações são agrupadas por status: Cadastrada, Em Aplicação, Concluída e Cancelada. As colunas "Data Inicial" e "Data Final" permitem reorganização com setas (ordenar crescente/decrescente). As recomendações são exibidas da mais recente para a mais antiga.
Campos do grid:
- Código
- Safra
- Data Inicial
- Data Final
- Fazenda
- Cultura
- Agrônomo
- Atividade
Uma legenda indica as cores ou ícones utilizados para representar o status de cada recomendação.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.3 Filtro de Busca
Ao acionar o botão de filtro, uma janela lateral é aberta. Os seguintes campos estão disponíveis para busca:
- Safra (seleção única)
- Data Inicial (data)
- Data Final (data com validação de não ser anterior à inicial)
- Fazenda (seleção única)
- Cultura (seleção única)
- Atividade (múltipla seleção)
- Status (seleção única)
A modal possui os botões: "Filtrar", "Limpar" e "Fechar".
[conteúdo visual omitido — ver página/tarefa original]
2.4 Tela de Registro da Recomendação
Ao clicar em uma recomendação na grid, é aberta uma tela dedicada contendo os detalhes do registro, organizados em cards informativos.
Cabeçalho - Card "Apontamento"
- Combobox "Configuração de Atividades": exibe apenas configurações cuja categoria seja "Lavoura";
- Combobox "Local de Estoque" (com link para cadastro);
- Campo "Data Inicial": preenchido com a data sugerida pelo agrônomo (editável);
- Campo "Data Final": preenchido com a data final sugerida (editável com validação);
- Campo "Data de Registro": preenchido automaticamente com a data atual (só leitura).
Card "Dados do Registro" (somente leitura)
- Nº da Recomendação
- Fazenda
- Safra
- Cultura
- Cultivar
- Data de Início
Card "Áreas / Talhões" (somente leitura)
- Mini-mapa com talhões
- Área Total
- Cultivar
- Percentual Utilizado
- Área Utilizada
Card "Insumos" (somente leitura)
Colunas:
- Produto
- Dosagem/ha
- Unidade
- Área
- Qtd Recomendada
- Qtd Retirada
- Qtd Devolvida
- Qtd Aplicada
Card "Dados Complementares" (se aplicável)
- Máquinas alocadas
- Equipe designada
- Serviços executados
Botões da tela
- Imprimir: gera um PDF com os dados organizados
- Processar Recomendação: avança para a execução da aplicação
- Salvar: salva os dados informados sem processar
- Voltar: retorna à tela principal sem alterações
---
3.0 Funcionalidade Geral
- Botões de Ação: Cada seção possui um botão de "ações" no final da linha, permitindo editar ou excluir entradas.
- Estrutura de Adição: Para cada seção (Máquinas, Equipe e Serviços), o botão de "Adicionar" permite incluir novos itens no sistema.
3.1 Fluxo Em Aplicação
Quando a caixa "Controla devolução" estiver marcada:
- O sistema executa a movimentação conforme a natureza "Em Aplicação";
- As atividades e a recomendação são atualizadas para status "Em Aplicação";
- O sistema habilita os botões Finalizar atividades e Cancelar atividades na tela.
 
[conteúdo visual omitido — ver página/tarefa original]
 
[conteúdo visual omitido — ver página/tarefa original]
3.2 Encerramento da aplicação
Ao clicar em Finalizar atividades, uma janela de confirmação é exibida com a pergunta: "Houve sobra de insumos nesta aplicação?"
você pode optar por:
- Encerrar sem devolução: caso as quantidades estejam corretas ou mesmo com excesso. Nesse caso, o sistema permite o encerramento, apresentando uma segunda janela caso detecte diferenças;
- Registrar devoluções: abre a tela para informar as quantidades devolvidas, movimentando o estoque e ajustando os dados da recomendação e atividades;
- Cancelar: retorna para a tela anterior sem alterações.

[conteúdo visual omitido — ver página/tarefa original]
 
[conteúdo visual omitido — ver página/tarefa original]
 
4.0 Cancelar atividades
Permite reverter todas as movimentações de estoque realizadas (Em Aplicação, Finaliza Aplicação e Devolução), excluir as atividades geradas e retornar o status da recomendação para "Cadastrada". A interface é atualizada e reexibe o botão "Gerar Atividades da Recomendação".
[conteúdo visual omitido — ver página/tarefa original]
 
Versão
Versão do Sistema
Autor/Revisor
2512
Autor: Cauan Roza Kozerski
