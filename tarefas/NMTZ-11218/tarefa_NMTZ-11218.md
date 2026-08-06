---
chave: NMTZ-11218
tipo: Melhoria
area: fiscal
status: EM_ANDAMENTO
extraido_em: 2026-08-06
---

# NMTZ-11218 — Snapshot do Jira

> Gerado por `scripts/criar_pasta_tarefa.py` a partir do `jira_adapter`.
> Isto é um retrato do momento da extração — para o estado atual da
> tarefa, consulte o Jira diretamente. Rode com `--atualizar-jira` para
> regravar este arquivo com um snapshot mais recente.

## summary

FISCAL - Implementar apuração do evento  R-4010 da  EFD-Reinf

## description

1 - Rotina(s)
1.1 - Sped Reinf
- Caminho: ERP » Processos » Arquivos Digitais » Sped Reinf
- Regra de negócio: Esta rotina existe para que empresas que possuam contabilidade interna possam gerar e transmitir eventos relacionados à retenção de impostos federais assim facilitando e agilizando o processo de cumprimento dessa obrigação.
- Pré-requisitos: Para utilizar esta rotina, é necessário:
- Usuário possuir acesso à rotina;
- Empresa possuir o controle financeiro e fiscal no sistema;
- Evento R-1000 (Informações do Contribuinte) já transmitido e com protocolo de recibo válido.
2 - História de usuário
Como um contador, eu quero que seja possível declarar os pagamentos realizados a pessoa física por meio do sistema, para agilizar o processo de cumprimento dessa obrigação acessória, Sped Reinf.
3 - Requisitos
3.1 - Exibir indicativo de período aberto
- Descrição: Neste requisito deve ser indicado em tela que o período selecionado na tela Gerar Eventos está aberto. Essa indicação deve seguir o mesmo padrão já utilizado para os outros eventos periódicos.
- Funcionalidades:
- Ao informar a Data Inicial, selecionar o evento R-4010: Pagamentos / Créditos a Pessoa Física e clicar no botão Gerar, o sistema deve redirecionar para a tela do evento com:
- Indicativo "Período aberto Mês/Ano" exibido;
- Botão "Fechar Período" habilitado.
- Protótipo: Não se aplica
- Dependência: Não se aplica
3.2 - Estrutura do card e controles da tela
- Descrição: Neste requisito deve ser implementada a estrutura visual do card R-4010, com os controles de seleção, expansão e transmissão dos registros.
- Funcionalidades:
- Implementar o card "R-4010 Pagamentos/créditos a pessoa física" ao clicar em Gerar;
- O card deve permitir retrair/expandir;
- Cada registro deve ter checkbox para seleção individual;
- No header do card deverão constar os botões:
- Enviar: habilitado somente após seleção de pelo menos um registro. Ao clicar: gerar o XML, transmitir com o certificado digital da empresa logada e salvar o arquivo enviado. Permitir envio de apenas um registro por vez;
- Atualizar: sempre habilitado; ao clicar, recarrega a listagem do banco de dados;
- Download: sempre habilitado; ao clicar, baixa o XML do(s) registro(s) selecionado(s). Se mais de um selecionado, compactar em .zip;
- Para retorno de valores na apuração do registro R-4010, o sistema deverá seguir a seguinte lógica de montagem:
- Antes de exibir os documentos na tela, o sistema deve percorrer as duas origens abaixo e agrupar os documentos encontrados por Pessoa + Natureza de Rendimento dentro do período de apuração selecionado.
Origem 1 — Notas Fiscais de Entrada com retenção de IRRF:
- Buscar todas as Notas Fiscais de Entrada da rotina Processos » Movimentações Fiscais » Nota Fiscal que atendam simultaneamente aos seguintes critérios:
- A pessoa vinculada ao documento fiscal deve ser Pessoa Física, identificada por CPF válido (11 dígitos) em seu cadastro;
- Pelo menos um item do documento deve possuir informação preenchida no campo Natureza de Rendimento Sped Reinf, localizado em seu cadastro;
- Na aba Retenções do item do documento fiscal, deverá existir valor informado para o tributo IRRF;
- Itens sem Natureza de Rendimento configurada ou sem valor de IRRF informado não deverão compor a geração das informações da EFD-Reinf;
- Notas fiscais canceladas não devem ser consideradas.
- Fato Gerador do IRRF: o fato gerador ocorre no momento do registro da nota fiscal. Por isso, o IRRF é declarado integralmente no mês de emissão/entrada da NF, independentemente de quando o pagamento for realizado ou de quantas parcelas existam.
- Exemplo: NF de entrada emitida em Junho/2026, valor R$ 5.000,00, parcelada em 2x. O IRRF retido será declarado integralmente em Junho/2026, sem aguardar o pagamento das parcelas.
Origem 2 — Lançamentos Financeiros com Natureza de Rendimento:
- O sistema deverá buscar os lançamentos da rotina Financeiro » Lançamento Financeiro que atendam simultaneamente aos seguintes critérios:
- A pessoa vinculada ao lançamento financeiro seja Pessoa Física, identificada por CPF válido (11 dígitos) em seu cadastro;
- A Natureza de Operação vinculada ao lançamento possua informação preenchida no campo Natureza de Rendimento Sped Reinf;
- O lançamento seja elegível para o período de apuração conforme a regra de fato gerador configurada na Natureza de Operação;
- Lançamentos cuja Natureza de Operação não possua Natureza de Rendimento configurada não deverão ser considerados para geração da EFD-Reinf.
- Para montagem do lançamento  financeiro na apuração o sistema irá considerar o campo Fato Gerador, onde:
- Fato Gerador = Pagamento: o sistema considera apenas lançamentos com baixa financeira realizada dentro do período de apuração. A data da baixa define a competência.
- Exemplo: Lançamento em Maio/2026, baixa em Junho/2026, Fato Gerador = Pagamento → apurado em Junho/2026.
- Fato Gerador = Reconhecimento: o sistema considera o lançamento com base na data do próprio lançamento, independentemente da existência de baixa financeira.
- Exemplo: Lançamento em Maio/2026, baixa em Junho/2026, Fato Gerador = Reconhecimento → apurado em Maio/2026.
- O valor utilizado para compor o valor do rendimento bruto será sempre o valor do lançamento financeiro, independente se foi parcelado.
- A existência de retenção de IRRF não é requisito para que o lançamento componha a apuração:
- Quando houver IRRF retido, o sistema gerará as informações de rendimento e retenção;
- Quando não houver IRRF retido, o sistema gerará normalmente o registro do rendimento com valor zero nos campos de retenção, considerando apenas o valor do rendimento bruto e isento
- No card de apuração os registros serão agrupados e totalizados por Pessoa + Natureza de Rendimento:
- Estado retraído (linha resumo): uma linha por combinação de Pessoa + Natureza de Rendimento. Os valores exibidos são a soma de todos os documentos do grupo dentro do período de apuração.
Campo
Onde Buscar
Pessoa
Nome da pessoa vinculada à NF de Entrada ou ao Lançamento Financeiro
CPF
Buscar do campo Pessoa da nota de entrada ou do lançamento financeiro (extrair o CPF/CNPJ do cadastro da pessoa vinculada).
Natureza de Rendimento
Código do campo Natureza de Rendimento Sped Reinf vinculado ao item do documento fiscal ou à Natureza de Operação do Lançamento Financeiro.
Valor Rendimento Bruto
Somatório do Valor Rendimento Bruto de todos os documentos do grupo (mesma Pessoa + Natureza de Rendimento) no período de apuração
Valor IRRF Retido
Somatório dos valores de IRRF retida de todos os documentos do grupo no período de apuração
Valor isento
Somatório dos valores de isentos de todos os documentos do grupo no período de apuração
- Estado expandido (detalhamento): uma linha por documento-fonte (NF de Entrada ou Lançamento Financeiro) que compõe o agrupamento, com os valores individuais do documento:
Campo
Onde Buscar
Nota Fiscal
Número da NF de Entrada (campo Número da rotina Nota Fiscal); ou código do lançamento financeiro quando a origem for lançamento lançamento financeiro.
Fato Gerador
- Para NF de Entrada retonar data do campo Data Entrada/Saída da nota fiscal.
- Para Lançamento Financeiro com Fato Gerador Reconhecimento: montar campo com a Data do Lançamento financeiro. Para Lançamento Financeiro com Fato Gerador Pagamento: montar com a data da baixa da duplicata
Pessoa
Busca o valor do campo Pessoa da Nota Fiscal de Entrada com retenção na fonte (IRRF, PIS, COFINS ou CSLL), considerando apenas documentos cujo cadastro da pessoa possua CPF válido com 11 dígitos.
Buscar do campo Pessoa do lançamento financeiro com retenção na fonte IRRF da rotina Processos » Financeiro » Lançamento Financeiro,  considerando apenas documentos cujo cadastro da pessoa possua CPF válido com 11 dígitos.
CPF
Extrair o CPF do cadastro da pessoa vinculada no documento fiscal ou no lançamento financeiro (somente CNPJ)
Natureza de Rendimento
Buscar do campo Natureza de Rendimento Sped Reinf vinculado no item do documento fiscal; 
Buscar do campo Natureza de Rendimento Sped Reinf vinculado à natureza de operação na aba Lançamento Financeiro, quando se tratar de lançamento financeiro.
Valor Rendimento Bruto
O sistema retornará o valor conforme a origem do documento:      
- (1) NF de Entrada: valor total da NF (campo Total da nota fiscal) dos itens que possuem retenção de IRRF. Declarado integralmente no mês de entrada, independente de parcelamento.
-  Exemplo: NF entrada Junho/2026 valor R$ 5.000,00 parcelada em 2x → declarar R$ 5.000,00 em Junho/2026. 
- (2) Lançamento Financeiro: valor do campo Valor do Lançamento independente do fato gerado. 
Valor Rendimento tributado
O sistema retornará o valor conforme a origem do documento:      
- Quando originado pela NF de Entrada: Retornar o valor do campo “Base de Cálculo IRRF” da aba “Retenções”. Declarado integralmente no mês de entrada, independente de parcelamento.
- Quando originado do  Lançamento Financeiro: retornar valor do campo Valor do Lançamento independente do fato gerado.
Valor IRRF Retido
O sistema retornará o valor conforme a origem do documento:  
- (1) NF de Entrada: valor do campo IRRF na aba Retenções do item da NF. Declarado integralmente no mês de entrada da nota, independente de parcelamento. Exemplo: NF Junho/2026, IRRF R$ 75,00, parcelada em 2x → declarar R$ 75,00 integralmente em Junho/2026. 
- (2) Lançamento Financeiro: valor do campo Valor IRRF do lançamento, no período conforme regra do Fato Gerador
Tipo de Isenção
Retorna o valor informado no campo Tipo de Isenção do cadastro da Natureza de Operação vinculada ao lançamento financeiro.
Para dpocumentos originados das notas fiscais, o campos sempre retornará 0.
Valor isento
O campo Valor Rendimento Isento será preenchido exclusivamente para Lançamentos Financeiros que possuam o campo Tipo de Isenção informado no cadastro da Natureza de Operação.
Para determinar o valor do campo, o sistema deverá aplicar as seguintes regras:
- Quando o campo Tipo de Isenção estiver preenchido na natureza de rendimento e o campo Valor IRRF não possuir valor informado, o sistema retornará o Valor do Lançamento Financeiro no campo Valor Rendimento Isento.
- Quando houver valor informado no campo Valor IRRF, o campo Valor Rendimento Isento permanecerá em branco, pois o lançamento não será considerado isento.
Observação: Nesta primeira etapa, o campo Valor Rendimento Isento será alimentado somente para os Lançamentos Financeiros que atendam às regras acima. Para Notas Fiscais de Entrada, este campo não se aplica, sendo que o respectivo grupo não será gerado no XML.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Dependência: Não se aplica
---
3.3. - Preencher XML do evento
- Descrição: Neste requisito deve ser preenchido o XML do R-4020 conforme planilha.
- Funcionalidades:
- As informações devem ser obtidas na rotina Nota Fiscal, considerando apenas documentos em que o campo Entrada/Saída esteja definido como Entrada. Os dados de retenções devem ser extraídos da aba Retidos.
- Omitir campos sem dados no XML.
- Garantir que os valores enviados no XML sejam idênticos aos exibidos em tela.
- Buscar informações conforme coluna ‘Busca de dados’ da planilha.
[conteúdo visual omitido — ver página/tarefa original]
- Protótipo: 
---
4 - Critérios de aceite
4.1 - Exibir indicativo de período aberto
- Ao informar a Data Inicial, selecionar o evento R-4010: Pagamentos / Créditos a Pessoa Física e clicar em Gerar, o sistema deve redirecionar para a tela do evento.
- O indicativo "Período aberto Mês/Ano" deve ser exibido na tela, seguindo o mesmo padrão visual utilizado para outros eventos periódicos.
- O botão "Fechar Período" deve estar habilitado ao carregar a tela do evento.
- A funcionalidade deve se comportar de forma idêntica à já existente para os eventos R-2010 e R-2055.
4.2 - Estrutura e controles do card
- Ao selecionar o evento R-4010 e clicar em Gerar, o sistema deve exibir o card "R-4010 Pagamentos/créditos a pessoa física".
- O card deve permitir retrair e expandir.
- Cada registro deve exibir um checkbox de seleção individual.
- O botão Enviar deve estar desabilitado quando nenhum registro estiver selecionado e habilitado após a seleção de pelo menos um. Ao clicar, o sistema deve:
- Gerar o XML do registro selecionado;
- Transmitir utilizando o certificado digital da empresa logada;
- Salvar o arquivo XML enviado;
- Bloquear a seleção de mais de um registro por vez para envio.
- O botão Atualizar deve estar sempre habilitado e recarregar a listagem ao clicar.
- O botão Download deve estar sempre habilitado, baixar o XML do(s) registro(s) selecionado(s) e compactar em .zip quando mais de um estiver selecionado.
4.3 - Apuração — Origem 1 (NF de Entrada com retenção de IRRF — Pessoa Física)
- NFs de entrada de Pessoa Física (CPF 11 dígitos), com pelo menos um item com Natureza de Rendimento Sped Reinf preenchida e valor de IRRF na aba Retenções, devem aparecer na apuração do período correspondente à sua data de entrada.
- O valor do IRRF deve ser declarado integralmente no mês de entrada, mesmo que a NF esteja parcelada. Exemplo: NF entrada Junho/2026 com IRRF R$ 75,00 parcelada em 2x → IRRF deve aparecer integralmente em Junho/2026.
- NFs de Pessoa Jurídica (CNPJ), NFs sem Natureza de Rendimento configurada no item e NFs sem valor de IRRF na aba Retenções não devem aparecer na apuração.
- NFs canceladas não devem ser consideradas.
4.4 - Apuração — Origem 2 (Lançamentos Financeiros — Pessoa Física)
- Lançamentos financeiros de Pessoa Física cuja Natureza de Operação possua Natureza de Rendimento Sped Reinf configurada devem aparecer na apuração.
- Quando o campo Fato Gerador da Natureza de Operação estiver configurado como Pagamento, o lançamento deve aparecer na apuração do período da baixa financeira. Exemplo: lançamento Maio/2026, baixa Junho/2026 → apuração de Junho/2026.
- Quando o campo Fato Gerador estiver configurado como Reconhecimento, o lançamento deve aparecer na apuração do período da data do lançamento, independentemente da existência de baixa. Exemplo: lançamento Maio/2026, baixa Junho/2026 → apuração de Maio/2026.
- Lançamentos sem IRRF retido devem aparecer normalmente na apuração no campo de valor isento, com o campo Valor IRRF zerado.
- Lançamentos cuja Natureza de Operação não possua Natureza de Rendimento configurada não devem aparecer na apuração.
4.5 - Agrupamento e totalização dos registros
- Os registros no card devem ser agrupados por Pessoa + Natureza de Rendimento. Dois documentos do mesmo beneficiário PF com a mesma Natureza de Rendimento devem gerar uma única linha retraída, com os valores somados.
- No estado retraído, os valores exibidos (IRRF) devem corresponder à soma de todos os documentos do grupo no período de apuração.
- No estado expandido, cada documento-fonte (NF ou Lançamento Financeiro) deve aparecer em uma linha individual com seus próprios valores.
- Quando o evento for gerado pela matriz, os dados devem ser consolidados utilizando o CNPJ da matriz.
4.6 - Montagem do XML R-4010
- O sistema deve gerar um XML R-4010 por beneficiário (CPF) no período de apuração, contendo todos os pagamentos daquele CPF agrupados por natRend.
- O campo perApur deve corresponder ao período (Mês/Ano) selecionado na tela.
- O campo dtFG de cada infoPgto deve refletir a data do fato gerador conforme a regra da origem (data de entrada da NF ou data determinada pelo Fato Gerador do lançamento).
- O campo vlrRendBruto deve corresponder ao valor total da NF ou ao valor do lançamento financeiro.
- O campo vlrIR deve corresponder ao VALOR_IRRF_RETIDO da NF ou ao valor IRRF do lançamento. Quando ausente, informar 0,00.
- O XML gerado deve ser válido contra o schema XSD R-4010-evt4010PagtoBeneficiarioPF-v2_01_02_B.xsd já existente no sistema.
- O XML deve ser assinado digitalmente com o certificado digital da empresa antes da transmissão.

