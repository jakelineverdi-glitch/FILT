---
confluence_page_id: 5615910915
confluence_versao: 5
titulo: "Arquivos digitais >> Sped Reinf"
status: ativa
sincronizado_em: 2026-08-06T14:06:43
---

# Arquivos digitais >> Sped Reinf

 ERP » Processos » Arquivos Digitais » Sped Reinf 
Acesso:
ERP » Processos » Arquivos Digitais » Sped Reinf  
Índice:
1.0 — Evento R-2050 · Comercialização da Produção por Produtor Rural PJ/Agroindústria
  1.1 Objetivo
  1.2 Pré-requisitos
  1.3 Funcionamento da Geração do R-2050
      1.3.1 - Abrir período
      1.3.2 - Gerar seção 'R-2050 Comercialização da Produção por Produtor Rural PJ/Agroindústria'
      1.3.3 - Buscar informações para o XML
      1.3.4 - Atualizar registro com as legendas
2.0 — Evento R-2060 · Contribuição Previdenciária sobre a Receita Bruta (CPRB)
  2.1 Objetivo
  2.2 Pré-requisitos
 2.3 Implementação da geração do evento R-2060 na apuração da EFD-Reinf
      2.3.1 - Cadastro de Atividades Econômicas Sujeitas à CPRB
      2.3.2 - Configuração do Código da Atividade para CPRB
      2.3.3 - Geração do card R-2060 Contribuição Previdenciária sobre a Receita Bruta (CPRB)
    2.3.4 - Atualização do registro com legendas de status
     2.3.5 - Busca de informações para o XML do R-2060
3.0 — Evento R-4020 — Pagamentos/Créditos a Pessoa Jurídica
 3.1 Objetivo do R-4020
3.2 Pré-Requisitos
3.3 Apuração e estrutura do Evento R-4020
      3.3.1 - Indicativo de período aberto
      3.3.2 - Estrutura do card R-4020 e controles da tela
      3.3.3 - Regras de apuração por origem dos documentos
      3.3.4 - Apresentação dos registros no card
      3.3.5 - Atualização do registro com legendas de status
      3.3.6 -  Preenchimento do XML do R-4020
