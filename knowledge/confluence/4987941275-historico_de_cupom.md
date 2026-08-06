---
confluence_page_id: 4987941275
confluence_versao: 2
titulo: "Histórico de Cupom"
status: ativa
sincronizado_em: 2026-08-05T13:28:55
---

# Histórico de Cupom

Objetivo
Esta rotina permite a consulta e o gerenciamento de cupons fiscais emitidos no PDV após a finalização das vendas.
O recurso possibilita a aplicação de filtros para localizar cupons específicos, de forma prática e organizada, por meio de filtros como data de emissão, número do cupom, pessoa associada a venda e status de envio. Além de visualizar as informações, a rotina também oferece ações complementares, como reenviar cupons não transmitidos (em contingência), reimprimir cupons e efetuar o cancelamento de cupons enviados, conforme permissões de acesso configuradas.
Este recurso contribui para maior controle fiscal e operacional, permitindo consultas rápidas, correções e reemissões quando necessário, otimizando o atendimento ao cliente e a conformidade com a legislação fiscal.
Acesso
ERP » Processos » PDV » Abrir PDV » Histórico de cupom
Índice
1.0 Pré-requisitos
- Ter permissão de acesso à rotina Histórico de Cupom.
- Ter cupons fiscais emitidos previamente pelo PDV, por meio da finalização de vendas.
2.0 Painel de Filtros e Pesquisa
O painel de filtros permite localizar rapidamente cupons específicos, evitando a necessidade de navegação manual em listas extensas.
Campos de Filtro:
[conteúdo visual omitido — ver página/tarefa original]
- Data de emissão entre – Campo para informar o intervalo de datas a fim de localizar cupons emitidos no período especificado. O preenchimento das datas é obrigatório para garantir maior precisão e eficiência nos resultados da busca.
- Cupom fiscal – Não é obrigatório preenchimento, mas você pode usar para buscar um cupom específico pelo número.
- Pessoa – Lista suspensa para selecionar a pessoa associada ao cupom, conforme registrada no ato da venda.
- Status – Lista suspensa com as opções:
- Enviado – Cupom transmitido com sucesso à SEFAZ.
- Cancelado – Cupom fiscal cancelado.
- Em contingência – Cupom emitido sem transmissão imediata, aguardando envio posterior.
- Denegada – Transmissão recusada pela SEFAZ devido a irregularidades do emitente ou destinatário (ex.: situação cadastral inválida).
- Inutilizada – Numeração do cupom inutilizada junto à SEFAZ para evitar uso indevido.
- Rejeitada – Transmissão recusada pela SEFAZ por erros de preenchimento ou inconsistências na nota.
Botões:
- Limpar todos – Remove todos os filtros aplicados e retorna a lista para o estado inicial.
(Atalho: Shift + Backspace)
- Pesquisar – Executa a busca de cupons de acordo com os filtros aplicados.
(Atalho: Shift + Enter)
2.1 Painel de Resultados
Exibe a lista de cupons encontrados, organizada em colunas:
[conteúdo visual omitido — ver página/tarefa original]
- Data emissão – Data em que o cupom foi gerado.
- Cupom fiscal – Número do cupom emitido.
- Pessoa – Nome da pessoa associada ao cupom (ou "Consumidor Final" quando não informado).
- Valor – Valor total do cupom fiscal.
- Ações – Conjunto de funções disponíveis para o cupom selecionado.
2.2 Painel de Ações (⋮)
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Reenviar:
- Permite reenviar cupons fiscais em contingência ou não transmitidos ao SEFAZ.
- Imprimir:
- Realiza a impressão do Cupom Fiscal da venda realizada no PDV.
- Cancelar Cupom:
- O cancelamento do cupom fiscal de venda no PDV está disponível para todas as formas de pagamento no modal de acerto financeiro.
- Pagamentos em Cartão de Crédito, Débito e PIX Integração:
O estorno será realizado diretamente na adquirente do cartão, com base no processo de venda original.
- Motivo do Cancelamento:
Para realizar o cancelamento do cupom fiscal, é necessário informar o motivo do cancelamento.
- Confirmação do Cancelamento:
Após informar o motivo, o operador deve confirmar o cancelamento para que o processo seja finalizado corretamente.
[conteúdo visual omitido — ver página/tarefa original]
- Cancelamento de Cupom:
- Limitação de Prazo:
O cancelamento não será permitido após 30 minutos da venda, devido ao prazo legal da SEFAZ (prazo variável conforme a UF).
- Tentativa de Cancelamento Fora do Prazo:
Caso o operador tente realizar o cancelamento fora do prazo, será exibida a seguinte mensagem informativa:
"501 - Rejeição: Prazo de Cancelamento Superior ao Previsto na Legislação."
[conteúdo visual omitido — ver página/tarefa original]
- Reimprimir comprovante (TEF) :
- Permite a reimpressão das vias de pagamento realizadas via cartão de crédito ou débito, tanto para o cliente quanto para o estabelecimento.
- A reimpressão pode ser realizada para os cupons de pagamento gerados durante a transação, com as mesmas informações da venda original.
- Gerando duas vias sendo uma para o cliente (via cópia do comprovante de pagamento) quanto para o estabelecimento (via comprovante interno).
- Durante o processo de Reimpressão será necessário informar alguns dados obrigatório para a reimpressão.
- Modal Reimprimir comprovante (TEF)
- Ao acessar a reimpressão de comprovante, será apresentado uma tela para ser preenchidos alguns dados obrigatórios para prosseguir com a reimpressão.
[conteúdo visual omitido — ver página/tarefa original]
- Durante o processo de reimpressão, será solicitado o tipo de comprovante a ser reimpresso:
- Específica:
Utilizada para reimprimir qualquer transação de pagamento realizada via [TEF] na estação de trabalho. O operador pode escolher a transação específica a ser reimpressa.
- Último Comprovante:
Utilizada para reimprimir o último comprovante de pagamento efetuado via [TEF] na estação de trabalho. Esta opção reimprime a transação mais recente realizada.
- Processo para Impressão Específica:
- Código do Supervisor:
Solicitar o código do supervisor ou do usuário vinculado ao PDV. Esse código corresponde à pessoa autorizada a realizar a reimpressão do comprovante.
[conteúdo visual omitido — ver página/tarefa original]
- Tipo de Comprovante a Ser Reimpresso:
O operador deverá escolher o tipo de comprovante a ser reimpresso entre as seguintes opções:
- Rede
- Cielo
- Outros
Verificação da Adquirente do estabelecimento:
- Caso o tipo selecionado seja Rede, utilizar a opção correspondente à adquirente Rede.
- Caso o tipo selecionado seja Cielo, utilizar a opção correspondente à adquirente Cielo.
- Se a opção selecionada for Outros, o sistema irá englobar todas as demais adquirentes, permitindo a reimpressão de comprovantes para transações realizadas com Cartões de Crédito, Débito ou PIX.
[conteúdo visual omitido — ver página/tarefa original]
- Processo de Reimpressão - Selecionando a Adquirente Rede:
- Documento a Ser Reimpresso:
Solicitará o documento a ser reimpresso, que pode ser encontrado na impressão realizada anteriormente, no campo HOST.
- Data da Transação (DDMMAAAA):
A data da transação deverá ser preenchida no formato DDMMAAAA, sem nenhum caractere especial ou letras.
- Via a Ser Reimpressa:
O operador deverá selecionar qual via deseja reimprimir:
- Via Lojista: Reimpressão da via destinada ao estabelecimento.
- Via Portador: Reimpressão da via destinada ao cliente (portador do cartão).
- Todos: Reimpressão de todas as vias (loja e portador).
- Valor da Venda:
O valor da venda deverá ser preenchido conforme os dados da transação original. Caso necessário, o operador poderá consultar e confirmar o valor.
[conteúdo visual omitido — ver página/tarefa original]
- Processo de Reimpressão - Selecionando a Adquirente Cielo:
- Documento a Ser Reimpresso:
Solicitará o documento a ser reimpresso, que pode ser encontrado na impressão realizada anteriormente, no campo HOST.
- Data da Transação (DDMMAAAA):
A data da transação deverá ser preenchida no formato DDMMAAAA, sem nenhum caractere especial ou letras.
- Valor da Venda:
O valor da venda deverá ser preenchido conforme os dados da transação original. Caso necessário, o operador poderá consultar e confirmar o valor.
[conteúdo visual omitido — ver página/tarefa original]
- Processo de Reimpressão - Selecionando opção Outras:
- Documento a Ser Reimpresso:
Solicitará o documento a ser reimpresso, que pode ser encontrado na impressão realizada anteriormente, no campo HOST.
- Data da Transação (DDMMAAAA):
A data da transação deverá ser preenchida no formato DDMMAAAA, sem nenhum caractere especial ou letras.
- Valor da Venda:
O valor da venda deverá ser preenchido conforme os dados da transação original. Caso necessário, o operador poderá consultar e confirmar o valor.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
2508
14/08/2025
Lucas Keoma Pasquali
2510
28/10/2025
Lucas Keoma Pasquali
