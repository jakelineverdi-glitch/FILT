---
confluence_page_id: 5322735617
confluence_versao: 3
titulo: "Atividades de Lavoura"
status: ativa
sincronizado_em: 2026-08-05T13:26:38
---

# Atividades de Lavoura

Objetivo
Esta rotina tem como finalidade permitir que produtores rurais e gerentes agrícolas filtrem e visualizem relatórios detalhados das atividades de lavoura, utilizando critérios específicos para consulta. Através dela, é possível analisar os apontamentos realizados, acompanhar os custos envolvidos e conferir as informações relacionadas às atividades agrícolas, garantindo maior rastreabilidade e apoio à gestão operacional.
Índice
---
1.0 Pré-requisitos
Para utilização desta rotina, é necessário que:
- O usuário possua acesso ao módulo Produtor Rural, pois a rotina está disponível exclusivamente para esse módulo;
- Existam atividades de lavoura cadastradas na rotina Registrar Atividades, localizada em ERP » Produtor Rural » Gestão de Safra » Registrar Atividades;
- Os cadastros de itens (insumos) e atividades estejam devidamente configurados e classificados como do tipo Lavoura no sistema.
2.0 Filtros
Ao acessar a tela, a coluna de filtros é exibida automaticamente. Para gerar o relatório, preencha os filtros conforme necessário e clique em Filtrar. O relatório considera apenas atividades classificadas com a categoria Lavoura.
Os filtros disponíveis são:
- Empresa: Opcional. Grupo empresarial ao qual o estabelecimento pertence.
- Estabelecimento: Obrigatório. Estabelecimento cujas atividades serão consultadas. Apenas os estabelecimentos vinculados à empresa informada serão exibidos.
- Planejamento de Safra: Opcional. Planejamento de safra vinculado às atividades. Ao informar este filtro, os campos Fazenda, Safra e Cultura são preenchidos automaticamente com base nos dados do planejamento. Quando informado, os filtros Fazenda, Safra, Data Inicial e Data Final deixam de ser obrigatórios.
- Safra: Obrigatório quando o filtro Planejamento de Safra não estiver informado. Safra à qual as atividades pertencem.
- Fazenda: Obrigatório quando o filtro Planejamento de Safra não estiver informado. Fazenda onde as atividades foram realizadas.
- Área/Talhão: Opcional. Área ou talhão onde as atividades foram realizadas. Quando houver Planejamento de Safra informado, serão exibidas apenas as áreas/talhões vinculados ao planejamento.
- Data Inicial e Data Final: Obrigatórios quando o filtro Planejamento de Safra não estiver informado. Indicam o período de consulta das atividades. A filtragem considera a data inicial da atividade, ou seja, atividades iniciadas dentro do período são listadas mesmo que tenham sido finalizadas após a data final informada.
- Tipo de Atividade: Opcional. Tipo da atividade cadastrada no sistema.
- Apontamento/Registro de Atividade: Opcional. Código do apontamento para buscar um registro específico.
- Item/Insumo: Opcional. Insumo utilizado na atividade.
- Patrimônio: Opcional. Patrimônio ou máquina utilizado na atividade.
- Serviço: Opcional. Serviço utilizado na atividade.
- Status da Atividade: Opcional. Situação atual da atividade. As opções disponíveis são Cadastrado, Em aplicação e Concluído.
Após preencher os filtros desejados, clique em Filtrar para gerar o relatório. Para limpar todos os campos, clique em Limpar.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Estrutura e exibição dos dados no relatório
Após aplicar os filtros, o relatório é exibido organizado pelos seguintes agrupamentos: Cultura como agrupamento principal, seguido por Área/Talhão e por último Cultivar. No cabeçalho de cada grupo são exibidos a Cultura, a Área/Talhão e o tamanho total da área.
Para cada cultivar são listados todos os apontamentos realizados, com as seguintes colunas:
- Data Registro: Data em que o apontamento foi registrado.
- Apontamento: Número do apontamento, exibido como link que direciona para a tela de visualização ou impressão do registro.
- Item: Item, bem ou serviço aplicado na atividade.
- Tipo: Indica se o registro é um Insumo ou Patrimônio ou Serviço.
- Unidade: Unidade de medida do item conforme cadastro.
- Quantidade Total: Quantidade total aplicada.
- Valor Unitário: Valor unitário do item.
- Valor Total: Valor total calculado.
Cada linha do relatório representa um item. Para apontamentos com múltiplos itens, o número do apontamento e a data são repetidos em cada linha. Insumos e serviços são exibidos em linhas distintas, respeitando seus respectivos tipos e valores.
Ao final de cada cultivar são exibidos os totais de Insumos, Serviços e Patrimônio. Ao final do relatório é apresentado o consolidado geral de todas as áreas.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Totalizadores por Área/Cultivar e Total Geral
Para cada área e cultivar, o rodapé exibe:
- Total de Insumos: Soma dos valores totais dos itens do tipo Insumo.
- Total de Serviços: Soma dos valores totais dos itens do tipo Serviço.
- Total Patrimônio: Soma dos valores totais dos itens do tipo Patrimônio.
- Total Geral por cultivar: Soma de insumos, serviços e patrimônios aplicados na variedade.
Ao final do relatório é exibido o totalizador consolidado:
- Total Geral de Insumos
- Total Geral de Serviços
- Total Geral consolidado (insumos + patrimônio + serviços de todas as áreas)
Observação: Os totalizadores permitem análise clara e consolidada dos custos por fazenda, área e cultivar, incluindo gastos com máquinas, insumos e serviços.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Exportação do relatório (PDF e XLSX)
O relatório disponibiliza botões de download para exportação nos formatos PDF e XLSX.
Exportação PDF:
- O relatório é gerado sem agrupamento por atividade.
- Os apontamentos são listados de forma contínua por Área/Talhão e Cultivar.
- A exportação inclui as colunas definidas na seção 2.1 Estrutura e exibição dos dados no relatório.
Exportação XLSX:
- O relatório é gerado sem agrupamento por atividade.
- Os dados são exibidos linha a linha, sem linhas vazias ou valores zerados indevidos.
- O arquivo permite a utilização de filtros no cabeçalho.
- Os valores numéricos são exportados sem o caractere ' antes do número, permitindo o uso de fórmulas no Excel.
- A exportação inclui as colunas definidas na seção 2.1 Estrutura e exibição dos dados no relatório.
[conteúdo visual omitido — ver página/tarefa original]
---
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
27/04/2026
Autor: Eduardo Krause
 
