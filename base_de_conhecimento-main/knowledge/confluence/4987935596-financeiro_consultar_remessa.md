---
confluence_page_id: 4987935596
confluence_versao: 2
titulo: "Financeiro » Consultar Remessa"
status: ativa
sincronizado_em: 2026-08-05T13:27:45
---

# Financeiro » Consultar Remessa

Objetivo
A rotina de Consultar Remessa tem como objetivo permitir que o usuário visualize e acompanhe a relação de boletos que foram emitidos e enviados às instituições financeiras por meio de arquivos de remessa. Essa funcionalidade garante rastreabilidade e controle sobre os títulos registrados, alterados ou baixados via remessa, assegurando a integridade da comunicação entre a empresa, o pagador e o banco durante o processo de cobrança.
Acesso
Financeiro » Consultar Remessa
Índice
1.0 Pré-requisito
Para utilizar esta rotina e necessário ter pelo menos uma remessa bancaria transmitida com arquivo .REM gerado.
2.0 Consultar Remessa
Para acessar informações sobre as remessas transmitidas, acesso o menu “Consultar Remessa”.
Essa tela permite ao usuário consultar, auditar e controlar os arquivos de remessa enviados ao banco, garantindo que nenhuma cobrança foi esquecida e facilitando o reenvio, se necessário. Além disso, serve como comprovação dos registros de boletos transmitidos.
[conteúdo visual omitido — ver página/tarefa original]
- Código: Identificador numérico sequencial atribuído automaticamente a cada arquivo de remessa gerado.
- Nome do Arquivo: Nome do arquivo .rem conforme padrão bancário, gerado pelo sistema para envio à instituição financeira.
- Gerado em: Data em que o arquivo foi processado e finalizado no sistema.
- Hora: Horário exato em que a remessa foi gerada.
- Valor da Remessa: Soma dos valores dos boletos contidos na remessa. Representa o montante financeiro a ser registrado no banco.
- Quantidade Duplicatas: Número total de boletos (duplicatas) incluídos no arquivo de remessa.
2.1 Remessa Bancária
Ao clicar sobre uma das remessas listadas na tela "Consultar Remessa", o sistema abre esta nova tela detalhada automaticamente.
Essa interface tem o objetivo de apresentar todas as informações detalhadas dos boletos que compõem o arquivo de remessa selecionado, permitindo que o usuário visualize dados como: duplicatas incluídas, valores, situação de pagamento, tipo de ocorrência enviada ao banco, e mais.
Além disso, essa tela oferece a opção de fazer o download do arquivo .rem, facilitando o reenvio ou conferência do conteúdo transmitido.
[conteúdo visual omitido — ver página/tarefa original]
2.1.1 Cabeçalho da Remessa Bancária
Essa seção identifica a remessa que está sendo consultada.
- Portador: Indica o convênio bancário ou carteira de cobrança usada para geração da remessa.
- Data Remessa: Data em que o arquivo de remessa foi gerado.
- Nome do Arquivo Gerado: Nome do arquivo .rem criado para envio ao banco. Pode ser baixado clicando no botão “Download”.
2.1.2 Tabela de Boletos
Lista todos os boletos contidos na remessa selecionada, com as seguintes colunas:
- Estabelecimento – Unidade ou filial que gerou o boleto. 
- Pessoa – Nome do cliente devedor.
- Duplicata – Número da duplicata associada ao boleto.
- Valor – Valor nominal do boleto.
- Emissão – Data de emissão do boleto.
- Vencimento – Data de vencimento do boleto.
- Quitado – Indica se o boleto já foi pago (Sim ou Não).
- Tipo de Ocorrência – Tipo de instrução enviada ao banco (ex: Registro de Boleto, Baixa, Alteração).
- Nosso Número – Identificador único do boleto no banco.
- Juros – Valor de juros aplicados até a data da geração da remessa.
- Valor Multa – Valor de multa aplicada, se houver.
- Histórico – Observações ou detalhes sobre o título, geralmente vinculados a notas fiscais ou negociações.
- Campo coluna pode ser selecionado quantas colunas serão exibidas no cabeçalho da tabela de boletos
Para ter acesso às duplicatas que compõe o arquivo, clique sobre o número da duplicata.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2308
15/08/2023
Autor: Eduarda
2507
18/07/2025
Autor: Heloize
