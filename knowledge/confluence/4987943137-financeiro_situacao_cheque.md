---
confluence_page_id: 4987943137
confluence_versao: 4
titulo: "Financeiro » Situação Cheque"
status: ativa
sincronizado_em: 2026-08-05T13:28:23
---

# Financeiro » Situação Cheque

Objetivo
O relatório de Situação Cheque tem como objetivo fornecer uma visão completa e detalhada da situação atual de todos os cheques (emitidos e recebidos) registrados no sistema. Esta ferramenta é essencial para o controle financeiro, permitindo ao usuário filtrar e analisar cheques por diversos critérios, como período de emissão ou vencimento, situação, pessoa e banco. Com ele, é possível identificar rapidamente pendências, cheques compensados, devolvidos ou cancelados, facilitando a tomada de decisões e a conciliação bancária de forma ágil e precisa.
Acesso
Relatórios » Financeiro » Situação Cheque
Índice
1.0 Pré-requisitos
Para a utilização desta rotina, é necessário ter registros de cheques recebidos ou emitidos no sistema.
2.0 Filtros da Consulta
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Empresa: Selecione a empresa desejada. (Campo obrigatório)
- Estabelecimento: Selecione o estabelecimento desejado. (Campo obrigatório)
- Data base: Escolha entre "Emissão" ou "Bom para" para definir o período da consulta.
- Período: Defina um período inicial e final para a busca. (Campo obrigatório)
- Pessoa: Selecione uma pessoa específica na lista (dropdown). Considera apenas o cliente vinculado ao acerto do cheque, não o emitente.
- Situação: Selecione uma ou mais situações do cheque (ex: Pendente, Depositado, Devolvido, Repassado, Compensado, Baixado, Cancelado e Quitado em caixa).
- Emissão: Selecione o tipo de emissão do cheque (opções: emitido, recebido e terceiro).
- Banco: Selecione o banco emissor do cheque na lista (dropdown).
- Agência e conta: Preencha com os dados da agência e conta, se necessário.
- Ordenar por: Selecione o critério de ordenação do relatório (dropdown: Pessoa, Bom para e documento).
- Checkbox “Incluir cheques sem “bom para””: Marque para incluir cheques que não possuem data de vencimento.
- Checkbox “Posição retroativa”: Ao marcar, um novo campo de data é habilitado para definir a data da posição do relatório.
- Agrupar por: Selecione o critério de agrupamento dos resultados (opções: Situação, Data de emissão e Bom para).
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório
O relatório exibe os resultados da consulta com as seguintes informações:
- Cliente: Código e nome do cliente relacionado ao cheque.
- Data de bom para: A data de vencimento do cheque é exibida abaixo do nome do cliente.
- Emitente: Nome da pessoa emissora do cheque, quando for de terceiro. Caso não haja terceiro, exibe "-".
- Situação: Situação atual do cheque (ex: Pendente, Depositado, Devolvido).
- Dados do emitente: Nome do banco, agência e conta do cheque em uma única coluna (banco na linha superior; agência e conta na linha inferior, ex: Ag: 1234 | CC: 99999-X).
- Dados de depósito: Banco, agência e conta de destino do depósito, quando o cheque estiver depositado. Para cheques pendentes, recebidos em caixa ou transferidos, exibe o caixa em que o cheque se encontra. Para cheques emitidos, exibe "-"
- Data de emissão: Data de emissão do cheque.
- Número: Número do cheque. Este campo possui um link que direciona para a tela de detalhes do cheque recebido (Processos > Financeiro > Cheque recebido) ou emitido (Processos > Financeiro > Cheque emitido).
- Valor: Valor do cheque.
- Linha de totais: Apresenta a quantidade total de cheques e a soma total dos valores para a seção.
O relatório também inclui os seguintes totais:
- Total geral: O valor total de todos os cheques listados.
- Total por situação: Exibe o valor total de cheques para cada uma das situações (Pendente, Depositado, Devolvido, Baixado, Repassado, Compensado, Quitado em caixa e Cancelado).
[conteúdo visual omitido — ver página/tarefa original]
3.1 Exportação para PDF E CSV
Para exportar os dados do relatório, siga os passos abaixo:
- Clique no ícone da impressora.
- Escolha o formato desejado entre PDF e CSV.
- O PDF gerado conterá as mesmas informações apresentadas na tela do relatório, incluindo as colunas "Nome de Terceiros", "Situação", "Conta Movimento" e "Data emissão".
- O CSV é gerado em UTF-8 com separador ponto e vírgula (;), com os dados bancários em colunas separadas (Banco, Agência e Conta) e as colunas "Nome de Terceiros", "Situação", "Conta Movimento" e "Data emissão".
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2508
04/08/2025
Autor: Edlaine Jovita
2607
07/07/2026
Autor: Eduardo Krause
