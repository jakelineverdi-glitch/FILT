---
confluence_page_id: 4987935511
confluence_versao: 2
titulo: "Financeiro » Retorno Bancário"
status: ativa
sincronizado_em: 2026-08-05T13:27:44
---

# Financeiro » Retorno Bancário

Objetivo
Esta rotina tem como objetivo importar arquivos de retorno bancário enviados pelas instituições financeiras, contendo informações sobre o processamento dos boletos registrados, como liquidações, baixas, rejeições e outras ocorrências. Ao realizar essa importação, o sistema atualiza automaticamente os títulos, facilitando o controle dos recebimentos e a conciliação bancária, sem necessidade de lançamentos manuais.
Acesso
Financeiro » Retorno Bancário
Índice
1.0 Pré-requisitos
Para utilizar a rotina Retorno Bancário, é necessário:
- Configuração prévia de boletos no cadastro de conta bancária (Cadastros » Financeiro » Conta Bancária/ Caixa)
- Registros de boletos emitidos no sistema
- Gerar o arquivo de Remessa bancária (Processos » Financeiro » Remessa Bancária), para casos de retorno por arquivo
- Enviar o arquivo à instituição financeira, para casos de retorno por arquivo
- Receber o arquivo de retorno da instituição financeira, para casos de retorno por arquivo
2.0 Retorno da Cobrança Bancária
A rotina de Retorno Bancário oferece duas formas para conciliar os boletos: por meio de um arquivo ou de forma automática. O processo por arquivo é feito com a importação de um arquivo de retorno enviado pelo banco, enquanto o retorno automático realiza a conciliação através de uma integração direta com a instituição financeira.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Retorno Automático
Para realizar o processo de forma automática será necessário preencher os seguintes campos:
- Selecione a Conta Bancária: Este campo é onde você escolhe a conta bancária específica que deseja utilizar para realizar as ações ou transações relacionadas. Ao selecionar uma conta bancária, você direciona as ações e transações subsequentes para essa conta específica, garantindo que os registros financeiros sejam precisos e que as transações sejam realizadas na conta correta.
- Vencimento Até o Dia: Este campo é utilizado para definir um limite de data até a qual você deseja filtrar ou selecionar informações.
Após o preenchimento, clique no botão “Consultar”.
[conteúdo visual omitido — ver página/tarefa original]
Caso haja registros é exibido uma segunda seção, denominada “Boletos”, com os registros de boletos retornados para conferência e finalização do processo.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Retorno por Aquivo
Para realizar o processo por arquivo, será necessário importar um arquivo de retorno bancário que foi previamente enviado pelo banco. O retorno por arquivo é um método comum para conciliar as transações financeiras da empresa com as efetivamente processadas pelo banco. 
Para realizar o retorno por arquivo, clique no botão “Por arquivo”, selecione o arquivo salvo no computador e arraste-o para o quadrante exibido na tela, ou clique sobre o quadrante e selecione o arquivo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após o processamento do arquivo, é exibida a conta bancária e a situação dos boletos informados no retorno.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2308
21/08/2023
Autor: Ana Lucia
2509
23/09/2025
Revisor: Edlaine Jovita
