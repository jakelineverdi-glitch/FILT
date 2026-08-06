---
confluence_page_id: 4987939437
confluence_versao: 2
titulo: "Estoque » Recálculo Estoque"
status: ativa
sincronizado_em: 2026-08-05T13:28:13
---

# Estoque » Recálculo Estoque

Objetivo
A rotina de Recálculo de Estoque tem como principal objetivo garantir a integridade, precisão e consistência das informações de saldo dos itens registrados no sistema. Por meio dela, é possível reprocessar o saldo de estoque dos itens para corrigir inconsistências que possam ter sido causadas por falhas operacionais, erros sistêmicos, lançamentos retroativos ou alterações manuais. Essa funcionalidade é fundamental para manter a acuracidade dos dados de estoque e assegurar que os saldos exibidos estejam alinhados com a movimentação real dos produtos.
Acesso
Processos » Estoque » Recálculo Estoque
Índice
1.0 Pré-requisitos
Para utilizar a rotina de recálculo de estoque, é necessário:
- Possuir permissão de acesso ativa à rotina no módulo de Estoque;
- Ter movimentações de estoque previamente registradas no sistema (entradas, saídas, ajustes, etc.);
- Configurações de locais de estoque devidamente associadas aos itens e às filiais;
- Preferencialmente, garantir que não haja movimentações em andamento no momento da execução do recálculo, a fim de evitar divergências.
2.0 Recálculo de Estoque
Ao acessar a rotina, será exibida uma aba lateral de filtros onde o usuário deve informar os critérios para o recálculo:
- Empresa: selecionar a empresa onde os itens estão registrados;
- Filial: selecionar uma ou mais filiais cujos estoques serão recalculados;
- Nível do Grupo: selecionar o nível hierárquico (grupo, subgrupo, etc.);
- Grupo: selecionar o grupo de itens desejado;
- Itens: selecionar especificamente os itens a serem recalculados.
[conteúdo visual omitido — ver página/tarefa original]
Após definir os filtros, clique no botão ‘Filtrar’ para iniciar o processo, que é dividido em três etapas:
- Seleção dos Itens
- Consulta de Saldos
- Aplicação dos Valores
2.1 Seleção dos Itens
Nesta etapa, são listados todos os itens resultantes do filtro. O usuário deve marcar os itens que realmente deseja submeter ao recálculo.
[conteúdo visual omitido — ver página/tarefa original]
É possível retornar à aba de filtros clicando no ícone de filtro para adicionar ou remover itens.
[conteúdo visual omitido — ver página/tarefa original]
O botão “Limpar” remove todos os itens selecionados da lista.
[conteúdo visual omitido — ver página/tarefa original]
Após selecionar os itens, clique em “Próximo”.
[conteúdo visual omitido — ver página/tarefa original]
Será exibido um alerta informando que itens sem movimentação não serão considerados no recálculo. Recomenda-se evitar qualquer movimentação de estoque durante a execução do processo para garantir a integridade dos resultados.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Consultar Saldos
Nesta etapa, o sistema exibe os saldos atuais dos itens por local de estoque, incluindo:
- Saldo Físico
- Saldo Disponível
- Em Trânsito a Receber
- Em Trânsito a Entregar
- A Receber
- A Entregar
- De Terceiros
- Em Terceiros
- Em Depósito
- A Fixar
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após verificar os dados, defina a Data Inicial a partir da qual o recálculo será executado. Em seguida, clique em “Recalcular”.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Será exibido um alerta informando que os saldos serão atualizados. Após confirmar clicando em “OK”, o sistema dará início ao processamento.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Aplicar Valores
Concluído o recálculo, o sistema apresentará os saldos antigos e os novos saldos para cada item, possibilitando uma comparação visual entre os valores antes e depois do ajuste.
Ao clicar em “Finalizar”, o sistema retornará à tela inicial com a aba de filtros aberta para permitir um novo recálculo, se necessário.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
Maio 2023
31/05/2023
Autor: Afonso Krupczak
2506
26/06/25
Revisor: Maria Carolina
 
