---
confluence_page_id: 4987928846
confluence_versao: 2
titulo: "Vendas » Regras Comissão"
status: ativa
sincronizado_em: 2026-08-05T13:27:25
---

# Vendas » Regras Comissão

Objetivo
Permitir a configuração de como as comissões de vendas serão calculadas e distribuídas entre vendedores e representantes comerciais. A rotina possibilita definir diferentes tipos de comissões, como valor fixo, percentual sobre o total das vendas ou por categoria de produtos vendidos. Essas regras padronizam o processo e garantem cálculos automáticos e precisos, evitando erros manuais e facilitando o controle gerencial.
Acesso
Configurações » Vendas » Regras Comissão
Índice
1.0 Pré-requisitos
Para que você consiga incluir um novo contrato de Regras de comissão, é fundamental que alguns cadastros básicos estejam devidamente configurados antes de iniciar a utilização desta rotina.
Abaixo, segue o passo a passo com o que deve ser realizado previamente:
- Cadastro de Fórmulas – Registrar as fórmulas de comissão que serão utilizadas, definindo a forma de cálculo (percentual, valor fixo, por categoria, etc.). 
Onde fazer: ERP » Cadastros » Fórmulas » Fórmula
2.0 Regras comissão
Esta tela permite visualizar, cadastrar, editar e excluir as regras de comissão que serão aplicadas nas vendas, definindo percentuais ou critérios para cálculo e distribuição entre vendedores e representantes comerciais.
[conteúdo visual omitido — ver página/tarefa original]
- Código: Número identificador único da regra, gerado automaticamente pelo sistema.
- Descrição: Nome ou informação que identifica a regra, podendo indicar percentual, tipo de comissão ou finalidade (ex.: “2%”, “Loja”).
- Data Início: Data a partir da qual a regra começa a valer para o cálculo de comissões.
- Data Fim: Data final de validade da regra; após essa data, ela deixa de ser aplicada.
- Ações: Ícone de lixeira para exclusão da regra. Ao clicar, o sistema solicita confirmação antes de excluir.
- Botão "+ NOVO": abre o formulário de cadastro para criar uma nova regra de comissão.
- Ordenação de colunas: permite reorganizar a listagem clicando no cabeçalho da coluna.
- Paginação: possibilita navegar entre as páginas de registros quando há muitas regras cadastradas.
- Filtro (ícone funil): permite aplicar filtros para localizar regras específicas.
- Exclusão: permite apagar uma regra usando o ícone da lixeira, com confirmação prévia.
3.0 Cadastro Regras Comissão
Esta tela é utilizada para registrar novas regras de comissão que serão aplicadas no cálculo e distribuição de comissões para vendedores e representantes comerciais. Ao abrir pelo botão “+ NOVO”, o usuário define as informações que determinam quem receberá a comissão, quais itens ou grupos serão considerados, como será calculado o valor e por quanto tempo a regra será válida.
[conteúdo visual omitido — ver página/tarefa original]
- Descrição: Nome da regra para fácil identificação (ex.: “Comissão 2% Loja” ou “Comissão Categoria Premium”).
- Data Início: Data a partir da qual a regra passa a ser aplicada no cálculo das comissões.
- Data Fim: Data limite de validade da regra; após essa data ela não será utilizada.
- Fórmula de Comissão: Define como a comissão será calculada (percentual sobre a venda, valor fixo, por categoria, etc.).
- Nível de Grupo: Permite escolher o nível hierárquico (ex.: Grupo, Subgrupo, Família de produtos) para aplicar a regra.
- Grupo de Itens: Seleção de produtos ou grupos de produtos que terão comissão calculada conforme esta regra.
- Desconsiderar esses Itens: Lista de produtos ou grupos que não devem gerar comissão, mesmo se pertencerem ao grupo definido acima.
- Vendedor: Campo para vincular a regra a um vendedor específico. Se não preenchido, a regra poderá se aplicar a todos, conforme demais configurações.
3.1 Condição
Após preencher o quadro de Regras de Comissão clique em +ADICIONAR e preencha o modal com a Condição: Ela tem como finalidade para definir critérios específicos que determinam quando e como a comissão será aplicada, permitindo que a regra principal seja mais flexível e adaptada a diferentes situações de venda.
Essas condições funcionam como filtros: a comissão só será calculada quando as vendas atenderem aos parâmetros definidos aqui.
[conteúdo visual omitido — ver página/tarefa original]
- % de Desconto Até: Percentual máximo de desconto permitido na venda para que a comissão seja aplicada. Caso o desconto concedido seja maior que o informado, a comissão não será gerada.
- % de Rentabilidade Até: Percentual máximo de rentabilidade da venda para que a condição seja válida. Serve para evitar comissionamento em vendas com margens muito baixas.
- Dias de Pagamento: Prazo máximo (em dias) para que o cliente pague a venda e o vendedor tenha direito à comissão.
- % de Comissão Aplicado: Percentual da comissão que será pago quando todos os critérios desta condição forem atendidos.
- Salvar: Confirma e adiciona a condição à regra de comissão.
- Cancelar: Fecha a janela sem gravar a condição.
Por fim, clique no botão SALVAR.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
26/04/2023
Autor: Ana Lucia
2508
11/08/2025
Autor: Heloize
 