## comment

Bom dia   e   sobre o tópico 5 da análise técnica, segue a devolutiva:
5. Decisões técnicas tomadas na análise (28/07/2026)
#
Tema
Decisão
Devolutiva
A-01
Tipo de Isenção 12 (Lucros/Dividendos distribuídos)
O código não existe no leiaute nem no XSD da EFD-Reinf. Ele continua disponível no cadastro (usado por outros fluxos), mas é suprimido apenas na geração do R-4010, com aviso na tela. Dividendos isentos são declarados só no rendimento bruto
O código de isenção 12, saiu na NT  após essa NT não foi atualizado o layout oficial.
A-02
Natureza incompatível com beneficiário PF
Filtrar a apuração pela Tabela 01 e avisar o usuário quando houver documento descartado, indicando onde corrigir o cadastro
Essa tratativa pode ser mantida, notificando o usuário que tal natureza não é compatível com o beneficiário do documento fiscal.
A-03
Rendimento tributado / IRRF
Valor do Lançamento em vlrRendTrib somente quando a natureza tem IR e houve retenção; nos demais casos os dois campos são omitidos
Essa tratativa pode manter, quando não tiver valor de IRRF destacado, montar apenas  a tag vlrRendBruto com o valor do documento/lançamento financeiro. Já as tags vlrRendTrib e vlrIRdevem ser omitidas no xml.
A-05
Consolidação pela matriz
Mantido o comportamento do R-4020 (apuração e envio pela filial corrente) — dívida registrada, ver item 6
Trataremos o envio consolidado pela matriz em outra  tarefa.
A-06
Envio de registros
Mantido o comportamento do R-4020: envio em lote de vários registros selecionados, cada Pessoa + Natureza gerando um evento independente com protocolo próprio (necessário para a exclusão via R-9000) — dívida registrada
Ok.
A-11
Planilha e protótipos
Conferidos campo a campo: nenhum campo novo e nenhuma diferença de estrutura em relação ao que já estava previsto
Ok.
---
Bom dia, Samara e Jakeline. Obrigado pela devolutiva — segue o retorno ponto a ponto.
Confirmados e já incorporados ao plano de desenvolvimento: A-02 (filtrar natureza incompatível com beneficiário PF e avisar o usuário), A-03 (sem IRRF destacado, montar apenas vlrRendBruto e omitir vlrRendTrib/vlrIR), A-05 (consolidação pela matriz em tarefa separada), A-06 e A-11.
---
Sobre o A-01, há um ponto a corrigir
A observação de que "após a NT não foi atualizado o layout oficial" vale para o manual do leiaute, mas o XSD foi republicado. O comunicado do portal SPED, publicado em 14/05/2026, diz:
"O esquema XSD referente à versão 2.1.2 do leiaute do evento R-4010 foi republicado, tendo em vista as alterações trazidas pela Nota Técnica 02/2026. Este novo arquivo substitui o anterior, mantendo a versão v2_01_02."
O detalhe que faz a diferença: a republicação manteve o mesmo identificador de versão, v2_01_02. O arquivo que temos no sistema é de 18/09/2024 e ainda restringe o tpIsencao a 1-8, 10, 11 e 99 — sem o 12. Como nome e versão não mudaram, o schema desatualizado passou despercebido, e foi isso que levou a análise a concluir que o código 12 não teria respaldo normativo. A conclusão estava errada: a NT 02/2026 e o XSD republicado o tornam válido.
Consequências:
- O tpIsencao 12 será emitido — a decisão anterior de suprimi-lo no R-4010 fica revogada.
- Para dividendos (natureza 12001), o evento passa a gerar o grupo rendIsento com o tipo 12 e o valor isento, somado ao vlrRendBruto. Ou seja, o protótipo enviado está correto e será seguido como desenhado (Indicativo isenção 12 e Valor isento preenchidos).
- Entra no escopo uma atualização de cadastro (Tabela 01): hoje o sistema não tem o código 12 na lista de rendimentos isentos, nem o vínculo dele com a natureza 12001, nem a indicação de que a 12001 passou a admitir retenção de IR. Sem esse ajuste o campo não seria gerado.
---
Fora desta fase
A divisão entre parcela isenta e parcela tributada quando o pagamento ultrapassa R$ 50.000,00 no mês. O lançamento financeiro hoje só tem Valor IRRF e Tipo de Isenção — não há campo para informar a parcela isenta em um pagamento misto. Nesta entrega declaramos o que estiver lançado. Se for necessário tratar o caso misto, sugiro tarefa específica, pois envolve campo novo no lançamento.
---
Ainda pendentes de definição (não bloqueiam o desenvolvimento)
- A-04 — os tipos de isenção 99 e 6 exigem, respectivamente, descrição do rendimento e data do laudo. Não há campo de origem para esses dados hoje. Bloqueamos esses dois tipos nesta fase?
- A-07 — ajustes de redação: o item 3.3 cita "XML do R-4020"; a tabela do estado expandido menciona retenção de PIS/COFINS/CSLL, que não se aplicam a pessoa física neste evento; e o campo CPF traz "(somente CNPJ)".
- A-13 — o protótipo desenha ícone de lixeira por linha, mas os cards mais recentes usam exclusão em lote pelo painel. Seguiremos o padrão novo.
- A-15 — a planilha pede o nmBenef quando o país da pessoa for "Exterior". Beneficiário no exterior é um conjunto de campos (país de residência, NIF, forma de tributação), não apenas o nome; preencher só o nome não torna o evento correto. Sugiro tarefa separada.
Com esses ajustes, a estimativa passa de 56h para aproximadamente 61h.
---
Conforme conversamos com a , os pontos a serem revistos nessa tarefa:
- Verificar na tela de cadastro da natureza da operação o motivo de não estar gravando no banco as informações do card Sped Reinf.
- Tratar a regra de agrupamento por Pessoa + Natureza de Rendimento. Conforme o critério de aceite 4.6, deve ser gerado um único XML R-4010 por beneficiário (CPF) no período de apuração, contendo todos os pagamentos daquele CPF agrupados por Natureza de Rendimento (natRend). Atualmente, ao transmitir registros do mesmo CPF com Naturezas de Rendimento distintas, o sistema gera eventos separados, ocasionando a rejeição MS1254. Ajustar a geração do XML para atender ao critério de aceite e verificar se essa mesma regra também deve ser aplicada ao R-4020.
- Ao realizar o envio em lote do R-4010, um dos registros é rejeitado informando que já existe um evento para o mesmo CPF na base de dados, porém esse evento não existe. Como contraprova, ao ajustar a nota e reenviar o mesmo registro de forma individual, o evento é transmitido com sucesso como envio original, e não como retificação. Isso demonstra que realmente não havia um evento anterior para esse CPF.
---
Jakeline, obrigado pelos apontamentos. Os problemas 2 e 3 eram o mesmo defeito e estão corrigidos. Segue o diagnóstico e o que mudou no comportamento, para orientar o reteste.
---
A causa raiz
A regra MS1254 do R-4010 diz que não é permitido enviar mais de um evento no mesmo período de apuração, mesmo estabelecimento e mesmo CPF do beneficiário. A chave de unicidade da Receita é estabelecimento + período + beneficiário — e a Natureza de Rendimento não faz parte dela: no leiaute, natRend identifica o grupo idePgto, que é uma lista dentro do mesmo evento (aceita até 100).
O sistema usava "beneficiário + natureza" como identidade do evento em todo o ciclo. Disso vinham os dois sintomas:
- Problema 2 — um CPF com duas naturezas gerava dois eventos; o segundo era rejeitado pela MS1254.
- Problema 3 — o recibo da entrega anterior era procurado por beneficiário + natureza. Quando a natureza era diferente, nenhum recibo era encontrado, o sistema enviava como inclusão e a Receita rejeitava por já existir evento daquele CPF. Isso explica também a contraprova que você fez: o evento realmente não existia para aquela natureza, mas existia para o CPF.
---
Sobre o R-4020 (sua pergunta)
Sim, tinha o mesmo defeito, e está em produção. A regra equivalente é a MS1353, com texto idêntico trocando CPF por CNPJ. O R-4020 também agrupava por CNPJ + natureza, então rejeitava da mesma forma quando um fornecedor tinha duas naturezas no mês. Corrigido junto, nesta mesma branch.
---
O que mudou no comportamento da tela
A linha do card continua sendo Pessoa + Natureza (como pede o critério 4.5) — o que mudou é o agrupamento da transmissão. Isso produz quatro diferenças visíveis:
- A seleção acompanha o beneficiário. Ao marcar uma linha, as outras linhas do mesmo CPF são marcadas automaticamente. É intencional: como o evento é substitutivo por CPF, enviar só uma natureza deixaria a declaração incompleta — e a natureza seguinte, ao ser enviada, substituiria a primeira.
- Um evento por beneficiário. Duas naturezas do mesmo CPF viram um XML com dois idePgto.
- Um R-9000 por beneficiário. A exclusão passa a remover o evento inteiro (todas as naturezas daquele CPF) — é consequência do leiaute, não escolha nossa. O botão também fica indisponível enquanto uma exclusão está em processamento, para evitar um segundo R-9000 sobre o mesmo recibo.
- Um XML no download. Antes, selecionar duas linhas do mesmo CPF baixaria um .zip com o mesmo arquivo repetido.
O status, o protocolo e o recibo passam a ser os mesmos em todas as linhas do beneficiário, já que se referem ao mesmo evento.
---
Roteiro sugerido para o reteste
- Mesmo CPF com duas naturezas no mês (ex.: 13002 por nota fiscal e 12001 por lançamento financeiro). Marcar uma linha e conferir que a outra é marcada junto. Enviar → um evento aceito, sem MS1254. No XML: um cpfBenef e dois idePgto.
- Reenviar o mesmo beneficiário → deve ir como retificação, com o recibo da entrega anterior, mesmo que a natureza da primeira entrega seja diferente. (É o problema 3.)
- Excluir → um R-9000; após o processamento, as duas linhas ficam como excluídas.
- Baixar o XML com as duas linhas marcadas → um arquivo, não um .zip com repetição.
- Sem alterar nada, clicar em Atualizar → nenhuma linha deve constar como alterada após o envio. Depois alterar o valor de uma das naturezas → as linhas do beneficiário passam a constar como alteradas.
- Repetir os passos 1 a 5 no R-4020, com um CNPJ de duas naturezas. Como é evento já em produção e o comportamento mudou, essa validação é importante.
- Fechar período com pendência → a mensagem deve citar o beneficiário uma vez, com as naturezas agrupadas.
Cobrimos os cenários com testes automatizados (a suíte do módulo está com 480 testes, sem falhas), incluindo o caso de retificação com natureza diferente. Confirmei que esses testes falham na versão anterior do código, ou seja, reproduzem os defeitos que você encontrou.
---
Sobre o problema 1 (cadastro da Natureza de Operação não grava o card Sped Reinf)
Não conseguimos reproduzir — testamos em desenvolvimento, homologação e produção, e em todos o cadastro grava normalmente. Aparentemente é específico do ambiente de teste da tarefa.
Poderia enviar o passo a passo exato (qual Natureza de Operação, quais campos preenchidos e em que ordem) e a versão do AT? Se reproduzir, abrimos tarefa própria, já que é cadastro de Natureza de Operação e não do R-4010.

