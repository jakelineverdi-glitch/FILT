---
confluence_page_id: 4987942508
confluence_versao: 3
titulo: "Estoque » Estoque Mínimo"
status: ativa
sincronizado_em: 2026-08-05T13:28:19
---

# Estoque » Estoque Mínimo

Objetivo
O objetivo do Relatório de Estoque Mínimo é identificar rapidamente os itens cujo saldo atual está igual ou abaixo do nível mínimo definido, auxiliando na gestão eficiente do abastecimento. Através dessa funcionalidade, é possível antecipar necessidades de reposição, evitando rupturas no estoque e garantindo a continuidade dos processos operacionais. O relatório permite aplicar filtros detalhados por empresa, estabelecimento, item, grupo, e ordenação, oferecendo uma visão clara e organizada dos produtos que demandam atenção imediata.
Acesso
ERP » Relatórios » Estoque » Estoque Mínimo 
Índice
1.0 Pré-requisitos
Para realizar o uso da rotina de Consulta Estoque Mínimo é preciso ter movimentações no sistema com os seus itens.
2.0 Seção “Filtros de Busca”
A tela de filtros permite que o usuário refine a consulta de itens com estoque igual ou abaixo do mínimo, tornando o relatório mais preciso e personalizado conforme a necessidade da análise. Os filtros disponíveis são:
- Empresa (obrigatório): Define a empresa na qual a análise será realizada.
- Estabelecimento (obrigatório): Seleciona o local físico (filial, unidade ou centro de distribuição) cujos estoques serão avaliados.
- Item: Permite buscar um ou mais itens específicos para consulta. Também é possível selecionar todos os itens.
- Nível do grupo: Determina o nível de detalhamento da estrutura de grupos (grupo, subgrupo etc.), facilitando a segmentação dos produtos.
- Grupos: Permite selecionar um ou mais grupos de itens para filtrar os resultados.
- Ordenar por: Define a ordenação da listagem no relatório, como por menor saldo, facilitando a priorização de reposição.
- Itens iguais ou abaixo do estoque mínimo (checkbox): Quando marcada, exibe apenas os itens cujo saldo está igual ou inferior ao limite mínimo definido.
-  Estoque Projetado: Este parâmetro é uma caixa de seleção que, quando marcada, ativa a visão de estoque projetado no relatório. Quando desmarcada (configuração padrão), o relatório mantém o comportamento e as colunas existentes, sem alterações. Caixa de seleção opcional.
- Quando habilitado  detalha as novas colunas que são exibidas no grid principal do relatório  quando o parâmetro " Estoque Projetado" estiver ativo.
- Coluna "Estoque a entregar": Exibe a quantidade de itens já comprometida em pedidos de venda abertos que ainda não foram faturados. No cabeçalho da coluna, há um ícone de ajuda com a dica: "Quantidade de itens já comprometida em pedidos de venda abertos que ainda não foram faturados."
- Coluna "Saldo disponível": Calculada como Saldo Físico menos Estoque a entregar, representa a quantidade real disponível para novas vendas. O cabeçalho possui um ícone de ajuda com a dica: "Quantidade real disponível para novas vendas. (Cálculo: Saldo Físico deduzido do Estoque a Entregar)."
- Coluna "Estoque a receber": Refere-se à quantidade prevista para entrada no estoque com base em pedidos de compra ainda não recebidos. O cabeçalho inclui um ícone de ajuda com a dica: "Quantidade prevista para entrada no estoque com base em pedidos de compra ainda não recebidos."
- Coluna "Diferença" quando o checkbox “Estoque projetado“ está ativo
- Esta subseção explica a alteração na fórmula de cálculo da coluna "Diferença" quando o parâmetro de estoque projetado estiver ativo.
- Fórmula da coluna "Diferença": Quando o parâmetro "Habilitar Estoque Projetado" estiver marcado, a coluna "Diferença" será recalculada utilizando a fórmula: Diferença = (Saldo Disponível + Estoque a Receber) - Estoque Mínimo.
Os botões “Limpar” e “Filtrar” possibilitam, respectivamente, resetar os filtros aplicados ou gerar o relatório com base nos critérios definidos.
3.0 Seção “Resultado da Busca”
Após a aplicação dos filtros disponíveis na tela, o sistema exibirá uma listagem contendo os itens que se enquadram nos critérios definidos, especialmente aqueles cujo saldo físico está igual ou abaixo do estoque mínimo estipulado.
As informações são apresentadas em formato de tabela, contendo as seguintes colunas:
- Código: Número identificador único do item no sistema.
- Item: Descrição do produto ou material consultado.
- Estoque Mínimo: Quantidade mínima definida para o item, com base na política de abastecimento da empresa.
- Saldo Físico: Quantidade atualmente registrada em estoque, desconsiderando movimentações futuras.
- Diferença: Resultado da subtração entre o saldo físico e o estoque mínimo. Valores negativos indicam a necessidade de reposição urgente.
A visualização da tabela é objetiva e facilita a análise rápida de quais itens estão em situação crítica. O campo de Estoque Mínimo pode ser alterado no topo da tela para aplicar um limite geral, caso não existam parâmetros individuais cadastrados para os itens.
Essa estrutura permite que o responsável pela gestão de estoques identifique rapidamente os produtos que necessitam de reposição e priorize ações de compra ou remanejamento interno.
4.0 Seção “Download em PDF e CSV”
Após consultar os itens com saldo físico igual ou inferior ao estoque mínimo, o sistema permite a exportação dos resultados em formato PDF, facilitando o compartilhamento e o arquivamento das informações.
Para realizar o download, localize o ícone com três pontos no canto superior direito da tela do relatório.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar nesse ícone, serão disponibilizadas as seguintes opções de exportação:
- Download em PDF
Gera um arquivo em PDF contendo todos os dados listados na tela, respeitando os filtros aplicados (empresa, estabelecimento, grupos, itens etc.). O documento apresenta a tabela com colunas de Código, Item, Estoque Mínimo, Saldo Físico e Diferença, possibilitando uma visão consolidada dos itens que demandam atenção para reposição.
Essa funcionalidade é ideal para análises externas, reuniões gerenciais ou registros formais de controle de estoque.
4.1 Seção “Download em PDF”
- As diferenças devem ser representadas com ícones ou marcadores (ex: negativo com “⚠”, positivo com “✔”, zero com “–”).
[conteúdo visual omitido — ver página/tarefa original]
4.2 Seção “Pontos importantes de atenção”
O sistema permite exportar os dados apresentados na consulta em um relatório em PDF, que contém um cabeçalho padronizado e os resultados conforme os filtros aplicados. Essa funcionalidade é útil para registros internos, auditorias, reuniões ou envio para outros setores.
O cabeçalho do PDF gerado inclui as seguintes informações:
- Nome do relatório: “Relatório de Estoque Mínimo”
- Empresa e Estabelecimento: Informações conforme definidos nos filtros
- Data e hora da emissão: Momento exato da geração do relatório
Abaixo do cabeçalho, o relatório apresenta uma tabela com as seguintes colunas:
- Código do item
- Descrição do item
- Estoque Mínimo
- Estoque Físico
- Diferença: Representa quanto falta ou excede em relação ao estoque mínimo
A coluna Diferença é acompanhada de ícones visuais para facilitar a leitura:
- ⚠ para valores negativos (estoque abaixo do mínimo)
- ✔ para valores positivos (estoque acima do mínimo)
- – para valores zerados (estoque igual ao mínimo)
[conteúdo visual omitido — ver página/tarefa original]
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2508
06/08/2025
Mayara Xavier Simões
