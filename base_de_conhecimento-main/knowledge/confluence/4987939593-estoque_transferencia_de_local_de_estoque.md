---
confluence_page_id: 4987939593
confluence_versao: 2
titulo: "Estoque » Transferência de Local de Estoque."
status: ativa
sincronizado_em: 2026-08-05T13:28:14
---

# Estoque » Transferência de Local de Estoque.

Objetivo
Permitir o remanejamento físico de produtos entre diferentes locais de armazenamento na empresa, assegurando o controle e rastreabilidade dessas movimentações no sistema, sem alterar a quantidade total em estoque, mas atualizando corretamente sua localização.
Acesso
Estoque » Transferência entre Locais de Estoque
Índice
1.0 Pré-requisitos
Para que você consiga realizar uma transferência de produtos entre locais de estoque no sistema, é importante garantir que alguns cadastros essenciais estejam prontos. Abaixo, segue o passo a passo com o que precisa ser feito antes:
- Cadastro de Itens:
Acesse: Cadastros » Itens » Itens
É obrigatório ter os produtos previamente cadastrados para que possam ser selecionados e movimentados na transferência.
- Cadastro de Locais de Estoque:
Acesse: Cadastros » Itens » Local de Estoque
É necessário que existam pelo menos dois locais de estoque ativos cadastrados no sistema: um de origem e outro de destino.
- Cadastro de Natureza de Operação:
Acesse: Cadastros » Operações » Natureza de Operação
A transferência exige a seleção de uma natureza de operação do tipo "Transferência", devidamente configurada para refletir corretamente o movimento no estoque e nos relatórios.
2.0 Consulta Transferência de local de Estoque
A rotina permite que os usuários visualizem e consultem todas as transferências de estoque registradas, com informações resumidas sobre cada lançamento, além de permitir ações como visualizar detalhes ou excluir o lançamento.
[conteúdo visual omitido — ver página/tarefa original]
- Número de Lançamento: Identificador único da transferência de estoque. Serve como referência para consultas e auditorias.
- Data de Lançamento: Indica a data e hora em que a transferência foi registrada no sistema.
- Local de Estoque Origem: Nome do local de onde os produtos foram retirados (estoque de origem).
- Local de Estoque Destino: Nome do local para onde os produtos foram enviados (estoque de destino).
- Usuário: Informa o nome do usuário que realizou a operação de transferência.
- Ações: Ícones disponíveis para o usuário:
- Ícone de visualização/detalhamento da movimentação.
- Ícone de exclusão da transferência (se permitido).
- Botão “Novo”: Permite criar uma nova transferência de local de estoque.
- Botão de Filtro (ícone de funil): Abre a área de filtros para refinar a busca por critérios como data, local de origem/destino ou usuário.
- Navegação por páginas: Permite visualizar mais registros com controle de quantidade de linhas por página.:
3.0 Transferência de Local de Estoque
Permitir que o usuário registre e controle as movimentações internas de estoque, transferindo itens de um local de armazenamento para outro dentro da empresa. A tela garante que cada movimentação seja documentada com os dados necessários, assegurando precisão no saldo dos estoques e rastreabilidade nas operações logísticas.
[conteúdo visual omitido — ver página/tarefa original]
- Natureza da Operação *: Campo obrigatório que define o tipo da movimentação. Está vinculado à operação fiscal ou gerencial que define como o sistema deve registrar essa movimentação (por exemplo: "Transferência Interna").
- Data de Lançamento *: Define a data e horário em que a transferência está sendo registrada. O sistema pode sugerir a data atual, mas permite ajustes manuais se necessário.
- Local de Estoque Origem *: Campo obrigatório onde se seleciona de qual local os itens serão removidos. Ex: "ESTOQUE MATRIZ", "FILIAL 01", etc.
- Local de Estoque Destino *: Campo obrigatório onde se define para onde os itens estão sendo transferidos. Esse campo é desabilitado até que o "Local de Origem" seja selecionado, evitando a seleção do mesmo local nos dois campos.
- Item / Adicionar: Área onde o usuário irá incluir os produtos que serão transferidos, informando os itens, quantidades e outros dados específicos. A transferência não pode ser finalizada sem que haja pelo menos um item adicionado.
- Botão “Salvar”: Registra a transferência no sistema após o preenchimento de todos os campos obrigatórios e inclusão de itens.
O local de origem e destino não podem ser iguais, para evitar transferências inválidas.
3.1 Item
A modal de item permite detalhar qual item será transferido, em qual unidade de medida e em que quantidade, além de exibir o estoque disponível em cada local para auxiliar o usuário a tomar decisões corretas.
[conteúdo visual omitido — ver página/tarefa original]
- Item (Descrição, Código de Barras, Marca) *: Campo obrigatório para selecionar o produto que será transferido. Pode ser localizado por nome, código, ou código de barras.
- Unidade: Unidade de medida do item (ex: SC – sacas, KG – quilogramas, etc.), preenchida automaticamente conforme o cadastro do item.
- Quantidade *: Define a quantidade a ser movimentada. O sistema não permite transferir quantidade superior ao estoque disponível no local de origem.
- Botão de Adicionar: Salva o item e retorna à tela principal de transferência.
- Botão de Cancelar: Fecha a modal sem registrar a operação.
Após selecionado os itens a serem transferido de local de estoque, basta clicar em Salvar.

Versão do Sistema Documentado
Versão
Data
Autor/Revisor
Maio 2023
23/05/2023
Autor: Afonso Krupczak
2507
28/07/2025
Autor: Heloize