## customfield_10068

1 - Menu
ERP » Processos » Arquivos Digitais » Sped Reinf
2 - Objetivo
Implementada a declaração de pagamentos a pessoas físicas no Sped Reinf.
3 - Alteração
Implementado o evento R-4010 — Pagamentos/créditos a pessoa física na tela de geração de eventos do Sped Reinf. Ao selecionar o evento e clicar em "Gerar", o sistema redireciona para a tela específica do R-4010, exibindo o indicativo "Período aberto Mês/Ano" e habilitando o botão "Fechar Período". O card do evento permite retrair e expandir, e cada registro individual pode ser selecionado por checkbox.
Implementados os botões "Enviar", "Atualizar" e "Download" na barra de botões do card. O botão "Enviar" permite a geração do XML, transmissão com certificado digital e salvamento do arquivo enviado para múltiplos registros selecionados em lote. O botão "Atualizar" recarrega a listagem de registros, e o botão "Download" baixa o XML dos registros selecionados, compactando em .zip se houver mais de um. Cada registro do evento R-4010 é gerado com protocolo e recibo próprios, permitindo a exclusão granular por meio do evento R-9000.
Adequada a apuração para considerar Notas Fiscais de Entrada com retenção de IRRF quando a pessoa vinculada for Pessoa Física (CPF), pelo menos um item possuir "Natureza de Rendimento Sped Reinf" configurada e houver valor de IRRF na aba Retenções do item. O IRRF é declarado integralmente no mês de emissão/entrada da nota, independentemente de parcelamento. Notas canceladas, denegadas ou inutilizadas são desconsideradas.
Implementada a apuração para considerar Lançamentos Financeiros quando a pessoa for Pessoa Física e a Natureza de Operação possuir "Natureza de Rendimento" configurada. A competência do rendimento segue o campo "Fato Gerador": "Reconhecimento" utiliza a data do lançamento, e "Pagamento" utiliza a data da última baixa dentro do período. O valor declarado é o Valor do Lançamento integral, e a retenção de IRRF não é um requisito para esta origem.
Atualizadas as regras de apuração e geração do evento R-4010. A Natureza de Rendimento 12001 passa a admitir retenção de IRRF a partir de 01/01/2026 e tem o Tipo de Isenção 12 (Lucros e dividendos distribuídos) como obrigatório, enquanto a Natureza 10001 teve seu vínculo com a isenção 5 removido. Ajustado o preenchimento do campo País Exterior PJ para a Natureza 12001. Durante a apuração, documentos com Natureza de Rendimento incompatível com pessoa física (ex: grupo 15, exclusivo de PJ) são descartados, e o card exibe um aviso com as naturezas excluídas e indicação de correção. Os campos de valor tributado e IRRF são preenchidos apenas se a natureza tiver IR na Tabela 01 e houver retenção; caso contrário, declara-se apenas o rendimento bruto. Rendimentos isentos são gerados somente se o Tipo de Isenção configurado for permitido pela natureza. Quando ocorrem Tipos de Isenção 6 (que exige data de laudo) e 99 (que exige descrição de rendimento), o sistema declara o valor como rendimento bruto e exibe um aviso, por falta de campos de origem para esses dados nesta etapa.

