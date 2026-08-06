---
confluence_page_id: 4987942774
confluence_versao: 4
titulo: "Estoque » Inventário."
status: ativa
sincronizado_em: 2026-08-05T13:28:21
---

# Estoque » Inventário.

Objetivos
O relatório de Estoque de Inventário tem como objetivo apresentar, de forma consolidada, os saldos físicos dos itens em um determinado momento da contagem, permitindo a conferência entre as quantidades registradas no sistema e as quantidades apuradas fisicamente durante o inventário. Essa rotina é essencial para garantir a integridade dos dados de estoque, identificar divergências e apoiar processos de ajuste, auditoria e fechamento contábil.
Acesso
Relatórios » Estoque » Inventário
Índice
1.0 Pré-requisitos
Para utilizar a rotina de relatório de inventário de estoque, é necessário:
- Ter acesso a rotina;
- Ter movimentações e saldos atualizados no sistema até a data de referência do inventário;
- Os itens, locais de estoque, marcas e grupos devem estar devidamente cadastrados no sistema.
2.0 Relatório de Inventário
Ao acessar a rotina, será exibida a aba lateral de filtros, onde o usuário pode selecionar os parâmetros desejados para geração do relatório.
Filtros disponíveis:
- Empresa: selecionar a empresa vinculada ao inventário;
- Estabelecimento: definir o(s) estabelecimento(s) onde os itens estão localizados;
- Data de Inventário: informar a data de referência para apuração dos saldos;
- Grupo de Itens: selecionar um ou mais grupos de itens (opcional);
- Local de Estoque: filtrar por local específico onde o item está armazenado;
- Marca: selecionar a marca dos itens a serem exibidos;
- Item: busca direta por item específico;
- Tipo de Saldo de Estoque: escolher entre Físico, Em Terceiros ou De Terceiros;
- Saldo: filtrar entre Positivo, Negativo ou Zerado;
- Exibir Custo: Disponibiliza as opções "Custo Médio" e "Custo Aquisição" para seleção simultânea dos indicadores financeiros desejados.
- Atalho "Adicionar Todos": Localizado logo abaixo do multiselect, este atalho permite selecionar automaticamente todas as opções disponíveis no filtro.
- Persistência das seleções: As opções selecionadas são gravadas no cache local do usuário (LocalStorage/SessionStorage), garantindo que as últimas escolhas sejam mantidas e pré-carregadas ao retornar à tela do relatório.
- Exibir os Valores dos Itens: se marcado, o relatório exibirá também os valores financeiros dos itens (unitário e total).
[conteúdo visual omitido — ver página/tarefa original]
Após preencher os filtros desejados, clique no botão “Filtrar” para gerar a listagem de itens em tela.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Informações exibidas:
- Movimentações até: data de referência do inventário considerada para apuração dos saldos;
- Código: código interno do item;
- Item: descrição do item;
- Unidade: unidade de medida do item;
- Quantidade: saldo em estoque (conforme o tipo de saldo selecionado);
- Valor Unitário (opcional): exibido quando o campo “Exibir os Valores dos Itens” estiver marcado;
- Valor Total (opcional): resultado do valor unitário multiplicado pela quantidade.
3.0 Download dos Relatórios
O relatório de inventário pode ser exportado nos seguintes formatos:
- PDF: layout formatado, adequado para impressão e arquivamento físico.
- CSV (Excel): formato tabular, ideal para análise de dados em planilhas eletrônicas.
Para exportar, clique no botão de menu (três pontos) localizado no canto superior direito da tela.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
