---
confluence_page_id: 4987930946
confluence_versao: 2
titulo: "Movimentações Fiscais » Manifestação de NF-e"
status: ativa
sincronizado_em: 2026-08-05T13:27:33
---

# Movimentações Fiscais » Manifestação de NF-e

Objetivo
A rotina de manifestação de NF-e tem como principais objetivos facilitar e permitir que a empresa declare formalmente sua ciência ou desconhecimento sobre a operação descrita no documento fiscal eletrônico e realize a consulta, importação e download dos XMLs de NF-e emitidas por terceiros contra o seu CNPJ.
Acesso
Processos » Movimentações Fiscais » Manifestação de NF-e
Índice
1.0 Pré-requisitos
Configuração » Documentos Fiscais » DF-e: Para o correto funcionamento da rotina de Manifestação de NF-e, é obrigatório que o certificado digital esteja previamente vinculado ao sistema. Nesta rotina, é necessário selecionar o certificado digital que será utilizado para a comunicação com a Sefaz.
Configuração » Documentos Fiscais » DF-e: Ainda nessa mesma rotina, a caixa de seleção 'Consultar notas' na aba NOTA FISCAL (NF-E) deve estar marcado para que o sistema realize a busca das notas fiscais automaticamente.
Após a emissão da nota fiscal, o sistema adota um intervalo mínimo de 1 hora e 30 minutos para realizar a consulta e retornar as informações de manifestação. Este prazo é necessário para evitar o chamado consumo indevido, que ocorre quando o sistema realiza consultas excessivas ou em intervalos muito curtos aos servidores da SEFAZ.
Consultas em excesso podem gerar bloqueios temporários da empresa nos serviços da SEFAZ, impossibilitando novas consultas ou transmissões até a regularização. Portanto, o tempo de espera implementado é uma medida de segurança e atende às normas de utilização dos serviços da SEFAZ.
2.0 Seção ‘'Filtros de Busca’'
Para realizar a manifestação de uma NF-e é necessário acessar a rotina, em seguida preencher os campos obrigatórios do filtro e clicar em “FILTRAR”:
[conteúdo visual omitido — ver página/tarefa original]
Data Emissão Inicial: Define a data de início para filtrar as notas fiscais eletrônicas que serão exibidas na tela de manifestação. Ao preencher a data de emissão inicial, somente as notas fiscais emitidas a partir dessa data serão consideradas para a manifestação.
Data Emissão Final: Define a data de termino para filtrar as notas fiscais eletrônicas que serão exibidas na tela de manifestação. Ao preencher a data de emissão inicial, somente as notas fiscais emitidas a partir dessa data serão consideradas para a manifestação.
Status dos Documentos: Refere-se a situação em que o documento fiscal se encontra. 
- Pendentes: São para documentos ainda não lançados no sistema.
- Lançados: São para os que já estão no sistema.
- Ambos: Serão exibidas tanto as informações pendentes quanto as que já foram lançadas.
Status das Movimentações: Refere-se ao status das manifestações que já foram realizadas.
- Confirmação da Operação: indica que a empresa reconhece e confirma a compra ou a prestação de serviço descrita na nota fiscal.
- Ciência da Emissão: informa que tomou conhecimento da nota, mas ainda não confirma se a operação foi realizada.
- Confirmação de Recebimento: declara que a mercadoria ou o serviço foi efetivamente recebido pela empresa.
- Desconhecimento da Operação: indica que não reconhece a nota fiscal, o que pode indicar emissão indevida ou fraudulenta.
- Operação Não Realizada: informa que, apesar de ter conhecimento da nota, a operação não foi concluída ou não aconteceu.
Visualizar Transferências: Notas Eletrônicas de outras filiais associadas. Essa opção permite ao usuário especificar se deseja ou não incluir as notas fiscais do tipo Transferência nas consultas ou importações de NF-e emitidas por outras filiais do mesmo grupo empresarial.
- Sim: Ao selecionar “Sim”, o sistema irá exibir apenas as notas fiscais de transferência, ou seja, aquelas emitidas entre filiais da própria empresa.
- Não: Ao selecionar “Não”, o sistema irá considerar somente as demais notas, excluindo as do tipo transferência. Serão exibidas notas como compras, devoluções, serviços prestados por terceiros, entre outras que não envolvem transferência entre filiais.
2.1 Seção ‘'Resultado da Busca’'
Após realizar a consulta de NF-e, será necessário selecionar a nota fiscal desejada por meio da caixa de seleção. Assim que uma nota for selecionada, o botão "Manifestar" será habilitado no canto superior da seção.
2.1.1 Funcionalidades dos Botões e Ícones:
- Manifestar: Executa o registro da manifestação, enviando a requisição diretamente à SEFAZ com o tipo de manifestação escolhido.
- Três Pontos (Opções): Ao clicar, são exibidas as opções de manifestação disponíveis para a nota fiscal selecionada.
- ⏷ Seta de Expansão: Exibe os detalhes da nota fiscal
- Chave da NF-e
- ID do Manifesto Eletrônico (MD-e)
- Razão Social do emitente
- CNPJ e Inscrição Estadual
- Tipo de Evento já registrado
- Impressora: Exibe a DANFE (Documento Auxiliar da Nota Fiscal Eletrônica) para visualização ou impressão.
- Nuvem: Faz o download do XML da nota fiscal selecionada.
- Folha “XML”: Inicia o processo de entrada da nota fiscal no sistema. Onde será direcionado para a rotina: Processos » Movimentações fiscais » Importação XML.
É possível realizar manifestações em lote: selecione múltiplas notas fiscais através das caixas de seleção, escolher o tipo de manifestação desejado e, em seguida, clicar em "Manifestar". Isso otimiza o processo, especialmente para empresas que recebem um grande volume de documentos diariamente.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2304
30/05/2023
Autor: Ana Lucia
2506
13/06/2025
Autor: Wyllian Rodrigues