## customfield_10059

Implementado o evento R-4010 — Pagamentos/créditos a beneficiário pessoa física na tela ERP » Processos » Arquivos Digitais » Sped Reinf, espelhando o R-4020 (PJ) já em produção. A apuração percorre duas origens e agrupa por Pessoa + Natureza de Rendimento, gerando um evento por registro (com protocolo e recibo próprios, o que preserva a exclusão granular via R-9000) e permitindo o envio em lote de vários registros selecionados. Repositórios alterados: sped, nimitz e database.
1. Adequação à Nota Técnica 02/2026
Durante o desenvolvimento constatou-se que o XSD do R-4010 foi republicado pela Receita em 14/05/2026 mantendo o mesmo identificador de versão (v2_01_02) — por isso o schema desatualizado no sistema (de 18/09/2024) havia passado despercebido. Isso alterou duas premissas da análise: o tipo de isenção 12 (Lucros e dividendos distribuídos) passou a ser oficial e obrigatório para a natureza 12001, e a natureza 12001 passou a admitir retenção de IR a partir de 01/01/2026.
- sped: schema do R-4010 substituído pelo republicado, mantida a supressão local da assinatura (permite validar o XML antes de assiná-lo).
- database: migration no schema VIASOFT — inclusão do tipo de isenção 12 (com ALTER do ENUM, que não o aceitava), vínculo 12001 com a isenção 12, vínculo 12001 com o tributo IR, exclusão do vínculo 10001 com a isenção 5 (também previsto na NT) e correção do campo País Exterior PJ da 12001, que estava divergente do Anexo I.
2. Apuração
Origem 1 — Notas Fiscais de Entrada com IRRF retido. Pessoa física (CPF de 11 dígitos), item com Natureza de Rendimento no cadastro do produto e valor de IRRF na aba Retenções. Fato gerador = data de entrada da nota; o IRRF é declarado integralmente no mês de entrada, independentemente de parcelamento. Notas canceladas, denegadas e inutilizadas ficam fora.
Origem 2 — Lançamentos Financeiros. Pessoa física cuja Natureza de Operação tenha Natureza de Rendimento configurada. A competência segue o campo Fato Gerador: Reconhecimento usa a data do lançamento; Pagamento usa a data da baixa (a última dentro do período). O valor declarado é sempre o Valor do Lançamento integral. Retenção de IRRF não é requisito.
Validações da Tabela 01 aplicadas na apuração:
- Natureza incompatível com pessoa física (ex.: grupo 15, exclusivo de PJ): o documento é descartado e o card avisa quais naturezas ficaram de fora, indicando onde corrigir o cadastro.
- Valor tributado e IRRF só são informados quando a natureza tem IR na Tabela 01 e houve retenção; nos demais casos declara-se apenas o rendimento bruto.
- Rendimento isento só é gerado quando o Tipo de Isenção configurado é permitido pela natureza.
- Os tipos de isenção 6 (exige data do laudo) e 99 (exige descrição do rendimento) ficaram bloqueados nesta etapa, por não haver campo de origem para esses dados. Quando ocorrem, o valor é declarado apenas como rendimento bruto e o card exibe aviso.
3. Geração e transmissão do XML
- Conversor do evento com validação automatizada contra o XSD oficial, incluindo o caso de dividendos com isenção 12.
- Retificação automática: a partir do segundo envio do mesmo registro, o sistema localiza o recibo vigente (por CPF + natureza, descartando recibos já excluídos por R-9000 ou já retificados) e envia como retificação, sem o usuário informar o número.
- Envio em lote não atômico: a falha de um registro não impede os demais, e o retorno identifica individualmente o que não foi transmitido e por quê.
- Status por registro no card (pendente, em processamento, rejeitado, excluído, enviado), com reconsulta automática dos eventos em processamento e marcação de excluído quando o R-9000 é aceito.
- Sinalização de registro alterado após o envio: quando a apuração atual deixa de corresponder ao que foi declarado, o registro é destacado e pode ser reenviado como retificação.
- Fechamento do período (R-4099) passou a considerar as duas séries: é bloqueado quando houver registro do R-4010 ou do R-4020 rejeitado, em processamento ou ainda não enviado.
Endpoints novos: POST /reinf/r4010/notas-fiscais (apuração) e POST /reinf/gerarR4010 (envio).
4. Tela
- Novo checkbox R-4010: pagamentos / créditos a Pessoa Física na tela Gerar eventos. Como R-4010 e R-4020 são da mesma série (R-4000), podem ser selecionados juntos.
- Novo card R-4010: Pagamentos/créditos a pessoa física, posicionado entre o R-2010 e o R-4020, com retrair/expandir, checkbox por registro, paginação e os botões Enviar, Excluir, Atualizar e Download (compactando em .zip quando há mais de um XML).
- Linha retraída: Pessoa, CPF, Natureza de rendimento, Valor rendimento Bruto, Valor rendimento tributado, Valor IRRF retido e Valor do rendimento isento.
- Detalhamento expandido: recibo de entrega (ou motivo da rejeição) e, por documento, Nota fiscal, Fato Gerador, Valor do rendimento bruto, Valor do rendimento tributado, Valor IRRF retido, Indicativo isenção e Valor isento.
- O indicativo de período aberto/fechado e o botão Fechar Período já eram parametrizados por série e passaram a atender o R-4010 sem alteração.
5. Fora desta etapa
- Consolidação pela matriz (critério 4.5): mantido o comportamento do R-4020 — apuração e envio pela filial corrente. Conforme alinhado, será tratada em tarefa separada.
- Limite de R$ 50.000,00 para dividendos (Lei 15.270/2025): a divisão entre parcela isenta e parcela tributada em um mesmo pagamento não foi implementada, pois o lançamento financeiro não possui campo para informar a parcela isenta. Declara-se o que estiver lançado.
- Beneficiário no exterior: exige um conjunto de campos (país de residência, NIF, forma de tributação), não apenas o nome do beneficiário. Sugerida tarefa própria.
- Grupos do leiaute não utilizados nesta etapa: dependentes, deduções, RRA, processos administrativos/judiciais, operadora de saúde e pagamentos ao exterior.
6. Verificação realizada
- sped: 463 testes automatizados, sem falhas (eram 415 antes da tarefa). Cobrem os dois apuradores, as regras da Tabela 01, o de-para do tipo de isenção, a geração do XML validada contra o XSD oficial, a detecção de alteração após envio e o bloqueio do fechamento pelo R-4010.
- nimitz: verificação de tipos e build com AOT sem erros.
- Pendente antes da homologação: aplicar a migration do database. Sem ela a natureza 12001 não possui o vínculo com a isenção 12 nem com o tributo IR, e o grupo de rendimento isento dos dividendos não é gerado.
🔧 Alterações Realizadas – NMTZ-11218 | PR #6560
Resumo das alterações
- Adicionado o tipo de isenção '12' para Lucros e dividendos distribuídos na tabela RENDIMENTO_ISENTO.  ↳ Permite registrar um novo tipo de isenção fiscal para lucros e dividendos, conforme a legislação da EFD-Reinf.
- Atualizada a natureza de rendimento 12001 (Lucro e dividendo) para aceitar o tipo de isenção '12'.  ↳ Garante que lucros e dividendos possam ser classificados com o novo tipo de isenção, conforme a Nota Técnica EFD-Reinf 02/2026.
- Habilitada a retenção de Imposto de Renda (IR) para a natureza de rendimento 12001 (Lucro e dividendo).  ↳ Permite que o sistema calcule e registre o IR retido sobre lucros e dividendos, conforme as novas regras da EFD-Reinf.
- Removida a aceitação do tipo de isenção '5' para a natureza de rendimento 10001 (trabalho com vínculo).  ↳ Ajusta a classificação de rendimentos de trabalho com vínculo, removendo uma isenção que não se aplica mais a partir de 05/2026, conforme a Nota Técnica EFD-Reinf 02/2026.
- Corrigido o campo PAIS_EXTERIOR_PJ para a natureza de rendimento 12001 para 'FACULTATIVO'.  ↳ Alinha a configuração de lucros e dividendos com a regra de que a informação de país exterior para Pessoa Jurídica é opcional, conforme o Anexo I da EFD-Reinf.
🔧 Alterações Realizadas – NMTZ-11218 | PR #924
Resumo das alterações
- Implementada a apuração do evento R-4010 da EFD-Reinf para beneficiários pessoa física.  ↳ O sistema agora consegue identificar e preparar os dados de rendimentos pagos a pessoas físicas para declaração na EFD-Reinf.
- Adicionado suporte para apuração do R-4010 a partir de duas origens: notas fiscais de entrada (Origem 1) e lançamentos financeiros (Origem 2).  ↳ Os dados para o R-4010 são coletados tanto de notas fiscais de entrada com retenção de IRRF quanto de lançamentos financeiros que geram rendimentos.
- Criadas novas classes de modelo para o R-4010, como R4010Base, IdeBenefBaseR4010, InfoPgtoBaseR4010, DocumentoApuradoR4010 e R4010RegistroDTO.  ↳ Foram desenvolvidas estruturas de dados internas para representar e manipular as informações do evento R-4010, facilitando a integração e o processamento.
- Desenvolvida a lógica de descarte de naturezas de rendimento não aplicáveis a pessoa física na apuração do R-4010.  ↳ O
---
🔧 Alterações Realizadas – NMTZ-11218 | PR #19075
Resumo das alterações
- Implementação completa do evento R-4010 da EFD-Reinf para pagamentos a pessoa física.  ↳ O sistema agora permite apurar, visualizar, enviar e gerenciar os eventos R-4010 referentes a pagamentos e créditos a pessoas físicas, conforme exigido pela EFD-Reinf.
- Criação do componente EventoR4010Component para a interface de usuário do evento R-4010.
- Ajuste na lógica de seleção e exclusão de beneficiários nos eventos R-4010 e R-4020, agrupando por CPF/CNPJ.  ↳ A seleção e exclusão de registros agora considera todos os eventos de um mesmo beneficiário (pessoa física ou jurídica) em conjunto, simplificando a gestão.
- Atualização dos modelos de dados (R4010EnvioResultado, R4010NotasFiscaisRequest, R4010Request, r4010Apuracao) para suportar o evento R-4010.
- Modificação dos modelos de dados (R4020EnvioResultado, R4020Request) para remover a natureza de rendimento do escopo de envio e resultado do R-4020.  ↳ O envio e o resultado do evento R-4020 agora são tratados por beneficiário (CNPJ) e não mais por natureza de rendimento individual.
- Inclusão de novas chaves de internacionalização (i18nService) para o evento R-4010, cobrindo labels, mensagens de sucesso, falha e avisos.
- Integração do evento R-4010 na listagem de eventos (spedReinf.evento.list.component) e no formulário de configuração (spedReinf.form.component) do SPED Reinf.
- Adição de endpoints no SpedReinfService para apuração (findApuracaoR4010) e envio (enviarR4010) do evento R-4010.
---
Resumo das alterações
- Adicionado o tipo de rendimento isento '12' à tabela RENDIMENTO_ISENTO.  ↳ Permite o registro de lucros e dividendos distribuídos conforme o § 3º do art. 6º-A da Lei nº 9.250/1995 na EFD-Reinf.
- Associada a natureza de rendimento '12001' (Lucro e dividendo) ao novo tipo de isenção '12'.  ↳ Garante que lucros e dividendos possam ser classificados com a nova isenção na EFD-Reinf.
- Habilitada a retenção de Imposto de Renda (IR) para a natureza de rendimento '12001'.  ↳ Permite que o evento R-4010 da EFD-Reinf inclua valores de rendimento tributável e IR retido para lucros e dividendos.
- Removida a associação da natureza de rendimento '10001' (trabalho com vínculo) com o tipo de isenção '5'.  ↳ Ajusta a classificação de rendimentos de trabalho com vínculo, descontinuando uma regra de isenção específica.
- Corrigido o campo PAIS_EXTERIOR_PJ para a natureza de rendimento '12001'.  ↳ Alinha a configuração da natureza de rendimento '12001' com o Anexo I da EFD-Reinf, definindo a informação de País Exterior PJ como facultativa.
---
Resumo das alterações
- Implementação do evento R-4010 da EFD-Reinf para pagamentos a pessoa física.  ↳ Foi adicionada uma nova funcionalidade para apurar e transmitir os dados de pagamentos e créditos a pessoas físicas, conforme exigido pela EFD-Reinf.
- Criação de componentes e modelos de dados específicos para o evento R-4010.  ↳ Foram desenvolvidas novas telas e estruturas de dados para gerenciar a visualização, seleção e envio dos registros do R-4010.
- Ajuste na lógica de seleção e exclusão de beneficiários para os eventos R-4010 e R-4020.  ↳ A forma como os beneficiários são selecionados e excluídos para transmissão ou exclusão foi padronizada, permitindo que todas as naturezas de rendimento de um mesmo beneficiário sejam tratadas em conjunto.
- Atualização do serviço SpedReinfService com métodos para apuração e envio do R-4010.  ↳ O sistema agora pode buscar os dados apurados e enviar os eventos R-4010 para a Receita Federal.
- Integração do evento R-4010 na listagem (SpedReinfEventoListComponent) e formulário de configuração (SpedReinfFormComponent) do SPED Reinf.  ↳ O novo evento R-4010 foi adicionado às telas principais do módulo SPED Reinf, permitindo sua seleção e visualização junto aos demais eventos.
- Adição de chaves de internacionalização (i18n) para textos relacionados ao R-4010.  ↳ Todos os novos textos e mensagens do evento R-4010 foram traduzidos e disponibilizados para diferentes idiomas no sistema.
- Refatoração dos modelos de dados e requisições do evento R-4020 para agrupar por CNPJ.  ↳ A estrutura de dados para o evento R-4020 foi simplificada, permitindo que os pagamentos a uma mesma pessoa jurídica sejam agrupados por CNPJ, em vez de por CNPJ e natureza de rendimento.
---
Resumo das alterações
- Implementa a apuração do evento R-4010 da EFD-Reinf para beneficiários pessoa física, com suporte às origens 1 (notas fiscais de entrada com IRRF) e 2 (lançamentos financeiros).  ↳ Permite que o sistema calcule e prepare os dados para o envio do evento R-4010, que detalha os rendimentos pagos a pessoas físicas sujeitos a retenção de Imposto de Renda.
- Adiciona lógica para descarte de naturezas de rendimento não aplicáveis a beneficiários pessoa física na apuração do R-4010.  ↳ Garante que apenas os rendimentos corretos sejam considerados para o R-4010, evitando erros de validação na Receita Federal.
- Implementa a comparação da apuração atual do R-4010 com o XML já enviado, identificando divergências.  ↳ Alerta o usuário quando um registro do R-4010 foi alterado no sistema após o envio para a Receita Federal, indicando a necessidade de retificação.
- Ajusta o XSD do evento R-4010 para flexibilizar restrições de elementos, permitindo valores opcionais e intervalos.  ↳ Adapta o esquema de validação do XML para aceitar variações válidas no preenchimento dos dados, conforme as regras da EFD-Reinf.
- Refatora a geração do ID do evento Reinf em ReinfUtils.gerarId para incluir um sequencial real e o CPF completo no ID de declarantes pessoa física.  ↳ Corrige um problema onde IDs duplicados eram gerados, causando rejeição de eventos pela Receita Federal.
- Remove o campo natRend dos DTOs R4020EnvioResultado e R4020RegistroEnvio.  ↳ Simplifica a estrutura de dados de envio do R-4020, alinhando-a com as necessidades de agrupamento do evento.
- Adiciona novos endpoints /gerarR4010 e /r4010/notas-fiscais no ReinfCertificadoController.  ↳ Permite que a interface do usuário interaja com as novas funcionalidades de apuração e envio do R-4010.
- Cria a interface RegistroSerieR4000 para padronizar o tratamento de registros dos eventos R-4010 e R-4020.  ↳ Facilita a manutenção e a extensão do código ao permitir que funções genéricas operem sobre ambos os tipos de eventos da série R-4000.
- Implementa a lógica de resolução do Fato Gerador para a Origem 2 do R-4010, considerando RECONHECIMENTO ou PAGAMENTO.  ↳ Garante que a data correta do evento (lançamento ou baixa) seja utilizada para a apuração, conforme a configuração da natureza de operação.
- Adiciona a enum TipoIsencaoR4010 com os códigos de isenção válidos para o R-4010, incluindo o novo código 12 (LUCROS_DIVIDENDOS_DISTRIBUIDOS).  ↳ Permite que o sistema categorize corretamente os rendimentos isentos, conforme as regras da EFD-Reinf.

