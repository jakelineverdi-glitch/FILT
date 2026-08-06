---
confluence_page_id: 4987934886
confluence_versao: 5
titulo: "Financeiro » Baixa de Duplicatas"
status: ativa
sincronizado_em: 2026-08-06T14:06:42
---

# Financeiro » Baixa de Duplicatas

Objetivo
A baixa de duplicatas é um processo contábil que tem como objetivo registrar a quitação de uma duplicata ou título de crédito por parte do devedor. Ela indica que a empresa credora recebeu o valor correspondente ao título e, portanto, não há mais um valor a receber. A baixa de duplicatas é importante para a empresa, pois permite o controle eficiente das contas a receber e a correta atualização do balanço patrimonial. Quando uma duplicata é baixada, ela deixa de ser considerada como um ativo da empresa, uma vez que o valor já foi recebido. Além disso, a baixa de duplicatas também é necessária para o cálculo correto dos impostos e a geração de relatórios financeiros precisos. Ao registrar a quitação das duplicatas, a empresa pode acompanhar de forma adequada o seu fluxo de caixa e avaliar a sua situação financeira. Em resumo, o objetivo da baixa de duplicatas é formalizar a quitação de um título de crédito, atualizar as informações contábeis e financeiras da empresa e garantir o correto registro do recebimento do valor devido.
Acesso
Processos » Financeiro » Baixa de Duplicatas
Índice
1.0 Pré-requisitos
Para utilização da rotina Baixa de Duplicatas, é necessário:
- Possuir usuário com permissão para acessar a rotina;
- Possuir duplicatas cadastradas no sistema, sejam a receber ou a pagar;
- Ter configurado os estabelecimentos, grupos de crédito e pessoas vinculadas às duplicatas.
2.0 Baixa de Duplicatas
Ao acessar a rotina, é aberta automaticamente uma barra lateral referente aos filtros a serem aplicados, neste é possível refinar as buscas pelas duplicatas a serem baixadas. Ao fechar a barra lateral, é possível acioná-la novamente ao clicar sobre o botão de funil ao lado superior direito da tela.
2.1 Filtros 
A baixa de duplicatas permite o uso dos seguintes filtros:
- Tipo de Documento: Campo de seleção única e obrigatória, podendo ser:
- Duplicata a Receber: Para baixar duplicatas a receber.
- Duplicata a Pagar: Para baixar duplicatas a pagar.
- Se selecionado “Duplicatas a Receber”:
- Estabelecimento: Campo de preenchimento obrigatório para seleção do estabelecimento, com a opção "Adicionar todos" para selecionar todos os estabelecimentos.
- Grupo: Permite a seleção de um grupo de crédito.
- Pessoa: Permite a seleção de fornecedor ou cliente.
- Número Duplicata: Permite a busca por um número de duplicata específico.
- Data Emissão/Entrada: Permite definir um período de emissão ou entrada da duplicata.
- Data Vencimento: Permite definir um período de vencimento da duplicata.
- Data da Baixa: Campo obrigatório. Informe a data da baixa, ou a data que foi realizado o pagamento.
- Data Base de Cálculo: Este campo é obrigatório. A data informada aqui será utilizada como base para o cálculo de juros e descontos.
- Se selecionado “Duplicatas a Pagar”:
- Estabelecimento: Campo de preenchimento obrigatório para seleção do estabelecimento, com a opção "Adicionar todos" para selecionar todos os estabelecimentos.
- Pessoa: Permite a seleção de fornecedor ou cliente.
- Número Duplicata: Permite a busca por um número de duplicata específico.
- Data Emissão/Entrada: Permite definir um período de emissão ou entrada da duplicata.
- Data Vencimento: Permite definir um período de vencimento da duplicata.
- Data da Baixa: Campo obrigatório. Informe a data da baixa, ou a data que foi realizado o pagamento.
Filtro de Moeda Indexadora
- Data cotação: Campo obrigatório que define a data base para consulta de cotações de moedas estrangeiras. Este campo é utilizado como referência para todos os cálculos de valores indexados durante a baixa. Disponível tanto para duplicatas a receber quanto a pagar.
Validação automática de moeda diária: Ao aplicar o filtro, o sistema verifica automaticamente se existem títulos com moedas estrangeiras (indexadoras) vinculadas. Caso existam, valida se há cotação diária cadastrada para a data informada no campo Data cotação. Se a cotação não existir, o sistema exibe mensagem de alerta e oferece opção para redirecionar à rotina de cadastro de moedas diárias.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.2 Baixa de Duplicatas a Receber
A consulta é exibida com 27 colunas, que podem ser ocultas ou exibidas através da lista suspensa.
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 Parâmetros
Ao clicar no menu de três pontos, é possível selecionar parâmetros.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar sobre o botão de “Parâmetros”, é possível definir:
- Percentual de Juros
- Percentual de Desconto
- Moeda
- Data Base de Cálculo
[conteúdo visual omitido — ver página/tarefa original]
Os valores de juros e multas são calculados na tela de baixa assim que definidos e aplicados.
2.2.2 Exibição de resultados
As colunas exibidas são:
- Estabelecimento
- Duplicata
- Emissão 
- Vencimento
- Valor
- Qtde. Dias
- Dt Calc. Juros
- Valor Acréscimo
- Valor Multa
- Juros
- Descontos
- Saldo
- Valor a Receber
- Cód. Pessoa
- Pessoa
- Cód. Pessoa Complemento
- Pessoa Complemento
- Cód. Vendedor
- Vendedor
- Conta Bancária/ Caixa
- Total Receb. 
- Total Juros
- Total Multa
- Total Desc.
- Situação
- Situação Acerto Financeiro
- Histórico
Colunas de Moeda Indexadora
Além das colunas padrão, o sistema exibe as seguintes colunas quando há duplicatas com moedas estrangeiras:
- Valor Indexado: Valor da parcela dividido pela cotação diária da data de cotação informada no filtro. Campo calculado, não editável.
- Saldo Indexado: Saldo da duplicata dividido pela cotação diária da data de cotação. Campo calculado, não editável.
- Total Receb Indexado: Total recebido dividido pela cotação diária da data de cotação (duplicatas a receber). Campo calculado, não editável.
- Valor a Receber Indexado: Campo editável onde o usuário pode informar o valor em moeda estrangeira que deseja baixar. Ao preencher este campo, o sistema multiplica automaticamente o valor pela cotação para alimentar o campo "Valor a Receber" em reais.
- Variação Cambial Positiva: Diferença positiva entre o valor em reais da duplicata cadastrada e o valor em reais na baixa. Campo calculado, não editável. Exibido quando a cotação do dia da baixa é maior que a cotação do dia da duplicata.
- Variação Cambial Negativa: Diferença negativa entre o valor em reais da duplicata cadastrada e o valor em reais na baixa. Campo calculado, não editável. Exibido quando a cotação do dia da baixa é menor que a cotação do dia da duplicata.
- Botão de Moeda Indexadora: Ícone de cifrão (💲) ao lado do definidor de colunas permite consultar e cadastrar cotações das moedas estrangeiras presentes nas duplicatas listadas. Ao clicar, abre janela com grid mostrando as moedas, data da cotação e opção para registrar novas cotações.
[conteúdo visual omitido — ver página/tarefa original]
Abaixo das colunas, contém filtros, qual um espaço para preenchimento, a fim de refinar os resultados.
[conteúdo visual omitido — ver página/tarefa original]
Na parte inferior da página, é exibida uma linha, que retorna as somas de Multa, Juros, Descontos e o Total das duplicatas selecionadas.
2.2.3 Campos editáveis
Nos resultados do relatório, é possível editar os campos:
- Valor Multa
- Juros
- Descontos 
- Valor a Receber
[conteúdo visual omitido — ver página/tarefa original]
2.3 Baixa de Duplicatas a Pagar
Após aplicar os filtros, a consulta é exibida com 25 colunas, que podem ser ocultas ou exibidas através da lista suspensa.
[conteúdo visual omitido — ver página/tarefa original]
2.3.1 Exibição de resultados
As colunas exibidas são:
- Estabelecimento
- Duplicata
- Emissão 
- Entrada
- Vencimento
- Valor
- Qtde. Dias
- Valor Acréscimo
- Valor Multa
- Juros
- Descontos
- Saldo
- Valor a Pagar
- Cód. Pessoa
- Pessoa
- Cód. Pessoa Complemento
- Pessoa Complemento
- Conta Bancária/ Caixa
- Total Pago 
- Total Juros
- Total Multa
- Total Desc.
- Situação
- Situação Acerto Financeiro
- Histórico
Colunas de Moeda Indexadora
De forma análoga às duplicatas a receber, o sistema exibe as seguintes colunas para duplicatas a pagar com moedas estrangeiras:
- Valor Indexado: Valor da parcela dividido pela cotação diária da data de cotação. Campo calculado, não editável.
- Saldo Indexado: Saldo da duplicata dividido pela cotação diária da data de cotação. Campo calculado, não editável.
- Total Pago Indexado: Total pago dividido pela cotação diária da data de cotação (duplicatas a pagar). Campo calculado, não editável.
- Valor a Pagar Indexado: Campo editável onde o usuário pode informar o valor em moeda estrangeira que deseja pagar. Ao preencher, o sistema multiplica o valor pela cotação para alimentar o campo "Valor a Pagar" em reais.
- Variação Cambial Positiva e Variação Cambial Negativa: Seguem a mesma lógica das duplicatas a receber, registrando as diferenças cambiais conforme a cotação do dia da baixa em relação à cotação do dia da duplicata.
- Botão de Moeda Indexadora: Mesmo funcionamento do botão nas duplicatas a receber, permitindo consulta e cadastro de cotações.
Abaixo das colunas, contém filtros, qual um espaço para preenchimento, a fim de refinar os resultados.
[conteúdo visual omitido — ver página/tarefa original]
Na parte inferior da página, é exibida uma linha, que retorna as somas de Multa, Juros, Descontos e o Total das duplicatas selecionadas.
2.3.2 Campos editáveis
Nos resultados do relatório, é possível editar os campos:
- Valor Multa
- Juros
- Descontos 
- Valor a Pagar
[conteúdo visual omitido — ver página/tarefa original]
2.4 Tipos de Pagamento
Os tipos de pagamento para acerto financeiro podem ser:
- Adiantamento
- Dinheiro
- Renegociar (disponível somente para duplicatas a receber)
- Abatimento de Duplicatas
- Cartão (disponível somente para duplicatas a receber)
- Pix
- Cheque
- Bens e Ativos
- Crédito Devolução
Para adicionar uma forma de pagamento, clique no ícone do lápis à direita da janela de acerto financeiro para editar. Para excluir, clique no ícone da lixeira. Você pode selecionar mais de um tipo de pagamento para quitar a duplicata.
[conteúdo visual omitido — ver página/tarefa original]
Variação Cambial no Acerto Financeiro
Quando há duplicatas com moeda indexadora envolvidas no acerto financeiro, o sistema exibe dois campos adicionais de variação cambial:
- Variação cambial positiva: Campo ao lado de "Desconto" que registra a soma das variações cambiais positivas de todas as duplicatas selecionadas para baixa. Campo calculado, reflete automaticamente as variações das parcelas.
- Variação cambial negativa: Campo ao lado de "Variação cambial positiva" que registra a soma das variações cambiais negativas. Campo calculado.
Fórmula do Valor Líquido (com variações cambiais): Valor da duplicata + Multa + Juros - Desconto + Variação cambial positiva - Variação cambial negativa = Valor Líquido.
Abatimento com Moeda Indexadora: Ao selecionar a forma de pagamento "Abatimento de Duplicatas" com títulos em moeda estrangeira, o sistema exibe coluna adicional "Saldo Indexado" na tela de seleção de duplicatas. Esta coluna mostra o saldo de cada duplicata convertido para a moeda estrangeira, permitindo visualizar claramente quanto está sendo abatido em moeda estrangeira versus em reais.
[conteúdo visual omitido — ver página/tarefa original]
2.4.1 Adiantamento
O adiantamento pode ser utilizado tanto para duplicatas a pagar quanto para duplicatas a receber. Para consultar os adiantamentos diponíveis, pode ser acessado em tela ou em 
Financeiro » Adiantamentos.
Ao escolher o tipo de acerto financeiro “Adiantamento”, abrirá uma nova janela que permite selecionar os adiantamentos realizados para o fornecedor, para o caso de baixa de duplicata a pagar, ou adiantamentos realizados pelo cliente, para casos de baixa de duplicatas a receber. Permite também selecionar qual valor a ser utiilizado para o acerto financeiro deste adiantamento, sendo parcial ou integral a quitação da duplicata.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Ao definir os valores, clique em “Confirmar” na janela de seleção de adiantamentos.
Após a confirmação, clique em “Salvar” na janela de Acerto Financeiro.
[conteúdo visual omitido — ver página/tarefa original]
Após o valor a ser pago ser atingido, clique em “Concluir”.
O sistema permite emitir um recibo referente a baixa realizada.
2.4.2 Dinheiro
É possível selecionar para realização de baixa de duplicata a pagar e receber, utilizado para recebimento ou pagamento usando valores em espécie ou TED. O sistema registra esse valor e informa de onde ele vai entrar ou sair: do caixa ou da conta bancária. É a forma mais simples e imediata de acerto.
- Valor: Informar o valor a ser baixado no portador informado;
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão o sistema puxa o primeiro registro que foi cadastrado.
- Histórico: Campo não editável. É preenchido automaticamente com detalhes do lançamento.
- Complemento: Permite a inclusão de informações adicionais sobre o lançamento.
[conteúdo visual omitido — ver página/tarefa original]
Após a confirmação, e edição de valores, se necessário, clique em “Salvar” na janela de Acerto Financeiro.
Após o valor a ser pago ser atingido, clique em “Concluir”.
O sistema permite emitir um recibo referente a baixa realizada.
2.4.3 Renegociar  
A renegociação de duplicatas a receber oferece a possibilidade de alterar o prazo e a forma de pagamento, bem como gerar novos títulos com datas distintas, sem a incidência de juros ou encargos. Essa funcionalidade é útil para corrigir erros operacionais no lançamento original, permitindo a criação de novas parcelas, boletos ou duplicatas com valores e datas acordados. Em essência, trata-se de "refazer o acordo" para facilitar o pagamento ou retificar um lançamento.
Ao selecionar a forma de pagamento “Renegociar” os campos disponíveis são:
- Valor: Informe o valor a ser renegociado da duplicata selecionada.
- Conta Contábil: Campo somente para visualização, sem permissão de edição. Trata-se da conta contábil responsável pela provisão e pelo posterior recebimento.
- Conta Bancária/Caixa: Selecione o portador desejado. Por padrão, o sistema considera o primeiro registro cadastrado.
- Situação: Campo obrigatório onde o usuário define como o crédito será tratado, podendo incluir a emissão de boletos, cheques ou a renegociação da parcela.
- Vencimento: Escolha entre:
- “Dia Fixo”: utilizado para definir um dia fixo exemplo 5 de todo mês
- “Conforme Parcelamento”, utilizando formas de parcelamento pré-cadastrados.
- “Personalizado”, onde o usuário define manualmente a data de vencimento e a quantidade de parcelas.
- Forma Parcelamento: As opções disponíveis devem estar previamente cadastradas no caminho: ERP » Cadastros » Financeiro » Forma Parcelamento.
- Histórico Fixo: Campo não editável. Preenchido automaticamente com detalhes do lançamento.
- Histórico Complementar: Não é um campo obrigatório. Ele permite a inclusão de informações adicionais sobre o lançamento.
Após preencher pelo menos os campos obrigatórios, clique em “Gerar”. Com as parcelas do acerto financeiro da duplicata geradas, o sistema permite editar a conta financeira individualmente para cada parcela.
É possível selecionar tanto Conta Bancária quanto Caixa, de forma independente entre as parcelas, garantindo que cada parcela seja direcionada corretamente conforme a necessidade da operação (gerando boleto ou apenas a duplicata, conforme a configuração da conta bancária).
Estando todas as informações corretas, finalize o processo clicando em “Salvar” e, em seguida, em “Concluir”. O sistema permite emitir um recibo referente a renegociação realizada. 
[conteúdo visual omitido — ver página/tarefa original]
2.4.4 Abatimento de duplicatas
É realizado o encontro de contas, que é quando você tem uma duplicata a pagar e uma duplicata a receber da mesma pessoa, ou empresa. Em vez de pagar em dinheiro, você “desconta” uma da outra, usando o valor que você tem a receber para quitar ou reduzir o valor que deve.
Ao selecionar a forma de pagamento “Abatimento de Duplicatas”, o sistema apresenta as duplicatas a serem selecionadas para o abatimento. 
Selecione a duplicata a ser abatida, clique em “Confirmar”.
Na tela de Acerto Financeiro, clique em “Salvar” e “Concluir”.
O sistema permite emitir um recibo referente ao abatimento realizado.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.4.5 Cartão
A forma de pagamento “Cartão” é disponível para duplicatas a receber, sendo selecionado para recebimento feitos por cartão de crédito ou débito. No crédito, é possível dividir em parcelas. É preciso registrar qual empresa (operadora) processa o cartão, qual bandeira (Visa, Mastercard, etc.) e os dados de autorização que saem no comprovante.
- Operação: Selecione se a operação é Débito ou Crédito.
- Valor: Informe o valor a ser baixado na modalidade selecionada.
- Número de parcelas: Esse campo só é habilitado quando a modalidade “Crédito” for selecionada.
- Operadora: Selecione a Operadora do cartão. As opções já vem cadastradas automaticamente no sistema.
- Bandeira: Selecione a Bandeira. Da mesma forma que a Operadora, as opções de Bandeira já vem cadastradas automaticamente no sistema.
- NSU: Número Sequencial Único é um identificador numérico gerado pelas operadoras de cartões, bancos ou sistemas de pagamento para rastrear e diferenciar transações financeiras. Ele é informado na filipeta do cartão.
- Código Autorização: Deve ser informado o código de autorização da transação, também é localizado na filipeta do cartão.
- Conta Contábil: Defina a conta contábil responsável pela provisão e pelo posterior pagamento ou recebimento.
Após, definir o tipo de pagamento e realizar os preenchimentos necessários, clique em “Adicionar”.
Na tela de Acerto Financeiro, clique em “Salvar” e “Concluir”.
O sistema permite emitir um recibo referente a baixa realizada.
[conteúdo visual omitido — ver página/tarefa original]
2.4.6 Pix
A forma de pagamento “Pix” é utilizada tanto para duplicatas a receber quanto a duplicatas a pagar. É uma forma de transferência imediata entre contas bancárias, usando celular ou computador. O dinheiro cai na hora, qualquer dia e horário. Aqui você registra o valor e qual conta ou caixa vai receber, ou pagar.
- Valor: Informar o valor a ser baixado no portador informado.
- Conta Bancária/Caixa: Selecionar o portador desejado. Por padrão, sistema consta o primeiro registro que foi cadastrado.
- Histórico: Campo não editável. Preenchido automaticamente com detalhes do lançamento.
Após, definir o tipo de pagamento e realizar os preenchimentos necessários, clique em “Adicionar”.
Na tela de Acerto Financeiro, clique em “Salvar” e “Concluir”.
O sistema permite emitir um recibo referente a baixa realizada.
[conteúdo visual omitido — ver página/tarefa original]
2.4.7 Cheque 
Esse tipo de pagamento está diponível para duplicatas a receber e a pagar. Utilizado para pagamento com um cheque. Pode ser um cheque próprio ou de terceiro. Ele pode ser novo (você está cadastrando agora) ou já ter sido registrado antes e ainda não compensado. É preciso informar banco, agência, número do cheque e valor. Ao selecionar o cheque, clique em novo e preencha os campos:
- Cheque de Terceiros: Quando marcado esse checkbox, o sistema habilitará o campo Pessoa, para o usuário selecionar os dados conforme o cheque emitido por terceiro. Os campos “Terceiro” e “CPF/CNPJ“ serão habilitados para preenchimento.
- Banco: selecione a instituição financeira do cheque.
- Agência: Número da agência da conta do Banco.
- Conta: Número da Conta da conta do Banco.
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
Após, definir o tipo de pagamento e realizar os preenchimentos necessários, clique em “Adicionar”.
Na tela de Acerto Financeiro, clique em “Salvar” e “Concluir”.
O sistema permite emitir um recibo referente a baixa realizada.
2.4.8 Bens e Ativos
Quando você paga ou recebe algo oferecendo um bem (carro, máquina, imóvel, etc.) ou outro ativo em vez de dinheiro. O valor do bem é usado para quitar a dívida ou parte dela, quando for com a mesma pessoa ou empresa da operação.
[conteúdo visual omitido — ver página/tarefa original]
2.4.9 Crédito Devolução
Da mesma forma que o adiantamento, caso a pessoa possua algum registro de crédito devolução na filial logada ou em outras filiais da empresa, o sistema permitirá selecionar para utilizar como meio de pagamento da duplicata a receber. É necessário ter acesso as filiais onde o crédito foi originado para que ele seja listado.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após, definir o valor do bem, clique em “Adicionar”.
Na tela de Acerto Financeiro, clique em “Salvar” e “Concluir”.
O sistema permite emitir um recibo referente a baixa realizada.
O status da duplicata será alterado e pode ser consultado em Financeiro » Duplicatas a Receber
O status da duplicata será alterado e pode ser consultado em Financeiro » Duplicatas a Pagar
4.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2306
28/06/2023
Autor: Afonso Krupczak 
2508
15/08/2025
Revisor: Tiago Jubelli
2508
19/08/2025
Revisor: Edlaine Jovita
06/02/2026
Autor: Eduardo Krause
