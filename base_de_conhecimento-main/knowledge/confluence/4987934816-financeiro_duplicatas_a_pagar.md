---
confluence_page_id: 4987934816
confluence_versao: 3
titulo: "Financeiro » Duplicatas a Pagar"
status: ativa
sincronizado_em: 2026-08-05T13:27:42
---

# Financeiro » Duplicatas a Pagar

Objetivo
A rotina "Duplicatas a Pagar" é uma ferramenta central para a gestão financeira, oferecendo uma visão detalhada das obrigações da empresa e um controle preciso do fluxo de caixa. Ela exibe o status das duplicatas (Pendente, Quitada, Vencida, Renegociada), informações financeiras detalhadas (valores, datas, histórico de baixa), e permite busca e filtragem avançada por diversos critérios. Os benefícios incluem a otimização do controle financeiro, melhor tomada de decisões, prevenção de inadimplência, planejamento financeiro eficaz e redução de custos, tornando-a essencial para a saúde financeira e sustentabilidade do negócio.
Acesso
Processos»  Financeiro» Duplicatas a Pagar
Índice
1.0 Pré-requisitos
Para que a rotina de Duplicatas a Pagar seja utilizada eficientemente, é fundamental haver registros de duplicatas a pagar no sistema.
2.0 Duplicatas a pagar
Ao acessar a rotina, será exibida uma listagem dos registros de duplicatas a pagar. A visualização pode ser personalizada por meio da reorganização dos campos da tabela ou pela aplicação de filtros. Os principais campos disponíveis na listagem são:
- Status: Situação atual do recebível, indicada por uma cor no início da linha e complementada por uma dica ao passar o cursor. As cores representam:
- Azul: Pendente.
- Verde: Quitado.
- Vermelho: Vencida.
- Amarelo: Renegociada.
- Duplicata: Número da Duplicata.
- Pessoa: O fornecedor associado à duplicata a pagar.
- Emissão: Data da emissão da duplicata.
- Vencimento: Data da emissão de vencimento da duplicata.
- Valor Fatura: Valor total da fatura vinculada à duplicata.
- Valor Duplicata: Valor da duplicata.
- Saldo Duplicata: Valor da duplicata - valor pago da duplicada = saldo da duplicata. 
[conteúdo visual omitido — ver página/tarefa original]
2.1 Filtros da Consulta 
No canto superior direito, um ícone de funil representa o botão de filtro. Ao clicar nele, uma barra lateral é exibida, permitindo refinar os resultados exibidos na tela. Os filtros disponíveis são:
- Código: Código de cadastro da Duplicata.
- Pessoa: Permite selecionar o fornecedor associada à duplicata.
- Status: Pendente, Vencida, Quitada ou Renegociada.
- Número da Duplicata: Permite filtrar a duplicata pelo número.
- Data de Emissão: Permite selecionar um período de emissão da duplicata.
- Data de Vencimento: Permite selecionar um período de vencimento da duplicata.
- Data de Entrada: Permite selecionar um período de entrada da duplicata.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Duplicatas a Pagar
Ao clicar sobre uma linha da listagem, o sistema exibirá o detalhamento completo da duplicata a pagar, exibindo o código da duplicata e status (Pendente, Vencida, Quitada ou Renegociada) seguido das seguintes seções:
2.2.1 Duplicata Pagar
A seção "Duplicata Pagar" exibe informações detalhadas sobre cada duplicata, incluindo:
- Centro de Resultado: O centro de resultado associado ao lançamento.
- Data de Emissão: A data em que a duplicata foi emitida.
- Data de Entrada: A data em que foi realizada a entrada da duplicata.
- Data de Vencimento: A data em que a duplicata vence.
- Pessoa: A pessoa ou entidade vinculada à duplicata.
- Complemento: Informações adicionais sobre o fornecedor associado.
- Número da Duplicata: O número de identificação da duplicata.
- Parcelamento: Detalhes sobre qual a parcela da duplicata.
- Fatura: A fatura relacionada à duplicata.
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Valores
A seção “Valores” exibe as informações detalhadas sobre os valores atribuídos à duplicata:
- Valor Duplicata: Valor da duplicata.
- Valor Fatura: Valor total da fatura.
- Valor Acréscimo: Valor de acréscimo (Multa ou Juros).
- Valor Desconto: Valor de descontos (Antecipação, pontualidade ou outros descontos).
- Valor Baixado: Valor baixado.
- Saldo: Representa o valor pendente da duplicata.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Dados Bancários e Contábeis
A seção "Dados Bancários e Contábeis" apresenta informações detalhadas acerca das condições contábeis e bancárias aplicáveis à duplicata:
- Conta Bancária/Caixa: Refere-se à conta bancária ou de caixa designada para o pagamento da duplicata.
- Conta Contábil: Indica a conta contábil na qual o recebimento da duplicata será registrado.
- Situação: Este é o único campo editável. Para salvar as alterações feitas na situação do acerto financeiro, clique no botão "Salvar" no canto superior direito da tela.
- Histórico: Contém o histórico do lançamento, incluindo informações sobre o documento fiscal vinculado à duplicata.
[conteúdo visual omitido — ver página/tarefa original]
2.2.4 Histórico de Baixas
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
3.0 Contas para pagamento
Nesta seção, é possível vincular a conta bancária ou a chave Pix do fornecedor à duplicata a pagar, permitindo o preenchimento automático dos dados de pagamento e sua utilização nos processos de geração de remessas bancárias.
[conteúdo visual omitido — ver página/tarefa original]
Como cadastrar: 
- O campo não é obrigatório, permitindo salvar a duplicata sem preenchê-lo.
- Caso o fornecedor possua uma conta bancária padrão ativa, o campo é preenchido automaticamente no momento da emissão da duplicata.
- O campo pode ser alterado enquanto a duplicata estiver em aberto, após a quitação da duplicata, o campo fica somente leitura.
Dados para Pagamento: Permite ao usuário selecionar apenas uma conta bancária ou uma chave Pix para realizar o pagamento da duplicata. Exibe somente contas bancárias ativas e chaves Pix cadastradas do fornecedor. Permite selecionar apenas um registro.
Favorecido: Campo preenchido automaticamente conforme a conta ou chave Pix selecionada em Dados para Pagamento. Não permite edição manual e atualiza-se sempre que o usuário altera a conta ou chave Pix. Acima do campo, há um link que direciona ao cadastro do fornecedor, na seção Contas para Pagamento.
O preenchimento automático ocorre:
- Na emissão da duplicata via Nota Fiscal;
- Na emissão via CT-e;
- No lançamento financeiro manual.
- Caso não exista conta padrão cadastrada, nenhum dado é preenchido automaticamente.
- O preenchimento automático não interfere nos processos de baixa já existentes.
4.0 Botões e funcionalidades do Menu de Ações
No menu de três pontos ao lado superior direito da tela, é apresentado as opções:
- Lançamento Contábil Gerado: Ao clicar redireciona para tela Processos» Contábil » Lançamentos com detalhamento do lançamento contábil associado à duplicata.
- Imprimir Recibo: Permite a impressão do recibo de pagamento da duplicata. Esta opção fica disponível somente após a quitação da duplicata.
- Documento Origem: Ao clicar exibe uma tela com as informações:
- Tipo: Qual tipo do documento associado (Ex: nota fiscal, lançamento financeiro, etc).
- Número: Número do documento (Nota, lançamento, etc).
- Pessoa: Pessoa associada ao documento.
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
28/07/2023
Autor: Ana Lucia
2508
19/08/2025
Revisor: Edlaine Jovita
2508
09/09/2025
Mayara Xavier Simões
2509
17/09/2025
Revisor: Edlaine Jovita
 