## customfield_10049

Como preparar o cenário
O R-4010 declara pagamentos feitos a pessoa física, e a apuração busca em duas rotinas diferentes: Nota Fiscal de entrada e Lançamento Financeiro. Para o registro aparecer no card, o vínculo com a Natureza de Rendimento Sped Reinf precisa estar configurado — no cadastro do produto (origem nota fiscal) ou na Natureza de Operação (origem lançamento financeiro). Sem esse vínculo o documento simplesmente não é apurado, e isso é comportamento esperado.
Antes de começar
- Confirmar que a atualização de banco desta tarefa foi aplicada. Sem ela a natureza 12001 não tem o vínculo com a isenção 12 nem com o tributo IR, e o teste de dividendos (caso 7) falha por falta de cadastro, não por defeito.
- Em Configurações » Fiscal » Sped Reinf: certificado digital válido e Identificação do Ambiente em Produção Restrita, para não transmitir declaração real.
- Evento R-1000 (Informações do Contribuinte) já transmitido e aceito. Sem ele a Receita rejeita qualquer evento do período.
- Usar período de apuração de 01/2026 ou posterior — as regras de dividendos valem a partir dessa competência.
Cadastros a criar
- Pessoa A — pessoa física, com CPF válido de 11 dígitos.
- Pessoa B — pessoa jurídica, com CNPJ (usada apenas para confirmar que não aparece no R-4010).
- Produto P1 — no cadastro do item, campo Natureza de Rendimento Sped Reinf = 13002 (Locação/Sublocação).
- Produto P2 — sem Natureza de Rendimento preenchida.
- Natureza de Operação NO-1 (aba Lançamento Financeiro) — Natureza de Rendimento = 13002, Fato Gerador = Reconhecimento, sem Tipo de Isenção.
- Natureza de Operação NO-2 — Natureza de Rendimento = 13002, Fato Gerador = Pagamento, sem Tipo de Isenção.
- Natureza de Operação NO-3 — Natureza de Rendimento = 12001 (Lucro e Dividendo), Fato Gerador = Reconhecimento, Tipo de Isenção = Lucros e dividendos distribuídos.
Documentos a lançar (todos no mês escolhido para apuração)
- NF-1: nota fiscal de ENTRADA, Pessoa A, produto P1, valor 10.000,00. Na aba Retenções do item, informar Base de Cálculo IRRF 10.000,00 e IRRF 150,00.
- NF-2: nota de entrada, Pessoa B (PJ), produto P1, com IRRF — usada só para conferir que não aparece.
- NF-3: nota de entrada, Pessoa A, produto P2 (sem natureza), com IRRF — não deve aparecer.
- NF-4: nota de entrada, Pessoa A, produto P1, com IRRF, e depois CANCELADA — não deve aparecer.
- LF-1: lançamento financeiro, Pessoa A, NO-1, valor 5.000,00, com Valor IRRF 80,00, data do lançamento dentro do mês.
- LF-2: lançamento financeiro, Pessoa A, NO-2, valor 3.000,00, lançado no mês ANTERIOR e com baixa dentro do mês de apuração.
- LF-3: lançamento financeiro, Pessoa A, NO-3 (dividendos), valor 1.256,00, SEM Valor IRRF.
Para gerar o card: em ERP » Processos » Arquivos Digitais » Sped Reinf, informar o Período de apuração, marcar R-4010: pagamentos / créditos a Pessoa Física e clicar em Gerar.
---
Casos de teste
1. Período aberto e botão Fechar Período
Gerar o evento R-4010 para um período ainda não fechado. Esperado: a tela exibe o indicativo “Período aberto Mês/Ano” e o botão Fechar Período habilitado, no mesmo padrão dos demais eventos periódicos.
2. Card e controles
Esperado: card “R-4010: Pagamentos/créditos a pessoa física” exibido entre o R-2010 e o R-4020; permite retrair e expandir; cada linha tem checkbox; os botões Enviar e Excluir começam desabilitados (sem seleção) e Atualizar e Download permanecem disponíveis. Ao marcar um registro, Enviar habilita.
3. Origem 1 — nota fiscal de entrada com IRRF
Esperado: NF-1 aparece com Pessoa A, CPF, natureza 13002, Valor rendimento Bruto 10.000,00, Valor rendimento tributado 10.000,00 e Valor IRRF retido 150,00. Ao expandir, a linha do documento traz o número da nota, o Fato Gerador com a data de entrada e Indicativo isenção vazio (nota fiscal não gera isenção).
4. Origem 1 — documentos que não devem ser apurados
Esperado: NF-2 (pessoa jurídica), NF-3 (produto sem Natureza de Rendimento) e NF-4 (cancelada) não aparecem no card e não entram nos totais.
5. Origem 2 — Fato Gerador Reconhecimento
Esperado: LF-1 aparece na apuração do mês do lançamento, com Valor rendimento Bruto 5.000,00 e IRRF 80,00, independentemente de existir baixa. No detalhamento, o Fato Gerador mostra a data do lançamento e a coluna Nota fiscal mostra o código do lançamento.
6. Origem 2 — Fato Gerador Pagamento
Esperado: LF-2 aparece na apuração do mês da BAIXA (não no mês do lançamento), com o valor integral de 3.000,00 mesmo se a baixa for parcial, e o Fato Gerador mostra a data da baixa. Conferir também que o lançamento não aparece na apuração do mês anterior.
7. Dividendos — isenção 12 (Nota Técnica 02/2026)
Esperado: LF-3 aparece com Valor rendimento Bruto 1.256,00 e Valor do rendimento isento 1.256,00; os campos de tributado e IRRF ficam zerados. No detalhamento, Indicativo isenção = 12. Enviar o registro e conferir no XML baixado que existe o grupo rendIsento com tpIsencao 12 e vlrIsento 1256,00, e que vlrRendTrib e vlrIR não foram gerados.
8. Natureza incompatível com pessoa física
Alterar temporariamente o produto P1 (ou criar uma Natureza de Operação) apontando uma natureza do grupo 15, que é exclusiva de pessoa jurídica, e gerar o card. Esperado: o documento não aparece na listagem nem nos totais, e o sistema exibe uma mensagem de aviso nomeando a natureza que ficou de fora e orientando a revisar o cadastro. A apuração dos demais registros continua funcionando.
9. Agrupamento por Pessoa + Natureza de Rendimento
Com NF-1 e LF-1 (mesma Pessoa A, mesma natureza 13002) no mesmo período. Esperado: uma única linha retraída somando os dois documentos (Bruto 15.000,00 e IRRF 230,00) e, ao expandir, duas linhas de detalhe, cada uma com seus próprios valores e datas de fato gerador.
10. Envio e status do registro
Selecionar um ou mais registros e clicar em Enviar. Esperado: o XML é gerado e transmitido com o certificado da empresa; a legenda de status do registro passa a refletir o retorno da Receita (em processamento e, depois de Atualizar, enviado ou rejeitado); ao expandir, aparece o Recibo de entrega com data e hora. Em caso de rejeição, o motivo é exibido no lugar do recibo. Conferir que os valores do XML são iguais aos exibidos em tela.
11. Retificação automática no segundo envio
Com um registro já enviado e aceito, selecioná-lo e enviar novamente. Esperado: o sistema pede confirmação de retificação e, ao confirmar, transmite com indicativo de retificação e o número do recibo da entrega anterior — sem o usuário informar o recibo. Conferir no XML que indRetif = 2 e nrRecibo está preenchido.
12. Registro alterado depois do envio
Com um registro já enviado e aceito, alterar o valor do documento de origem (por exemplo, o Valor IRRF do lançamento) e clicar em Atualizar. Esperado: o registro fica destacado, indicando que os valores apurados não são mais os declarados, e permite reenvio como retificação. Depois do reenvio aceito, o destaque desaparece.
13. Download do XML
Esperado: com um registro transmitido selecionado, o Download baixa o XML avulso; com dois ou mais selecionados, baixa um arquivo .zip contendo um XML por registro.
14. Exclusão do evento (R-9000)
Selecionar registros já enviados e aceitos e usar o botão de exclusão. Esperado: o sistema pede confirmação e transmite um R-9000 por registro; após o processamento na Receita e um Atualizar, os registros passam a constar como excluídos na legenda. Registros ainda não enviados não habilitam o botão.
15. Fechamento do período
Com pelo menos um registro do R-4010 ainda não enviado (ou rejeitado, ou em processamento), tentar Fechar Período. Esperado: o fechamento é bloqueado com mensagem indicando o beneficiário e a natureza pendentes. Depois de todos os registros aceitos, o fechamento conclui e a tela passa a indicar período fechado, com as ações de envio e exclusão desabilitadas. Se o R-4020 também estiver na tela, a validação considera as duas séries.
---
Fora do escopo desta validação
- Consolidação pela matriz: a apuração e o envio são pela filial logada. Em empresa com várias filiais, é preciso entrar em cada uma.
- Pagamento de dividendos que ultrapasse R$ 50.000,00 no mês com parte isenta e parte tributada no mesmo lançamento: não há campo para informar a divisão, então o sistema declara o que estiver lançado.
- Beneficiário residente no exterior.
- Tipos de isenção 6 e 99: se configurados, o valor é declarado apenas como rendimento bruto e o card exibe aviso — comportamento esperado nesta etapa.

