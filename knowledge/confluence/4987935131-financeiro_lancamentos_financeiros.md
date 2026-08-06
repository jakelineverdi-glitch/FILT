---
confluence_page_id: 4987935131
confluence_versao: 7
titulo: "Financeiro » Lançamentos Financeiros"
status: ativa
sincronizado_em: 2026-08-05T13:27:43
---

# Financeiro » Lançamentos Financeiros

Objetivo
Os lançamentos financeiros desempenham um papel fundamental no controle, monitoramento e gestão eficiente das finanças de uma organização. Eles fornecem informações precisas e atualizadas, auxiliando na tomada de decisões e no cumprimento das obrigações contábeis e regulatórias. Além disso, complementam os processos da empresa, permitindo o registro manual de determinadas receitas e despesas, como salários de colaboradores ou aluguéis recebidos, quando não há um documento fiscal correspondente. Dessa forma, garantem que os dados financeiros reflitam fielmente a realidade da organização.
Acesso
Processos » Financeiro » Lançamentos Financeiros
Índice
1.0 Pré-requisitos
Para garantir que o cadastro de um Lançamento Financeiro seja realizado corretamente e permita sua utilização eficiente em todas as operações do sistema, é necessário que já existam alguns cadastros e configurações prévias. Os cadastros obrigatórios antes de iniciar são:
- Cadastros » Pessoas » Pessoa
- Cadastros » Operações » Natureza da Operação
- Cadastros » Contábil » Plano de Contas
- Cadastros » Contábil » Centro de Resultado
2.0 Seção Lançamento Financeiro
- Data de Lançamento: Deve corresponder à data do fato gerador da transação, ou seja, o momento efetivo da ocorrência da despesa ou do recebimento. É fundamental que essa informação esteja em conformidade com a realidade financeira da empresa, especialmente porque esses registros integram o Livro Caixa Digital do Produtor Rural (LCDPR), devendo refletir com precisão as movimentações econômicas para fins contábeis e fiscais. É um campo obrigatório.
- Natureza da Operação: Informando esse campo deixa o tipo da operação mais específica (campo obrigatório). Porém, apenas as naturezas que possuem vínculo com o tipo de operação “Lançamento Financeiro“ serão listadas para a busca. Por padrão, o sistema tem quatro tipo de naturezas financeiras já pré-cadastradas: 
- Implantação de Valores Negativos;
- Implantação de Valores Positivos;
- Outros Pagamentos;
- Outros Recebimentos.
- Pessoa: Aqui deve ser selecionado o cadastro da Pessoa vinculada com o lançamento. Obrigatoriamente, é preciso vincular cada lançamento a uma pessoa específica. 
- Complemento: Também obrigatório, uma vez que é vinculado diretamente ao cadastro da pessoa. Caso o cadastro da pessoa possua somente um “Complemento” cadastrado, então esse campo será preenchido automaticamente, caso contrário, o usuário deve selecionar o complemento desejado.
- Conta Contábil: Nesse campo será vinculado a conta contábil com a despesa/receita que esteja lançando. É um campo obrigatório e refletirá diretamente nos lançamentos contábeis.
- Centro de Resultado: Após selecionar a conta contábil, o campo centro de resultado fica liberado para seleção. Nele é possível selecionar um entre os cadastros do sistema.
- Vendedor: Esse campo serve para informar um vendedor específico relacionado ao recebimento ou pagamento. Através dele, será possível consultar as duplicatas geradas a partir desse lançamento nos relatórios de duplicatas a receber. Esse campo é um parâmetro a mais para controle principalmente de recebimentos, não sendo considerado no cálculo de comissões dos vendedores.
- Valor Lançamento: Informar o valor do lançamento conforme a moeda utilizada. Este campo também é obrigatório.
- Observação: Embora não seja um campo obrigatório, ele permite a inclusão de informações adicionais sobre o lançamento. Como se trata de um registro sem vínculo com documentos fiscais, quanto mais detalhada for a descrição, maior será a clareza e o controle sobre as finanças.
- Tipo de Documento: Este campo é exclusivo e obrigatório para produtores rurais, pois tem como finalidade atender aos requisitos do Livro Caixa Digital do Produtor Rural (LCDPR). É necessário selecionar um dos tipos de documento disponíveis para proporcionar maior transparência ao fisco e identificar corretamente a natureza do lançamento.
- Safra: Incluído para que seja possível vincular esse recebimento ou despesa a alguma safra que esteja em andamento e previamente cadastrada no sistema.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.1 Rateio de Custos
- Rateio por Centro de Resultado: É usado quando é preciso dividir esse valor entre várias filiais e/ou centros de custos, garantindo informações mais detalhadas e precisas. Selecione a Filial, o Centro de Resultado e o valor que deseja baixar nessa seleção. Para incluir mais uma linha de rateio, basta clicar no “+“ e fazer novamente a seleção de filial, centro de resultado e informar o valor. Após preencher todos os dados, basta clicar em Adicionar.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção Tributação
Se o lançamento gerar tributação, é necessário clicar no botão "Adicionar" no card "Tributação". Esses lançamentos serão incluídos no arquivo do SPED Contribuições, especificamente no Bloco F. 
- Indicador de Operação: Deve ser utilizado pelas empresas para informar quando a receita está sujeita à tributação de PIS e COFINS.
- CST PIS e Cofins: Informe o Código de Situação Tributária (CST), conforme o regime tributário aplicável ao item. Esse código identifica a forma como o PIS/Cofins será tratado na operação fiscal e determina que o detalhamento configurado será válido exclusivamente para as operações que utilizarem o CST selecionado;
- Base PIS e Cofins: o percentual de base de cálculo indica quanto do valor daquele item será tributado pelo PIS/COFINS. É um campo obrigatório e caso não possua informação (isento) deve ser preenchido com zero.
- Valor Base PIS e Cofins: Esse campo será gerado automaticamente com o resultado do cálculo após o preenchimento do percentual da base.
- Alíquota PIS:  Insira a alíquota de PIS correspondente à operação.
- Valor PIS: Será calculado automaticamente (Valor Base PIS e Cofins * Alíquota PIS), após o preenchimento da alíquota de PIS.
- Alíquota Cofins: Insira a alíquota de Cofins correspondente à operação.
- Valor Cofins: Será calculado automaticamente (Valor Base PIS e Cofins * Alíquota Cofins), após o preenchimento da alíquota de Cofins.
- Código da Contribuição Apurada: campo fica visível na tributação apenas quando selecionado uma operação do tipo saída, utilizado para identificar qual o regime de apuração e a natureza da contribuição que está sendo calculada e informada no SPED Contribuições. É fundamental para a correta classificação das operações tributárias e para garantir que o PIS e COFINS sejam apurados de acordo com as regras fiscais aplicáveis.
[conteúdo visual omitido — ver página/tarefa original]
- Natureza Base de Crédito: Este campo é habilitado somente para pagamentos e deve ser preenchido com a natureza da despesa correspondente que irá gerar o crédito de PIS e Cofins.
- Indicador De Origem do Crédito: Deve ser selecionado se a operação tem origem no Mercado Interno (nacional) ou é resultante de Importação.
- Descrição do Documento: Campo destinado ao detalhamento da operação a fim de ter maior clareza e o controle sobre as finanças.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Seção Acerto Financeiro
Ao acionar a função "Adicionar" no card "Acerto Financeiro", o usuário deverá definir o método de acerto a ser aplicado. As opções serão de acordo com os cadastros prévios no sistema, podendo optar entre:
- Dinheiro: Quando selecionada essa opção, o usuário poderá selecionar entre Conta Bancária, Caixa ou ambas.
- Valor: Informar o valor a ser baixado no portador informado;
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Preenchido automaticamente com detalhes do lançamento.
- Complemento: Não é um campo obrigatório. Ele permite a inclusão de informações adicionais sobre o lançamento.
[conteúdo visual omitido — ver página/tarefa original]
- Duplicata: Duplicata, nada mais é que um título de crédito emitido pelo credor (fornecedor ou prestador de serviços) como comprovação de uma venda a prazo de bens ou serviços. Ao selecionar essa modalidade de acerto, o pagamento será processado a prazo, possibilitando a emissão de duplicatas ou boletos em parcelas, conforme as condições previamente estabelecidas na negociação. 
- Valor: Informe o valor a ser baixado no portador selecionado.
- Conta Contábil: Defina a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
- Conta Bancária/Caixa: Selecione o portador desejado. Por padrão, o sistema considera o primeiro registro cadastrado.
- Situação: Campo obrigatório onde o usuário define como o crédito será tratado, podendo incluir a emissão de boletos, cheques ou a renegociação da parcela.
- Vencimento: Escolha entre:
- "Conforme Parcelamento", utilizando formas de parcelamento pré-cadastradas.
- "Personalizado", onde o usuário define manualmente a data de vencimento e a quantidade de parcelas.
- Forma Parcelamento: As opções disponíveis devem estar previamente cadastradas no caminho: ERP » Cadastros » Financeiro » Forma Parcelamento.
- Histórico Fixo: Preenchido automaticamente com detalhes do lançamento.
- Histórico Complementar: Não é um campo obrigatório. Ele permite a inclusão de informações adicionais sobre o lançamento.
Após preencher pelo menos os campos obrigatórios, clique em “Gerar”. Com as parcelas do acerto financeiro da duplicata geradas, o sistema permite editar a conta financeira individualmente para cada parcela.
É possível selecionar tanto Conta Bancária quanto Caixa, de forma independente entre as parcelas, garantindo que cada parcela seja direcionada corretamente conforme a necessidade da operação (gerando boleto ou apenas a duplicata, conforme a configuração da conta bancária).
Estando todas as informações corretas, finalize o processo clicando em “Salvar” e, em seguida, em “Concluir”.
[conteúdo visual omitido — ver página/tarefa original]
 