4.0 — Versão do sistema documentado
1.0 — Evento R-2050 — Comercialização da Produção por Produtor Rural PJ/Agroindústria
1.1 Objetivo do R-2050
Esta rotina tem como finalidade permitir que o contador de empresas de produção rural ou agroindústria declare mensalmente a receita bruta das comercializações de produção rural e as contribuições previdenciárias retidas, com base nas Notas Fiscais do Produtor lançadas no sistema. A geração automatizada do evento R-2050 na apuração da EFD-Reinf facilita o cumprimento da obrigação acessória junto à Receita Federal, garantindo maior agilidade e confiabilidade no processo de envio dessas informações fiscais.
1.2 Pré-requisitos — R-2050
Para utilizar esta rotina, é necessário que o módulo fiscal do sistema esteja habilitado e que o usuário possua permissão para acessar o menu de SPED Reinf e realizar operações de geração e envio de eventos. A empresa deve estar configurada em Configurações >> Fiscal >> Sped Reinf, como Produtor Rural PJ ou Agroindústria. Além disso, deve haver lançamentos de comercialização de produção rural no período selecionado para que registros sejam gerados. A configuração do campo “Classificação Tributária” na tela de configuração do SPED Reinf deve estar definida como 06 ou 07 para que o evento R-2050 fique disponível para seleção; caso contrário, o evento ficará desabilitado. A habilitação e configuração são de responsabilidade do administrador do sistema ou do responsável pela área fiscal.
1.3  Funcionamento da geração do evento R-2050
Esta seção detalha as etapas envolvidas na geração do evento R-2050 na apuração da EFD-Reinf, desde a abertura do período até o envio e atualização dos registros com os status de transmissão. O processo contempla a seleção do evento na tela de geração, a exibição do card específico com os dados das Notas Fiscais de saída do produtor rural, a montagem do XML conforme o schema definido, e o acompanhamento do status do envio.
[conteúdo visual omitido — ver página/tarefa original]
1.3.1 - Abrir período
Ao clicar em "Gerar" na tela de seleção de eventos, o sistema navega para a tela de Eventos, onde exibe no topo um banner informativo com o texto "Período aberto mm/aaaa" e o botão "Fechar Período" posicionado à direita. Nesta fase, não é necessário enviar nenhum evento à Receita Federal.
- Mensagem de status: exibida no topo da tela de Eventos após a geração, informando o período que está aberto.
- Botão Fechar Período: disponível junto ao banner para que o usuário encerre o período quando necessário.
- Disponibilidade do evento: o R-2050 estará disponível para seleção somente se o campo "Classificação Tributária" na configuração do SPED Reinf estiver definido como 06 ou 07; caso contrário, o evento ficará desabilitado na tela de "Gerar eventos".
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
1.3.2 - Gerar seção 'R-2050 Comercialização da Produção por Produtor Rural PJ/Agroindústria'
Nesta etapa, o sistema cria a seção específica para o evento R-2050 na apuração da EFD-Reinf, exibindo os dados das Notas Fiscais de saída do produtor rural com valores de FUNRURAL destacados.
- Nesta etapa, o sistema cria o card do evento R-2050 na tela de Eventos do SPED Reinf. O card organiza visualmente as notas fiscais agrupadas por Indicador de Comercialização — cada linha representa um indicador e exibe os totais das notas daquele grupo. Apesar do agrupamento visual em múltiplas linhas, o R-2050 é gerado e transmitido como um único evento XML por estabelecimento por período, consolidando todos os indicadores presentes. Não é permitido o envio de mais de um evento R-2050 para o mesmo estabelecimento no mesmo período de apuração.
- Exibição do card: será exibido somente quando o evento R-2050 for selecionado e o usuário clicar em “Gerar”.
- Origem dos dados: Notas Fiscais de Saída do Produtor lançadas em ERP » Processos » Movimentações Fiscais » Nota Fiscal no período, considerando apenas as notas com valores de FUNRURAL destacados na aba “FUNRURAL (Rat + CP + SENAR)”.
- Agrupamento visual: o card exibe uma linha por Indicador de Comercialização identificado no período, cada uma totalizando as notas fiscais daquele indicador. O indicador é determinado pelo campo “Indicativo da aquisição” vinculado ao cadastro da pessoa do documento. Podem aparecer simultaneamente múltiplos indicadores (ex.: 0, 1, 7) caso haja notas enquadradas em categorias distintas.
- Envio único: embora o card exiba o agrupamento por indicador, o XML gerado ao clicar em Enviar consolida todos os indicadores do estabelecimento em um único evento R-2050. Cada linha possui uma caixa de seleção, mas o evento transmitido abrange o conjunto completo de indicadores apurados no período.
- Botão Enviar: habilitado somente após seleção de ao menos um registro. Ao clicar, monta e transmite o XML com o certificado digital da empresa, gerando um único evento com todos os indicadores de comercialização do período.
- Botão Excluir: permite excluir o registro selecionado.
- Botão Atualizar: sempre habilitado; recarrega as informações sem necessidade de gerar novamente.
- Botão Download: sempre habilitado; baixa o XML do(s) registro(s) selecionado(s).
- Recibo de entrega: após a transmissão bem-sucedida, o número do recibo e a data/hora são exibidos na parte inferior do card no formato “Recibo de entrega: [número] – [data hora]”.
[conteúdo visual omitido — ver página/tarefa original]
 Notas emitidas após o envio — retificação: quando uma nota fiscal é emitida após a transmissão do evento R-2050, ela aparece na listagem expandida do card destacada em cor âmbar. Essa nota não foi incluída na transmissão original e não compõe os totais exibidos no card. Um tooltip informa: “Nota emitida após o envio do evento: não foi declarada e não compõe os totais. Envie uma retificação para incluí-la.” Para incorporá-la à declaração, basta selecionar o registro e clicar em Enviar novamente; o sistema gera automaticamente o XML com o indicador de retificação (indRetif = 2), substituindo o evento original junto à Receita Federal.