## customfield_10050

Caso de testes 01 - Exibir indicativo de período aberto ao gerar o evento R-4010
```
Dado que informo a Data Inicial do período de apuração 
  Quando seleciono o evento "R-4010: Pagamentos / Créditos a Pessoa Física" e clico em "Gerar" 
  Então o sistema deve redirecionar para a tela do evento 
  E deve exibir o indicativo "Período aberto Mês/Ano" 
  E o botão "Fechar Período" deve estar habilitado
```
- Tela inicial:
[conteúdo visual omitido — ver página/tarefa original]
- Tela de envio:
[conteúdo visual omitido — ver página/tarefa original]
 Caso de teste 02 - Card do R-4010 exibido com estrutura e controles padrão
```
Quando gero o evento R-4010 para um período com registros apurados
    Então o card "R-4010 Pagamentos/créditos a pessoa física" deve ser exibido
    E o card deve permitir retrair e expandir
    E cada registro deve possuir um checkbox de seleção individual
    E o botão "Enviar" deve estar desabilitado
    E os botões "Atualizar" e "Download" devem estar habilitados
```
[conteúdo visual omitido — ver página/tarefa original]
  Caso de teste 03 - Habilitar o botão Enviar após seleção de um registro
```
 Dado que o card R-4010 está exibido com ao menos um registro
    Quando marco o checkbox de um registro
    Então o botão "Enviar" deve ficar habilitado
```
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 04 - Enviar um registro selecionado
```
 Dado que selecionei um registro do card R-4010
    Quando clico no botão "Enviar"
    Então o sistema deve gerar o XML do registro
    E transmitir utilizando o certificado digital da empresa logada
    E salvar o arquivo XML enviado
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 05 - Download de múltiplos registros compactado em zip
```
   Dado que selecionei dois ou mais registros já transmitidos
    Quando clico no botão "Download"
    Então o sistema deve baixar um arquivo .zip contendo um XML por registro
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 06 - Apurar NF de entrada de pessoa física com Natureza de Rendimento e IRRF
```
Dado uma nota fiscal de entrada da Pessoa A, com CPF válido de 11 dígitos
    E um item com "Natureza de Rendimento Sped Reinf" preenchida
    E valor de IRRF informado na aba "Retenções"
    Quando gero a apuração do R-4010 para o período de entrada da nota
    Então o registro deve aparecer no card com o Valor Rendimento Bruto igual ao total da nota
    E o Valor IRRF Retido igual ao valor informado na aba Retenções
```
- NF 996:
[conteúdo visual omitido — ver página/tarefa original]
- Apuração referente ao mês 08/2026:
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 07 - Declarar IRRF integralmente no mês de entrada mesmo com parcelamento
```
 Dado uma NF de entrada emitida em Junho/2026, valor R$ 5.000,00, parcelada em 2x
    E IRRF de R$ 75,00 informado na aba Retenções
    Quando apuro o R-4010 para Junho/2026
    Então o Valor IRRF Retido deve ser R$ 75,00 integralmente em Junho/2026
```
- NF 123:
[conteúdo visual omitido — ver página/tarefa original]
- Duplicatas geradas:
[conteúdo visual omitido — ver página/tarefa original]
- Apuração com IRRF retido declarado integralmente:
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 08 - Apurar lançamento com Fato Gerador = Reconhecimento
```
Dado um lançamento financeiro da Pessoa A em Maio/2026, com baixa em Junho/2026
    E a Natureza de Operação vinculada com Natureza de Rendimento e Fato Gerador "Reconhecimento"
    Quando apuro o R-4010
    Então o lançamento deve constar na apuração de Maio/2026
```
Caso de teste 09 - Apurar lançamento com Fato Gerador = Pagamento
```
Dado um lançamento financeiro da Pessoa A em Maio/2026, com baixa em Junho/2026
    E a Natureza de Operação vinculada com Natureza de Rendimento e Fato Gerador "Pagamento"
    Quando apuro o R-4010
    Então o lançamento deve constar na apuração de Junho/2026, mês da baixa
    E não deve constar na apuração de Maio/2026
```
 Caso de teste 10 - Declarar valor integral do lançamento mesmo com baixa parcial
