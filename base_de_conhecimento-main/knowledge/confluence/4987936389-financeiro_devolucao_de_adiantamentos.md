---
confluence_page_id: 4987936389
confluence_versao: 2
titulo: "Financeiro » Devolução de Adiantamentos"
status: ativa
sincronizado_em: 2026-08-05T13:27:47
---

# Financeiro » Devolução de Adiantamentos

Financeiro » Devolução de Adiantamentos
Objetivo
A tela de Devolução de Adiantamentos tem como objetivo registrar e controlar o retorno de valores previamente recebidos ou pagos como adiantamento, seja a clientes ou fornecedores. Essa funcionalidade é essencial para tratar casos em que os adiantamentos não se concretizam ou são revertidos por cancelamento da operação, garantindo precisão nos saldos financeiros, transparência nos registros e conformidade com as obrigações legais e contábeis. Além disso, fornece dados consistentes para a gestão financeira da empresa, evitando distorções no fluxo de caixa e facilitando auditorias.
Acesso
Processos » Financeiro » Devolução de Adiantamentos
Índice
1.0 Pré-requisito
Para utilizar a rotina de devolução de adiantamento é necessário possuir um adiantamento cadastrado na rotina ERP » Processos » Financeiro » Adiantamentos.
2.0 Devolução de Adiantamento
O processo de devolução de adiantamentos de cliente e fornecedores é realizado de forma prática e rápida.
Ao acessar a rotina, a tela será apresentada com uma listagem dos registros já cadastrados, exibindo os principais dados de cada devolução de adiantamento de forma estruturada e ordenada, com os seguintes campos.
[conteúdo visual omitido — ver página/tarefa original]
- Código: Número sequencial gerado automaticamente pelo sistema para identificar cada devolução registrada. Serve como referência principal para consultas e rastreamento.
- Data da Devolução: Indica a data em que o valor foi efetivamente devolvido, seja ao cliente ou ao fornecedor. Essa informação é crucial para fins financeiros, contábeis e fiscais.
- Tipo Adiantamento: Informa se a devolução está relacionada a um Cliente ou Fornecedor, ajudando na categorização das transações e nos filtros por tipo de operação.
- Pessoa: Código ou nome da pessoa vinculada ao adiantamento (cliente ou fornecedor). Permite identificar rapidamente quem foi o beneficiário ou responsável pela devolução.
- Valor: Mostra o valor financeiro total que foi devolvido na operação. Pode representar a devolução total ou parcial de um adiantamento anteriormente recebido ou pago.
3.0 Lançamento de Devolução de Adiantamento
Para fazer uma devolução, será necessário clicar no botão “Novo”:
Em seguida será aberto em tela o filtro, basta preencher os campos e clicar em “Filtrar”:
[conteúdo visual omitido — ver página/tarefa original]
- Tipo: Define se a consulta será feita para devoluções de Adiantamento de Clientes ou Adiantamento a Fornecedores. Essa seleção altera o contexto da busca e os dados exibidos no grid.
- Adiantamento: Permite informar o número ou código do adiantamento original que deu origem à devolução. Ideal quando se deseja localizar uma devolução específica.
- Grupo: Refere-se ao grupo financeiro vinculado ao adiantamento (como adiantamento de safra, armazenagem, insumos etc.). Facilita a filtragem por categoria de operação.
- Pessoa (campo obrigatório): Identifica o cliente ou fornecedor relacionado ao adiantamento. Pode ser buscado por nome, código ou outro identificador cadastrado.
- Data de Lançamento: Intervalo de datas que permite buscar devoluções com base na data em que foram lançadas no sistema, independente da data de devolução efetiva.
- Data de Devolução (campo obrigatório): Define a data em que a devolução foi realizada. É possível informar uma data exata ou um intervalo (caso o campo aceite isso). Campo essencial para delimitar o período de busca.
Após filtradas as informações serão mostradas em tela, para realizar a devolução de adiantamento, será necessário selecionar a caixa de seleção e em seguida clicar no botão “Devolver”:
[conteúdo visual omitido — ver página/tarefa original]
4.0 Acerto Financeiro
Então será aberto o modal para preencher o Acerto Financeiro, ela permite registrar a forma, como o valor da devolução será pago (ou devolvido) e finaliza o processo financeiro da operação.
4.1 Formas de Pagamento
No card Formas de Pagamento na parte superior, o usuário pode escolher a forma de pagamento utilizada para realizar a devolução. As opções disponíveis são:
- Dinheiro
- PIX
- Cheque
(Outras formas podem estar disponíveis dependendo da configuração do sistema.)
[conteúdo visual omitido — ver página/tarefa original]
4.2 Dinheiro
Ao selecionar "Dinheiro", são apresentados os seguintes campos:
[conteúdo visual omitido — ver página/tarefa original]
- Valor (obrigatório): Valor a ser devolvido ao cliente ou fornecedor. Deve corresponder ao valor da devolução registrada.
- Conta Bancária/Caixa (obrigatório): Indica a origem do recurso (conta bancária ou caixa interno) utilizado para a devolução. É necessário selecionar uma conta válida.
- Histórico: Campo preenchido automaticamente com a descrição do lançamento, com referência à devolução. Pode ser editado para fins de controle interno ou relatórios contábeis.
- Complemento: Campo opcional para inserir observações adicionais, como detalhes da operação ou justificativas específicas.
- Botão "Salvar": Após preencher os dados, o usuário deve clicar em Salvar para registrar o pagamento nessa forma selecionada.
4.3 PIX
Ao selecionar "PIX", são apresentados os seguintes campos:
[conteúdo visual omitido — ver página/tarefa original]
- Valor *: Campo obrigatório onde o usuário informa o valor a ser devolvido via PIX. Deve corresponder ao valor ou parte do valor total da devolução.
- Conta Bancária/Caixa *: Seleção da conta de origem do recurso, ou seja, de qual conta bancária ou caixa interno sairá o valor do PIX. Campo obrigatório para garantir a conciliação bancária e o registro contábil correto.
- Histórico: Preenchido automaticamente pelo sistema com uma descrição da transação, identificando que se trata de uma devolução via PIX. O campo pode ser editado, caso o usuário deseje complementar ou personalizar a informação.
4.4 Cheque
Ao selecionar "Cheque", deverá clicar em novo, depois será aberto uma modal, são apresentados os seguintes campos:
[conteúdo visual omitido — ver página/tarefa original]
4.4.1 Dados do Cheque
- Conta Bancária: Conta de origem vinculada ao cheque. Define de qual conta bancária sairá o valor. Campo obrigatório.
- Número do Cheque: Número identificador do cheque físico. É essencial para rastreamento e conferência posterior. Campo obrigatório.
- Data de Emissão: Data em que o cheque foi emitido. Usado para controle contábil e registro fiscal. Campo obrigatório.
- Bom Para: Data de vencimento do cheque (prazo para compensação). Útil para cheques pré-datados.
4.4.2 Pessoa
- Pessoa: Cliente ou fornecedor vinculado ao cheque. Neste contexto, trata-se da pessoa que receberá o pagamento da devolução. Campo obrigatório.
- Complemento: Informação adicional sobre a pessoa, podendo representar um detalhamento do vínculo (filial, unidade, departamento etc.). Campo obrigatório.
- Manter Dados: Quando marcado, mantém os dados preenchidos ao inserir vários cheques em sequência, facilitando o preenchimento em lotes.
4.4.3 Dados do Acerto
- Valor do Cheque: Valor total do cheque que será utilizado para quitar a devolução. Campo obrigatório.
- Conta Contábil: Conta contábil à qual será vinculado o lançamento do cheque. Garante que o lançamento esteja corretamente registrado no plano de contas. Campo obrigatório.
- Botão de Cancelar: fecha a modal sem salvar os dados informados.
- Adicionar: Registra o forma de pagamento como forma de pagamento de devolução.
Ao selecionar “Buscar” outra modal irá abrir, a tela tem como finalidade localizar e vincular um cheque já registrado no sistema à operação financeira em andamento, seja ele recebido ou emitido, dependendo do tipo de devolução. Com os seguintes campos:
[conteúdo visual omitido — ver página/tarefa original]
- Recebidos / Emitidos: Seleciona o tipo de cheque que será utilizado na operação:
- Recebidos: cheques que a empresa recebeu de terceiros e estão disponíveis para uso.
- Emitidos: cheques emitidos pela própria empresa para devolução de valores.
- Pessoa: Nome ou código da pessoa (cliente ou fornecedor) vinculada ao cheque. Esse campo permite filtrar os registros pela pessoa relacionada à transação.
- Banco: Permite filtrar os cheques por instituição bancária de origem. Auxilia na busca em casos com grande volume de cheques cadastrados.
- Número do Cheque: Campo opcional para localizar um cheque específico, caso o usuário saiba exatamente qual número deseja vincular.
Botões de Ação
- Filtrar: Aplica os critérios de busca preenchidos nos campos para exibir os cheques disponíveis.
- Limpar: Limpa todos os campos do filtro, permitindo reiniciar a busca.
- Confirmar: Após localizar e selecionar o cheque desejado, esse botão vincula o cheque à operação de devolução.
- Cancelar: Fecha a tela sem vincular nenhum cheque à operação.
Por fim, Independentemente da forma de pagamento escolhida, basta clicar no botão “Salvar” na respectiva seção da modal e, em seguida, finalizar o processo clicando em “Concluir”.
Com isso, a devolução será concluída e o recibo correspondente será exibido em tela, permitindo sua impressão ou salvamento em formato PDF.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2307
26/07/2023
Autor: Ana Lucia
2507
10/07/2025
Heloize Silveira
 
