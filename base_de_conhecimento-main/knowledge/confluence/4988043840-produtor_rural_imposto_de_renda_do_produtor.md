---
confluence_page_id: 4988043840
confluence_versao: 2
titulo: "Produtor Rural » Imposto de Renda do Produtor"
status: ativa
sincronizado_em: 2026-08-05T13:28:48
---

# Produtor Rural » Imposto de Renda do Produtor

Objetivo
Esta rotina tem como objetivo disponibilizar um relatório consolidado da movimentação financeira e fiscal de produtores rurais, permitindo ao usuário consultar de forma estruturada as receitas, compras, duplicatas pagas, duplicatas recebidas e adiantamentos pagos, com base em filtros definidos. A funcionalidade é especialmente útil para conferência de dados relacionados ao Imposto de Renda do Produtor.
Acesso
Relatórios » Produtor Rural » Imposto de Renda do Produtor
Índice
1.0 Pré-requisitos
Para acessar a rotina de Relatório do Imposto de Renda do Produtor, é necessário:
Acesso à rotina.
A pessoa vinculada ao relatório (produtor rural) deve estar devidamente cadastrada com o perfil tributário de Produtor Rural.
2.0 Filtros para Geração do Relatório
Ao acessar a rotina de geração do relatório de Extrato de Produtor Rural, será exibida uma aba lateral com os filtros disponíveis para refinar os dados que serão apresentados na tela e posteriormente exportados. Os filtros disponíveis são:
- Empresa: seleção obrigatória da empresa que será considerada para o relatório. Apenas empresas com o módulo habilitado estarão disponíveis para seleção.
- Estabelecimento: seleção obrigatória do estabelecimento responsável pelas movimentações do produtor rural.
- Data Inicial e Data Final: determinam o período de análise a ser considerado na geração do relatório. Apenas movimentações dentro desse intervalo serão incluídas.
- Pessoa: seleção obrigatória do produtor rural, baseado no cadastro de pessoas. O relatório será gerado exclusivamente para a pessoa selecionada.
- Complemento: campo opcional para refinar a busca com um termo textual adicional (ex: parte do nome).
- Relatório Sintético: ao ser marcado, exibe um relatório mais compacto com totalizações por tipo de movimentação e por mês, ocultando os detalhes individuais dos documentos.
Após o preenchimento dos filtros, o usuário deve clicar no botão Filtrar para carregar as informações conforme os critérios definidos.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Extrato do Produtor Rural
Após aplicar os filtros, o relatório exibirá as informações organizadas por seções que detalham a movimentação do produtor rural no período selecionado. Os dados são agrupados e totalizados automaticamente, apresentando os seguintes blocos:
3.1 Receitas
A seção de Receitas apresenta as informações referentes às entradas financeiras oriundas das vendas do produtor rural, com base em notas fiscais emitidas nas operações realizadas.
Os campos apresentados nesta seção incluem:
- Operação: exibe o código e a descrição da operação fiscal vinculada à nota. Esse campo identifica o tipo de movimentação de entrada vinculada ao produtor.
- Data de Emissão: data em que o documento fiscal foi emitido, servindo como base para o agrupamento mensal das receitas.
- Nota Fiscal: número da nota fiscal emitida.
- Item: exibe o código e a descrição dos itens comercializado.
- Valor Total do Item: valor bruto total do item lançado na nota fiscal.
- Funrural/CP, Funrural/Senar e Funrural/Rat: valores recolhidos referentes às contribuições obrigatórias do produtor rural, que podem incidir sobre as operações de venda.
- Royalties: valor de royalties incidentes sobre o item, quando aplicável.
- Valor Recebido: corresponde ao valor efetivamente recebido pelo produtor rural pela operação, podendo incluir o valor total ou parcial do item.
Ao final da seção, o sistema apresenta totalizadores por coluna, reunindo os valores totais das receitas do período filtrado, o que facilita a conferência do montante recebido e os encargos eventualmente aplicados.
[conteúdo visual omitido — ver página/tarefa original]
3.2 Compras
A seção de Compras apresenta os lançamentos relacionados às aquisições efetuadas pelo produtor rural, com detalhamento das informações fiscais e valores envolvidos em cada item comprado.
- Operação: apresenta o código e a descrição da operação fiscal associada à nota fiscal de vendas.
- Data de Emissão: corresponde à data de emissão da nota fiscal registrada na operação.
- Nota Fiscal: número da nota fiscal emitida, apresentado como hiperlink.
- Item: indica o código e a descrição do produto adquirido.
- Valor Bruto do Item: representa o valor original do item adquirido, sem aplicação de descontos ou outras deduções.
- Descontos: campo destinado ao valor total de descontos aplicados na compra.
- Valor Total do Item: mostra o valor final do item após a aplicação de possíveis descontos. Em operações sem descontos, o valor total é igual ao valor bruto.
- Forma de Pagamento: exibe a forma como a transação foi ou será quitada.
O sistema exibe ao final desta seção os totalizadores, que resumem os valores totais de compras no período filtrado.
[conteúdo visual omitido — ver página/tarefa original]
3.3 Duplicatas Pagas
A seção de Duplicatas Pagas apresenta o detalhamento das obrigações financeiras do produtor rural, relacionadas a duplicatas emitidas e quitadas durante o período selecionado nos filtros. Esta área permite o acompanhamento preciso das dívidas honradas, facilitando a gestão contábil e a conferência de movimentações.
Os seguintes campos são exibidos:
- Duplicata: número identificador da duplicata, composto por código único e número de parcela (exemplo: 00100009856-1/1). Esse dado permite rastrear a origem do título de pagamento, sendo fundamental para conferências futuras.
- Data de Emissão: data em que a duplicata foi gerada no sistema, representando o momento em que a obrigação foi registrada.
- Data de Vencimento: data limite para pagamento da duplicata. É utilizada para análise de pontualidade dos pagamentos e aplicação de encargos, quando necessário.
- Data de Pagamento: campo destinado à data real de quitação da duplicata. Caso a duplicata ainda não tenha sido paga, este campo permanecerá em branco.
- Valor Duplicata: valor total da duplicata registrada no sistema.
- Saldo: valor ainda pendente de pagamento no momento da geração do relatório. Quando a duplicata estiver totalmente quitada, o saldo será R$ 0,00.
- Juros/Multa: valores adicionais cobrados sobre a duplicata em caso de atraso no pagamento. Se não houver atraso, o campo será R$ 0,00.
- Descontos: eventuais descontos concedidos sobre a duplicata no momento da quitação.
- Valor Pago: valor efetivamente quitado pelo produtor em relação à duplicata em questão.
- Saldo da Duplicata: valor restante da duplicata após o pagamento e a aplicação de descontos ou encargos. Este campo será zerado se o título estiver totalmente quitado.
No canto superior direito da tabela, é informado o Saldo Inicial, que representa o somatório de duplicatas abertas no início do período considerado no relatório.
Esta seção proporciona uma visão consolidada das dívidas liquidadas, assegurando ao produtor e ao setor contábil uma base precisa para o controle de pagamentos e fechamento fiscal.
[conteúdo visual omitido — ver página/tarefa original]
3.4 Duplicatas Recebidas
A seção de Duplicatas Recebidas apresenta as informações relacionadas aos títulos a receber do produtor rural, permitindo a análise detalhada de receitas registradas por meio de duplicatas emitidas e recebidas. Essa área é essencial para a conferência de créditos pendentes e controle das entradas financeiras.
As colunas exibidas nesta seção são:
Duplicata: número identificador do título a receber, composto por um código e a numeração de parcela, permitindo sua rastreabilidade dentro do sistema.
Data Emissão: data em que a duplicata foi gerada, refletindo o momento de registro da receita a receber.
Data Vencimento: prazo limite previsto para o recebimento do valor da duplicata.
Data Pagamento: campo destinado ao registro da data efetiva de pagamento. Caso o valor ainda não tenha sido recebido, o campo permanece em branco.
Valor Duplicata: valor total do título emitido.
Saldo: valor ainda pendente de recebimento. Se o título não foi pago, o saldo será igual ao valor da duplicata.
Juros/Multa: encargos acrescidos ao valor original em caso de atraso no pagamento.
Descontos: reduções aplicadas sobre o valor da duplicata, caso tenham sido concedidas.
Valor Pago: valor efetivamente recebido até o momento da geração do relatório.
Saldo da Duplicata: valor restante após eventuais pagamentos, descontos ou acréscimos.
Ao final da listagem, o relatório apresenta totalizadores agrupados por mês e por ano-calendário, permitindo ao usuário identificar a quantidade de duplicatas recebidas e o valor total por período.
No canto superior direito, é exibido o Saldo Inicial, que indica o valor acumulado de duplicatas abertas no início do período selecionado.
Essa visualização permite uma análise mais clara do comportamento de recebíveis do produtor rural ao longo do tempo, facilitando decisões contábeis e fiscais.
[conteúdo visual omitido — ver página/tarefa original]
3.5 Adiantamentos Pagos
A seção de Adiantamentos Pagos apresenta os registros de valores antecipados ao produtor rural, detalhando os lançamentos financeiros realizados e seu respectivo uso ao longo do período analisado. Essa área do relatório é essencial para o controle de créditos antecipados que futuramente serão compensados em compras, fornecimentos ou outros acordos com o produtor.
As colunas exibidas nesta seção são:
Documento: número do documento relacionado ao adiantamento pago. Um mesmo documento pode constar em múltiplas linhas, indicando movimentações distintas dentro do mesmo lançamento.
Data Emissão: data em que o adiantamento foi registrado no sistema.
Data Pagamento: data efetiva do pagamento realizado ao produtor.
Valor Documento: valor total do adiantamento concedido.
Saldo: valor disponível do adiantamento no momento da emissão do relatório. Representa o montante ainda não utilizado pelo produtor.
Valor Utilizado: valor total do adiantamento que já foi consumido ou compensado em operações com o produtor.
Saldo Final: diferença entre o valor disponível e o valor utilizado. Caso o valor utilizado ultrapasse o valor disponível, o saldo final será negativo, sinalizando uma utilização superior ao adiantamento original.
Além das informações detalhadas por linha, o relatório também apresenta no canto superior direito o campo Saldo Inicial, que representa o total acumulado de adiantamentos em aberto no início do período analisado.
Este controle proporciona uma visualização clara das antecipações financeiras realizadas ao produtor, permitindo o acompanhamento dos saldos pendentes, conferência de compensações e apoio à gestão financeira e fiscal da empresa no contexto do Imposto de Renda do Produtor.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Relatório PDF
Após a visualização do relatório em tela, o sistema permite a exportação em formato PDF.
Para isso, acesse o menu de ações, clicando no ícone de três pontos (⋮) localizado no canto superior direito da tela, e em seguida selecionar a opção de exportação.
O arquivo PDF será gerado e baixado automaticamente com as informações conforme os filtros aplicados.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2507
21/07/2025
Autor: Maria Carolina