```
Dado um lançamento financeiro no valor de R$ 3.000,00 com Fato Gerador "Pagamento"
    E baixa parcial ocorrida dentro do período de apuração
    Quando apuro o R-4010
    Então o Valor Rendimento Bruto declarado deve ser R$ 3.000,00, valor integral do lançamento
```
Caso de teste 11 - Lançamento sem retenção de IRRF é apurado normalmente
```
Dado um lançamento financeiro de Pessoa Física com Natureza de Rendimento configurada
    E sem valor informado no campo Valor IRRF
    Quando apuro o R-4010
    Então o registro deve aparecer no card com o Valor IRRF Retido zerado
    E o Valor Rendimento Bruto preenchido normalmente
```
Caso de teste 12 - Lançamento sem Natureza de Rendimento configurada não é apurado
```
   Dado um lançamento financeiro cuja Natureza de Operação não possui Natureza de Rendimento configurada
    Quando apuro o R-4010
    Então o lançamento não deve aparecer no card nem compor os totais
```
Caso de teste 13 - Agrupar documentos por Pessoa + Natureza de Rendimento
```
Dado uma NF de entrada e um lançamento financeiro da mesma Pessoa A
    E ambos com a mesma Natureza de Rendimento "13002"
    E dentro do mesmo período de apuração
    Quando apuro o R-4010
    Então deve ser exibida uma única linha retraída para a Pessoa A + natureza 13002
    E os valores de Bruto e IRRF devem ser a soma dos dois documentos
    E ao expandir o registro devem aparecer duas linhas de detalhamento, uma por documento
```
Caso de teste 14 - Natureza incompatível com beneficiário Pessoa Física é descartada e avisada
```
Dado um documento vinculado a uma Natureza de Rendimento exclusiva de Pessoa Jurídica (ex.: grupo 15)
    Quando apuro o R-4010
    Então o documento não deve aparecer na listagem nem nos totais
    E o sistema deve exibir um aviso nomeando a natureza descartada e orientando a correção do cadastro
    E a apuração dos demais registros deve continuar normalmente
```
- NF 335:
[conteúdo visual omitido — ver página/tarefa original]
- Natureza de rendimento incompatível com o R-4010:
[conteúdo visual omitido — ver página/tarefa original]
- Evento não é listado com os demais e uma mensagem de aviso aparece para alertar o usuário.
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 15 - Gerar um XML por beneficiário (CPF) agrupando por Natureza de Rendimento
```
 Dado registros apurados para a Pessoa A com mais de uma Natureza de Rendimento no período
    Quando envio o(s) registro(s) selecionado(s)
    Então deve ser gerado um XML por CPF, contendo todos os pagamentos agrupados por natRend
    E o campo perApur deve corresponder ao período selecionado na tela
```
Caso de teste 16 - Omitir vlrRendTrib e vlrIR quando não houver IRRF retido
```
Dado um lançamento financeiro sem valor de IRRF retido
    Quando o XML do R-4010 é gerado para esse registro
    Então apenas a tag vlrRendBruto deve ser montada com o valor do documento
    E as tags vlrRendTrib e vlrIR não devem ser geradas no XML
```
Caso de teste 17 - Gerar vlrRendTrib e vlrIR quando houver retenção e a natureza permitir IR
```
Dado um documento de origem com IRRF retido
  E com Natureza de Rendimento que permite retenção de IR conforme a Tabela 01
  Quando o XML do R-4010 é gerado
  Então a tag <vlrRendTrib> deve conter o valor tributável apresentado na tela
  E a tag <vlrIR> deve conter o valor do IRRF apresentado na tela
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 18 - Declarar dividendos com isenção 12 (natureza 12001), conforme NT 02/2026
```
Dado um lançamento financeiro de Pessoa Física com Natureza de Rendimento "12001"
    E Tipo de Isenção "12 - Lucros e dividendos distribuídos" configurado
    E sem valor de IRRF retido
    Quando apuro e envio o R-4010
    Então o registro deve exibir em tela o Valor Rendimento Isento igual ao valor do lançamento
    E o Indicativo isenção deve ser "12"
    E o XML gerado deve conter o grupo rendIsento com tpIsencao=12 e vlrIsento igual ao valor declarado
    E as tags vlrRendTrib e vlrIR não devem ser geradas
```
Caso de teste 19 - XML deve ser válido contra o XSD oficial e assinado digitalmente
```
 Dado um ou mais registros selecionados para envio
    Quando o sistema gera e transmite o XML
    Então o XML deve ser válido contra o schema R-4010-evt4010PagtoBeneficiarioPF-v2_01_02_B.xsd (versão republicada em 14/05/2026)
    E deve estar assinado digitalmente com o certificado da empresa antes da transmissão
    E os valores do XML devem ser idênticos aos exibidos em tela
