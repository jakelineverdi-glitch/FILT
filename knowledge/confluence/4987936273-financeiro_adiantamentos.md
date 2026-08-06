---
confluence_page_id: 4987936273
confluence_versao: 2
titulo: "Financeiro » Adiantamentos"
status: ativa
sincronizado_em: 2026-08-05T13:27:47
---

# Financeiro » Adiantamentos

Objetivo
Os adiantamentos, tanto de clientes quanto a fornecedores, têm como objetivo principal facilitar o fluxo de caixa e garantir o cumprimento de compromissos comerciais. No caso dos adiantamentos de clientes, a empresa recebe valores antes da entrega do produto ou serviço, assegurando o compromisso do comprador, reduzindo riscos de inadimplência e obtendo recursos antecipados para financiar a produção ou aquisição de mercadorias. Já os adiantamentos a fornecedores consistem no pagamento antecipado por bens ou serviços que ainda serão entregues, com a finalidade de garantir a reserva ou prioridade na produção, cumprir exigências comerciais, aproveitar condições especiais de pagamento e fortalecer o relacionamento com o parceiro comercial. Ambos os tipos de adiantamento contribuem para a segurança e previsibilidade das operações financeiras e logísticas da empresa.
Acesso
Processos » Financeiro » Adiantamentos
Índice
1.0 Pré-requisitos
Para garantir que o cadastro de um Adiantamento seja realizado corretamente e permita sua utilização eficiente em todas as operações do sistema, é necessário que já existam alguns cadastros e configurações prévias. Os cadastros obrigatórios antes de iniciar são:
- Cadastros » Pessoas » Pessoa
- Cadastros » Contábil » Plano de Contas
- Cadastros » Contábil » Centro de Resultado
2.0 Seção Adiantamento
- ´Cliente/Fornecedor´: Selecione a opção correspondente para categorizar corretamente o lançamento. Essa classificação é essencial para organizar e identificar a origem da transação no sistema.  
- ´Pessoa´: Aqui deve ser selecionado o cadastro da Pessoa vinculada com o adiantamento. Obrigatoriamente, é preciso vincular cada registro a uma pessoa específica.
- ´Complemento´: Também obrigatório, uma vez que é vinculado diretamente ao cadastro da pessoa. Caso o cadastro da pessoa possua somente um “Complemento” cadastrado, então esse campo será preenchido automaticamente, caso contrário, o usuário deve selecionar o complemento desejado.
- ´Centro de Resultado´: Esse campo é para selecionar uma unidade de negócio ou departamento responsável por gerar receita, ou custos, é obrigatório e deve estar pré-cadastrado.
- ´Conta Contábil´: Nesse campo será vinculado a conta contábil com o adiantamento que esteja lançando. É um campo obrigatório e refletirá diretamente nos lançamentos contábeis.
- ´Data de Lançamento´: Deve corresponder à data do fato gerador da transação, ou seja, o momento efetivo da ocorrência do adiantamento, seja ele de cliente ou fornecedor. É fundamental que essa informação esteja conforme a realidade financeira da empresa, especialmente porque esses registros integram o Livro Caixa Digital do Produtor Rural (LCDPR), devendo refletir com precisão as movimentações econômicas para fins contábeis e fiscais. É um campo obrigatório.
- ´Tipo de Documento´: Este campo é exclusivo e obrigatório para produtores rurais, ao ter como finalidade atender aos requisitos do Livro Caixa Digital do Produtor Rural (LCDPR). É necessário selecionar um dos tipos de documento disponíveis para proporcionar maior transparência ao fisco e identificar corretamente a natureza do lançamento.
- ´Valor´: Informar o valor do lançamento conforme a moeda utilizada. Este campo também é obrigatório.
- ´Saldo´: Este campo exibe o saldo total disponível na conta contábil da pessoa vinculada ao adiantamento, permitindo o acompanhamento preciso dos valores registrados.
- ´Observação´: Embora não seja um campo obrigatório, ele permite a inclusão de informações adicionais sobre o adiantamento. Como se trata de um registro sem vínculo com documentos fiscais, quanto mais detalhada for a descrição, maior será a clareza e o controle sobre as finanças.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção Acerto Financeiro
Ao acionar a função “Adicionar” no card “Acerto Financeiro”, o usuário deverá definir o método de acerto a ser aplicado. As opções serão conforme os cadastros prévios no sistema, podendo optar entre:
- ´Dinheiro´: Quando selecionada essa opção, o usuário poderá selecionar entre Conta Bancária, Caixa ou ambas.
- Valor: Informar o valor a ser baixado no portador informado;
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão, o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Preenchido automaticamente com detalhes do lançamento.
- Complemento: Não é um campo obrigatório. Ele permite a inclusão de informações adicionais sobre o lançamento.
[conteúdo visual omitido — ver página/tarefa original]
- ´Cartão´: A opção de pagamento via cartão deve ser utilizada exclusivamente para o recebimento de valores. Não é permitido o uso dessa forma de pagamento para outras finalidades.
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
- ´Pix´: Quando selecionada essa opção, o usuário poderá selecionar entre Conta Bancária, Caixa ou ambas.
- Valor: Informar o valor a ser baixado no portador informado;
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Preenchido automaticamente com detalhes do lançamento.
[conteúdo visual omitido — ver página/tarefa original]
- ´Cheque´: Quando selecionado Cheque como forma de acerto, o usuário selecionará um cheque que já foi incluído anteriormente no sistema via recebimento e desde que não tenha sido compensado, ou é possível cadastrar um Novo diretamente por essa rotina, preenchendo os seguintes campos obrigatórios:
- Cheque de Terceiros: Quando marcado esse checkbox, o sistema habilitará o campo Pessoa, para o usuário selecionar os dados conforme o cheque emitido por terceiro. Os campos “Terceiro” e “CPF/CNPJ” serão habilitados para preenchimento.
- Banco: selecione a instituição financeira do cheque.
- Agência: Número da agência da conta do Banco.
- Conta:  Número da Conta do Banco.
- Número do Cheque: Número sequencial do cheque emitido.
- Data de Emissão: Deve ser informada a data de emissão do cheque.
- Pessoa: Se o cheque for próprio, o campo Pessoa será preenchido automaticamente com o cadastro da Pessoa vinculado à conta bancária.
- Complemento: Selecione o complemento do cadastro da pessoa desejado. Caso haja somente um cadastro de complemento, ele será preenchido automaticamente.
- Manter Dados: Quando marcado esse checkbox, caso haja mais de um cheque para realizar o acerto, o sistema manterá alguns dados pré-preenchidos para facilitar o preenchimento dos cheques na sequência.
- Valor Cheque: Informe o valor a ser baixado nesse cheque.
- Conta Bancária/Caixa: Selecione o portador desejado. Por padrão, o sistema considera o primeiro registro cadastrado.
- Conta Contábil: Defina a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
4.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2501
21/02/2025
Autor: Raquel Trombeta
25/06
25/07/2025
Autor: Tiago Jubelli
 
