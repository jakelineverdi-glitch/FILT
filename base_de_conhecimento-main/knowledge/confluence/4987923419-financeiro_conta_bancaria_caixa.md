---
confluence_page_id: 4987923419
confluence_versao: 7
titulo: "Financeiro » Conta Bancária / Caixa"
status: ativa
sincronizado_em: 2026-08-05T13:27:08
---

# Financeiro » Conta Bancária / Caixa

Objetivo
 A rotina de Cadastro de Conta Bancária/Caixa tem como objetivo permitir o registro e controle das contas financeiras da empresa, sejam elas contas bancárias tradicionais, contas digitais, caixas físicos ou tesourarias. Os saldos dessas contas são atualizados automaticamente conforme as movimentações financeiras registradas no sistema, como lançamento de notas, recebimentos, pagamentos, transferências e emissão de boletos ou cheques. Essa rotina é essencial para garantir a integridade das movimentações financeiras e assegurar o correto vínculo entre operações contábeis, financeiras e bancárias.
Acesso
Cadastros » Financeiro » Conta Bancária/Caixa 
Índice
1.0 Pré-requisitos
Para utilizar a rotina, é necessário:
- Ter permissão de acesso a rotina;
- Possuir os dados bancários ou informações do caixa disponíveis para preenchimento;
- Ter o estabelecimento vinculado devidamente cadastrado no sistema;
- Para contas bancárias, é necessário que a instituição financeira esteja cadastrada como Pessoa com o perfil tributário configurado como Instituição Financeira ou Intermediador de Pagamento.
2.0 Cadastro de Conta Bancária ou Caixa 
Para iniciar o cadastro, clique no botão “Novo”, localizado no canto superior direito da tela.
[conteúdo visual omitido — ver página/tarefa original]
O primeiro passo é definir o Tipo de Conta:
- Banco (conta bancária tradicional ou digital)
- Caixa (controle físico de valores em espécie no estabelecimento)
[conteúdo visual omitido — ver página/tarefa original]
3.0 Conta Banco
Caso a opção Banco seja selecionada, os seguintes campos devem ser preenchidos:
- Banco: selecione o banco responsável. Caso o banco desejado não esteja disponível, entre em contato com a VIASOFT para habilitação.
- Conta PIX: marque essa opção se a conta for utilizada para transações de PIX.
- Agência / Nome da Agência
- Número da Conta / Correntista
- Data de Abertura
- Valor Limite (cheque especial ou limite operacional da conta)
- Estabelecimentos: informe os estabelecimentos autorizados a utilizar essa conta.
- Instituição Financeira: selecione o cadastro da pessoa correspondente (perfil tributário como “Instituição Financeira” ou “Intermediador de Pagamento”).
- Emite Cheque: marque se a conta será usada para emissão de cheques.
- Emite Boleto: marque se a conta será usada para emissão de boletos. Ao marcar esta opção, serão habilitadas as seções adicionais para configurar boletos.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Configuração de cobrança via Boleto
Se a conta for utilizada para emissão de boletos, é necessário preencher os seguintes campos:
[conteúdo visual omitido — ver página/tarefa original]
3.1.1 Dados Bancários:
Informe os dados bancários  para emissão dos boletos pelo sistema. Consulte com seu banco os dados para preenchimento correto destes campos:
- Formato de Transmissão: selecione entre CNAB 240 ou CNAB 400;
- Tipo de Transmissão: selecione entre Online, Automática ou Manual;
Os campos abaixo só ficam ativos após selecionar ao menos uma Matriz/Filial na seção “Filiais que usam essa configuração 3.1.5”.
- Número convênio: informe o número do convênio fornecido pelo banco para emissão dos boletos;
- Descrição convênio: informe uma descrição para identificação do convênio (conforme orientação do banco);.
- Espécie de Título: tipo de documento a ser emitido (ex: Duplicata, Nota Promissória);
- Consulte seu banco para garantir o preenchimento correto.
[conteúdo visual omitido — ver página/tarefa original]
3.1.2 Sacador/Avalista
Caso haja necessidade de incluir um sacador ou avalista, habilite o parâmetro e selecione a pessoa correspondente.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.1.3 Detalhes de Cobrança
Nessa seção, será tratado o tipo da carteira de cobrança e como ira funcionar a cobrança. Terá os seguintes campos para preenchimento:
[conteúdo visual omitido — ver página/tarefa original]
- Código da Carteira de Cobrança: Campo para selecionar a maneira que será feita a cobrança.
- Moeda: Campo para selecionar o tipo da moeda que será usada.
- Tipo Protesto: Campo para selecionar a maneira que será protestado o boleto. Se será em dias corridos, dias úteis ou não irá protestar.
- Dias para Protesto/Devolução: Campo será habilitado apenas quando no campo “Tipo Protesto” estiver selecionado uma opção.
3.1.4 Outras configurações para emissão de boletos
Essa seção tem como principal função determinar o tipo de emissão e preparar os dados que serão apresentados no boleto gerado em PDF. Os campos a serem preenchidos serão:
Controlar numeração por filial: por padrão deve vir desmarcada.
- Quando estiver desmarcada, o controle do “nosso número” será feito por uma numeração única para toda a empresa, usando os campos abaixo.
- Quando estiver marcada, os campos de numeração abaixo ficam bloqueados para edição (mas os valores continuam guardados) e o “nosso número” passa a ser controlado separadamente para cada filial na lista de filiais.
Emissão de Boletos: selecione se a numeração será gerada pelo Banco ou pelo Cliente;
Faixa de Nosso Número Inicial / Limite / Último Número: controle da numeração de boletos quando a opção “Controlar numeração por filial” estiver desmarcada;
Número da Última Remessa via Arquivo: preenchido automaticamente após geração de remessas.
[conteúdo visual omitido — ver página/tarefa original]
3.1.5 Filiais que usam essa configuração
Adicione as empresas do sistema que emitirão boletos com esta configuração.
Para conseguir selecionar uma matriz/filial nessa lista, é necessário que, no cadastro de Matriz/Filial, a opção “Emitir boleto” esteja ativa.
- O sistema só vai listar as matrizes/filiais que estiverem com a opção “Emitir boleto” marcada/ativa.
- Se a filial não aparecer na lista, revise a configuração da Matriz/Filial e ative a opção “Emitir boleto”.
Ao selecionar uma Matriz/Filial, os campos “Número convênio” e “Descrição convênio” serão exibidos para preenchimento. Ponto 3.1.1
Você poderá marcar ou desmarque o campo “Ativo” para ativar ou inativar a emissão de boleto para a matriz/filial.
Quando a opção “Controlar numeração por filial” estiver marcada, a lista de filiais deve permitir informar, para cada filial:
- Faixa nosso número (inicial)
- Nosso número limite
- Último nosso número (usado)
Validações:
- A Faixa nosso número (inicial) deve ser menor que o Nosso número limite;
- O Último nosso número (usado) não pode ultrapassar o limite configurado.
Obrigatoriedade: esses campos por filial devem ser obrigatórios apenas quando a emissão estiver configurada para o modo em que o Cliente emite e e numera. Quando o Banco emite e e numera, esses campos não devem ser obrigatórios.
[conteúdo visual omitido — ver página/tarefa original]
3.1.6 Mensagens Adicionais
Inclua mensagens sobre juros, multa, desconto ou instruções para impressão no boleto.
3.2 Configuração de Cheques
Se a conta estiver habilitada para emissão de cheques, preencha:
[conteúdo visual omitido — ver página/tarefa original]
- Controla Sequencial de Cheques: marcação para controle automático da sequência;
- Folha Inicial / Folha Final / Folha Atual: defina o intervalo numérico e o ponto atual da checagem.
3.3 Envio da conta para remessas de pagamento (TecnoSpeed)
Quando a conta bancária for usada para pagar fornecedores por remessa de pagamento, marque a opção "Gera remessa de pagamentos". Ao marcar essa opção, preencher os dados da conta e clicar em Salvar, o sistema envia automaticamente os dados da conta para a TecnoSpeed (serviço responsável pelas remessas de pagamento).
Antes de usar: os dados da conta (agência, conta e dígitos) devem estar validados junto ao banco e compatíveis com o contrato bancário. As credenciais de integração também precisam estar configuradas no sistema.
Como funciona:
- O envio acontece ao salvar, apenas quando a conta ainda não foi enviada antes.
- Respeita o ambiente configurado (homologação ou produção).
- Se você alterar os dados da conta (agência, conta, ambiente, entre outros) e salvar novamente, o sistema atualiza automaticamente esses dados na TecnoSpeed.
Mensagens exibidas ao salvar:
- Sucesso: "Salvo com sucesso!".
- Não autorizado: "Não foi possível cadastrar a conta bancária, entre em contato com o suporte." (os dados permanecem na tela, sem serem salvos).
- Dados inválidos: "Não foi possível concluir o cadastro da conta. Verifique os dados informados e tente novamente." (quando possível, o sistema indica o erro; os dados permanecem na tela, sem serem salvos).
Para desativar o envio: desmarque a opção "Gera remessa de pagamentos" e clique em Salvar. A conta é removida da TecnoSpeed e deixa de enviar remessas; o sistema exibe a mensagem "Salvo com sucesso!".
4.0 Conta Caixa
Caso selecione o tipo Caixa, o preenchimento será mais simples:
[conteúdo visual omitido — ver página/tarefa original]
- Descrição: nome ou identificação do caixa a ser cadastrado;
- Estabelecimentos: informe quais estabelecimentos poderão utilizar esse caixa.
O caixa é geralmente utilizado para controle de valores em espécie dentro de lojas, unidades ou departamentos.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2501
23/12/2024
Karina dos Santos
2502
03/02/2025
Patricia Cardoso de Oliveira
2507
08/07/2025
Revisor: Maria Carolina
03/03/2026
Autor: Eduardo Krause
2608
31/07/2026
Autor: Toni Roger
 
 