```
Verificação
Tela
XML
Bate?
CPF do beneficiário
02113239930 (Elias Schmitz)
02113239930
✅
Nota fiscal / Fato Gerador
6969 · 04/08/2026
dtFG=2026-08-04
✅
Valor rendimento Bruto
R$ 1.550,22
1550,22
✅
Valor rendimento tributado
R$ 1.550,22
1550,22
✅
Valor IRRF retido
R$ 23,25
23,25
✅
Valor rendimento isento
R$ 0,00
(tag ausente, correto — sem rendIsento)
✅
Status
Verde "Enviado com sucesso"
—
✅
Recibo de entrega
2740660-02-4010-2608-2740660
—
✅ evidência de aceite pela RFB
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 20 - Retificação automática no reenvio de um registro já aceito
```
Dado um registro do R-4010 já enviado e aceito, com recibo vigente
    Quando seleciono o mesmo registro (Pessoa + Natureza) e envio novamente
    Então o sistema deve enviar o evento com indRetif = 2
    E o número do recibo da entrega anterior deve ser preenchido automaticamente, sem intervenção do usuário
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 21 - Envio em lote não atômico
```
Dado múltiplos registros selecionados, sendo um deles inválido para transmissão
    Quando clico em "Enviar"
    Então a falha desse registro não deve impedir a transmissão dos demais
    E o retorno deve identificar individualmente qual registro falhou e o motivo
```
[conteúdo visual omitido — ver página/tarefa original]
Caso de teste 22 - Bloquear fechamento de período com pendências no R-4010 ou R-4020
```
Dado que existe ao menos um registro do R-4010 ainda não enviado, rejeitado ou em processamento
    Quando tento "Fechar Período"
    Então o fechamento deve ser bloqueado  
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]

## customfield_10051

Análise técnica — R-4010 (Pagamentos/créditos a pessoa física)
Repositórios impactados: sped (apuração, XML e envio) e nimitz (card/tela). Não há migration: TipoEventoReinf.R4010, o ENUM RETORNO_EVENTO_REINF.TIPO_EVENTO_REINF, as classes JAXB do R-4010 e o XSD R-4010-evt4010PagtoBeneficiarioPF-v2_01_02_B.xsd já existem no sistema, e a apuração apenas lê tabelas já existentes.
Estimativa de desenvolvimento: 56 horas (faixa 50–62 h). Detalhamento no final.
---
1. Backend — apuração (2 origens)
Origem
Artefatos
Regra
1 — NF de entrada
buscaR4010Origem1.sql, NotaFiscalR4010Origem1, ApuradorOrigem1R4010
Pessoa física (CPF 11 dígitos), item com Natureza de Rendimento e IRRF na aba Retenções; agrupa por nota + natureza; dtFG = Data Entrada/Saída; notas canceladas/denegadas/inutilizadas fora
2 — Lançamento financeiro
buscaR4010Origem2.sql, LancamentoR4010Origem2, ApuradorOrigem2R4010
Pessoa física, Natureza de Operação com Natureza de Rendimento configurada; dtFG conforme Fato Gerador (Reconhecimento = data do lançamento; Pagamento = data da baixa no período); valor = Valor do Lançamento integral, mesmo parcelado
Os documentos das duas origens são agrupados por Pessoa + Natureza de Rendimento e devolvidos pelo endpoint POST /reinf/r4010/notas-fiscais em R4010ApuracaoDTO (registros + avisos não bloqueantes da tela).
2. Backend — XML, envio e ciclo de vida
- R4010Base + R4010ToXmlConversor, com validação contra o XSD nos testes automatizados e conferência campo a campo com a planilha do requisito 3.3.
- POST /reinf/gerarR4010: geração, assinatura com o certificado da empresa e transmissão em lote não atômico — a falha de um registro não derruba os demais.
- Retificação automática: quando já existe recibo vigente para o registro (mesma Pessoa + Natureza no período), o evento é enviado com indRetif = 2 e o número do recibo anterior, sem intervenção do usuário.
- Status, protocolo, recibo e motivo de rejeição por registro; exclusão via R-9000; fechamento do período estendido para considerar o R-4010 (validarPendenciasR4000 + mensagens do R-4099 generalizadas para a série R-4000).
3. Frontend
Card eventoR4010 no padrão do R-4020, com paginação, seleção múltipla e botões Enviar / Atualizar / Download / Excluir no painel.
- Retraído: Pessoa · CPF · Natureza de rendimento · Valor rendimento Bruto · Valor rendimento tributado · Valor IRRF retido · Valor do rendimento isento.
- Expandido: recibo/data-hora/motivo de rejeição + uma linha por documento: Nota fiscal (ou código do lançamento) · Fato Gerador · Bruto · Tributado · IRRF retido · Indicativo isenção · Valor isento.
- Checkbox "R-4010: pagamentos / créditos a Pessoa Física" na tela Gerar eventos e integração com o indicativo/fechamento de período.
4. Validações da Tabela 01 (VIASOFT.NATUREZA_RENDIMENTOS)
A Tabela 01 do Anexo I da EFD-Reinf já está cadastrada no sistema e é a chave de validação do evento — o XML é rejeitado pela RFB se ela não for respeitada. Quatro regras entram na apuração:
- Natureza aplicável a pessoa física — só entram naturezas com País Exterior PF diferente de "Não se aplica". As demais (o grupo 15, por exemplo, que é de rendimentos pagos a PJ) são descartadas e o card exibe aviso nomeando as naturezas envolvidas.
- Rendimento tributável e IRRF — vlrRendTrib e vlrIR só são enviados quando a natureza tem "IR" na coluna Tributo e houve IRRF retido.
- Isenção — tpIsencao limitado aos códigos aceitos pelo leiaute e permitidos para aquela natureza; vlrIsento maior que zero e nunca maior que o rendimento bruto.
- Dividendos (12001) — natureza sem tributo e sem isenção permitida: o pagamento é declarado apenas em vlrRendBruto + dtFG.
5. Decisões técnicas tomadas na análise (28/07/2026)
#
Tema
Decisão
A-01
Tipo de Isenção 12 (Lucros/Dividendos distribuídos)
O código não existe no leiaute nem no XSD da EFD-Reinf. Ele continua disponível no cadastro (usado por outros fluxos), mas é suprimido apenas na geração do R-4010, com aviso na tela. Dividendos isentos são declarados só no rendimento bruto
A-02
Natureza incompatível com beneficiário PF
Filtrar a apuração pela Tabela 01 e avisar o usuário quando houver documento descartado, indicando onde corrigir o cadastro
A-03
Rendimento tributado / IRRF
Valor do Lançamento em vlrRendTrib somente quando a natureza tem IR e houve retenção; nos demais casos os dois campos são omitidos
A-05
Consolidação pela matriz
Mantido o comportamento do R-4020 (apuração e envio pela filial corrente) — dívida registrada, ver item 6
A-06
Envio de registros
Mantido o comportamento do R-4020: envio em lote de vários registros selecionados, cada Pessoa + Natureza gerando um evento independente com protocolo próprio (necessário para a exclusão via R-9000) — dívida registrada
A-11
Planilha e protótipos
Conferidos campo a campo: nenhum campo novo e nenhuma diferença de estrutura em relação ao que já estava previsto
6. Dívidas assumidas e divergências com o texto do requisito
Pontos em que a implementação não seguirá o texto literal da especificação, todos por prevalência do leiaute oficial ou por alinhamento com o R-4020 já em produção:
- Consolidação pela matriz (critério 4.5) — não será implementada nesta fase. A apuração e o envio continuam pela filial corrente, como no R-4020; consolidar apenas no R-4010 criaria dois comportamentos diferentes na mesma tela. Quando for priorizado, deve valer para a série R-4000 inteira (+6 h só a parte do R-4010).
- "Permitir envio de apenas um registro por vez" (requisito 3.2) — substituído por envio em lote, decisão já aplicada ao R-4020. A granularidade continua sendo de um evento por Pessoa + Natureza.
- Rendimento tributado (requisito 3.2) — o texto pede o Valor do Lançamento "independente do fato gerador", mas o leiaute só permite vlrRendTrib quando a natureza tem IR. Prevalece o leiaute (A-03).
- Protótipo × Tipo de Isenção 12 — o protótipo exibe dividendos com indicativo de isenção 12 e valor isento preenchido. Como o código não existe no leiaute, na tela real esses lançamentos aparecerão com valor isento zerado e um aviso explicativo.
- Exclusão de registros — o protótipo traz lixeira por linha; será usado o padrão atual dos cards da Reinf (exclusão em lote pelo painel).
7. Pontos a confirmar com Requisitos/Fiscal (não bloqueiam o início do desenvolvimento)
- Isenções 99 e 6 — exigem "Descrição do rendimento" e "Data do laudo", que não têm campo de origem hoje: ficam de fora desta fase ou entram novos campos de cadastro?
- Beneficiário no exterior — a planilha prevê preencher o nome do beneficiário quando o país da pessoa é "Exterior"; isso é um sub-escopo completo do leiaute (grupo de pagamento ao exterior) e a recomendação é tratá-lo em tarefa separada.
- Ratificação — dividendos isentos declarados apenas como rendimento bruto (A-01) e lançamento com natureza tributável mas sem retenção declarado apenas como bruto (A-03).
- Ajustes de redação no requisito, herdados do R-4020: menção ao "XML do R-4020" no 3.3, "extrair o CPF (somente CNPJ)" e a citação de PIS/COFINS/CSLL, que não se aplicam a pessoa física neste evento.
8. Estimativa de desenvolvimento
Fase
Item
Horas
Backend
Origem 1 (query + apurador + testes)
4
Backend
Origem 2 (query + apurador com isenção + testes)
6
Backend
DTOs, agrupamento, endpoint de apuração
5
Backend
Validações da Tabela 01 + mensagens
4
Backend
Montagem e conversão do XML
6
Backend
Envio (lote, retificação, assinatura, persistência)
5
Backend
Status por registro, exclusão R-9000, fechamento R-4099
4
Backend
Testes automatizados (XML × XSD e apuradores)
5
Frontend
Card, models, service e mensagens
9
Frontend
Integração na tela (Gerar eventos, lista, fechamento)
3
Validação
Homologação e transmissão real
5
Total
 
56
Faixa: 50–62 h. Fora deste total: consolidação pela matriz (+6 h), caso o critério 4.5 seja reaberto.
Comparativo: o R-4020 (PJ) consumiu ~28 h na Parte 2, tendo três origens e rateio proporcional. O R-4010 tem uma origem a menos e herda toda a infraestrutura já pronta (XSD, assinatura, envio, status, R-9000, R-4099, download), mas acrescenta o grupo de rendimentos isentos, o rendimento tributável e as validações da Tabela 01.

## customfield_10082

⚠️ Aprovado com ressalvas — Revisão de Código | NMTZ-11218 | PRs: #924, #6560, #11287, #19075
A implementação cobre todos os requisitos funcionais principais do evento R-4010 da EFD-Reinf, incluindo apuração, agrupamento, geração/transmissão do XML, integração com tela e regras de negócio; porém, há requisitos parcialmente atendidos devido à ausência de consolidação pela matriz e pequenas divergências de escopo em relação à descrição.
---
Requisitos e regras de negócio
- Exibir indicativo de período aberto ao selecionar o evento R-4010 e clicar em Gerar, com botão "Fechar Período" habilitado: ✅ Atendido
- → ReinfServiceImpl.java: lógica de fechamento de período e integração com série R-4000
- → spedReinf.form.component.html: integração do card R-4010 com controles de período
- Implementar card "R-4010 Pagamentos/créditos a pessoa física" na tela, com retração/expansão, checkbox individual, botões Enviar (habilitado após seleção), Atualizar, Download (.zip para múltiplos), e seleção de apenas um registro por vez para envio: ✅ Atendido
- → eventoR4010.component.html: estrutura do card, controles de seleção, botões
- → spedReinf.evento.list.component.html: integração do card R-4010 na tela principal
- → spedReinf.service.ts: lógica de envio, atualização e download
- Apuração Origem 1 — Notas Fiscais de Entrada com retenção de IRRF (Pessoa Física, item com Natureza de Rendimento, valor de IRRF, não cancelada, fato gerador = data de entrada, valor declarado integralmente no mês): ✅ Atendido
- → buscaR4010Origem1.sql: query para buscar NFs de entrada válidas
- → ApuradorOrigem1R4010.java: lógica de apuração, agrupamento e regras de negócio
- → NotaFiscalR4010Origem1.java: DTO de origem
- Apuração Origem 2 — Lançamentos Financeiros (Pessoa Física, Natureza de Operação com Natureza de Rendimento, Fato Gerador = Pagamento ou Reconhecimento, valor do lançamento integral, IRRF opcional, valor isento conforme regras): ✅ Atendido
- → buscaR4010Origem2.sql: query para buscar lançamentos financeiros válidos
- → ApuradorOrigem2R4010.java: lógica de apuração, agrupamento, regras de isenção
- → LancamentoR4010Origem2.java: DTO de origem
- Agrupamento e totalização dos registros por Pessoa + Natureza de Rendimento, com linha retraída (totais) e expandida (detalhamento por documento), valores somados corretamente, e consolidação pela matriz quando evento for gerado pela matriz: ⚠️ Parcial – consolidação pela matriz não implementada, apenas pela filial corrente (admitido no resumoDev)
- → R4010RegistroDTO.java: estrutura de agrupamento
- → ReinfServiceImpl.java: agrupamento e totalização dos registros
- Montagem do XML R-4010 por beneficiário (CPF) no período de apuração, agrupando pagamentos por natRend, campos perApur, dtFG, vlrRendBruto, vlrIR, vlrRendTrib, vlrIsento conforme regras, XML válido contra XSD, assinado digitalmente antes da transmissão: ✅ Atendido
- → R4010ToXmlConversor.java: montagem do XML, formatação, regras de omissão de campos
- → R-4010-evt4010PagtoBeneficiarioPF-v2_01_02_B.xsd: schema atualizado
- → ReinfServiceImpl.java: lógica de transmissão, assinatura e validação
- Retificação automática: envio como retificação quando já existe recibo vigente para o registro (CPF + natureza), sem intervenção do usuário: ✅ Atendido
- → ReinfServiceImpl.java: lógica de busca de recibo vigente e ajuste de indRetif/nrRecibo
- Status por registro no card (pendente, em processamento, rejeitado, excluído, enviado), reconsulta automática dos eventos em processamento, marcação de excluído quando o R-9000 é aceito, sinalização de registro alterado após envio: ✅ Atendido
- → ReinfServiceImpl.java: aplicação de status, reconsulta, exclusão e detecção de alteração
- → DivergenciaR4010.java: comparação da apuração atual com XML enviado
- Fechamento do período (R-4099) bloqueado quando houver registro do R-4010 ou do R-4020 rejeitado, em processamento ou não enviado: ✅ Atendido
- → ReinfServiceImpl.java: validação de pendências para fechamento do período
- Fora desta etapa: consolidação pela matriz, limite de R$ 50.000,00 para dividendos, beneficiário no exterior, grupos do leiaute não utilizados (dependentes, deduções, RRA, processos, operadora de saúde, pagamentos ao exterior): ⚠️ Parcial – funcionalidades explicitamente não implementadas nesta etapa (admitido no resumoDev)
- → ReinfServiceImpl.java: ausência de lógica para consolidação pela matriz e outros pontos citados
---
🗄️ Banco de dados e migrations
- [MÉDIO] buscaR4010Origem1.sql, buscaR4010Origem2.sql: queries utilizam LEFT JOIN e GROUP_CONCAT, que são específicos de MySQL/MariaDB; se houver intenção de portabilidade para outros bancos, pode haver incompatibilidade → sugerir documentar dependência de engine ou adaptar para outros SGBDs se necessário
---
⚙️ Backend e orientação a objetos
- [MÉDIO] ReinfServiceImpl.java: lógica de consolidação pela matriz não implementada, apesar de constar na descrição da issue (admitido no resumoDev como dívida técnica) → sugerir alinhar com requisitos/fiscal e planejar implementação futura ou ajustar documentação para refletir o comportamento real