[conteúdo visual omitido — ver página/tarefa original]
- Campos exibidos quando retraído (linha por Indicador de Comercialização):
Campo
Origem e regra de preenchimento
Indicador de Comercialização
CP, RAT e SENAR preenchidos + pessoa CPF/CNPJ → “1”; Apenas SENAR + pessoa não-PAA → “7”; CP/RAT/SENAR ou só SENAR + indicativo PAA (2 ou 5) → “8”; CP/RAT/SENAR + CFOP exportação (7xxx) → “9”; demais casos → “0”.
Receita Bruta Total
Somatório do campo ‘Total Bruto’ de todas as notas de saída com FUNRURAL daquele indicador no período.
Valor Total CP
Somatório dos valores de CP de todas as notas do indicador no período.
Valor Total RAT
Somatório dos valores de RAT de todas as notas do indicador no período.
Valor Total SENAR
Somatório dos valores de SENAR de todas as notas do indicador no período.
[conteúdo visual omitido — ver página/tarefa original]
- Campos exibidos quando expandido (uma linha por Nota Fiscal):
Campo
Origem
Nota Fiscal
Campo ‘Número’ da nota de saída com retenção de FUNRURAL.
Data Emissão
Campo ‘Data Emissão’ da nota de saída.
Valor Bruto
Campo ‘Total Bruto’ da nota, considerando apenas os itens com FUNRURAL destacado.
Valor CP
Valor do campo “Valor CP” na aba “FUNRURAL (RAT + SENAR + CP)” da nota fiscal de saída.
Valor RAT
Valor do campo “Valor RAT” na aba “FUNRURAL (RAT + SENAR + CP)” da nota fiscal de saída.
Valor SENAR
Valor do campo “Valor SENAR” na aba “FUNRURAL (RAT + SENAR + CP)” da nota fiscal de saída.
[conteúdo visual omitido — ver página/tarefa original]
1.3.3 - Buscar informações para o XML
Nesta etapa, o sistema realiza a coleta das informações necessárias para o preenchimento do XML do evento R-2050, seguindo o schema evtInfoProdRural.
- Mapeamento: Os dados são obtidos conforme o mapeamento definido na planilha do evento R-2050, garantindo que os campos do XML correspondam exatamente às informações exibidas na tela.
- Campos opcionais: Campos sem valor devem ser omitidos do XML para evitar envio de dados desnecessários.
- Validação: Os valores apresentados ao usuário correspondem fielmente ao conteúdo do XML gerado.
[conteúdo visual omitido — ver página/tarefa original]
1.3.4 - Atualizar registro com as legendas
Após o envio do evento, o sistema atualiza o status do registro conforme o retorno da Receita Federal, armazenando informações relevantes para acompanhamento.
- Armazenamento de dados: Após o envio, são armazenados e exibidos a data/hora de transmissão e o número do recibo.
- Salvamento do XML: O XML enviado é salvo para consulta futura.
- Tratamento de rejeições: Em caso de eventos rejeitados, o motivo do erro é exibido no registro para que o usuário possa tomar as providências necessárias.
- Reenvio: Caso haja necessidade de reenvio no mesmo período e estabelecimento, o sistema envia o evento como retificação, preenchendo o campo indRetif = 2 e utilizando o número do recibo anterior no campo nrRecibo.
- Status dos registros:
Status
Quando ocorre?
Cor
Pendente de envio
Registro gerado e ainda não transmitido.
Roxo
Em andamento
Registro em transmissão ou aguardando processamento.
Azul
Rejeitado
Registro não aceito devido a inconsistências.
Amarelo
Excluído
Registro excluído pelo usuário.
Vermelho
Enviado com sucesso
Registro processado e entregue com sucesso.
Verde
[conteúdo visual omitido — ver página/tarefa original]
---
2.0 — Evento R-2060 — Contribuição Previdenciária sobre a Receita Bruta (CPRB)
2.1 Objetivo do R-2060
Esta rotina tem como finalidade implementar a geração do evento R-2060 para a apuração da Contribuição Previdenciária sobre a Receita Bruta (CPRB) na EFD-Reinf, permitindo que o contador declare a CPRB apurada no período diretamente pelo sistema. A rotina agiliza o cumprimento da obrigação acessória, garantindo a correta transmissão do evento R-2060 à Receita Federal. Além disso, integra o cadastro das atividades econômicas sujeitas à CPRB, configurações específicas para o cálculo e geração do evento, e o acompanhamento do status de transmissão.
2.2 Pré-requisitos — R-2060
Para utilizar esta rotina, é necessário que o módulo de SPED Reinf esteja habilitado no sistema, com permissões adequadas para acesso às configurações fiscais e geração de eventos digitais. O cadastro das atividades econômicas sujeitas à CPRB deve estar previamente implementado e atualizado na Tabela 09 da EFD-Reinf (Menu: Atualização Automática >> SPED Reinf). A empresa deve estar enquadrada no regime de desoneração da folha de pagamento (Lei 12.546/2011), com o campo “Indicador de Desoneração da Folha pela CPRB” configurado como ‘S’ e o “Código da Atividade para CPRB” preenchido na tela de configuração do SPED Reinf. O certificado digital A1 ou A3 deve estar configurado no sistema.
2.3  Implementação da geração do evento R-2060 na apuração da EFD-Reinf
Esta seção detalha as etapas para a implementação da geração do evento R-2060, incluindo o cadastro das atividades econômicas sujeitas à CPRB, a configuração do código da atividade para cálculo, a geração do card para apuração e transmissão do evento, a atualização dos status de transmissão e o preenchimento correto do XML conforme o leiaute da EFD-Reinf.
2.3.1 - Cadastro de Atividades Econômicas Sujeitas à CPRB
Nesta subseção é implementada a tabela de atividades econômicas (CNAEs) sujeitas à CPRB, conforme a Tabela 09 da EFD-Reinf, disponível na aba “SPED Reinf” das “Atualizações Automáticas” (Menu: Atualização Automática >> SPED Reinf).
- Tabela FSPEDPCATIVPREV (Mestre): armazena o código da atividade (CODATIV) e sua descrição (DESCRICAO). Somente leitura — inclusão, alteração e exclusão não são permitidas.
- Código da Atividade (CODATIV): CNAE de 7 dígitos numéricos, chave primária e único.
- Descrição (DESCRICAO): texto livre, máximo 200 caracteres, obrigatório.
- Tabela FSPEDPCATIVPREVDET (Detalhe): contém NCM, vigências e alíquotas para cada CNAE.
- Campos do detalhe: NCM, Data Inicial (DATAINI), Data Final (DATAFIN), Alíquota, Código de Receita (CODREC). Todos somente leitura.
- Regras de vigência: para um mesmo NCM podem existir várias linhas, sendo que a última pode ter Data Final em branco (vigência aberta); todas as demais devem ter Data Final preenchida.
Esta tabela é pré-requisito para os demais processos relacionados à CPRB.
[conteúdo visual omitido — ver página/tarefa original]
2.3.2 - Configuração do Código da Atividade para CPRB
Nesta etapa é implementado um novo campo na tela Configurações > Fiscal > SPED Reinf para identificar a atividade econômica utilizada para apuração da CPRB.
- Campo “Código da Atividade para CPRB”: lista suspensa com filtro exibindo os CNAEs da tabela FSPEDPCATIVPREV no formato código + descrição. Inserido após o campo “Indicador de Desoneração da Folha pela CPRB”.
- Regra de habilitação:
– Habilitado somente quando o “Indicador de Desoneração da Folha pela CPRB” = ‘S’.
– Desabilitado e limpo automaticamente quando o indicador = ‘N’.
- Obrigatoriedade: campo obrigatório quando habilitado. Ao salvar com indicador ‘S’ e campo vazio, o sistema bloqueia e exibe: “O Código da Atividade para CPRB é obrigatório para empresas enquadradas na desoneração da Folha pela CPRB”.
- Dependência: requer o cadastro da Tabela 09 (seção 2.1).
[conteúdo visual omitido — ver página/tarefa original]
2.3.3 - Geração do card R-2060 Contribuição Previdenciária sobre a Receita Bruta (CPRB)
Esta subseção detalha a criação do card para apuração e transmissão do evento R-2060 na tela de apuração do SPED Reinf.
- Disponibilidade: opção R-2060 habilitada somente se o “Indicador de Desoneração da Folha pela CPRB” = ‘S’.
- Geração do card: ao selecionar R-2060 em “Selecionar os eventos” e clicar em “Gerar”, o sistema apresenta um card com os estabelecimentos que possuem apuração de CPRB no período.
- Registros: cada estabelecimento gera um único registro no card, independentemente do número de notas fiscais (evento por estabelecimento por competência).
- Botão Enviar: habilitado somente após seleção de ao menos um registro; monta o XML e transmite com o certificado digital.
- Botão Atualizar: sempre habilitado; atualiza as informações sem necessidade de gerar novamente.
- Transmissão: um registro por vez.
- XML: salvo após transmissão, disponível para download no grid.
- Interatividade: o card e registros podem ser retraídos e expandidos.
Campos exibidos quando retraído:
Campo
Descrição
Estabelecimento
CNPJ e razão social do estabelecimento.
Código da Atividade Econômica
CNAE conforme configuração do campo “Código da Atividade para CPRB” no SPED Reinf do estabelecimento.
Receita Bruta Total
Somatório da receita bruta de todas as notas de saída e prestações de serviço do estabelecimento no período.
Exclusões da Receita Bruta
Somatório dos valores a excluir da base (exportações, cancelamentos, IPI, ICMS-ST etc.).
Base de Cálculo da CPRB
Receita Bruta menos as Exclusões.
Valor da Contribuição
Base de Cálculo × Alíquota vigente da Tabela 09 para a competência. Exemplo: R$ 1.000.000,00 × 4,5% = R$ 45.000,00.
[conteúdo visual omitido — ver página/tarefa original]
- Campos exibidos quando expandido — Ajustes:
Cada linha de atividade, quando expandida, exibe a lista de ajustes calculados automaticamente para o período:
Campo
Descrição
Valores possíveis
Tipo de Ajuste
Indica redução ou acréscimo da CPRB
Fixo: 0 — Redução
Código do Ajuste
Classificação legal do ajuste
4 (Exportações), 5 (Frete internacional), 7 (IPI), 8 (ICMS-ST), 11 (Devoluções)
Valor do Ajuste
Valor monetário calculado conforme tipo identificado no período
Somatório conforme regras de cada tipo
Descrição
Texto fixo por tipo
“Ajuste de exportações”, “Ajuste de frete”, “Ajuste de IPI”, “Ajuste ICMS-ST”, “Ajuste de devoluções”
Período de Referência
Mês/ano da competência
Formato AAAA-MM
Os ajustes são opcionais. Se não houver, o sub-bloco não é exibido nem enviado no XML. Não é permitido cadastro, edição ou exclusão manual de ajustes antes do envio.
[conteúdo visual omitido — ver página/tarefa original]
2.3.4 - Atualização do registro com legendas de status
Esta subseção trata da atualização automática do status dos registros conforme o retorno da Receita Federal após a transmissão.
- Após envio: data e hora de transmissão e número do recibo (nrRec) armazenados e exibidos no grid.
- XML: salvo e disponível para download.
- Rejeição: código e descrição do motivo exibidos no registro.
- Retificação automática: caso exista recibo anterior para o mesmo estabelecimento e competência, o sistema gera exclusão do evento anterior (R-9000) e reenvia como retificação (indRetif = 2) automaticamente, sem ação manual do usuário.
- Status dos registros:
Status
Quando ocorre?
Cor
Pendente de envio
Registro gerado, não transmitido.
Roxo
Em andamento
Em transmissão ou aguardando processamento.
Azul
Rejeitado
Não aceito por inconsistência.
Amarelo
Excluído
Registro excluído via R-9000.
Vermelho
Enviado com sucesso
Processado e aceito com sucesso.
Verde
[conteúdo visual omitido — ver página/tarefa original]
2.3.5 - Busca de informações para o XML do R-2060
Esta subseção define as regras para o preenchimento do XML do evento R-2060, conforme o leiaute da EFD-Reinf versão 2.01.02 (schema evtInfoCPRB).
- Campos opcionais: omitidos no XML quando sem valor — nenhum campo enviado vazio ou zerado.
- Correspondência: valores em tela devem corresponder exatamente ao conteúdo do XML.
- Formato perApur: yyyy-MM (apenas mês/ano).
- Formato dtAjuste: yyyy-MM.
- Mapeamento completo: conforme planilha técnica R-2060.xlsx (disponível como referência na tarefa NID-1075).
- Dependências: requer seções 2.1 e 2.2 implementadas.
---
3.0 — Evento R-4020 — Pagamentos/Créditos a Pessoa Jurídica
3.1 Objetivo do R-4020
Esta rotina tem como finalidade permitir que o contador declare mensalmente, por meio do sistema, os pagamentos e créditos realizados a pessoas jurídicas com retenção de impostos federais (IRRF, CSLL, PIS e COFINS), cumprindo a obrigação acessória do Sped Reinf. A geração automatizada do evento R-4020 na apuração da EFD-Reinf consolida três origens de documentos — notas fiscais de entrada, baixas de duplicatas a pagar e lançamentos financeiros — agrupando os registros por Pessoa e Natureza de Rendimento, calculando as retenções conforme o fato gerador de cada tributo e transmitindo o XML com o certificado digital da empresa.
3.2 Pré-requisitos — R-4020
Para utilizar esta rotina, é necessário que o módulo de Sped Reinf esteja habilitado no sistema e que o usuário possua permissão para acessar a funcionalidade de geração e transmissão de eventos fiscais. Além disso:
- Os cadastros de pessoas jurídicas devem estar atualizados com CNPJ válido (14 dígitos).
- O campo Natureza de Rendimento Sped Reinf deve estar configurado nos itens dos documentos fiscais (notas fiscais de entrada) e nas Naturezas de Operação dos lançamentos financeiros que devem compor a apuração.
[conteúdo visual omitido — ver página/tarefa original]
- Para retenção de IRRF via nota fiscal, os itens devem ter valor informado na aba Retenções do documento.
[conteúdo visual omitido — ver página/tarefa original]
- Para retenção de CSLL, PIS e COFINS via nota fiscal, é necessário que existam baixas de duplicatas a pagar ou acertos financeiros vinculados à nota no período.
- Para lançamentos financeiros, a Natureza de Operação deve ter o campo Fato Gerador configurado como Pagamento ou Reconhecimento.
- O certificado digital A1 ou A3 deve estar configurado no sistema para transmissão.
A habilitação e configuração são de responsabilidade do administrador do sistema ou do responsável pela área fiscal.
3.3  Apuração e estrutura do Evento R-4020
Esta seção detalha a implementação da apuração do evento R-4020, incluindo o indicativo de período aberto, a estrutura do card na tela de Eventos, a lógica de apuração por origem dos documentos e as regras de agrupamento e cálculo proporcional das retenções.
[conteúdo visual omitido — ver página/tarefa original]
3.3.1 - Indicativo de período aberto
Ao informar a Data Inicial, selecionar o evento R-4020: Pagamentos / Créditos a Pessoa Jurídica e clicar em Gerar, o sistema redireciona para a tela de Eventos, exibindo no topo o indicativo de período e os controles de gestão do período.
- Indicativo “Período aberto Mês/Ano”: banner exibido no topo da tela de Eventos informando que o período está aberto, conforme o padrão já utilizado pelos eventos R-2010, R-2020, R-2050 e R-2060.
- Botão “Fechar Período”: habilitado junto ao banner para que o usuário encerre o período quando necessário.
- Comportamento: nesta fase, não é obrigatório enviar nenhum evento à Receita Federal antes de fechar o período.
3.3.2 - Estrutura do card R-4020 e controles da tela
Ao clicar em Gerar, o sistema apresenta o card “R-4020 Pagamentos/créditos a pessoa jurídica” com os registros apurados no período.
- Card R-4020: exibido somente após clicar em Gerar com o evento R-4020 selecionado.
- Controle de expansão/retração: o card e cada registro podem ser retraídos ou expandidos individualmente.
- Caixa de seleção: cada registro possui checkbox para seleção individual.
- Botão Enviar: habilitado somente após seleção de pelo menos um registro. Ao clicar, gera o XML, transmite com o certificado digital da empresa logada e salva o arquivo. Permite envio de apenas um registro por vez.
- Botão Atualizar: sempre habilitado; recarrega a listagem do banco de dados sem necessidade de gerar novamente.
- Botão Download: sempre habilitado; baixa o XML do(s) registro(s) selecionado(s). Se mais de um selecionado, os arquivos são compactados em formato .zip.
[conteúdo visual omitido — ver página/tarefa original]
3.3.3 - Regras de apuração por origem dos documentos
O sistema percorre três origens de documentos e agrupa os resultados por Pessoa + Natureza de Rendimento dentro do período de apuração selecionado.
Origem 1 — Notas Fiscais de Entrada com retenção de IRRF
Busca todas as Notas Fiscais de Entrada em ERP » Processos » Movimentações Fiscais » Nota Fiscal que atendam simultaneamente a:
- Pessoa vinculada ao documento é Pessoa Jurídica com CNPJ válido (14 dígitos).
- Pelo menos um item possui o campo Natureza de Rendimento Sped Reinf preenchido.
- Na aba Retenções do item, existe valor informado para IRRF.
- A nota fiscal não está cancelada.
Fato gerador do IRRF: o crédito ocorre na data de emissão/entrada da nota fiscal. O IRRF é declarado integralmente no mês de emissão, independentemente de parcelamento ou data de pagamento.
Exemplo: NF emitida em Junho/2026, valor bruto R$ 10.000,00, IRRF R$ 150,00, pagamento parcelado em 3×. O IRRF de R$ 150,00 é declarado integralmente em Junho/2026, sem aguardar os pagamentos.
---
Origem 2 — Baixas de Duplicatas / Pagamentos vinculados a NF com retenção de CSLL, PIS e/ou COFINS
Busca todas as baixas de duplicatas a pagar e acertos financeiros realizados dentro do período de apuração que possuam vínculo com Nota Fiscal de Entrada, validando:
- Pessoa jurídica com CNPJ válido (14 dígitos).
- Pelo menos um item da NF com campo Natureza de Rendimento Sped Reinf preenchido.
- Existência de valor em pelo menos um dos tributos CSLL, PIS ou COFINS na aba Retenções do item.
- A NF não está cancelada e a baixa não está estornada.
Fato gerador de CSLL, PIS e COFINS: a data da baixa da duplicata ou do acerto financeiro determina o período de apuração.
Regra de apropriação proporcional das retenções:
Como o sistema (FILT) gera as duplicatas pelo valor líquido da NF (valor bruto menos o total das retenções), a proporção de cada parcela é calculada sobre a soma das duplicatas — e não sobre o valor bruto da NF. Isso garante que a soma de todas as proporções chegue a 100% e que os valores declarados correspondam exatamente às retenções da nota.
Fórmulas aplicadas para cada tributo (CSLL, PIS e COFINS):
Proporção da duplicata = Valor Original da Duplicata ÷ Soma de todas as Duplicatas da NF
Valor Bruto do período   = Soma(Valor Bruto dos itens com Natureza de Rendimento) × Proporção
CSLL do período          = Valor CSLL Retida na NF × Proporção
PIS do período           = Valor PIS Retido na NF × Proporção
COFINS do período        = Valor COFINS Retida na NF × Proporção
No último pagamento, o sistema aplica ajuste de arredondamento para garantir que a soma dos valores declarados corresponda exatamente ao total informado na nota fiscal.
Exemplo — NF parcelada em 3×:
Campo
Valor
Valor bruto da NF
R$ 10.000,00
IRRF retido
R$ 150,00
CSLL retida
R$ 150,00
PIS retido
R$ 65,00
COFINS retida
R$ 300,00
Total retenções
R$ 665,00
Valor líquido (duplicatas)
R$ 9.335,00
3 duplicatas de
R$ 3.111,67
 
