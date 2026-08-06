---
confluence_page_id: 4987942554
confluence_versao: 2
titulo: "Estoque» Movimentação do Item"
status: ativa
sincronizado_em: 2026-08-05T13:28:20
---

# Estoque» Movimentação do Item

Objetivo
O Relatório de Movimentação do Item tem como objetivo apresentar um histórico completo de todas as movimentações do produto desde sua criação no sistema. Ele exibe tanto as entradas quanto as saídas, incluindo:
- Notas fiscais de compra e venda
- Ajustes de estoque (positivos e negativos)
- Reajustes de custo
- Transferências entre locais de estoque
Além disso, o relatório permite visualizar a movimentação segmentada por local de armazenamento, oferecendo uma visão mais precisa da distribuição dos produtos dentro da empresa. Trata-se de uma ferramenta essencial para o controle de gestão, auxiliando na análise de:
- Custos atualizados
- Histórico de movimentações
- Saldos disponíveis por local e período
Esse relatório é ideal para quem precisa acompanhar com precisão a rotatividade dos produtos, tomar decisões estratégicas sobre estoque e garantir a consistência contábil e operacional.
Acesso
Relatórios » Estoque » Movimentação do item 
Índice:
1.0 Pré-requisitos:
Para utilizar a rotina de Movimentação do Item, é necessário que o item já possua movimentações registradas no sistema, como:
- Entradas: provenientes de notas de compra, devoluções ou ajustes positivos;
- Saídas: decorrentes de vendas, transferências ou ajustes negativos;
- Reajustes de custo: que atualizam o valor do item com base nas movimentações;
- Transferências entre estoques: movimentações entre o estoque padrão e demais locais de armazenamento. Essas movimentações são fundamentais, pois é a partir delas que o relatório calcula os custos, apresenta os saldos atualizados e detalha a movimentação do item por tipo, data e local de estoque. Sem essas movimentações registradas, a rotina não terá dados para exibir.
- Pesagem: é necessário que o romaneio já esteja devidamente registrado no sistema, contemplando as informações básicas do cliente, do veículo e do produto a ser pesado. O processo de pesagem depende do registro dos dados de entrada, onde o sistema considera o peso bruto inicial do veículo, e do registro da tara, que corresponde ao peso do veículo vazio. Com base nessas informações, o sistema calcula automaticamente o peso líquido da carga. Além disso, é indispensável que o item esteja previamente cadastrado para que o resultado da pesagem seja corretamente vinculado ao estoque e às movimentações correspondentes. Sem o registro adequado dessas etapas, a rotina de pesagem não terá como processar os dados, impossibilitando a geração do romaneio e o posterior faturamento.
2.0 Seção “Filtros de Busca”
Ao acessar a rotina de Movimentação do Item, a tela inicial será composta por um filtro de busca, que permite refinar a consulta com base em três campos principais:
- Item (campo obrigatório):
É necessário informar o item que será consultado, podendo buscá-lo pelo nome ou pelo código de cadastro utilizado no sistema.
- Data Inicial:
Define o início do período de busca. A partir dessa data, serão listadas todas as movimentações registradas para o item.
- Data Final:
Define o fim do período de análise. Todas as movimentações até essa data serão consideradas no relatório.
Esse filtro garante que a consulta seja direcionada e eficiente, retornando apenas as movimentações relevantes do item no intervalo de tempo desejado.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção ''Resultado da Busca''
Após aplicar os filtros de busca, o sistema retorna os dados referentes ao item selecionado. A visualização será organizada em três quadros principais: Item, Resumo e Movimentações.
3.1 Quadro: Item
Exibe as informações básicas do item consultado, incluindo:
- Nome do produto
- Período da consulta (conforme a data inicial e final aplicadas no filtro)
[conteúdo visual omitido — ver página/tarefa original]
3.2 Quadro: Resumo
Este quadro apresenta um panorama do item, com informações relevantes para gestão de estoque e custo:
- Custo Médio Atual
- Data da Última Entrada
- Data da Última Saída
- Saldos de Estoque, detalhados por tipo:
- Estoque Físico
- Estoque a Receber
- Estoque em Trânsito a Receber
- Estoque a Entregar
- Estoque em Trânsito a Entregar
- Estoque Disponível
Esses saldos são organizados por local de estoque, podendo ser o estoque padrão ou qualquer outro local previamente cadastrado no sistema.
[conteúdo visual omitido — ver página/tarefa original]
3.3 Quadro: Movimentações
Neste quadro, você encontrará quatro abas distintas que detalham todos os tipos de movimentação do item:
4.0 Movimentação por Local
Apresenta as movimentações organizadas por local de estoque, detalhando:
- Saldo Inicial
- Entradas
- Saídas
- Saldo Final
Você pode filtrar tanto o local de estoque quanto o tipo de saldo que deseja visualizar.
5.0 Custo Médio
Lista todas as movimentações que impactaram o custo médio do item, incluindo:
- Entradas com atualização de custo
- Reajustes manuais ou automáticos
6.0 Notas Fiscais de Entrada
Mostra todas as notas de compra vinculadas ao item dentro do período filtrado. Para cada nota, são apresentados:
- Número da Nota
- Data e Hora de Lançamento
- Local de Estoque
- Valor Unitário
- Quantidade
- Valor Contábil
- Impostos: ICMS, PIS, COFINS, ICMS-ST
- CMV (Custo da Mercadoria Vendida)
6.1 Notas Fiscais de Saída
Apresenta todas as notas de venda em que o item foi movimentado, com os mesmos detalhes da aba de entrada:
- Número da Nota
- Data e Hora de Lançamento
- Local de Estoque
- Valor Unitário
- Quantidade
- Valor Contábil
- Impostos: ICMS, PIS, COFINS, ICMS-ST
- CMV
[conteúdo visual omitido — ver página/tarefa original]
7.0 Pesagens 
A tela exibida corresponde ao módulo Movimentação de Item, mais especificamente na aba Pesagens, que puxa os dado preenchido em: “Processos > Cereais > Pesagem”
O usuário deve entra no estoque, acessa a movimentação de itens, aplica filtros (como período de data e item específico) e, ao selecionar a aba Pesagens, são apresentados os registros correspondentes.
Elementos da tela:
Menu de abas:
- Pesagens 
Colunas exibidas na listagem:
- Data Pesagem – Data e hora em que a pesagem foi registrada.
- Número Pesagem – Código sequencial da pesagem.
- Safra – Nome/identificação da safra.
- Produtor – Nome do produtor vinculado ao registro.
- Fazenda – Nome da fazenda onde ocorreu a operação.
- Área/Talhão – Identificação da área ou talhão.
- Cultivar – Tipo e variedade do produto colhido (ex.: Milho).
- Local Estoque – Local de armazenamento (armazém ou almoxarifado).
- Transportadora – Nome da empresa ou pessoa responsável pelo transporte.
- Motorista – Nome do motorista vinculado à pesagem.
[conteúdo visual omitido — ver página/tarefa original]
8.0 Seção ''Download em CSV''
Após consultar os saldos e detalhes de movimentações do item, é possível exportar os dados diretamente da tela. Para isso, localize o ícone com três pontos no canto superior direito do quadro Movimentações. Ao clicar nesse ícone, será disponibilizada a opção de gerar um relatório em formato CSV, contendo as seguintes informações:
- Movimentações do Produto: Entradas, saídas, saldos e totais por data e tipo de operação.
- Custo do Produto: Histórico de reajustes e atualizações do custo médio.
- Notas Fiscais de Entrada e Saída: Dados completos das notas, com valores, impostos e locais de estoque.
- Organização por Locais de Estoque: As informações são separadas por cada local de armazenamento cadastrado no sistema, facilitando a análise segmentada. Esse recurso é ideal para quem precisa realizar análises externas, auditorias ou manter um registro consolidado das movimentações para fins fiscais e gerenciais.
- [conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
8.1 Seção Download em CSV Pesagem 
Para baixar o arquivo CSV, deve ir nos menu representado no sistema com 3 pontos na vertical no lado direito, como mostra na imagem a seguir, e selecionar a opção de Downloads em CSV.
[conteúdo visual omitido — ver página/tarefa original]
Colunas exibidas na listagem:
- Data Pesagem – Data e hora em que a pesagem foi registrada.
- Número Pesagem – Código sequencial da pesagem.
- Safra – Nome/identificação da safra.
- Produtor – Nome do produtor vinculado ao registro.
- Fazenda – Nome da fazenda onde ocorreu a operação.
- Área/Talhão – Identificação da área ou talhão.
- Cultivar – Tipo e variedade do produto colhido (ex.: Milho).
- Local Estoque – Local de armazenamento (armazém ou almoxarifado).
- Transportadora – Nome da empresa ou pessoa responsável pelo transporte.
- Motorista – Nome do motorista vinculado à pesagem.
[conteúdo visual omitido — ver página/tarefa original]
9.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2507
22/07/2025
Anelize Krause
2508
13/08/2025
Mayara Xavier Simões
