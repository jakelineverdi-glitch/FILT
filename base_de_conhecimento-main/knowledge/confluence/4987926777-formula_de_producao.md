---
confluence_page_id: 4987926777
confluence_versao: 2
titulo: "Fórmula de Produção"
status: ativa
sincronizado_em: 2026-08-05T13:27:18
---

# Fórmula de Produção

Objetivo
A rotina de Cadastro de Fórmulas de Produto tem como objetivo definir e estruturar a composição dos produtos resultantes de processos produtivos, permitindo que o sistema realize automaticamente: a baixa correta das matérias-primas utilizadas na produção, o cálculo preciso dos custos envolvidos no processo produtivo, a rastreabilidade completa dos insumos aplicados em cada lote produzido, a padronização das formulações, evitando erros operacionais e inconsistências e também realizar o acompanhamento do custo real e do custo planejado do produto final. Com as fórmulas devidamente configuradas, o processo produtivo torna-se mais estruturado, confiável e alinhado às necessidades de gestão e auditoria.
Acesso
ERP » Cadastros » Produção Interna » Fórmulas de Produção
Índice
1.0 Pré-requisitos
Para utilizar esta rotina, é necessário:
- Ter acesso ao módulo Produção;
- Ter os itens/insumos cadastrados no sistema;
- Ter o produto final previamente cadastrado;
2.0 Cadastrar nova Fórmula de Produção
Ao acessar a rotina, a tela principal exibirá todos os itens que possuem fórmulas cadastradas. Para cadastrar uma nova fórmula, clique no botão “Novo”, localizado no canto superior direito da tela.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seleção do Item Produzido
A primeira etapa é informar o Item produzido, que representa o produto final resultante do processo produtivo.
Os campos apresentados são:
- Item produzido: selecione o item final a ser produzido.
- Unidade de medida:  preenchida automaticamente conforme o cadastro do item. Possui hiperlink para o cadastro de unidades de medida.
Após selecionar o item produzido, clique no botão “Adicionar” para iniciar o cadastro das fórmulas do produto.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Cadastro da Fórmula (Composição)
Ao clicar em Adicionar, será aberta uma janela modal para cadastro da fórmula e de suas matérias-primas.
2.2.1 Seção Fórmula
Campos exibidos no topo da modal:
- Descrição: Nome da fórmula.
- Vigência: Indica o status da fórmula (Ativa / Inativa).
- Fórmula padrão: Checkbox para definir se esta será a fórmula padrão do item produzido.
- Somente uma fórmula pode ser padrão.
- Caso não seja marcada, a fórmula é considerada alternativa.
Será aberta uma modal para selecionar os itens que irão compor a fórmula.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Seção Adicionar Matéria-prima
Nesta etapa são incluídos os itens que compõem a fórmula.
Campos:
- Matéria-prima: Seleção dos insumos que serão consumidos na produção.
- Quantidade utilizada: Quantidade consumida por unidade do produto final.
Após preencher os campos, clique em Incluir.
Os itens aparecerão listados na tabela abaixo, permitindo visualização completa dos insumos inseridos.
[conteúdo visual omitido — ver página/tarefa original]
Após inserir todas as matérias-primas, clique em Confirmar.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Edição e exclusão de uma matéria-prima
Ao clicar no ícone de lápis é habilitado um campo para editar a matéria-prima.
[conteúdo visual omitido — ver página/tarefa original]
É possível editar a matéria-prima e a quantidade utilizada. Para confirmar a edição clique para salvar.
[conteúdo visual omitido — ver página/tarefa original]
Para excluir uma matéria prima, clique no botão de lixeira.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.2. 4 Conclusão do Cadastro
De volta à tela principal, clique em Salvar para finalizar o registro da fórmula.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Copiar uma Fórmula de Produção
Para copiar uma fórmula de produção, localize a fórmula desejada no grid principal. Em seguida, no card “Fórmulas”, clique no ícone de menu e selecione a opção “Copiar fórmula”. Ao realizar essa ação, o sistema criará automaticamente uma nova fórmula idêntica à original, adicionando à sua descrição o texto “(CÓPIA)” seguido do nome da fórmula copiada. Caso a fórmula original seja do tipo Padrão, a fórmula copiada será criada como Alternativa, mantendo todas as demais informações e matérias-primas vinculadas.
Para copiar uma fórmula existente:
- Clique no menu 3 pontos na linha da fórmula desejada.
- Selecione Copiar Fórmula.
A nova fórmula será criada com o prefixo “(CÓPIA)” no nome, permitindo edição antes da ativação.
Essa funcionalidade agiliza a criação de versões semelhantes da mesma fórmula, evitando digitação manual.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
4.0 Inativar uma Fórmula de Produção
Para inativar, clique no menu 3 pontos e selecione Inativar Fórmula.
Regras importantes:
- Se a fórmula padrão for inativada, o sistema automaticamente define outra fórmula ativa como padrão.
- Fórmulas inativas não podem ser utilizadas em processos produtivos.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Excluir uma Fórmula de Produção
Para excluir definitivamente uma fórmula:
- Clique no ícone de lixeira localizado na coluna Ações.
A exclusão só será permitida se a fórmula não tiver sido utilizada em produções.
[conteúdo visual omitido — ver página/tarefa original]
6.0 Seção Filtros
Para facilitar a busca por fórmulas já cadastradas, clique no botão Filtro localizado no canto superior direito da tela.
A aba lateral exibirá os seguintes filtros:
- Código
- Item produzido
Após selecionar os filtros desejados, clique em Filtrar.
O botão Limpar reinicia todos os campos.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2512
03/12/2025
Autor: Maria Carolina
2512
19/12/2025
Mayara Xavier Simões
