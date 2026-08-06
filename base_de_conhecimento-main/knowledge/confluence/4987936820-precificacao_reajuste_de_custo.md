---
confluence_page_id: 4987936820
confluence_versao: 2
titulo: "Precificação » Reajuste de Custo"
status: ativa
sincronizado_em: 2026-08-05T13:27:48
---

# Precificação » Reajuste de Custo

Objetivo
Essa rotina tem como finalidade ajustar os valores de itens ou serviços conforme as variações de preço ou custo ao longo do tempo.
Esses ajustes são importantes para manter o equilíbrio financeiro da empresa e garantir que os custos reais estejam corretamente refletidos nos preços dos produtos ou serviços oferecidos.
Acesso
Processos » Precificação » Reajuste de Custos
Índice
1.0 Pré-requisitos
Antes de utilizar a rotina de reajuste de custo, é fundamental verificar se as fórmulas de cálculo estão corretas e alinhadas com os critérios adotados pela sua empresa. Essa validação garante que o reajuste seja aplicado de forma precisa e coerente com a política de custos utilizada no negócio. Para isso, acesse a rotina:
Lá, você poderá consultar, ajustar ou confirmar as fórmulas responsáveis pelos cálculos dos diferentes tipos de custo utilizados no sistema.
2.0 Seção ''Filtro de Busca''
Ao acessar a rotina, o primeiro passo é aplicar os filtros obrigatórios, selecionando a empresa, a filial e o item que será reajustado. A busca do item pode ser feita de forma mais ampla, utilizando a hierarquia Nível de Grupo » Grupo de Concentração de Itens, o que permite selecionar mais de um item para reajuste de uma só vez.
[conteúdo visual omitido — ver página/tarefa original]
- Empresa: Usado para definir o grupo empresarial. Por padrão, o sistema preenche automaticamente com o grupo vinculado à filial acessada.
- Estabelecimento: Permite selecionar as filiais que terão os itens reajustados. Inicialmente, exibe a filial logada, mas é possível selecionar mais de uma.
- Nível de Grupo: Define o nível da hierarquia de grupos a ser utilizado no reajuste. Somente uma opção pode ser selecionada por vez.
- Grupo: Filtra os grupos disponíveis com base no nível de grupo escolhido. Possibilita segmentar os itens que serão ajustados.
- Item: Seleciona os itens que serão incluídos no reajuste. É possível selecionar mais de um item, conforme os filtros aplicados no campo Grupo.
2.1 Seção ''Processo de Reajuste''
O processo de reajuste funciona em 3 etapas:
1ª etapa: Seleção dos Itens
[conteúdo visual omitido — ver página/tarefa original]
Após aplicar os filtros, o sistema listará os itens conforme os critérios definidos. As colunas apresentadas na listagem são:
- Código do Item: Identificador do produto ou serviço.
- Descrição: Nome ou descrição do item.
- UN: Unidade de medida tributária do item.
- Custo de Aquisição: Valor de aquisição do item, com base na data e hora informadas.
- Custo Médio: Média ponderada dos custos do item no mesmo período.
- Custo Presente: Custo atual do item, considerando as movimentações mais recentes.
- Custo PMZ: Custo calculado pelo método PMZ (Preço Médio Z), conforme data e hora aplicadas.
2ª Etapa: Simulação de Valores
Nesta etapa, é possível simular os valores a serem reajustados. Informe os dados variáveis, especificando se o custo sofrerá aumento ou redução, e preencha as informações na tela:
[conteúdo visual omitido — ver página/tarefa original]
- Data de Reajuste: O novo custo passa a valer a partir do momento do reajuste, servindo como base para as movimentações futuras.
- Hora de Reajuste: Pegará o horário da operação realizada
- Tipo de Custo: Esse campo você pode selecionar o tipo de custo que deseja reajustar. Ele conte quatro tipos de custos no sistema. 
- Custo Aquisição: É o valor pago na última compra do item, incluindo todos os encargos envolvidos, como frete, impostos, seguros e taxas. 
- Custo Médio: É a média ponderada entre os custos das entradas (compras) e as quantidades do item em estoque. Ele se ajusta sempre que há nova entrada com preço diferente. 
- Custo Presente: Representa o custo atual do item, ou seja, o valor mais recente considerado base para cálculo de saídas e operações no sistema. 
- Custo PMZ: É um método de cálculo específico que considera o custo médio de várias fontes (inclusive movimentações e ajustes internos), com regras definidas pelo sistema.
Geralmente é usado para cenários mais técnicos, com maior controle contábil e fiscal.
[conteúdo visual omitido — ver página/tarefa original]
3 etapa: Aplicar Valores
Nesta etapa, será exibido um resumo do processo de reajuste, com base nas informações aplicadas nos passos anteriores. A tela apresenta os seguintes dados:
- Descrição do Item: Nome ou identificação do item selecionado para reajuste.
- Unidade de Medida (UN): Unidade tributária vinculada ao item (ex: UN, KG, CX).
- Custo de Aquisição Atual: Valor atualmente registrado como custo de aquisição do item.
- Custo de Aquisição Simulado: Novo valor calculado com base no tipo de reajuste escolhido (percentual, valor unitário ou fixo).
[conteúdo visual omitido — ver página/tarefa original]
Para aplicação do novo custo, clique em finalizar.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
Maio de 2023
28/05/2023
Autor: Eduarda
2506
16/06/2025
Autor: Wyllian Rodrigues
 