- Cartão: A opção de pagamento via cartão deve ser utilizada exclusivamente para o recebimento de valores. Não é permitido o uso dessa forma de pagamento para outras finalidades.
- Operação: Selecione se a operação é Débito ou Crédito.
- Valor: Informe o valor a ser baixado na modalidade selecionada.
- Número de parcelas: Esse campo só é habilitado quando a modalidade “Crédito” for selecionada.
- Operadora: Selecione a Operadora do cartão. As opções já vem cadastradas automaticamente no sistema.
- Bandeira: Selecione a Bandeira. Da mesma forma que a Operadora, as opções de Bandeira já vem cadastradas automaticamente no sistema.
- NSU: Número Sequencial Único é um identificador numérico gerado pelas operadoras de cartões, bancos ou sistemas de pagamento para rastrear e diferenciar transações financeiras. Ele é informado na filipeta do cartão.
- Código Autorização: Deve ser informado o código de autorização da transação, também é localizado na filipeta do cartão.
- Conta Contábil: Defina a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Pix: É um meio de pagamento rápido, seguro, acessível e de baixo custo, permitindo a transferência de recursos em tempo real, a qualquer dia e hora, para facilitar transações entre pessoas, empresas e governo, promovendo inclusão financeira e modernização do sistema de pagamentos no Brasil.
- Valor: Informar o valor a ser baixado no portador informado;
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Preenchido automaticamente com detalhes do lançamento.
[conteúdo visual omitido — ver página/tarefa original]
- Cheque: Quando selecionado Cheque como forma de acerto, o usuário selecionará um cheque que já foi incluído anteriormente no sistema via recebimento e desde que não tenha sido compensado, ou é possível cadastrar um Novo diretamente por essa rotina, preenchendo os seguintes campos obrigatórios:
- Cheque de Terceiros: Quando marcado esse checkbox, o sistema habilitará o campo Pessoa, para que o usuário selecione os dados conforme o cheque emitido por terceiro. Os campos “Terceiro” e “CPF/CNPJ“ serão habilitados para preenchimento.
- Banco: selecione a instituição financeira do cheque.
- Agência: Número da agência da conta do Banco.
- Conta:  Número da Conta da conta do Banco.
- Número do Cheque: Número sequencial do cheque emitido.
- Data de Emissão: Deve ser informada a data de emissão do cheque.
- Pessoa: Se o cheque for próprio, o campo Pessoa será preenchido automaticamente com o cadastro da Pessoa vinculado à conta bancária.
- Complemento: Selecione o complemento do cadastro da pessoa desejado. Caso haja somente um cadastro de complemento, ele será preenchido automaticamente. 
- Manter Dados: Quando marcado esse checkbox, caso haja mais de um cheque para realizar o acerto, o sistema manterá alguns dados pré-preenchidos para facilitar o preenchimento dos cheques na sequencia.
- Valor Cheque: Informe o valor a ser baixado nesse cheque.
- Conta Bancária/Caixa: Selecione o portador desejado. Por padrão, o sistema considera o primeiro registro cadastrado.
- Conta Contábil: Defina a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
 2501
20/02/2025
Autor: Raquel Trombeta
2506
28/07/2025
Revisor: Tiago Jubelli
2602
06/02/2026
Revisor: Eduardo Krause
2606
19/06/2026
Revisor: Raquel Trombeta
 
