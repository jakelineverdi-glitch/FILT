---
confluence_page_id: 4987944358
confluence_versao: 3
titulo: "Vendas » Carteira de Clientes"
status: ativa
sincronizado_em: 2026-08-05T13:28:43
---

# Vendas » Carteira de Clientes

Objetivo
O objetivo dessa funcionalidade é permitir ao gestor financeiro a análise e controle dos limites de crédito concedidos aos clientes, seja individualmente ou por grupos de crédito, e gerar relatórios completos com a possibilidade de exportação para PDF. A rotina é composta por um menu de fácil acesso, filtros dinâmicos para detalhamento das informações e geração de relatórios que podem ser exportados e baixados em formato PDF, refletindo as informações em tela.
---
Índice
---
Acesso
- Relatórios » Vendas » Carteira de Clientes
---
 Pré-requisitos
Para utilizar o Relatório de Carteira de Clientes, é necessário que:
- O usuário possua acesso ao menu de relatórios.
- Estejam registrados os limites de crédito individual no cadastro de pessoas e em grupo no cadastro de Grupo de Crédito.
- O cadastro de vendedores esteja vinculado aos respectivos clientes.
[conteúdo visual omitido — ver página/tarefa original]
---
Seção Filtros
Os filtros disponíveis são:
- Grupo de Crédito: Filtra pessoas pertencentes a um grupo de crédito.
- Pessoa: Seleção de uma ou mais pessoas cadastradas.
- Complemento: Filtra pelos complementos vinculados às pessoas selecionadas.
- Vendedor: Filtra por vendedores específicos, retornando apenas clientes associados.
- Status de Crédito: Filtra por limites zerados/excedidos, positivos ou todos.
- Ordenar Por: Permite ordenar os resultados por saldo de limite de crédito, por pessoa (alfabética) ou por grupo (alfabética).
[conteúdo visual omitido — ver página/tarefa original]
Os resultados podem ser ordenados conforme a seleção no filtro "Ordenar Por":
- Por pessoa: Ordem alfabética considerando os nomes das pessoas.
- Por grupo: Ordem alfabética considerando os nomes dos grupos de crédito.
- Por saldo de limite de crédito: Ordenação decrescente, do maior para o menor saldo disponível.
---
Visualização do Relatório
O relatório apresenta os dados de limite de crédito de cada cliente, com informações detalhadas de:
- Pessoa: Código e nome da pessoa, com link para o cadastro.
- Grupo: Código e nome do grupo, com link para o cadastro. Se não houver grupo, será exibido um "-".
- Limite Aplicado: Valor total do limite de crédito.
- Disponível: Valor disponível do limite de crédito.
- Revisão: Data da próxima revisão do limite de crédito.
- Saldo: Percentual de saldo disponível.
[conteúdo visual omitido — ver página/tarefa original]
Além disso, os dados são agrupados por pessoa e grupo de crédito, e ao expandir cada agrupamento, são exibidas informações adicionais de complemento (endereço) e vendedor associado.
[conteúdo visual omitido — ver página/tarefa original]
Exportação do Relatório em PDF
Foi implementada a exportação do relatório de Carteira de Clientes para o formato PDF.
[conteúdo visual omitido — ver página/tarefa original]
 Essa funcionalidade garante que o relatório gerado em tela seja exportado com a mesma formatação, estrutura e dados filtrados, incluindo agrupamentos por pessoa e grupo. 
[conteúdo visual omitido — ver página/tarefa original]
Data da Documentação
Autor/Revisor
18/12/2025
Autor: Toni Roger