Competência
Proporção
Valor Bruto
CSLL
PIS
COFINS
Julho/2026
33,34%
R$ 3.333,34
R$ 50,00
R$ 21,67
R$ 100,00
Agosto/2026
33,33%
R$ 3.333,33
R$ 50,00
R$ 21,67
R$ 100,00
Setembro/2026
33,33%
R$ 3.333,33
R$ 50,00
R$ 21,66*
R$ 100,00
*Ajuste de arredondamento aplicado no último pagamento.
Exceção — NF sem geração de duplicatas (PIX, dinheiro, boleto à vista): quando a NF não gerar duplicatas a pagar, o sistema considera o documento como integralmente quitado na data de emissão e declara CSLL, PIS e COFINS integralmente na competência de emissão.
Exemplo: NF emitida em Junho/2026, pagamento via PIX, CSLL R$ 100,00 → declarar R$ 100,00 em Junho/2026.
---
Origem 3 — Lançamentos Financeiros com Natureza de Rendimento
Busca lançamentos em ERP » Processos » Financeiro » Lançamento Financeiro que atendam a:
- Pessoa jurídica com CNPJ válido (14 dígitos).
- Natureza de Operação com campo Natureza de Rendimento Sped Reinf preenchido.
- Elegibilidade para o período conforme a regra de Fato Gerador configurada na Natureza de Operação.
[conteúdo visual omitido — ver página/tarefa original]
O período de apuração depende do campo Fato Gerador da Natureza de Operação:
Fato Gerador
Regra
Exemplo
Pagamento
Considera lançamentos com baixa financeira realizada dentro do período. O período é definido pela data da baixa.
Lançamento em Maio/2026 baixado em Junho/2026 → declarado em Junho/2026.
Reconhecimento
Considera a data do lançamento, independentemente da existência de baixa. O período é definido pela data do lançamento.
Lançamento em Maio/2026 baixado em Junho/2026 → declarado em Maio/2026.
Quando o lançamento não possuir retenção de IRRF, o sistema gera normalmente o registro do rendimento informando valor zero nos campos de retenção. Lançamentos cuja Natureza de Operação não possua Natureza de Rendimento configurada não são considerados para geração da EFD-Reinf.
3.3.4 - Apresentação dos registros no card
Os registros são agrupados e totalizados por Pessoa + Natureza de Rendimento. Quando a geração for realizada pela empresa matriz, as informações dos estabelecimentos filiais são consolidadas pelo CNPJ da matriz.
Campos exibidos no estado retraído (linha resumo):
Campo
Origem
Pessoa
Campo Pessoa da nota de entrada ou do lançamento financeiro (somente CNPJ).
CNPJ/CPF
Extraído do cadastro da pessoa vinculada (somente CNPJ).
Natureza de Rendimento
Código do campo Natureza de Rendimento Sped Reinf do item ou da natureza de operação.
Valor Rendimento Bruto
Somatório dos valores brutos de todos os documentos do grupo no período.
Valor IRRF Retido
Somatório dos valores de IRRF retidos dos documentos do grupo.
Valor IRRF Suspenso
Em branco (suspensões não tratadas atualmente).
Valor CSLL Retido
Somatório dos valores de CSLL retidos dos documentos do grupo.
Valor CSLL Suspenso
Em branco (suspensões não tratadas atualmente).
Valor PIS Retido
Somatório dos valores de PIS retidos dos documentos do grupo.
Valor PIS Suspenso
Em branco (suspensões não tratadas atualmente).
Valor COFINS Retido
Somatório dos valores de COFINS retidos dos documentos do grupo.
Valor COFINS Suspenso
Em branco (suspensões não tratadas atualmente).
[conteúdo visual omitido — ver página/tarefa original]
Campos exibidos no estado expandido (detalhamento por documento):
Campo
Origem
Nota Fiscal / Documento
Número da NF de entrada, número da duplicata (para baixas) ou código do lançamento financeiro.
Fato Gerador
NF com IRRF: data de entrada/saída da nota. NF com CSLL/PIS/COFINS: data da baixa da duplicata. Lançamento financeiro: data da baixa (Pagamento) ou data do lançamento (Reconhecimento).
Pessoa
Campo Pessoa da nota ou do lançamento financeiro.
CNPJ/CPF
Extraído do cadastro da pessoa vinculada (somente CNPJ).
Natureza de Rendimento
Código vinculado ao item da nota ou à natureza de operação do lançamento.
Valor Rendimento Bruto
NF com IRRF: valor total bruto da nota, integralmente no mês de emissão. NF com CSLL/PIS/COFINS: valor bruto apropriado proporcionalmente ao pagamento (fórmula da seção 2.3, Origem 2). Lançamento financeiro: valor do campo “Valor do Lançamento”, conforme fato gerador configurado.
Base de Cálculo IRRF
NF: campo “Base de Cálculo IRRF” da aba Retenções, integralmente no mês de emissão. Lançamento financeiro: valor do campo “Valor do Lançamento”.
Valor IRRF Retido
NF: campo “Valor IRRF” da aba Retenções, integralmente no mês de emissão. Lançamento financeiro: campo “Valor IRRF”, conforme fato gerador.
Valor IRRF Suspenso
Em branco.
Base de Cálculo CSLL
Valor bruto proporcional ao pagamento da duplicata (fórmula da seção 2.3). Para pagamentos à vista, base integral na data de emissão.
Valor CSLL Retido
Apropriado proporcionalmente às baixas. Para pagamentos à vista, valor integral na data de emissão.
Valor CSLL Suspenso
Em branco.
Base de Cálculo PIS
Mesmo critério da Base de Cálculo CSLL.
Valor PIS Retido
Apropriado proporcionalmente às baixas. Para pagamentos à vista, valor integral na data de emissão.
Valor PIS Suspenso
Em branco.
Base de Cálculo COFINS
Mesmo critério da Base de Cálculo CSLL.
Valor COFINS Retido
Apropriado proporcionalmente às baixas. Para pagamentos à vista, valor integral na data de emissão.
Valor COFINS Suspenso
Em branco.
[conteúdo visual omitido — ver página/tarefa original]
3.3.5 - Atualização do registro com legendas de status
Após o envio do evento, o sistema atualiza o status do registro conforme o retorno da Receita Federal.
- Após transmissão: data/hora e número do recibo armazenados e exibidos no grid.
- XML: salvo para consulta futura e disponível para download.
- Rejeição: código e motivo do erro exibidos no registro.
- Reenvio como retificação: enviado com indRetif = 2 e nrRecibo do envio anterior.
- Status dos registros:
Status
Quando ocorre?
Cor
Pendente de envio
Registro gerado, não transmitido.
Roxo
Em andamento
Em transmissão ou aguardando processamento.
Azul
Rejeitado
Não aceito por inconsistência.
Amarelo
Excluído
Registro excluído.
Vermelho
Enviado com sucesso
Processado e aceito com sucesso.
Verde
[conteúdo visual omitido — ver página/tarefa original]
3.3.6 - Preenchimento do XML do R-4020
Esta seção define as regras gerais para a montagem do XML do evento R-4020, complementando as regras de apuração descritas nas seções 2.3 e 2.4.
- Fonte dos dados: as informações de retenção devem ser extraídas da aba Retidos da Nota Fiscal de Entrada (documentos com campo Entrada/Saída definido como Entrada).
- Omissão de campos vazios: campos sem valor não devem ser enviados no XML — nenhum campo enviado vazio ("") ou nulo. Isso se aplica a todos os campos opcionais do layout do evento.
- Fidelidade dos valores: os valores enviados no XML devem ser exatamente iguais aos exibidos na interface — sem arredondamentos, sem alterações de formato e sem perda de precisão decimal.
- Conformidade com o layout: o XML gerado deve estar em conformidade com o layout oficial do evento R-4020 da Receita Federal, seguindo o mapeamento definido na coluna “Busca de dados” da planilha de referência do evento.
- Correspondência tela–XML: os valores apresentados ao usuário na tela de apuração correspondem fielmente ao conteúdo que será enviado no XML, garantindo rastreabilidade e transparência da declaração.
---
4.0 — Versão do sistema documentado
Versão
Data
Autor/Revisor
2608
04/08/2026
Autor: Jakeline Verdi
