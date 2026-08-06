---
confluence_page_id: 4987940079
confluence_versao: 2
titulo: "Implantação de Saldo » Outras Movimentações"
status: ativa
sincronizado_em: 2026-08-05T13:28:16
---

# Implantação de Saldo » Outras Movimentações

Objetivo
A finalidade da rotina “Outras Operações” é registrar documentos fiscais no processo de implantação para serem referenciados em outros processos da empresa. O lançamento por meio desta rotina não gera movimentações em estoque, financeiro ou contábil. Contudo, é fundamental para controlar o saldo em aberto dessas notas e evitar faturamentos indevidos com quantidades maiores do que o documento original.
Acesso
Processos » Implantação de Saldo » Outras Movimentações
Índice
1.0 Pré-requisitos
Cadastro de “Pessoa” em Cadastros » Pessoas » Pessoa, vinculada ao documento da movimentação no sistema.
2.0 Outras Movimentações
Ao acessar a rotina, é possível visualizar a lista das outras movimentações já registradas. As colunas exibidas, que permitem ordenação, são:
- Status representado pelas cores:
- Cinza: Movimentação Pendente.
- Verde: Movimentação Baixada.
- Código: refere-se ao código do cadastro.
- Série/ Número: refere–se a série e número da nota registrada.
- Data Lançamento: Data que ocorreu o registro.
- Pessoa: Pessoa da nota fiscal.
- Botão de ação (Excluir)
Para visualizar detalhes do registro de outras movimentações, clique sobre a linha correspondente e o sistema exibirá os detalhes registrados.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Filtros
O painel de filtros permite restringir a consulta para obter resultados específicos. Os filtros disponíveis são:
- Código: Permite a busca pelo número do código do cadastro.
- Pessoa: Permite a busca pela pessoa do registro.
- Natureza de Operação: Permite a busca pela natureza da operação da nota fiscal cadastrada.
- Data Lançamento: Defina um período de lançamento inicial e final para a busca
- Série: Informe a série do documento fiscal para refinar as buscas.
- Número Documento: Preencha com o número do documento, ou da nota fiscal para realizar a busca.
- Chave da NF-e: Realize a busca pela chave de acesso da NF-e.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Cadastrando um Novo Registro 
Para cadastrar um novo registro de “Outras movimentações” acesse a rotina e clique no botão “NOVO”. Realize o preenchimento dos campos.
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 Seção Outras movimentações
Os campos disponíveis para preenchimento são:
- Natureza Operação: Este campo destina-se a registrar a natureza da operação realizada. Ele descreve o propósito ou o tipo de transação que está ocorrendo. Por exemplo, pode ser uma venda, compra, devolução, transferência, entre outros.
- Chave da NF-e: Neste campo, o usuário deve inserir a chave da Nota Fiscal Eletrônica (NF-e) relacionada à operação. A chave da NF-e é um código numérico único que identifica exclusivamente cada documento fiscal eletrônico.
- Série: Neste campo, o usuário deve fornecer o número de série da Nota Fiscal. A série é uma sequência de números utilizada para controlar a emissão das notas fiscais, geralmente atribuída pela empresa emissora.
- Número: Este campo é reservado para inserir o número da Nota Fiscal correspondente à operação em questão. É o número de identificação exclusivo atribuído a cada nota fiscal emitida.
- Data de Lançamento: Neste campo, o usuário deve informar a data em que a operação foi realizada ou registrada. É a data em que a nota fiscal foi emitida ou qualquer outra data relevante para a operação em questão.
- Pessoa: Este campo destina-se a registrar as informações sobre a pessoa física ou jurídica envolvida na operação.
- Complemento: Este campo permite fornecer informações adicionais relevantes para a operação, se necessário. Pode ser utilizado para adicionar detalhes, esclarecimentos ou instruções específicas sobre a transação.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Seção Item
Após o preenchimento dos itens da seção “Outras Movimentações” clique no botão “Adicionar” para informar os itens vinculados a Nota Fiscal.
- Item: Este campo destina-se a registrar o item específico relacionado à transação. Pode ser um produto, serviço ou qualquer outra unidade identificável que está sendo transacionada.
- Unidade: Neste campo, é exibida a unidade de medida referente ao item em questão. Este, já definido no cadastro do item. Pode ser uma unidade de peso, volume, quantidade, tempo, entre outras. Exemplos comuns incluem quilograma (kg), litro (l), peça (pc), hora (h), entre outros.
- Local de Estoque: Este campo é utilizado para indicar o local de estoque.
- Quantidade: Neste campo, o usuário deve inserir o número ou valor quantitativo do item envolvido na transação. É a quantidade específica do item que está sendo transacionada ou registrada.
- Valor Unitário: Este campo destina-se a registrar o valor individual ou unitário do item. É o preço ou custo associado a uma única unidade do item.
Após o preenchimento dos campos, clique no botão “Adicionar”. Se houver mais itens, repita o processo. Após finalizar o preenchimento dos itens, clique em cancelar.
A fim de corrigir o preenchimento, clique em “Limpar” e repita o processo.
[conteúdo visual omitido — ver página/tarefa original]
Após a finalização da adição dos itens é exibido a listagem de itens vinculados a nota fiscal, com as seguintes colunas:
- #: Refere-se a sequência dos itens adicionados.
- Código: Exibe o código do item.
- Item: Exibe a descrição do item.
- Local Estoque: Exibe o local de estoque.
- Unidade: Exibe a unidade de medida.
- Quantidade: Referente a quantidade informada do item.
- Quantidade não referenciada: Referente a quantidade já referenciada em outras notas, ou seja, quantidade já utilizada do saldo da nota fiscal em outras operações como em notas de devolução. Este campo é alterado somente após serem salvos registros onde houve a referenciação dessa documentação.
- Valor unitário: Referente ao valor unitário informado do item.
Ao finalizar o preenchimento de todos os campos, clique no botão “Salvar”.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.3 Excluindo um Registro
Caso seja necessário remover um registro, localize a nota na tela principal da rotina, ou localize o registro por meio da aplicação de filtros.
- É possível realizar a exclusão, clicando no ícone de lixeira, na listagem principal e confirme a exclusão.
- Ou clique sobre a linha correspondente ao registro. O sistema abrirá a tela de cadastro.
- Há um ícone de opções (três pontos) ao lado superior direito.
- Clique na opção para excluir.
- Confirme a exclusão clicando no botão “Excluir”.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.3.1 Impedimento de Exclusões
Não é possível excluir registros que já foram referenciados em outras notas fiscais ou operações do sistema. Essa regra visa garantir a integridade e a rastreabilidade dos dados, uma vez que a movimentação em questão já foi utilizada para gerar novos documentos.
Se você tentar excluir um registro nessas condições, o sistema apresentará uma notificação informando que a operação não é permitida.
Para visualizar a situação de um item, verifique a coluna "Quantidade não referenciada". Se essa quantidade for menor que a quantidade total, significa que o registro já foi parcialmente utilizado e, portanto, não poderá ser excluído.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
Maio 2023
29/05/2023
Autor: Ana Lucia
2509
22/09/2025
Revisor: Edlaine Jovita
 
