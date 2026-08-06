---
confluence_page_id: 4987934727
confluence_versao: 7
titulo: "Financeiro » Duplicatas a Receber"
status: ativa
sincronizado_em: 2026-08-05T13:27:41
---

# Financeiro » Duplicatas a Receber

Objetivo
A rotina permite que o usuário gerencie e acompanhe todos os recebíveis financeiros da empresa. Nela, é possível visualizar o status das duplicatas, como pendente, quitada, vencida ou renegociada, facilitando a identificação rápida do estado de cada registro. A funcionalidade também oferece recursos de busca avançada e filtragem, permitindo refinar as consultas e encontrar informações específicas de forma eficiente. Além disso, a rotina detalha informações essenciais como valores, datas de vencimento, dados bancários e históricos de baixa, o que contribui para um controle financeiro mais preciso e organizado. O acesso a esses dados em um único local otimiza o processo de gestão de recebíveis, resolvendo a dificuldade de rastrear o ciclo de vida das duplicatas.
Acesso
Processos » Financeiro » Duplicatas a  Receber
Índice
1.0 Pré-requisitos
Para que a rotina de Duplicatas a Receber seja utilizada eficientemente, é fundamental haver registros de duplicatas a receber no sistema.
2.0 Duplicatas a receber 
Ao acessar a rotina, será exibida uma listagem dos registros de duplicatas a receber. A visualização pode ser personalizada por meio da reorganização dos campos da tabela ou pela aplicação de filtros. Os principais campos disponíveis na listagem são:
- Status: Situação atual do recebível, indicada por uma cor no início da linha e complementada por uma dica ao passar o cursor. As cores representam:
- Azul: Pendente.
- Verde: Quitado.
- Vermelho: Vencida.
- Amarelo: Renegociada.
- Duplicata: Número da Duplicata.
- Pessoa: O devedor associado à duplicata a receber.
- Emissão: Data da emissão da duplicata.
- Vencimento: Data de vencimento da duplicata.
- Valor Fatura: Valor total da fatura vinculada à duplicata.
- Valor Duplicata: Valor da duplicata.
- Saldo Duplicata: Valor da duplicata - valor pago na duplicata = resultado do valor restante
[conteúdo visual omitido — ver página/tarefa original]
2.1 Filtros da Consulta 
No canto superior direito, um ícone de funil representa o botão de filtro. Ao clicar nele, uma barra lateral é exibida, permitindo refinar os resultados exibidos na tela. Os filtros disponíveis são:
- Código: Código de cadastro da Duplicata.
- Número da Duplicata: Permite filtrar a duplicata pelo número.
- Pessoa: Permite selecionar a Pessoa associada à duplicata.
- Vendedor: Permite selecionar as duplicatas geradas por um vendedor específico. Essa busca incluí duplicatas geradas a partir de notas fiscais e lançamentos financeiros.
- Status: Pendente, Vencida, Quitada ou Renegociada.
- Data de Emissão: Permite selecionar um período de emissão da duplicata.
- Data de Vencimento: Permite selecionar um período de vencimento da duplicata.
- Nosso Número: Permite informar a fim de refinar a busca para o “Nosso número” presente no boleto que está vinculado a duplicata.
- Caixa de seleção “Boletos Rejeitados”: Permite pesquisar duplicatas de boletos, que foram rejeitados.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Duplicatas a Receber
Ao clicar sobre uma linha da listagem, o sistema exibirá o detalhamento completo da duplicata a receber, exibindo o código da duplicata e status (Pendente, Vencida, Quitada ou Renegociada) seguido das seguintes seções:
2.2.1 Duplicata Receber
A seção "Duplicata a Receber" exibe informações detalhadas sobre cada duplicata, incluindo:
- Centro de Resultado: O centro de resultado associado ao lançamento.
- Data de Emissão: A data em que a duplicata foi emitida.
- Data de Vencimento: A data em que a duplicata vence.
- Pessoa: A pessoa ou entidade vinculada à duplicata.
- Complemento: Informações adicionais sobre a pessoa associada.
- Número da Duplicata: O número de identificação da duplicata.
- Parcelamento: Detalhes sobre qual a parcela da duplicata.
- Fatura: A fatura relacionada à duplicata.
- Caixa de seleção "Confissão de Dívida": Se selecionada, indica confissão de dívida.
- Caixa de seleção "Assinada": Se selecionada indica que a duplicata foi assinada.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Valores
A seção “Valores” exibe as informações detalhadas sobre os valores atribuídos à duplicata:
- Valor da Duplicata: O montante original da duplicata.
- Valor da Fatura: O valor total da fatura à qual a duplicata se refere.
- Base de Cálculo de Juros: A data a partir da qual os juros são calculados.
- Valor de Acréscimo: Qualquer valor adicionado, como multas ou juros.
- Valor de Desconto: Valores subtraídos, como descontos por antecipação ou pontualidade.
- O Saldo representa o valor pendente da duplicata.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Condições de Desconto
A seção “Condições de Desconto” exibe as informações detalhadas sobre as condições de desconto aplicadas à duplicata:
- Configuração de Desconto: Exibe o tipo de desconto.
- Forma de Desconto: Exibe se o desconto é percentual ou valor fixo.
- Desconto: Valor ou percentual de desconto.
- Opções de Pagamento: Se antecipação ou pontualidade.
- Dias antes do Vencimento: Quantos dias antes do vencimento o desconto é aplicável.
[conteúdo visual omitido — ver página/tarefa original]
2.2.4 Dados Bancários e Contábeis
A seção "Dados Bancários e Contábeis" apresenta informações detalhadas acerca das condições contábeis e bancárias aplicáveis à duplicata:
- Conta Bancária/Caixa: Refere-se à conta bancária ou de caixa designada para o recebimento da duplicata.
- Conta Contábil: Indica a conta contábil na qual o recebimento da duplicata será registrado.
- Situação: Este campo é editável. Para salvar as alterações feitas na situação do acerto financeiro, clique no botão "Salvar" no canto superior direito da tela.
- Histórico: Contém o histórico do lançamento, incluindo informações sobre o documento fiscal vinculado à duplicata.
[conteúdo visual omitido — ver página/tarefa original]
2.2.5 Histórico de Baixas
A seção "Histórico de Baixas" apresenta informações detalhadas acerca das baixas da duplicata:
- #: Sequência numérica da baixa
- Data: Data da baixa
- Multa: Valor da Multa baixada
- Juros: Valor dos Juros baixado
- Desconto: Valor do desconto baixado
- Saldo Baixado: Valor do saldo baixado
- Valor Baixado: Valor baixado, adicionado de acréscimos e descontos
- Usuário: usuário responsável pela baixa
- Data Estorno: Data do estorno, se houver
- Usuário Estorno: Usuário responsável pelo estorno, se houver
O campo é expansível e ao acionar o botão “>”, a seção exibe:
- Tipo de baixa: Forma de pagamento (ex: Dinheiro, Cheque).
- Documento: Número do documento.
- Valor: Valor baixado.
- Conta bancária de Baixa: Conta utilizada para a baixa.
- Histórico: Descrição da baixa, incluindo dados do documento fiscal associado à duplicata.
Linha de totais dos campos:
- Multa
- Juros
- Desconto
- Saldo Baixado
- Valor Baixado
[conteúdo visual omitido — ver página/tarefa original]
2.2.6 Boleto
A seção "Boleto" só aparecerá se houver um boleto vinculado à duplicata a receber. Ela exibirá as seguintes informações:
- Nosso Número
- Nosso Número Impresso no Boleto
- Em Cobrança Bancária (Sim/Não)
- Situação (emitido, rejeitado)
- Informação do Retorno (apresentada apenas se houver retorno de remessa bancária)
[conteúdo visual omitido — ver página/tarefa original]
2.2.7 Subsídio
Esta funcionalidade permite tratar casos de subsídio, onde é necessário alterar o pagador (Pessoa) de uma duplicata a receber. A liberação ocorre somente quando a duplicata estiver vinculada a uma Situação de Baixa configurada como “Situação para subsídio”.
Regras de habilitação
- Quando a Situação de Baixa estiver com “Situação para subsídio” marcada, o sistema permitirá informar/alterar a Pessoa para iniciar o processo de subsídio, porém a alteração só é efetivada após renegociar a duplicata.
- Após a alteração da Pessoa, o campo Data de Vencimento pode ficar disponível para ajuste conforme o fluxo adotado na renegociação.
- A Data de Emissão e os vínculos do documento de origem permanecem bloqueados (não podem ser alterados).
Importante: efetivação via renegociação (regra atual)
Mesmo com a Situação para subsídio ativa, a alteração do pagador só será considerada válida e aplicada integralmente quando o usuário renegociar a duplicata.
É a renegociação que efetiva as atualizações necessárias para que os efeitos sejam refletidos corretamente no sistema (ex.: vínculos, histórico e demais referências do título).
Boleto e remessa (quando aplicável)
Caso exista boleto emitido, a atualização de dados bancários (ex.: novo Sacado, novo boleto e ajustes de remessa) deve ocorrer dentro do fluxo de renegociação, garantindo que o sistema trate:
- substituição/geração de novo boleto com o pagador atualizado;
- atualização de Nosso Número;
- tratamento de remessa pendente (remoção do antigo e inclusão do novo), conforme regra padrão aplicada em renegociações.
Bloqueio para duplicatas quitadas
- Em duplicatas quitadas, não é permitida a alteração de Pessoa e nem a execução do fluxo de subsídio via renegociação.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Botões e funcionalidades do Menu de Ações
No menu de três pontos ao lado superior direito da tela, é apresentado as opções:
- Lançamento Contábil Gerado: Ao clicar redireciona para tela Processos» Contábil » Lançamentos com detalhamento do lançamento contábil associado à duplicata 
- Duplicata Mercantil: Realiza a reimpressão da duplicata
[conteúdo visual omitido — ver página/tarefa original]
- Documento Origem: Ao clicar exibe uma tela com as informações:
- Tipo: Qual tipo do documento associado (Ex: nota fiscal, lançamento financeiro, etc)
- Número: Número do documento (Nota, lançamento, etc)
- Pessoa: Pessoa associada ao documento 
[conteúdo visual omitido — ver página/tarefa original]
- Correspondência: Possível visualizar ou adicionar uma correspondência (Cadastro » Financeiro» Correspondência), como usar essa funcionalidade consulte a documentação Financeiro» Correspondência 
[conteúdo visual omitido — ver página/tarefa original]
- Gerar Boleto: Gera um boleto e vincula à duplicata. Disponível quando não houver boleto anteriormente emitido e vinculado a duplicata selecionada. 
- Selecione a conta bancária, defina o e-mail e clique em emitir para gerar o boleto.
[conteúdo visual omitido — ver página/tarefa original]
- Reimprimir Boleto: Permite reimprimir o boleto vinculado a duplicata. Disponível somente se houver um boleto já gerado associado a duplicata.
- Exibe a conta bancária do emissor do boleto para conferência, defina o e-mail e clique em reimprimir para gerar o boleto novamente.
[conteúdo visual omitido — ver página/tarefa original]
- Confissão de Dívida: Exibe os documentos vinculados e permite a baixa do arquivo ou exclusão. Ele é visível apenas em duplicatas de renegociação, quando a opção "confissão de dívida" é selecionada no acerto financeiro, especificamente na baixa de duplicatas em Processos » Financeiro » Baixa de Duplicatas.
[conteúdo visual omitido — ver página/tarefa original]
- Baixar Duplicata: Redireciona a tela de “Baixa de duplicatas” (Processos » Financeiro » Baixa de Duplicatas), filtrando a duplicata específica.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Auditoria: Exibe auditoria das movimentações realizadas na duplicata
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2307
31/07/2023
Autor: Ana Lucia
2508
18/08/2025
Revisor: Edlaine Jovita
2508
09/09/2025
Mayara Xavier Simões
2509
17/09/2025
Revisor: Edlaine Jovita
2603
05/03/2026
Autor: Eduardo Krause
 
