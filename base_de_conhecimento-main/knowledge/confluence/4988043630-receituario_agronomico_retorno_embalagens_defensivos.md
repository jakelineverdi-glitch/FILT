---
confluence_page_id: 4988043630
confluence_versao: 4
titulo: "Receituário Agronômico » Retorno Embalagens Defensivos"
status: ativa
sincronizado_em: 2026-08-06T14:06:43
---

# Receituário Agronômico » Retorno Embalagens Defensivos

Objetivo
O relatório Retorno Embalagens Defensivo existe para que revendas possam ter acesso consolidado às informações sobre o retorno de embalagens vazias de defensivos realizadas por seus clientes. A funcionalidade permite o acompanhamento dos volumes entregues, identificação de pendências de devolução e geração de relatórios organizados para controle interno, prestação de contas e auditorias.
Acesso
Relatórios » Receituário Agronômico » Devoluções Embalagens Defensivos
Índice
1.0 Pré-requisitos
Para utilizar a rotina de relatório de receituários agronômicos é necessário:
ERP » Processos » Receituário Agronômico » Devolução Embalagens Defensivos: Através dessa rotina é registrada a devolução das embalagens de defensivos.
2.0 Filtros
Ao acessar a rotina, o sistema exibe uma aba lateral com os filtros disponíveis para consulta dos registros de devolução. Esses filtros permitem refinar as informações apresentadas, garantindo uma busca mais precisa e eficiente dos dados cadastrados.
- Empresa: Permite selecionar a empresa responsável pela emissão dos receituários e pelo controle das devoluções de embalagens.
- Estabelecimento: Campo de preenchimento obrigatório utilizado para selecionar o estabelecimento ou unidade operacional responsável pela emissão dos receituários e pela recepção das embalagens devolvidas.
- Data Inicial: Define a data de início do período a ser considerado na consulta das devoluções registradas.
- Data Final: Define a data final do período de pesquisa, delimitando o intervalo de devoluções a ser exibido.
- Item: Permite realizar a filtragem por produto ou item de defensivo específico, possibilitando identificar as devoluções relacionadas a determinado material.
- Pessoa: Permite filtrar as devoluções vinculadas a uma pessoa específica, seja produtor rural, cliente ou responsável técnico.
- Exibir itens inativos? Ao marcar essa opção, mesmo que o cadastro de um defensivo tenha sido inativado no sistema, se houve registro de devolução para ele, será exibido nesse relatório.
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os filtros e clicar no botão “Filtrar”, será exibida uma listagem com todos os receituários emitidos conforme os critérios informados.
[conteúdo visual omitido — ver página/tarefa original]
O relatório exibe na parte superior o nome do estabelecimento responsável pela operação e, logo abaixo, apresenta as notas fiscais que originaram os registros de devolução organizados por pessoa. Essa estrutura facilita a visualização das informações e o acompanhamento individualizado de cada devolução registrada.
As colunas apresentadas são:
- Série/Número: Identifica a Série e o Número da nota fiscal de origem que deu causa ao retorno das embalagens ou, quando aplicável, da própria nota de devolução/retorno vinculada. Permite rastrear a operação no XML/DANFE e no histórico da Pessoa. Ao clicar nesse campo, será aberto em nova aba, o registro da nota fiscal.
- Data emissão: Data de emissão da nota fiscal de origem.
- Natureza de operação: Exibe a natureza de operação que foi utilizada na operação que originou a nota fiscal.
- Valor total: Valor total da nota fiscal.
Ao expandir os registros de cada pessoa, o sistema exibe os detalhes da nota fiscal e do item que deram origem à devolução, assim como a quantidade de embalagens e quantidade devolvida, proporcionando maior transparência e rastreabilidade dos dados apresentados.
[conteúdo visual omitido — ver página/tarefa original]
Ao selecionar a nota fiscal no campo Série/Número, será aberta em uma nova aba a nota fiscal correspondente à venda do defensivo, permitindo a consulta detalhada do documento original.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Impressão do relatório
Para gerar a versão em PDF do relatório, clique no menu 'Três pontos' localizado no canto superior direito da tela.
O sistema irá gerar um arquivo em PDF com os registros expandidos em uma nova aba do navegador.
3.1 Notas sem devolução
O relatório passou a exibir todas as notas de venda de defensivos, inclusive aquelas que não têm devolução de embalagens registrada. Antes, apareciam apenas as notas que tinham alguma devolução vinculada.
- Para as notas sem devolução, o campo "Quantidade embalagens devolvidas" é exibido com o valor 0.
- As notas com devolução continuam funcionando como antes (nenhuma alteração nos valores).
- Essa regra vale tanto na tela quanto no relatório em PDF.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2510
17/10/2024
Autor: Raquel Trombeta
2511
28/07/2026
Autor: Toni Roger
