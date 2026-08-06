---
confluence_page_id: 4987931837
confluence_versao: 2
titulo: "Movimentações Fiscais » Controle e Inutilização DF-e"
status: ativa
sincronizado_em: 2026-08-05T13:27:34
---

# Movimentações Fiscais » Controle e Inutilização DF-e

Objetivo
A inutilização de NF-e (Nota Fiscal eletrônica), tem como objetivo registrar junto à SEFAZ (Secretaria da Fazenda) que determinados números de documentos não serão utilizados. Isso é necessário para manter a sequência numérica obrigatória dos documentos fiscais, conforme exigido pela legislação tributária.
Acesso
Processos » Movimentações Fiscais » Controle e Inutilização DF-e
Índice
1.0 Pré-requisitos
Para utilizar a rotina de Inutilização Documentos, é imprescindível que o certificado digital esteja devidamente vinculado no sistema. Esse vínculo pode ser realizado acessando o menu: Configuração » Documentos Fiscais » DF-e.
Configurações » Documentos Fiscais » Modelo/Série: Nessa rotina, deve ser cadastrado o modelo e série de documento fiscal que será emitido pelo sistema.
2.0 Sessão 'Inutilização DF-e'
Importante: essa rotina permite inutilizar apenas os documentos que não foram emitidos e autorizados e que foram previamente cadastrados na rotina de Notas Fiscais ou no PDV.
- Modelo de Documento: selecione se deseja aplicar o filtro para Nota Fiscal Eletrônica (NF-e) ou Nota Fiscal de Consumidor Eletrônica (NFC-e).
- Número Inicial: Informar o número inicial da faixa de numeração que será inutilizada. Esse número representa o primeiro documento fiscal da sequência que não foi emitido e precisa ser desconsiderado.
- Número Final: Informar o número final da faixa de numeração a ser inutilizada. Deve ser maior ou igual ao número inicial, correspondendo ao último número da sequência que será declarada como não utilizada.
- Série: Campo obrigatório onde deve ser informada a série correspondente à faixa de numeração a ser inutilizada. Esse campo exibirá somente as séries que foram previamente cadastradas na rotina Configurações » Documentos Fiscais » Modelo/Série.
- Ano: Por padrão, o sistema traz o ano corrente. Esse dado é utilizado pela SEFAZ para registrar corretamente a inutilização.
- Justificativa: Campo obrigatório para inserção do motivo pelo qual a sequência de documentos não foi utilizada. A justificativa deve ser clara e objetiva, explicando o motivo da inutilização conforme exigência da legislação fiscal. Deve conter no mínimo 15 caracteres para salvar.
Após o preenchimento de todos os campos obrigatórios, o sistema habilitará o botão 'Inutilizar Documento', permitindo o envio da solicitação de inutilização e o registro do evento junto à SEFAZ.
[conteúdo visual omitido — ver página/tarefa original]
Após acionar o botão 'Inutilizar Documento', a solicitação de inutilização é enviada para a SEFAZ, que retornará com a informação se a inutilização foi aprovada ou rejeitada.
Quando aprovada, o sistema retorna o protocolo de autorização juntamente com o status “102 - Inutilização de número homologado”.
[conteúdo visual omitido — ver página/tarefa original]
Caso o número informado já tenha sido utilizado ou inutilizado anteriormente, o sistema exibirá uma mensagem de erro com o retorno da SEFAZ, informando que não foi possível homologar a inutilização da faixa, juntamente com o motivo da rejeição.
[conteúdo visual omitido — ver página/tarefa original]
E logo abaixo serão exibidos todos os documentos que já foram inutilizados:
[conteúdo visual omitido — ver página/tarefa original]
3.0 Sessão 'Documentos Inutilizados'
Nessa sessão, serão exibidos todos os documentos que foram inutilizados com sucesso.
Serão exibidas informações como ‘Modelo de Documento’, ‘Data do Evento’ e ‘Protocolo de Autorização’. O grid permite a ordenação dos registros em ordem crescente ou decrescente por qualquer uma das colunas apresentadas.
Ao selecionar um documento, o botão 'Exportar XML' será habilitado podendo baixar e salvar em computador local o XML de transmissão do evento.
[conteúdo visual omitido — ver página/tarefa original]
No botão 'Filtro', é possível fazer uma seleção dos documentos inutilizados, selecionando um período específico e/ou por modelo de documento fiscal. Quando clicar em Filtrar, somente os documentos que correspondem ao parâmetro serão exibidos.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar no menu 'Três pontos', é possível gerar um arquivo no formato CSV ou PDF dos documentos selecionados previamente. Essa função existe para facilitar o controle dos documentos inutilizados:
[conteúdo visual omitido — ver página/tarefa original]
Após a inutilização de um documento fiscal que tenha sido rejeitado ou ficado com status de 'não gerado' o sistema atualizará automaticamente o status na rotina de notas fiscais:
[conteúdo visual omitido — ver página/tarefa original]
4.0 Inutilizando documentos por dentro da rotina de emissão de NF-e
Em casos em que uma NF-e ou NFC-e apresente o status "Rejeitado" ou "Não Gerado" na listagem de notas fiscais, o sistema permite realizar a inutilização desses documentos diretamente pela própria interface da nota fiscal.
Para acessar a funcionalidade, abra a nota fiscal desejada e, no menu de ações (ícone de três pontos), selecione a opção "Inutilizar Documento". Ao selecionar essa opção, será exibida uma janela modal solicitando a justificativa para a inutilização. Após preencher o campo de justificativa, clique em "Salvar" para que o evento seja transmitido à Sefaz e a inutilização seja registrada conforme os critérios estabelecidos pelo fisco.
Importante: a funcionalidade segue as validações legais aplicáveis, permitindo a inutilização apenas para documentos que ainda não foram autorizados, ou seja, que estejam com status "Rejeitado" ou "Não Gerado".
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após a inutilização do documento fiscal, é possível consultar as informações do evento por meio do menu de ações da nota fiscal. Para isso, acesse o documento e, no ícone de três pontos, selecione a opção "Protocolo". Será exibida uma janela contendo os dados relacionados ao documento, incluindo o Status, o Protocolo de Autorização, a Data e Hora da autorização e a Justificativa da Inutilização registrada no momento do envio do evento.
[conteúdo visual omitido — ver página/tarefa original]
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2507
22/07/2025
Autor: Raquel Trombeta
