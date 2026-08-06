---
confluence_page_id: 4987929700
confluence_versao: 5
titulo: "Cadastros Compartilhados » Categoria de Compartilhamento"
status: ativa
sincronizado_em: 2026-08-05T13:27:29
---

# Cadastros Compartilhados » Categoria de Compartilhamento

Objetivo
A rotina de Categoria de Compartilhamento foi desenvolvida para otimizar a gestão de itens entre matrizes e filiais, permitindo o cadastro e a automação do compartilhamento de categorias de produtos entre diferentes unidades. Ao vincular um item a uma categoria, o sistema realiza a distribuição automática dessa categoria tanto para as filiais quanto para as matrizes ativas, eliminando a necessidade de cadastros duplicados em cada unidade. Essa funcionalidade oferece um controle centralizado, permitindo que o gestor defina quais unidades (matrizes e filiais) estarão habilitadas para o compartilhamento de itens, acelerando os processos e assegurando a consistência do estoque em todas as unidades. O objetivo é reduzir o trabalho manual, minimizar erros e aumentar a eficiência na gestão de inventários entre matrizes e filiais.
Acesso
Configurações » Cadastros Compartilhados » Categoria de Compartilhamento
Índice
1.0 Pré-requisitos
- Matrizes e filiais cadastradas: É necessário que existam matrizes e filiais cadastradas no sistema para realizar o compartilhamento.
- Unidades ativas: Matrizes e filiais devem estar ativas para que o compartilhamento de itens seja possível entre elas.
2.0 Listagem e Ações
Ao acessar a rotina, a tela principal exibe uma lista das categorias de compartilhamento já cadastradas. Nesta tela, o usuário pode visualizar e gerenciar as categorias existentes, além de ter acesso às funcionalidades de filtro, criação de novas categorias e exclusão.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Filtros
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Código: Permite a busca por código do cadastro.
- Descrição: Permite a busca por descrição do cadastro.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Cadastro 
Para registrar uma nova categoria de compartilhamento, clique no botão 'Novo' no canto superior direito da tela.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar neste botão, uma nova tela é exibida para o cadastro de uma nova categoria.
2.2.1 Seção Categoria de Compartilhamento
- Descrição: Campo de texto onde o usuário deve preencher o nome da categoria. Este campo é de preenchimento obrigatório e define a identificação da categoria na listagem.
2.2.2 Seção Compartilhamento Automático de Categoria
Lista de estabelecimentos: Exibe todas as empresas vinculadas à base, incluindo matrizes, filiais, empresas com CNPJs de raízes diferentes e produtores rurais (CPF), agrupadas por grupo empresarial, permitindo selecionar as unidades para o compartilhamento de itens.
Caixa de seleção: Para cada unidade listada há uma seleção individual que permite ativar ou desativar o compartilhamento de itens daquela unidade específica.
Notificar a inclusão de novos itens à categoria: Ao marcar esta opção, o sistema envia notificações automáticas para as unidades selecionadas sempre que um novo item for adicionado à categoria, mantendo as informações sincronizadas e a comunicação facilitada entre as unidades.
Compartilhamento de itens entre matrizes: Ao compartilhar um item cujo grupo ou subgrupo ainda não existe na unidade de destino, o sistema os cria automaticamente, garantindo que o item seja categorizado corretamente. Caso a unidade de destino tenha um local de estoque padrão configurado, ele será selecionado automaticamente no cadastro do item compartilhado. As tributações de ICMS e PIS/COFINS personalizadas também são replicadas e vinculadas corretamente na unidade de destino.
[conteúdo visual omitido — ver página/tarefa original]
Para Salvar o registro, após o preenchimento, clique no botão “Salvar”.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Edição de Cadastro 
Na tela principal da rotina, aplique os filtros para refinar a busca ou clique sobre o registro para realizar a edição.
É possível realizar a edição da Descrição e alterar o “Compartilhamento Automático de Categoria entre Filiais e Matrizes”, bem como marcar ou desmarcar a Caixa de seleção 'Notificar a inclusão de novos itens à categoria'.
Após realizar as alterações, clique em “Salvar”.
[conteúdo visual omitido — ver página/tarefa original]
2.4 Exclusão
Ao acessar a rotina, a tela principal exibe uma lista das categorias de compartilhamento já cadastradas. Localize na listagem ou aplique os filtros para refinar a busca do registro. 
- Para excluir um registro clique no botão de ação (Lixeira)
- O sistema solicitará a confirmação, para confirmar clique em “Excluir”;
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
A exclusão só é possível na tela principal.
Se houver vínculos na categoria de compartilhamento, o sistema não permitirá a exclusão. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Validação do Compartilhamento
Para verificar se o compartilhamento de itens ocorreu com sucesso, o usuário deve consultar a rotina Configurações » Cadastros Compartilhados » Itens por Categoria. Lá, é possível visualizar os itens compartilhados automaticamente entre as unidades ativas na categoria, incluindo empresas com CNPJs de raízes diferentes e produtores rurais (CPF).
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
25/04/2023
Autor: Krupczak
2604
15/04/2026
Autor: Eduardo Krause
 
