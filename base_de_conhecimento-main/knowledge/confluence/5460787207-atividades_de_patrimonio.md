---
confluence_page_id: 5460787207
confluence_versao: 4
titulo: "Atividades de Patrimônio"
status: ativa
sincronizado_em: 2026-08-05T13:26:38
---

# Atividades de Patrimônio

Objetivo
Esta rotina tem como finalidade permitir que produtores rurais, gestores agrícolas e analistas filtrem e visualizem relatórios detalhados dos apontamentos de atividades vinculadas a patrimônios (máquinas e equipamentos). Através dela, é possível controlar a operação por bem, garantir a rastreabilidade das atividades executadas, analisar os custos por patrimônio e apoiar a tomada de decisão relacionada à utilização e manutenção dos ativos.
Índice
1.0 Pré-requisitos
Para utilização desta rotina, é necessário que:
- O usuário possua acesso ao módulo Produtor Rural, pois a rotina está disponível exclusivamente para esse módulo;
- Existam atividades cadastradas na rotina Registrar Atividades, localizada em ERP » Produtor Rural » Gestão de Safra » Registrar Atividades;
- Existam cadastros de atividades classificados com a categoria Patrimônio;
- Existam patrimônios (máquinas e equipamentos) cadastrados no sistema;
- Existam apontamentos de atividades vinculados a patrimônios.
2.0 Filtros
Ao acessar a tela pelo submenu Atividades de Patrimônio, a coluna de filtros é exibida automaticamente. Enquanto nenhum filtro for aplicado, a tela exibe a mensagem “Preencha as informações do filtro para gerar o relatório.” A coluna de filtros também pode ser exibida ou ocultada através do ícone de filtro localizado no canto superior direito da tela.
O relatório considera apenas atividades classificadas com a categoria Patrimônio, conforme definido em Registrar Atividades » Card Apontamento » Configuração de Atividade » Categoria.
Os filtros disponíveis são:
- Empresa: Grupo empresarial ao qual o estabelecimento pertence. Lista as empresas disponíveis para o cliente.
- Estabelecimento: Estabelecimento cujas atividades serão consultadas.
- Data Inicial e Data Final: Obrigatórios. Indicam o período de consulta das atividades. A filtragem considera exclusivamente a data inicial da atividade cadastrada em Registrar Atividades, ou seja, atividades iniciadas dentro do período são listadas mesmo que tenham sido finalizadas após a data final informada.
- Fazenda: Opcional. Fazenda onde as atividades foram realizadas, conforme informado no cadastro da atividade.
- Safra: Opcional. Safra à qual as atividades pertencem, conforme informado no cadastro da atividade.
- Patrimônio: Opcional. Patrimônio ou máquina utilizado na atividade, conforme card Máquinas da rotina Registrar Atividades.
- Tipo de Atividade: Opcional. Tipo da atividade cadastrada no sistema (manutenção, abastecimento etc.). Permite a seleção de mais de uma atividade.
- Código da Atividade: Opcional. Código gerado automaticamente no cadastro da atividade, utilizado para buscar um registro específico.
- Grupo (Insumo): Opcional. Grupo informado no cadastro dos insumos utilizados nas atividades de patrimônio. Permite a seleção de mais de um grupo de itens.
- Item (Insumo): Opcional. Insumo utilizado na atividade, conforme card Insumos da rotina Registrar Atividades. Permite a seleção de mais de um item.
- Status da Atividade: Opcional. Situação atual da atividade. As opções disponíveis são Cadastrado e Concluído.
Após preencher os filtros desejados, clique em Filtrar para gerar o relatório. Para limpar todos os campos, clique em Limpar.
[conteúdo visual omitido — ver página/tarefa original]
---
2.1 Estrutura e exibição dos dados no relatório
Após aplicar os filtros, o relatório é exibido em um card principal denominado Apontamento de Patrimônio, com agrupamento principal por Patrimônio, sem agrupamento por atividade. No cabeçalho de cada grupo são exibidos o patrimônio e a sua nomenclatura.
Para cada patrimônio são listados todos os apontamentos realizados, com as seguintes colunas:
- Data Registro: Data em que o apontamento foi registrado.
- Apontamento: Número do apontamento, exibido como link que direciona para a tela de visualização ou impressão do registro.
- Contador Inicial: Leitura do contador da máquina no início da atividade, conforme card Máquinas da rotina Registrar Atividades.
- Contador Final: Leitura do contador da máquina ao final da atividade, conforme card Máquinas da rotina Registrar Atividades.
- Contador Total: Total apurado entre o contador final e o contador inicial, conforme regra aplicada na rotina Registrar Atividades.
- Item: Item ou serviço aplicado na atividade.
- Tipo: Indica se o registro é um Insumo ou Serviço.
- Unidade: Unidade de medida do item conforme cadastro no card de insumos.
- Quantidade Total: Quantidade total aplicada.
- Valor Unitário: Valor unitário do item.
- Valor Total: Valor total calculado.
Cada linha do relatório representa um item. Para apontamentos com múltiplos itens, o número do apontamento e a data são repetidos em cada linha. Insumos e serviços são exibidos em linhas distintas, respeitando seus respectivos tipos e valores.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Totalizadores por Patrimônio e Total Geral
Para cada patrimônio, o rodapé exibe:
- Total de Insumos: Soma dos valores totais dos itens do tipo Insumo.
- Total de Serviços: Soma dos valores totais dos itens do tipo Serviço.
- Total Geral do Patrimônio: Soma do total de insumos com o total de serviços.
Ao final do relatório, quando houver mais de um patrimônio, é exibido o totalizador consolidado:
- Total Geral de Insumos (todos os patrimônios)
- Total Geral de Serviços (todos os patrimônios)
- Total Geral consolidado (insumos + serviços de todos os patrimônios)
Observação: Os totalizadores permitem análise clara dos custos por patrimônio e visão consolidada dos gastos com máquinas e equipamentos.
[conteúdo visual omitido — ver página/tarefa original]
---
2.3 Exportação do relatório (PDF e XLSX)
O relatório disponibiliza botões de download para exportação nos formatos PDF e XLSX.
Exportação PDF:
- O relatório é gerado sem agrupamento por atividade.
- Os apontamentos são listados de forma contínua por Patrimônio.
- A exportação inclui as colunas definidas na seção 2.1 Estrutura e exibição dos dados no relatório, incluindo Contador Inicial, Contador Final e Contador Total.
Exportação XLSX:
- O relatório é gerado sem agrupamento por atividade.
- Os dados são exibidos linha a linha, sem linhas vazias ou valores zerados indevidos.
- O arquivo permite a utilização de filtros no cabeçalho.
- Os valores numéricos são exportados sem o caractere ' antes do número, permitindo o uso de fórmulas no Excel.
- A exportação inclui as colunas definidas na seção 2.1 Estrutura e exibição dos dados no relatório, incluindo Contador Inicial, Contador Final e Contador Total.
[conteúdo visual omitido — ver página/tarefa original]
---
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
11/06/2026
Autor: Eduardo Krause
