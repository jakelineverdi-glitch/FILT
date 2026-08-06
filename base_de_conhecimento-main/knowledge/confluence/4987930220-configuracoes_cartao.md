---
confluence_page_id: 4987930220
confluence_versao: 2
titulo: "Configurações » Cartão"
status: ativa
sincronizado_em: 2026-08-05T13:25:48
---

# Configurações » Cartão


Objetivo:
Permitir a utilização do TEF (Transferência Eletrônica de Fundos) integrado ao ERP, viabilizando a realização de transações por cartão (crédito/débito) de forma automática e segura durante o acerto financeiro. A configuração deve garantir que, quando habilitada, a operação utilize o fluxo TEF e seus retornos de transação; e, quando desabilitada, o sistema mantenha o recebimento no modo manual, sem tentativa de comunicação com o TEF.
Acesso:
ERP » Configurações » Cartão
Índice:
1.0 Pré-requisitos:
Para utilizar a integração TEF no ERP, é necessário:
- Ter o serviço/integração SiTef/TEF contratado e disponível para o ambiente do cliente.
- Ter permissão de acesso ao menu Configurações » Cartão.
- Possuir os dados de configuração fornecidos pela operadora/ambiente TEF (ex.: código do terminal, identificação da empresa e IP).
2.0 Configurações de Integração SITEF
A configuração do SITEF no ERP envolve a integração com o sistema de pagamento TEF, permitindo a realização de transações via cartão. Para que essa funcionalidade esteja disponível, os seguintes parâmetros devem ser configurados.
2.1 Seção “TEF”
Descrição:
Essa funcionalidade permite definir qual administradora de cartão será utilizada como padrão nas vendas realizadas por meio de TEF. Com essa configuração, o sistema passa a aplicar automaticamente a administradora selecionada sempre que uma venda for efetuada via TEF, evitando a necessidade de escolha manual a cada operação. Isso torna o processo de venda mais ágil, reduz a chance de erros no momento do pagamento e garante que as transações sejam registradas de forma consistente, de acordo com as regras e integrações configuradas para a administradora padrão. Para cadastrar uma nova administradora padrão no sistema, é necessário acessar o menu Pessoas » Pessoas e selecionar a opção Novo. O cadastro deve ser realizado como pessoa jurídica, utilizando um CNPJ válido. Durante o preenchimento das informações, é fundamental que, no card de Complemento principal, o campo Perfil tributário esteja configurado como instituição financeira. Essa configuração é indispensável para que o sistema reconheça corretamente o cadastro como uma administradora de cartão e permita sua utilização nas rotinas de vendas, especialmente nas operações realizadas via TEF. A partir disto, as novas transações realizadas com cartões no sistema serão cadastradas com a administradora padrão selecionada pelo administrador do sistema; se o cartão já estiver cadastrado, um novo cadastro não será incluído em “cartões”.
- Administradora padrão: Seleciona a administradora padrão para cartão por venda TEF.
2.2 Integração SiTef/TEF para ERP (Configurações » Cartão)
O que faz
Permite configurar e ligar/desligar a integração do SiTef/TEF no ERP (sem alterar a configuração do PDV).
Quando estiver ligada, o ERP realiza pagamentos com cartão pela integração. Quando estiver desligada, o ERP mantém o recebimento manual.
Campos
- Utiliza integração no ERP: ao marcar, libera os demais campos.
- Código Terminal: código de identificação do terminal.
- Empresa: código de identificação da empresa/estação. Identificador gerado atrás da Software Express. 
- SiTef IP: endereço IP da máquina usada para integração.
- Dica: “Integração específica para o ERP. Para configurar a integração do PDV acesse Cadastros » PDV » Caixas e Operadores”.
[conteúdo visual omitido — ver página/tarefa original]
---
2.3 Rotinas com cartão e opção de recebimento no Acerto Financeiro
O que faz
Quando a integração no ERP estiver ligada, as rotinas abaixo passam a permitir o recebimento pela integração SiTef/TEF no Acerto Financeiro.
Dentro do Acerto Financeiro, o usuário pode escolher se o recebimento será pela integração SiTef/TEF ou manual.
Onde será utilizado (janela: Acerto Financeiro)
- Lançamentos Financeiros
- Nota Fiscal
- Pedido de Venda
- Adiantamento
- Baixa de Duplicatas
Campos / opções no Acerto Financeiro
- Tipo de acerto:
- Manual: libera as funções tradicionais de preenchimento.
- SiTef/TEF: usa a integração SiTef/TEF do ERP.
- Parcelamento: exibido conforme a opção selecionada.
- Valor: pode ficar editável conforme a opção selecionada.
- Outros campos do acerto: podem aparecer ou não conforme a opção de recebimento escolhida.
[conteúdo visual omitido — ver página/tarefa original]
---
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2512
18/12/2025
Autor:  Eduardo Krause
2512
18/12/2025
Autor: João Ricardo dos Santos
