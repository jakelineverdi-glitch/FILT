---
chave: NMTZ-11468
tipo: Melhoria
area: fiscal
status: EM_ANDAMENTO
extraido_em: 2026-08-06
---

# NMTZ-11468 — Snapshot do Jira

> Gerado por `scripts/criar_pasta_tarefa.py` a partir do `jira_adapter`.
> Isto é um retrato do momento da extração — para o estado atual da
> tarefa, consulte o Jira diretamente. Rode com `--atualizar-jira` para
> regravar este arquivo com um snapshot mais recente.

## summary

FISCAL - Implementação da SMEPA/MS

## description

1 - Rotina(s)
1.1 - Envio SMEPA-MS 
- Caminho: ERP>>Processos>>Arquivos Digitais>>SMEPA-MS
- Regra de negócio: Esta rotina existe para que o usuário fiscal de empresas estabelecidas no Mato Grosso do Sul possa enviar a declaração mensal de estoque de sementes (SMEPA-MS) ao Sistema de Gestão de Informações da SEFAZ-MS diretamente pelo sistema, assim centralizando o processo e eliminando a necessidade de acesso a portais externos do governo estadual.
- Pré-requisitos: Para utilizar esta rotina, é necessário: 
- Cliente com ao menos uma filial localizada no estado do Mato Grosso do Sul;
- Chave de Acesso SMEPA-MS cadastrada na filial;
- Mercadorias com código de produto SMEPA-MS vinculado;
- Movimentação de estoque de sementes escrituradas no período de referência. 
- Como usar: <Link do manual>
1.2 - Arquivos Digitais 
- Caminho: ERP>>Configurações>>Fiscais>>Arquivos Digitais
- Regra de negócio: Esta rotina existe para que o usuário fiscal realize as devidas configurações referentes a obrigações estaduais ou federais antes de gerar os arquivos. 
- Pré-requisitos: Para utilizar está rotina, é necessário: 
- Possuir obrigações estaduais ou federais a serem entregues.
- Como usar: <Link do Manual>
2 - História de usuário 
Como um usuário fiscal de uma empresa do setor agropecuário do Mato Grosso do Sul, eu quero enviar a declaração mensal de estoque de sementes SMEPA-MS diretamente pelo sistema para que o processo seja automatizado, centralizado e rastreável, sem necessidade de acesso a portais externos do governo estadual. 
3 - Requisitos 
3.1 - Criar menu "Arquivos Digitais" com configuração da SMEPA/MS
- Descrição: Neste requisito deve ser criado um novo menu chamado "Arquivos Digitais" dentro de Configurações Fiscais (ERP>>Configurações>>Fiscal>>Arquivos Digitais). O menu é de uso geral — serve como ponto único de configuração para todas as obrigações acessórias, estaduais e federais, que o sistema vier a suportar. Ao abrir o menu, o sistema exibe as obrigações já configuradas para os estabelecimentos do usuário. Ao clicar em Novo, o usuário visualiza um campo de seleção com as obrigações disponíveis para aquela filial. Ao selecionar uma obrigação, um card é exibido abaixo com os campos específicos daquela obrigação. Ao salvar, a configuração fica vinculada à filial selecionada.
- Regra de exibição das obrigações disponíveis: 
- Obrigações federais (ex.: MIT) aparecem no seletor para todas as empresas, independentemente da UF;
- Obrigações estaduais aparecem no seletor apenas quando a UF da filial selecionada corresponde ao estado da obrigação;
- SMEPA/MS é uma obrigação estadual do Mato Grosso do Sul — só aparece como opção quando a filial selecionada tiver UF = MS.
- Funcionalidades: 
- Listar as obrigações já configuradas, agrupadas por filial, exibindo o tipo de obrigação e o ambiente configurado
- Ao clicar em Novo:
- Após selecionada a filial, exibir campo de seleção Obrigação com as opções disponíveis filtradas pela UF da filial (obrigações federais sempre visíveis; obrigações estaduais apenas quando a UF coincidir);
- Ao selecionar SMEPA/MS, expandir um card com o campo:
- Chave de Acesso (CHVSMEPA) — credencial fornecida pela IAGRO-MS, campo texto;
- Validar que não exista outra configuração ativa para a mesma filial e o mesmo tipo de obrigação;
- Permitir editar e inativar configurações existentes.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Dependência: Nenhuma.
3.2 - Adicionar campo “Código Produto SMEPA/MS no cadastro do Item
- Descrição: Neste requisito deve ser adicionada uma nova aba chamada “SMEPA/MS” dentro do card “Dados Adicionais” no cadastro do Item. Dentro dessa aba, o usuário informa o código do produto conforme o catálogo oficial da SMEPA/MS. Esse código é obrigatório para que o sistema consiga montar e enviar a declaração corretamente. 
- Funcionalidades: 
- Adicionar a aba “SMEPA/MS” no card “Dados Adicionais” no cadastro do Item;
- Dentro da aba deve exibir o campo: “Código Produto SMEPA/MS” para o usuário preencher;
- A aba SMEPA/MS e o campo Código Produto SMEPA/MS devem ser habilitados apenas quando a UF da filial seja = MS, para outras UFs não deve ser mostrada. 
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Dependência: Nenhuma 
3.3 - Determinar automaticamente a posse do estoque e a pessoa terceira 
- Descrição: Neste requisito deve ser implementada a lógica automática que determina, para cada item do inventário, o “Indicador de propriedade do estoque” (INDPROP) exigido pela SMEPA/MS  e, quando aplicável, a “Identificação de pessoa terceira”(IDPESSPROP). Nenhum campo novo precisa ser criado na tela de inventário - os dados são derivados de informações já existentes no sistema. 
- Funcionalidades: 
- INDPROP — derivado de `TIPO_SALDO_ESTOQUE`:
TIPO_SALDO_ESTOQUE
INDPROP
Significado
FISICO 
0
Estoque físico próprio do declarante
EM TERCEIROS 
1
Mercadoria do declarante em poder de terceiros 
DE TERCEIROS 
2
Mercadoria de terceiros em poder do declarante 
- DPESSPROP — buscado via notas fiscais (somente quando INDPROP = 1 ou 2)
- O sistema navega pelo seguinte caminho no banco de dados para identificar a pessoa terceira:
- Para cada item do inventário, o sistema obtém o identificador do item (ID_ITEM) navegando INVENTARIO_CONTAGEM → ITEM_FILIAL → ITEM, e utiliza esse ID_ITEM como parâmetro para reaproveitar o mecanismo já existente no Nimitz EstoqueTerceirosRepositoryImpl.findTerceiroComEstoque(codigoItem).
- Esse método navega, a partir do ID_ITEM recebido por parâmetro: ESTOQUE_MOVIMENTO → ESTOQUE_MOVIMENTO_NOTA_FISCAL_ITEM → NOTA_FISCAL_ITEM → NOTA_FISCAL → NATUREZA_OPERACAO_FILIAL → NATUREZA_OPERACAO → TIPO_NATUREZA_OPERACAO (filtrando os tipos de natureza de operação de remessa/retorno em depósito de terceiros) → ITEM_FILIAL → ITEM (confirmando o mesmo ID_ITEM) → PESSOA (via NOTA_FISCAL.ID_PESSOA=IDPESSPROP), retornando a nota fiscal mais recente (ORDER BY NOTA_FISCAL.DATA_EMISSAO DESC) que satisfaça o filtro.
NATUREZA DE OPERAÇÃO
TIPO 
INDPROP
Remessa de mercadoria para depósito em terceiros 
Saída 
1
Retorno de Mercadoria depositada em terceiros
Entrada
1
Remessa Mercadoria Depósito de TerceirosSaída
Saída 
2
Retorno de Remessa Depósito de Terceiros
Entrada
2
- O sistema busca a nota fiscal mais recente que satisfaça o filtro e usa a pessoa dessa nota como IDPESSPROP. Essa lógica reutiliza o mesmo mecanismo já existente em EstoqueTerceirosRepositoryImpl.findTerceiroComEstoque(), usado pelo Registro H010 do SPED Fiscal.
- Pessoa terceira não localizada: 
- Quando INDPROP = 1 ou INDPROP = 2 e a busca via notas fiscais não retorna nenhuma pessoa (IDPESSPROP não localizado), o sistema impede o envio da declaração para o estabelecimento em questão. A tela de transmissão (requisito 3.4) deve exibir mensagem clara indicando o item e o período para os quais a pessoa terceira não foi identificada, permitindo que o usuário regularize a nota fiscal de origem antes de tentar transmitir novamente.
- Protótipo: Não se aplica.
- Dependência: Nenhuma.
3.4 - Criar consulta de dados SMEPA-MS
- Descrição: Neste requisito deve ser criada a consulta nativa dessa rotina, a fonte de dados deve ser a tabela INVENTÁRIO, essa consulta retorna os dado de estoque de sementes agrupados por CODPRODSMEPA para o período informado e é o insumo principal para a montagem do payload JSON do requisito 3.5.
- Funcionalidades: 
- Consulta parametrizada por estabelecimento e mês/ano de referência;
- Lê os registros do Inventário do Filt e retorna os totais por produto e por situação de posse.
- Referência técnica dos campos utilizados (para uso pelo time de desenvolvimento):
Campo Fisco (Inventário)
Uso na consulta 
Equivalente Nimitz 
Observações 
ESTAB
Filtro Obrigatório
ITEM_FILIAL.ID_FILIAL → FILIAL
Estabelecimento do saldo de estoque (mesmo caminho já usado pelo H010).
DATA
Filtro Obrigatório
ESTOQUE_SALDO.DATA_SALDO <= data de corte (último dia do mês/ano de referência)
Mesmo padrão de corte já usado pela consulta nativa do H010 (:dataFinalInventario); é um parâmetro de execução, não um fechamento persistido.
IDMERC
JOIN com MERCADORIA 
ESTOQUE_SALDO.ID_ITEM_FILIAL → ITEM_FILIAL.ID_ITEM → ITEM
Para obter COD_PROD_SMEPA (novo campo, req. 3.2). Registros sem o código são descartados. Mesmo caminho de JOIN já existente na consulta do H010, adicionando a leitura do novo campo.
INDPROP
Agrupamento/filtro
ESTOQUE_SALDO.ID_TIPO_SALDO_ESTOQUE → TIPO_SALDO_ESTOQUE.DESCRICAO
Reaproveita a mesma expressão já usada na consulta nativa do H010 (ver req. 3.3): 0=FISICO; 1=EM TERCEIROS; 2=DE TERCEIROS.
SEMENTE 
Discriminador (INDPROP=0)
ITEM.EH_SEMENTE (Boolean)
false=estoqueProprio; true=totalSementes.
QUANTO
SUM — valor principal
SUM(ESTOQUE_SALDO.SALDO_FINAL), filtrado por DATA_SALDO <= data de corte, agrupado por item/filial/tipo de saldo
Mesmo padrão de subselect de soma já usado na consulta nativa do H010.
IDPESSPROP
JOIN com PESSOA (INDPROP≠0)
ESTOQUE_MOVIMENTO → NOTA_FISCAL, filtrado por ITEM.ID_ITEM (req. 3.3)
Mesmo mecanismo já usado pelo H010
- O sistema já possui o campo EH_SEMENTE na tabela de mercadorias (ITEM). Para cada item do inventário, o sistema percorre o caminho INVENTARIO_CONTAGEM → ITEM_FILIAL → ITEM e lê esse campo. Não é necessário criar nenhum campo novo para isso.
- O campo INDPROP (req. 3.3) não exige a criação de nenhum campo novo — é obtido diretamente de ESTOQUE_SALDO/TIPO_SALDO_ESTOQUE, com a mesma lógica já usada pelo H010. O campo IDPESSPROP também não é persistido em nenhuma tabela: é obtido em tempo de geração da declaração, via consulta a EstoqueTerceirosRepositoryImpl (req. 3.3), a partir do ITEM.ID_ITEM;
- Os campos COD_PROD_SMEPA (em ITEM) e CHV_SMEPA (em FILIAL) serão criados nos requisitos 3.2 e 3.1 respectivamente;
- Retornar três conjuntos de dados para a montagem do JSON — mapeamento lógico (sujeito à solução do INDPROP/IDPESSPROP):
Grupo de dados
Critério de seleção
Destino na declaração
Totais por produto
Situação "Próprio na empresa" → separa itens de semente (totalSementes) dos demais (estoqueProprio)
Situação "Próprio em terceiros" → totaliza como estoque enviado a terceiros
Situação "De terceiros" → totaliza por UF da empresa dona do estoque
Seção principal "produtos[]"
Detalhe terceirosMS
Situação "De terceiros" cuja empresa proprietária seja do Mato Grosso do Sul — agrupa por IE da empresa dona
Subseção "terceirosMS[]"
Detalhe enviadoTerceiros
Situação "Próprio em terceiros" — agrupa por IE da empresa depositária
Subseção "enviadoTerceiros[]"
- Itens de inventário sem Código de Produto SMEPA-MS preenchido são ignorados na consulta;
- Itens de semente (marcados como "semente" na mercadoria) são somados separadamente dos demais quando a situação é "Próprio na empresa";
- Quando houver mais de um item com a mesma IE da empresa relacionada, os valores são somados em um único registro;
- Os campos "aquisicaoGovernoFederal" e "emprestimoGovernoFederal" devem ser montados zerados.
- Protótipo: Não se aplica. 
- Dependência: Nenhuma. 
3.5 - Enviar Declaração SMEPA-MS
- Descrição: Neste requisito deve ser implementado o envio da SMEPA-MS onde o usuário irá informar a filial e mês e ano, o sistema deve buscar os dados de estoque do inventário, montando o arquivo no formato exigido pelo governo e fazendo o envio diretamente à API do Estado do Mato Grosso do Sul. O resultado de cada filial (sucesso ou mensagem de erro) fica registro na tela para o usuário. 
- Funcionalidades: 
- Validações antes de transmitir:
- Se a filial não possui CHVSMEPA configurada — bloquear com mensagem clara;
- Se existem itens no inventário sem COD_PROD_SMEPA — exibir lista dos itens pendentes e solicitar confirmação do usuário antes de prosseguir;
- Se o período selecionado é futuro — bloquear com mensagem de período inválido.
- Processamento por estabelecimento:
- Ler o inventário fechado do período (INVENTARIO_CONTAGEM) para cada filial selecionada;
- Para cada item do inventário:
- Derivar INDPROP a partir de TIPO_SALDO_ESTOQUE (conforme requisito 3.3);
- Buscar IDPESSPROP via notas fiscais quando INDPROP = 1 ou INDPROP = 2 (conforme requisito 3.3);
- Separar quantidades entre estoque agropecuário e sementes usando EH_SEMENTE (conforme requisito 3.3);
- Ler COD_PROD_SMEPA do item (conforme requisito 3.2);
- Obter token OAuth2 do servidor id.ms.gov.br utilizando a CHVSMEPA da filial (fluxo client_credentials);
- Enviar o payload à API SEGI-MS com o token no cabeçalho Authorization: Bearer;
- Armazenar em SMEPA_MS_TRANSMISSAO: JSON enviado, JSON de retorno, status e data/hora da transmissão.
- O envio da declaração leva em consideração o estabelecimento logado para enviar a declaração. 
- Painel de filtros: 
- Disponível apenas para empresas com ao menos um estabelecimento no Mato Grosso do Sul;
- Campo "Data" — período de referência (Mês/ano);
- Campo "Tipo de Declaração" — Original ou Retificadora;
- Botão "Gerar" — aciona as validações e o processamento dos dados para os estabelecimentos selecionados, sem transmiti-los ainda.
- Ao clicar em “Gerar”: 
- Executar as validações: Chave de Acesso configurada, itens sem "Código Produto SMEPA-MS" (solicita confirmação do usuário) e período de referência não pode ser futuro;
- Executar a mesma consulta de dados SMEPA-MS do requisito 3.4 para cada estabelecimento selecionado, aplicando as regras dos requisitos 3.1 a 3.4 (Chave de Acesso, Código Produto, INDPROP/IDPESSPROP), sem transmitir os dados ao governo;
- Exibir o resultado da consulta na aba "Detalhamento", permitindo a conferência dos valores antes do envio
- Aba Detalhamento:
Exibe o inventário que compôs o payload transmitido, produto a produto. As colunas refletem os campos exigidos pela IAGRO-MS:
Coluna
Campo na API
Origem
Significado
Código 
produtos[].codigo 
ITEM.COD_PROD_SMEPA 
Código do produto conforme tabela oficial da IAGRO-MS 
Descrição 
— 
ITEM.DESCRICAO 
Nome do produto agropecuário 
Próprio (Kg) 
estoqueProprio 
INDPROP = 0 e EH_SEMENTE = false 
Estoque do próprio declarante fisicamente no estabelecimento, excluindo sementes 
Depósito (Kg) 
depositoTerceirosMS 
INDPROP = 2, proprietário com UF = MS 
Estoque de propriedade de terceiros do próprio MS armazenado no estabelecimento declarante 
Sementes (Kg) 
totalSementes 
INDPROP = 0 e EH_SEMENTE = true 
Total de sementes próprias do declarante — separadas dos demais produtos por exigência da IAGRO-MS 
Outra UF (Kg) 
depositoTerceirosOutrasUF 
INDPROP = 2, proprietário com UF ≠ MS 
Estoque de propriedade de empresas de outros estados armazenado no estabelecimento declarante 
Total (Kg) 
— 
Soma de todas as colunas 
Próprio + Depósito + Sementes + Outra UF 
- Botão “Enviar” 
- Exibido junto à aba Detalhamento somente após o “Gerar” ser executado com sucesso. Ao clicar, o sistema transmite à API do governo os dados exibidos na aba Detalhamento, seguindo o fluxo abaixo, e a aba “Retorno” passa a ser exibida com o resultado.
- Aba Retorno:
Coluna
Descrição
Estabelecimento 
Código e nome da filial transmitida 
Status 
Texto simples do resultado: Enviado, Erro, Sem dados — sem indicador colorido 
Retorno 
Mensagem descritiva retornada pela API (ex.: "Declaração Enviada com Sucesso") 
JSON Envio 
Botão de download do JSON enviado à API 
JSON Retorno 
Botão de download do JSON de resposta recebido da API 
- Composição da declaração enviada ao governo - campos e suas origens: 
Campo da declaração
Formato 
De onde vem o dado 
ie 
Texto (15 car.)
IE do estabelecimento no MS. Se a filial for do MS → usa a IE cadastrada na filial. Se for de outro estado mas tiver IE de MS → usa a IE de "Outras Inscrições" (UF=MS).
referencia
Texto (MM/AAAA)
Mês e ano selecionados na tela, no formato MM/AAAA (ex.: 06/2026).
tipoDeclaracao
Texto (1 car.)
Tipo selecionado na tela: "O" = Original, "R" = Retificadora.
versao
Número
Fixo: 1.
produtos[].codigo
Número
Código SMEPA-MS vinculado à mercadoria (req. 3.2). Mercadorias com o mesmo código são agrupadas.
produtos[].estoqueProprio
Número
Soma das quantidades do inventário com situação "Próprio na empresa" e mercadoria marcada como NÃO semente, por produto.
produtos[].aquisicaoGovernoFederal
Número
Fixo: 0 — montar zerado no momento.
produtos[].emprestimoGovernoFederal
Número
Fixo: 0 — montar zerado no momento.
produtos[].totalSementes
Número
Soma das quantidades do inventário com situação "Próprio na empresa" e mercadoria marcada como semente, por produto.
produtos[].depositoTerceirosOutrasUF
Número
Soma das quantidades com situação "De terceiros" cuja empresa dona seja de estado diferente do MS, por produto.
produtos[].depositoTerceirosMS
Número
Soma das quantidades com situação "De terceiros" cuja empresa dona seja do MS, por produto.
produtos[].armazenado_em_Terceiros
Número
Soma das quantidades com situação "Próprio em terceiros" (estoque próprio fora do estabelecimento), por produto.
terceirosMS[].ie
Texto (15 car.)
IE da empresa dona do estoque (situação "De terceiros" + empresa do MS). Um registro por IE; IEs iguais são somadas.
terceirosMS[].quantidade
Número
Quantidade total vinculada à empresa dona em questão, por produto.
enviadoTerceiros[].inscricaoEstadualTerceiros
Texto (15 car.)
IE da empresa depositária (situação "Próprio em terceiros"). Um registro por IE; IEs iguais são somadas.
enviadoTerceiros[].quantidade
Número
Quantidade total vinculada à empresa depositária em questão, por produto.
- Como é determinada a IE do estabelecimento na declaração:
- Filial localizada no MS → usa a Inscrição Estadual (IE) cadastrada diretamente na filial;
- Filial de outro estado que possui IE de MS → usa a IE registrada em "Outras Inscrições" para UF=MS.
- Como cada situação de estoque (req. 3.3) é representada na declaração:
- "Próprio na empresa" → alimenta os campos estoqueProprio (mercadorias não-semente) e totalSementes (mercadorias semente);
- "Próprio em terceiros" → alimenta armazenado_em_Terceiros e o detalhamento por IE no enviadoTerceiros[];
- "De terceiros" → alimenta depositoTerceirosMS (empresa dona no MS) ou depositoTerceirosOutrasUF (empresa dona fora do MS), e o detalhamento por IE no terceirosMS[].
- Esses campos são preenchidos pelo usuário no inventário (req. 3.3).
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- [conteúdo visual omitido — ver página/tarefa original]
- Dependência: Esse requisito dependente da conclusão dos requisitos, 3.1, 3.2, 3.3 e 3.4. 
3.6 - Armazenar declarações SMEPA-MS enviadas 
- Descrição: Neste requisito deve ser criada a estrutura de armazenamento e consulta das declarações SMEPA-MS transmitidas. Cada execução do requisito 3.5 (envio) grava um registro nessa estrutura, que também é consultada pela aba "Retorno" para exibir o histórico de declarações já enviadas para a mesma filial e período.
- Funcionalidades: 
- Criar a tabela SMEPA_MS_TRANSMISSAO, contendo: filial, período de referência (mês/ano), tipo de declaração (Original/Retificadora), JSON enviado, JSON de retorno, status e data/hora da transmissão;
- Toda declaração transmitida pelo requisito 3.5 — com sucesso ou erro — deve gerar um novo registro nessa tabela, mesmo em reenvios para a mesma filial e período;
- Criar a consulta que recupera, para uma filial e período informados, todas as declarações já registradas, ordenadas da mais recente para a mais antiga;
- Essa consulta é utilizada pela aba "Retorno" do requisito 3.5 para exibir o histórico de envios, sem necessidade de gerar e reenviar a declaração novamente para consultá-la.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Dependência: Nenhuma. 
4 - Critérios de Aceite 
4.1 - Cadastrar Chave de Acesso SMEPA-MS na Filial 
- O campo "Chave de Acesso SMEPA-MS" deve estar disponível e editável no cadastro de filial/estabelecimento apenas quando a filial pertencer ao estado do Mato Grosso do Sul (UF = MS);
- O campo não deve ser visível no cadastro de filiais de outros estados (UF ≠ MS);
- O valor informado deve ser persistido corretamente no banco de dados após salvar o cadastro;
- O valor persistido deve ser recuperado e exibido corretamente ao reabrir o cadastro;
- O campo deve aceitar o comprimento necessário para a chave fornecida pela SEFA-MS.
4.2 - Cadastrar Código de Produto SMEPA-MS na Mercadoria
- O campo "Código Produto SMEPA-MS" deve estar visível no cadastro de mercadoria apenas quando o cliente possuir ao menos uma filial no estado do Mato Grosso do Sul (UF = MS);
- Para clientes sem nenhuma filial no MS, o campo não deve aparecer no cadastro de mercadoria;
- O campo deve aceitar apenas valores numéricos inteiros;
- O valor deve ser persistido e recuperado corretamente;
- Mercadorias sem o campo preenchido não devem impedir o funcionamento do restante do sistema.
4.3 - Determinar automaticamente a posse do estoque (INDPROP) e a pessoa terceira (IDPESSPROP)
- Para itens com TIPO_SALDO_ESTOQUE = FISICO, o sistema atribui INDPROP = 0 e não busca pessoa terceira;
- Para itens com TIPO_SALDO_ESTOQUE = EM TERCEIROS, o sistema atribui INDPROP = 1 e busca a pessoa via notas fiscais com naturezas de remessa/retorno de depósito em terceiros;
- Para itens com TIPO_SALDO_ESTOQUE = DE TERCEIROS, o sistema atribui INDPROP = 2 e busca a pessoa via notas fiscais com naturezas de remessa/retorno de depósito de terceiros;
- Para itens com EH_SEMENTE = true, a quantidade é incluída no campo de sementes do payload;
- Para itens com EH_SEMENTE = false e INDPROP = 0, a quantidade é incluída no campo de estoque agropecuário próprio;
- Quando a pessoa terceira não é encontrada via notas fiscais (INDPROP = 1 ou INDPROP = 2), o sistema bloqueia a transmissão para o estabelecimento e exibe mensagem indicando o(s) item(ns) e período sem pessoa terceira identificada.
4.4 - Criar Query de Dados SMEPA-MS
- A query deve retornar apenas dados do estabelecimento (ESTAB) e período (mês/ano) informados;
- A fonte dos dados deve ser o saldo de estoque apurado (ESTOQUE_SALDO) do Nimitz, na data de corte do período informado — correção em relação à redação original: não deve ser a tabela de contagem física de inventário (INVENTARIO/INVENTARIO_CONTAGEM), pois essa rotina é manual/opcional e pode não ter registros para todos os estabelecimentos/períodos (risco de omissão da declaração — ver Correção 3 no topo do documento);
- Produtos sem CODPRODSMEPA não devem aparecer no resultado;
- A totalização de estoqueProprio deve filtrar INDPROP=0 e SEMENTE=NÃO;
- A totalização de totalSementes deve filtrar INDPROP=0 e SEMENTE=SIM;
- A totalização de depositoTerceirosMS deve filtrar INDPROP=2 com pessoa proprietária UF=MS;
- A totalização de depositoTerceirosOutrasUF deve filtrar INDPROP=2 com pessoa proprietária UF≠MS;
- A totalização de armazenado_em_Terceiros deve filtrar INDPROP=1;
- O detalhe de terceirosMS deve ser agrupado por IE do proprietário (INDPROP=2 + UF=MS), unificando IEs duplicadas;
- O detalhe de enviadoTerceiros deve ser agrupado por IE da pessoa depositária (INDPROP=1), unificando IEs duplicadas;
- A query deve ser validada com dados reais de saldo de estoque (ESTOQUE_SALDO) antes da entrega do requisito 3.5.
4.5 - Enviar Declaração SMEPA-MS
- Ao acionar o envio para uma filial sem CHVSMEPA configurada, o sistema bloqueia e exibe mensagem indicando que a configuração está ausente;
- Ao acionar o envio com itens sem COD_PROD_SMEPA, o sistema lista os itens pendentes e solicita confirmação antes de prosseguir;
- Ao acionar o envio para um período futuro, o sistema bloqueia com mensagem de período inválido;
- Ao clicar em Gerar, o sistema inicia a transmissão e exibe o andamento por estabelecimento;
- Após a transmissão, a aba Retorno exibe uma linha por estabelecimento com status, retorno da API e botões de download;
- Ao transmitir com sucesso, o retorno da API é salvo e o status exibido na aba Retorno é Enviado;
- Ao ocorrer erro na autenticação OAuth2, o status exibido é Erro com a descrição do problema — o sistema não deve travar;
- Ao ocorrer erro na chamada à API SEGI-MS, o JSON de erro é salvo e exibido no botão de download do JSON Retorno;
- O JSON enviado à API é salvo independentemente do resultado da transmissão;
- Ao clicar no botão JSON Envio, o arquivo .json com o payload enviado é baixado corretamente;
- Ao clicar no botão JSON Retorno, o arquivo .json com o retorno da API é baixado corretamente;
- A aba Detalhamento exibe todos os itens do payload com as quantidades separadas por tipo (próprio, AGF, EGF, depósito, sementes, outra UF) e o total em kg;
- Itens sem COD_PROD_SMEPA preenchido, mas incluídos com confirmação do usuário, aparecem na aba Detalhamento com o código em branco;
- Ao filtrar por um período sem transmissões, as abas Retorno e Detalhamento são exibidas vazias.
4.6 - Armazenar declarações SMEPA/MS enviadas 
- Toda declaração transmitida pelo requisito 3.5 — com sucesso ou erro — deve gerar um registro na tabela SMEPA_MS_TRANSMISSAO;
- O registro deve conter filial, período de referência, tipo de declaração, JSON enviado, JSON de retorno, status e data/hora da transmissão;
- Um novo envio para a mesma filial e período deve gerar um novo registro, sem sobrescrever ou remover os registros de tentativas anteriores;
- A consulta de histórico deve retornar, para uma filial e período informados, todas as declarações já registradas, da mais recente para a mais antiga;
- A aba "Retorno" do requisito 3.5 deve exibir esse histórico sem exigir que o usuário gere e reenvie a declaração novamente.

## customfield_10068

1 - Menu
ERP » Configurações » Fiscal » Arquivos Digitais
ERP » Cadastros » Empresa » Filial
ERP » Cadastros » Itens » Item
ERP » Processos » Arquivos Digitais » SMEPA-MS
2 - Objetivo
Implementar o processo de geração e transmissão da declaração SMEPA/MS para automatizar o reporte de estoque de sementes.
3 - Alteração
Implementado o menu "Arquivos Digitais" em ERP » Configurações » Fiscal, permitindo configurar as obrigações acessórias para as filiais. Ao acessá-lo, o sistema lista as obrigações já configuradas, agrupadas por filial, com o tipo e ambiente exibidos. Ao clicar em "Novo" e selecionar uma filial, o campo "Obrigação" exibe as opções disponíveis, filtradas pela UF da filial, sendo a "SMEPA/MS" apresentada apenas para filiais do Mato Grosso do Sul. Ao selecionar "SMEPA/MS", uma seção é expandida com o campo "Chave de Acesso (CHVSMEPA)" para a credencial fornecida pela IAGRO-MS. O sistema impede a criação de outra configuração ativa para a mesma filial e tipo de obrigação. É possível editar e inativar configurações existentes.
Implementado o campo "Chave de Acesso SMEPA-MS" no cadastro da filial. O campo é exibido e editável apenas para filiais do Mato Grosso do Sul e aceita a credencial fornecida pela IAGRO-MS.
Implementada a aba "SMEPA/MS" na seção "Dados Adicionais" do cadastro do Item, contendo o campo "Código Produto SMEPA/MS". Este campo aceita apenas valores numéricos inteiros e é exibido apenas para itens de clientes que possuam ao menos uma filial no Mato Grosso do Sul. Se não preenchido, o item não será incluído na declaração SMEPA/MS.
Aplicada a regra de preenchimento da declaração SMEPA/MS. As quantidades de itens classificados como sementes são incluídas no campo de sementes da declaração. Outras quantidades de estoque físico são incluídas no campo de estoque agropecuário próprio.
Ajustado o processo de transmissão da declaração SMEPA/MS. O sistema impede a transmissão para o estabelecimento quando a identificação de pessoa terceira (para estoque em terceiros ou de terceiros) não é encontrada, exibindo uma mensagem informando os itens e o período afetados.
Implementada a geração da declaração SMEPA/MS, com base no saldo de estoque apurado na data de corte do período selecionado. A declaração apresenta os totais de estoque próprio, total de sementes, depósito em terceiros no MS, depósito em terceiros em outras UFs e mercadorias armazenadas em terceiros, e os detalhes de terceiros são agrupados pela Inscrição Estadual (IE) do proprietário ou depositário.
4 - Configurações Necessárias
Para configurar a obrigação SMEPA/MS para uma filial:
- Acesse ERP » Configurações » Fiscal » Arquivos Digitais.
- Clique em "Novo", selecione a filial desejada (UF = MS) e, no campo "Obrigação", selecione "SMEPA/MS".
- Preencha a "Chave de Acesso (CHVSMEPA)" com a credencial fornecida pela IAGRO-MS.
Para que os itens sejam incluídos na declaração:
- Acesse ERP » Cadastros » Itens » Item, abra o item desejado.
- Na seção "Dados Adicionais", acesse a aba "SMEPA/MS" e preencha o "Código Produto SMEPA/MS".

## customfield_10059

Requisito 3.1 — Menu "Arquivos Digitais" e configuração da SMEPA/MS
backend/fiscal
- Novo pacote configuracaoArquivoDigital com CRUD padrão (entity, Data, Service/ServiceImpl, ControllerImpl, Filtro) para a configuração genérica por filial.
- ConfiguracaoArquivoDigitalServiceImpl.buscaFilialLogada() busca (ou devolve objeto vazio) a configuração da filial logada e preenche tiposDisponiveis com base na UF; preSave() faz o upsert vinculando a filial e reaproveitando o id existente.
- TipoArquivoDigitalEnum (apenas em código, não persistido) define a abrangência de cada obrigação; hoje contém somente SMEPA_MS.
backend/database
- Migration cliente cria CONFIGURACAO_ARQUIVO_DIGITAL (FK unique para FILIAL, campo CHAVE_ACESSO_SMEPA_MS).
- Migration viasell cria o menu Arquivos Digitais em Configurações > Fiscal, com ações e vínculo de segmento/módulo.
frontend/nimitz
- Novo módulo arquivosDigitais com formulário sem grid: no ngOnInit chama busca-filial-logada, monta o seletor de Obrigação com os tipos retornados e exibe o card SMEPA/MS ao selecioná-lo.
- SemDadosComponent extraído para SemDadosModule para poder ser reutilizado fora do módulo de notificações.
---
Requisito 3.2 — Código Produto SMEPA/MS no cadastro do Item
backend/viasoft
- Nova entidade ProdutoSmepaMs (catálogo oficial IAGRO-MS) com @AutoComplete por código/descrição; controller/service/data somente leitura.
backend/fiscal
- Entidade ProdutoSmepaMs (imutável, @Immutable) mapeando a mesma tabela do viasoft, só para leitura pelo fiscal.
- Item.java recebe o relacionamento produtoSmepaMs (ManyToOne, não auditado no Envers).
backend/database
- Migrations viasoft criam PRODUTO_SMEPA_MS e populam o catálogo inicial de produtos.
- Migrations cliente adicionam ID_PRODUTO_SMEPA_MS em ITEM e ITEM_AUD; migration viasell cria o menu Produto SMEPA/MS (somente visualização).
frontend/nimitz
- Nova aba "SMEPA/MS" em Dados Adicionais do Item Filial, com autocomplete (produtoSmepaComplete()) ligado a item.produtoSmepaMs.
- Novo módulo produtoSmepaMs (viasoft) com listagem somente leitura do catálogo.
---
Requisitos 3.3/3.4 — Apuração do saldo de estoque e identificação do terceiro
backend/fiscal
- IndicadorPropriedadeSmepaMsEnum mapeia TIPO_SALDO_ESTOQUE para PRÓPRIO/EM TERCEIROS/DE TERCEIROS e carrega as naturezas de operação associadas a cada indicador.
- DeclaracaoSmepaMsNativeQueryImpl.findSaldosEstoque() (SQL findSaldosEstoque.sql) apura o último saldo por item/filial na data de corte, já cruzando com o produto SMEPA/MS.
- findTerceirosEstoque() (SQL findTerceiroEstoque.sql) localiza o terceiro pela nota fiscal mais recente, reaproveitando o mesmo critério já usado pelo Registro H010 do SPED Fiscal.
---
Requisito 3.5 — Geração e envio da Declaração SMEPA-MS
backend/fiscal
- DeclaracaoSmepaMsServiceImpl.gerar() apura a prévia (somente leitura), classifica as linhas por indicador de propriedade, acumula quantidades por item/produto e monta impedimentos/pendências.
- enviar() repete a apuração em transação própria, valida impedimentos, transmite via SmepaMsTransmissorService e persiste a DeclaracaoSmepaMs com seus itens.
- SmepaMsApiConfig resolve URLs/credenciais por ambiente e decide produção x homologação chamando ClienteClient.ehClienteReal().
- SmepaMsTransmissorServiceImpl obtém token OAuth2 (client_credentials), mantém cache em memória por ambiente e interpreta o retorno da API (sucesso, mensagens de erro, protocolo).
- SmepaMsPayloadMapper monta o payload da API agrupando terceiros por produto/IE e normalizando os BigDecimal (remove zeros à direita sem notação científica).
- Novas mensagens em messages.properties (chave ausente, período inválido, IE não encontrada, falhas de token/envio etc.).
backend/gestao-empresa
- Novo endpoint GET eh-cliente-real (ClienteServiceImpl.ehClienteReal()) consumido pelo fiscal para decidir o ambiente de transmissão.
propriedades (produção/homologação/interno)
- Adicionadas as URLs, client_id e client_secret de homologação e produção da SMEPA-MS.
frontend/nimitz
- Novo módulo smepaMs com formulário (referência, tipo de declaração, IE), botões Gerar/Enviar, diálogo de confirmação para itens sem código produto, e abas Retorno/Detalhamento.
- SmepaMsRetornoComponent exibe status/protocolo/mensagem e permite baixar os JSONs de envio e retorno; SmepaMsDetalhamentoComponent exibe os totais por produto.
---
Requisito 3.6 — Histórico de declarações transmitidas
backend/fiscal + backend/database
- Tabelas DECLARACAO_SMEPA_MS e DECLARACAO_SMEPA_MS_ITEM guardam cada tentativa de envio (JSON enviado/retorno, status, protocolo) e seus itens; nunca sobrescrevem tentativas anteriores.
- DeclaracaoSmepaMsData.findPage()/findToById() consultam o histórico por filial, ordenado do mais recente para o mais antigo, usado pela tela de listagem e pela aba Retorno.
- Migration viasell cria o menu SMEPA/MS em Processos > Arquivos Digitais.
---
Testes automatizados
- DeclaracaoSmepaMsServiceImplTest — agrupamento por produto separando sementes e depósito de terceiro do MS, classificação como outra UF, itens sem produto SMEPA (pendentes), impedimento por terceiro não localizado e bloqueio por chave de acesso ausente.
- SmepaMsApiConfigTest — homologação fora de produção sem consultar o cliente; produção só quando ehClienteReal é verdadeiro; bloqueio quando a consulta falha.
- SmepaMsPayloadMapperTest — cabeçalho no formato da API (IE sem pontuação, referência AAAA/MM), distribuição das quantidades, agrupamento de terceiros por IE e exclusão do depósito de terceiro de outra UF.
- SmepaMsTransmissorServiceImplTest — sucesso, recusa com HTTP 200, erro HTTP com mensagens concatenadas, corpo ilegível e timeout.
- IndicadorPropriedadeSmepaMsEnumTest, ReferenciaSmepaMsUtilTest e UfSmepaMsUtilTest — regras de conversão de referência (MM/AAAA ↔ AAAA/MM), validação de período futuro e comparação de UF.
---
Ambientes da API SMEPA-MS
- Em desenvolvimento e homologação, a API de produção da SMEPA-MS nunca será utilizada — o sistema sempre irá transmitir para a API de homologação nesses ambientes.
- Em produção, a API de produção só será utilizada quando o cliente tiver a flag CLIENTE_REAL marcada no cadastro de empresa (eh-cliente-real); demais clientes em produção continuarão sendo direcionados para a API de homologação.
---
🔧 Alterações Realizadas – NMTZ-11468 | PR #704
Resumo das alterações
- Adicionado o endpoint /eh-cliente-real no ClienteControllerImpl.  ↳ Permite que o sistema verifique se o cliente atualmente logado é um "cliente real", diferenciando-o de clientes de teste ou demonstração.
- Criada a interface do método ehClienteReal() no ClienteService.
- Implementado o método ehClienteReal() no ClienteServiceImpl.
- Adicionado o método existsByIdAndClienteRealTrue(Long idCliente) na interface ClienteData.
---
🔧 Alterações Realizadas – NMTZ-11468 | PR #95
Resumo das alterações
- Adicionadas configurações de URL e credenciais para o serviço SMEPA/MS.  ↳ Permite a integração do sistema com o serviço SMEPA/MS, definindo os endereços de acesso e as chaves de autenticação necessárias para comunicação em ambientes de homologação e produção.
---
🔧 Alterações Realizadas – NMTZ-11468 | PR #653
Resumo das alterações
- Criada a entidade ProdutoSmepaMs para representar produtos SMEPA-MS.  ↳ Permite o armazenamento e gerenciamento de informações de produtos específicos do sistema SMEPA-MS, como código e descrição.
- Implementado o repositório ProdutoSmepaMsData para acesso a dados.  ↳ Habilita operações de persistência e consulta no banco de dados para os produtos SMEPA-MS.
- Definido o objeto ProdutoSmepaMsFiltro para critérios de busca.  ↳ Permite filtrar a busca de produtos SMEPA-MS por ID, código ou descrição.
- Criada a interface ProdutoSmepaMsService para a lógica de negócio.  ↳ Define os contratos para as operações de serviço relacionadas aos produtos SMEPA-MS.
- Implementado o serviço ProdutoSmepaMsServiceImpl com lógica de busca.  ↳ Contém a implementação das regras de negócio para buscar produtos SMEPA-MS, incluindo pesquisa por descrição ou código.
- Desenvolvido o controller REST ProdutoSmepaMsControllerImpl para exposição da API.  ↳ Permite que outros sistemas ou interfaces de usuário consultem os produtos SMEPA-MS através de endpoints HTTP protegidos.
---
Resumo das alterações
- Adicionado o módulo SemDadosModule para encapsular o componente SemDadosComponent.  ↳ O componente que exibe uma mensagem quando não há dados para mostrar foi refatorado para ter seu próprio módulo, melhorando a organização do código.
- Implementado o formulário de configuração de arquivos digitais (ArquivosDigitaisFormComponent).  ↳ Permite configurar credenciais e outras informações para a transmissão de arquivos digitais, como a SMEPA/MS.
- Criado o serviço ConfiguracaoArquivoDigitalService para gerenciar as configurações de arquivos digitais.  ↳ Serviço responsável por buscar e salvar as configurações de arquivos digitais da filial logada.
- Adicionado o campo produtoSmepaMs à entidade Item.  ↳ Permite vincular um produto do sistema a um código de produto específico da SMEPA/MS.
- Incluída a aba SMEPA/MS no componente ItemFilialDadosAdicionaisComponent.  ↳ Usuários agora podem associar produtos a códigos SMEPA/MS diretamente na tela de dados adicionais do item por filial.
- Desenvolvido o módulo SmepaMsModule com componentes para declaração, listagem, formulário, detalhamento e retorno da SMEPA/MS.
---
Resumo das alterações
- Implementada a configuração de arquivos digitais para SMEPA/MS, incluindo a entidade ConfiguracaoArquivoDigital e seus serviços.  ↳ Permite configurar e gerenciar as chaves de acesso e os tipos de arquivos digitais disponíveis para a filial, especificamente para a declaração SMEPA/MS.
- Adicionada a entidade ProdutoSmepaMs e estabelecida sua relação com a entidade Item.  ↳ Permite vincular produtos do sistema a códigos específicos exigidos pela declaração SMEPA/MS.
- Criadas classes e métodos para a integração com a API SMEPA-MS, incluindo a transmissão de declarações.  ↳ Habilita a comunicação segura e o envio de dados para o sistema da Secretaria de Meio Ambiente, Desenvolvimento Econômico, Produção e Agricultura Familiar do Mato Grosso do Sul.
- Adicionado suporte a ambientes de homologação e produção na configuração da API SMEPA-MS.  ↳ Permite que o sistema opere em diferentes ambientes (teste e produção) da API SMEPA-MS, garantindo a correta validação e envio das declarações.
- Implementada a busca de saldos de estoque e referências de inventário para a geração da declaração SMEPA-MS.  ↳ O sistema agora consegue apurar automaticamente os

## customfield_10049

Checklist de desenvolvimento
- Tela genérica “Arquivos Digitais” para configurar a Chave de Acesso SMEPA-MS por filial, disponível para qualquer filial (não restrito por UF).
- Campo “Código Produto SMEPA/MS” no cadastro do Item, disponível para qualquer filial, já que filiais de outras UFs também podem ter obrigações junto à SMEPA/MS.
- Apuração do saldo de estoque do período (Gerar), com identificação automática de terceiros e detalhamento por produto.
- Envio da declaração à API da SMEPA-MS (Enviar), com histórico de transmissões e download dos JSONs de envio/retorno.
Rotinas/Menus
- ERP » Configurações » Fiscal » Arquivos Digitais
- ERP » Cadastros » Mercadorias » Item » Dados Adicionais » SMEPA/MS
- ERP » Processos » Arquivos Digitais » SMEPA/MS
Preparação do Ambiente
- A obrigação e a aba SMEPA/MS não são restritas por UF da filial — qualquer filial pode configurá-las. Para a declaração em si ser válida, é preciso que a filial tenha Inscrição Estadual do Mato Grosso do Sul: própria (se a filial for de MS) ou cadastrada em Outras Inscrições (se a filial for de outra UF).
- Chave de Acesso SMEPA-MS configurada em Arquivos Digitais para essa filial (usar chave de homologação, se disponível).
- Ao menos duas mercadorias com “Código Produto SMEPA/MS” vinculado, sendo uma marcada como semente (EH_SEMENTE) e outra não.
- Saldo de estoque no período de referência cobrindo os três indicadores: estoque físico próprio, estoque próprio em terceiros e estoque de terceiros em poder do declarante.
- Notas fiscais de remessa/retorno de depósito em terceiros cadastradas para o mesmo item, para permitir a identificação automática do terceiro (uma com pessoa de UF = MS e outra de UF diferente, se possível).
- Atenção: para os cenários que envolvem o retorno real da API SMEPA-MS (envio da declaração e download do JSON de retorno), é possível que não haja como executar o teste de ponta a ponta em ambiente de QA, pois é necessário uma Chave de Acesso e uma Inscrição Estadual válidas junto à IAGRO-MS/SEGI-MS. Esses cenários estão marcados individualmente abaixo.
Plano de teste 1: Configurar a Chave de Acesso SMEPA-MS na filial
Cenário: Usuário cadastra, edita e visualiza a configuração de Arquivos Digitais de uma filial, independente da UF.
Pré-condição: Filial cadastrada (qualquer UF) e sem configuração de Arquivos Digitais ainda.
Passos:
- Acessar Arquivos Digitais e clicar em Novo.
- Selecionar a filial e conferir que a obrigação “SMEPA/MS” aparece disponível no seletor, independente da UF da filial.
- Selecionar SMEPA/MS, informar a Chave de Acesso e salvar.
- Reabrir a configuração e conferir que a chave foi persistida corretamente.
- Editar a chave e salvar novamente, confirmando que a mesma configuração é atualizada (não cria um segundo registro para a filial).
Resultado Esperado: A configuração é salva vinculada à filial e reaproveitada em edições futuras, sem duplicar registros, independente da UF da filial.
Plano de teste 2: SMEPA/MS disponível para qualquer filial, independente da UF
Cenário: A obrigação SMEPA/MS deve poder ser configurada em qualquer filial, já que filiais de outras UFs também podem ter Inscrição Estadual do MS e precisar declarar.
Pré-condição: Cliente com uma filial de UF diferente de MS.
Passos:
- Em Arquivos Digitais, clicar em Novo e selecionar a filial de outra UF.
- Conferir que a obrigação SMEPA/MS aparece normalmente no seletor de obrigações, sem nenhuma restrição por UF.
- Selecionar SMEPA/MS, informar a Chave de Acesso e salvar normalmente.
Resultado Esperado: A obrigação SMEPA/MS pode ser configurada para filiais de qualquer UF, sem restrição.
Plano de teste 3: Vincular o Código Produto SMEPA/MS na Mercadoria
Cenário: Usuário vincula o código do catálogo oficial da SMEPA/MS a um Item, independente da UF da filial/cliente.
Pré-condição: Item cadastrado sem código SMEPA/MS vinculado.
Passos:
- Abrir o cadastro do Item, ir em Dados Adicionais e conferir que a aba “SMEPA/MS” está visível, independente da UF da filial/cliente.
- No campo de busca, digitar parte do código ou da descrição de um produto do catálogo e selecionar um resultado sugerido.
- Salvar o Item e reabrir, confirmando que o produto vinculado permanece selecionado.
- Limpar a seleção e salvar, confirmando que o vínculo é removido sem erro.
Resultado Esperado: O vínculo é persistido/removido corretamente e a aba está disponível para qualquer cliente/filial, sem restrição por UF.
Plano de teste 4: Gerar a prévia da declaração com estoque próprio e sementes
Cenário: Apuração do saldo próprio, separando itens de semente dos demais.
Pré-condição: Chave de acesso configurada; saldo de estoque físico próprio no período para um item semente e um item não semente, ambos com código SMEPA/MS vinculado.
Passos:
- Acessar SMEPA/MS, selecionar a filial, informar a referência (mês/ano) e o tipo de declaração Original.
- Clicar em Gerar.
- Na aba Detalhamento, conferir que o item não semente aparece na coluna “Próprio (Kg)” e o item semente aparece na coluna “Sementes (Kg)”, com os valores corretos.
- Conferir que a coluna “Total (Kg)” corresponde à soma das demais colunas da linha.
Resultado Esperado: Sementes e estoque próprio não-semente aparecem separados corretamente no detalhamento, sem transmitir nada ao governo.
Plano de teste 5: Gerar a prévia com estoque de terceiros do MS e de outra UF
Cenário: Apuração de estoque de propriedade de terceiros, separando por UF do proprietário.
Pré-condição: Saldo de estoque “DE TERCEIROS” no período para dois itens: um com nota fiscal identificando proprietário de MS, outro com proprietário de outra UF.
Passos:
- Gerar a declaração para a filial e período preparados.
- Na aba Detalhamento, conferir que o item com proprietário de MS aparece na coluna “Depósito (Kg)” e o item com proprietário de outra UF aparece na coluna “Outra UF (Kg)”.
Resultado Esperado: O estoque de terceiros é classificado corretamente conforme a UF da empresa proprietária.
Plano de teste 6: Gerar a prévia com estoque próprio em terceiros
Cenário: Apuração do estoque próprio armazenado em poder de terceiros.
Pré-condição: Saldo de estoque “EM TERCEIROS” no período, com nota fiscal de remessa para depósito identificando o terceiro depositante.
Passos:
- Gerar a declaração para a filial e período preparados.
- Verificar (via consulta interna, se aplicável, ou pelo total da linha) que o valor foi somado ao total do produto correspondente na declaração gerada.
Resultado Esperado: O estoque próprio em poder de terceiros é identificado e contabilizado no produto correspondente.
Plano de teste 7: Bloquear Gerar quando a filial não possui Chave de Acesso configurada
Cenário: Validação de pré-requisito antes de apurar a declaração.
Pré-condição: Filial (qualquer UF) sem nenhuma Chave de Acesso SMEPA-MS cadastrada em Arquivos Digitais.
Passos:
- Acessar SMEPA/MS para essa filial, informar referência e tipo de declaração.
- Clicar em Gerar.
Resultado Esperado: O sistema bloqueia a geração e exibe mensagem informando que a Chave de Acesso não está configurada para a filial.
Plano de teste 8: Bloquear Gerar para período futuro
Cenário: Validação de período de referência informado pelo usuário.
Pré-condição: Filial com chave de acesso configurada.
Passos:
- Selecionar um mês/ano posterior ao mês atual como referência.
- Clicar em Gerar.
Resultado Esperado: O sistema bloqueia a geração e exibe mensagem de período inválido/futuro.
Plano de teste 9: Itens sem Código Produto SMEPA/MS — confirmação de pendências
Cenário: Itens com saldo no período, mas sem código SMEPA/MS vinculado.
Pré-condição: Item com saldo de estoque no período e sem “Código Produto SMEPA/MS” vinculado.
Passos:
- Clicar em Gerar para a filial e período com esse item.
- Conferir que é exibido um diálogo listando o item pendente e solicitando confirmação.
- Clicar em Cancelar e confirmar que a declaração gerada é descartada.
- Repetir a geração e, no diálogo, clicar em Confirmar, verificando que a aba Detalhamento fica disponível normalmente (sem o item pendente).
Resultado Esperado: O usuário é avisado sobre os itens sem código e decide se quer prosseguir; itens pendentes ficam fora da declaração.
Plano de teste 10: Impedimento por terceiro não localizado
Cenário: Item com saldo em terceiros (próprio ou de terceiros), mas sem nenhuma nota fiscal que permita identificar a pessoa terceira.
Pré-condição: Saldo de estoque “EM TERCEIROS” ou “DE TERCEIROS” para um item sem nota fiscal de remessa/retorno de depósito cadastrada.
Passos:
- Clicar em Gerar para a filial e período com esse item.
- Conferir que é exibida uma mensagem de impedimento citando a descrição do item.
- Confirmar que o botão Enviar não fica disponível enquanto houver impedimento.
Resultado Esperado: O envio fica bloqueado e o usuário é orientado a regularizar a nota fiscal antes de tentar novamente.
Plano de teste 11: Enviar a declaração e conferir o retorno da API
⚠️ Alerta: este cenário depende de uma transmissão real à API da SMEPA-MS. Possivelmente não haverá como testar em ambiente de QA sem uma Chave de Acesso e uma Inscrição Estadual válidas junto à IAGRO-MS/SEGI-MS.
Cenário: Envio da declaração gerada e verificação do status/protocolo retornado pela API.
Pré-condição: Chave de Acesso e IE válidas para o ambiente de homologação da SMEPA-MS; declaração já gerada sem impedimentos.
Passos:
- Após Gerar com sucesso, clicar em Enviar.
- Conferir que a aba Retorno passa a ser exibida com o status “Enviado”, o protocolo retornado e a mensagem da API.
- Clicar no botão de JSON Envio e confirmar que o arquivo baixado corresponde ao payload transmitido.
- Clicar no botão de JSON Retorno e confirmar que o arquivo baixado corresponde à resposta da API.
Resultado Esperado: A declaração é transmitida com sucesso, o status “Enviado” e o protocolo são exibidos, e ambos os JSONs ficam disponíveis para download.
Plano de teste 12: Erro no envio (falha de autenticação ou da API)
⚠️ Alerta: assim como o plano anterior, este cenário depende de uma chamada real à API/servidor de token da SMEPA-MS. Possivelmente não haverá como reproduzir um erro real de forma controlada sem uma Chave de Acesso válida (ex.: usando uma chave inválida de propósito para simular a falha).
Cenário: Falha na autenticação OAuth2 ou na chamada à API SEGI-MS durante o envio.
Pré-condição: Chave de Acesso inválida ou indisponível configurada na filial; declaração gerada sem impedimentos.
Passos:
- Clicar em Enviar com a chave inválida configurada.
- Conferir que o sistema não trava e que a aba Retorno exibe status “Erro” com uma mensagem descritiva.
- Baixar o JSON de Retorno (quando disponível) e confirmar que contém o erro retornado.
Resultado Esperado: O erro é tratado sem travar o sistema, o status “Erro” é exibido com a mensagem retornada, e o registro fica salvo no histórico.
Plano de teste 13: Histórico de transmissões (reenvio para o mesmo período)
⚠️ Alerta: para gerar mais de uma tentativa real com retorno da API, valem as mesmas restrições dos planos 11 e 12 (Chave de Acesso e IE válidas). O registro do histórico em si, porém, pode ser validado mesmo com envios que resultem em erro.
Cenário: Reenvio da declaração para a mesma filial e período já transmitidos anteriormente.
Pré-condição: Já existe ao menos uma transmissão (sucesso ou erro) registrada para a filial/período.
Passos:
- Gerar e enviar novamente a declaração para a mesma filial e período.
- Conferir que um novo registro é criado no histórico, sem sobrescrever ou remover o registro anterior.
- Filtrar por um período sem nenhuma transmissão e confirmar que as abas Retorno e Detalhamento aparecem vazias (usando o componente Sem Dados).
Resultado Esperado: Cada envio gera um novo registro de histórico, preservando as tentativas anteriores; períodos sem transmissão exibem estado vazio.
Plano de teste 14: Listagem (grid) das transmissões SMEPA/MS
Cenário: A grid de listagem exibe corretamente o histórico de declarações já transmitidas para a filial logada.
Pré-condição: Existem ao menos duas transmissões registradas para a filial logada, com tipos de declaração e/ou status diferentes (ex.: uma Original com status Enviado e outra Retificadora com status Erro).
Passos:
- Acessar SMEPA/MS e conferir que a listagem (grid) é exibida por padrão, antes de qualquer Gerar/Enviar.
- Conferir que a grid exibe as colunas Referência, Tipo de declaração e Status, uma linha por transmissão.
- Conferir que a coluna Tipo de declaração mostra a descrição (ex.: "1 - Original" / "2 - Retificadora"), e não o valor interno do enum.
- Conferir que a coluna Status mostra a descrição (Enviado, Erro ou Sem dados), e não o valor interno do enum.
- Clicar em uma linha da grid e confirmar que abre o formulário em modo leitura, com o cabeçalho preenchido e as abas Retorno e Detalhamento mostrando os dados daquela transmissão específica.
- Voltar para a listagem e clicar em Novo, confirmando que o formulário abre limpo (sem dados da transmissão anterior) para gerar uma nova declaração.
- Conferir que a grid não oferece ações de alterar ou excluir diretamente pela listagem, já que o histórico é somente leitura.
- Trocar para uma filial sem nenhuma transmissão registrada e confirmar que a grid é exibida vazia (sem erro).
Resultado Esperado: A grid lista corretamente o histórico de transmissões da filial logada, com os descritivos de tipo e status, permite abrir cada transmissão em modo leitura e iniciar uma nova declaração, sem permitir edição/exclusão direta pela listagem.

## customfield_10050

Cenário 1 – Configurar Chave de Acesso SMEPA-MS em Arquivos Digitais para qualquer filial
- Dado que o usuário acessa o menu "Arquivos Digitais" em Configurações > Fiscal
- E clica em "Novo" e seleciona uma filial de qualquer UF
- Quando seleciona a obrigação "SMEPA/MS" no campo de seleção de obrigações disponíveis
- Então o campo "Chave de Acesso SMEPA-MS" é exibido para preenchimento
- E ao salvar, a configuração é vinculada à filial selecionada e pode ser editada posteriormente sem duplicar registros
Resultado Esperado:
A configuração da Chave de Acesso SMEPA-MS é salva e editável para qualquer filial, independente da UF, sem duplicidade de registros.
Cenário 2 – Exibir SMEPA/MS como obrigação disponível para filiais de qualquer UF
- Dado que o usuário acessa o menu "Arquivos Digitais" em Configurações > Fiscal
- E clica em "Novo" e seleciona uma filial cuja UF não seja MS
- Quando visualiza o campo de seleção de obrigações disponíveis
- Então a obrigação "SMEPA/MS" aparece normalmente como opção para seleção
Resultado Esperado:
A obrigação SMEPA/MS está disponível para configuração em filiais de qualquer UF, sem restrição.
Cenário 3 – Vincular e remover Código Produto SMEPA/MS em mercadoria
- Dado que o usuário acessa o cadastro de um item em Cadastros > Mercadorias > Item > Dados Adicionais
- E visualiza a aba "SMEPA/MS" disponível
- Quando pesquisa e seleciona um código do catálogo oficial SMEPA/MS no campo "Código Produto SMEPA/MS"
- Então ao salvar, o vínculo é persistido e permanece ao reabrir o item
- E ao limpar o campo e salvar novamente, o vínculo é removido sem erro
Resultado Esperado:
O campo "Código Produto SMEPA/MS" pode ser vinculado e removido corretamente, e a aba está disponível para qualquer filial/cliente.
Cenário 4 – Gerar prévia da declaração separando estoque próprio e sementes
- Dado que a filial possui Chave de Acesso SMEPA-MS configurada
- E existem itens com saldo de estoque físico próprio no período, sendo um marcado como semente e outro não, ambos com código SMEPA/MS vinculado
- Quando o usuário acessa o menu SMEPA/MS, seleciona a filial, referência e tipo de declaração "Original" e clica em "Gerar"
- Então na aba Detalhamento, o item não semente aparece na coluna “Próprio (Kg)” e o item semente na coluna “Sementes (Kg)”
- E a coluna “Total (Kg)” corresponde à soma das demais colunas
Resultado Esperado:
A prévia detalha corretamente os estoques próprios e de sementes, sem transmitir dados ao governo.
Cenário 5 – Gerar prévia com estoque de terceiros do MS e de outra UF
- Dado que existem itens com saldo de estoque "DE TERCEIROS" no período, um com nota fiscal de proprietário do MS e outro de outra UF
- Quando o usuário gera a declaração para a filial e período preparados
- Então na aba Detalhamento, o item com proprietário de MS aparece na coluna “Depósito (Kg)” e o de outra UF na coluna “Outra UF (Kg)”
Resultado Esperado:
O estoque de terceiros é classificado corretamente conforme a UF da empresa proprietária.
Cenário 6 – Gerar prévia com estoque próprio em terceiros
- Dado que existe saldo de estoque "EM TERCEIROS" no período, com nota fiscal de remessa para depósito identificando o terceiro
- Quando o usuário gera a declaração para a filial e período preparados
- Então o valor é somado ao total do produto correspondente na declaração gerada
Resultado Esperado:
O estoque próprio em poder de terceiros é identificado e contabilizado corretamente.
Cenário 7 – Bloquear geração da declaração sem Chave de Acesso configurada
- Dado que a filial não possui Chave de Acesso SMEPA-MS cadastrada em Arquivos Digitais
- Quando o usuário tenta gerar a declaração SMEPA/MS para essa filial
- Então o sistema bloqueia a geração e exibe mensagem informando que a Chave de Acesso não está configurada
Resultado Esperado:
A geração da declaração é bloqueada e o usuário é informado sobre a ausência da Chave de Acesso.
Cenário 8 – Bloquear geração da declaração para período futuro
- Dado que a filial possui Chave de Acesso SMEPA-MS configurada
- Quando o usuário seleciona um mês/ano posterior ao mês atual como referência e clica em "Gerar"
- Então o sistema bloqueia a geração e exibe mensagem de período inválido/futuro
Resultado Esperado:
A geração da declaração é bloqueada para períodos futuros, com mensagem clara ao usuário.
Cenário 9 – Itens sem Código Produto SMEPA/MS: confirmação de pendências
- Dado que existe item com saldo de estoque no período e sem “Código Produto SMEPA/MS” vinculado
- Quando o usuário clica em "Gerar" para a filial e período com esse item
- Então é exibido um diálogo listando o item pendente e solicitando confirmação
- E ao cancelar, a declaração gerada é descartada
- E ao confirmar, a aba Detalhamento fica disponível sem o item pendente
Resultado Esperado:
O usuário é avisado sobre itens sem código e pode decidir se prossegue; itens pendentes ficam fora da declaração.
Cenário 10 – Bloquear envio por terceiro não localizado
- Dado que existe saldo de estoque "EM TERCEIROS" ou "DE TERCEIROS" para um item sem nota fiscal de remessa/retorno de depósito cadastrada
- Quando o usuário tenta gerar a declaração para a filial e período com esse item
- Então é exibida mensagem de impedimento citando o item
- E o botão Enviar não fica disponível enquanto houver impedimento
Resultado Esperado:
O envio é bloqueado e o usuário é orientado a regularizar a nota fiscal antes de tentar novamente.
Cenário 11 – Enviar declaração e conferir retorno da API SMEPA-MS
- Dado que a filial possui Chave de Acesso e IE válidas para o ambiente de homologação da SMEPA-MS
- E a declaração já foi gerada sem impedimentos
- Quando o usuário clica em "Enviar"
- Então a aba Retorno exibe status “Enviado”, protocolo e mensagem da API
- E os botões de download dos JSONs de envio e retorno funcionam corretamente
Resultado Esperado:
A declaração é transmitida com sucesso, status e protocolo são exibidos, e ambos os JSONs ficam disponíveis para download.
Cenário 12 – Tratar erro no envio (falha de autenticação ou API)
- Dado que a filial possui Chave de Acesso inválida ou indisponível configurada
- E a declaração foi gerada sem impedimentos
- Quando o usuário clica em "Enviar"
- Então a aba Retorno exibe status “Erro” com mensagem descritiva
- E o JSON de Retorno pode ser baixado contendo o erro retornado
Resultado Esperado:
O erro é tratado sem travar o sistema, status “Erro” e mensagem são exibidos, e o registro fica salvo no histórico.
Cenário 13 – Histórico de transmissões: reenvio para o mesmo período
- Dado que já existe ao menos uma transmissão registrada para a filial e período
- Quando o usuário gera e envia novamente a declaração para a mesma filial e período
- Então um novo registro é criado no histórico, sem sobrescrever ou remover o anterior
- E ao filtrar por um período sem transmissões, as abas Retorno e Detalhamento aparecem vazias
Resultado Esperado:
Cada envio gera novo registro de histórico, preservando tentativas anteriores; períodos sem transmissão exibem estado vazio.
Cenário 14 – Listagem do histórico de transmissões SMEPA/MS
- Dado que existem ao menos duas transmissões registradas para a filial logada, com tipos de declaração e/ou status diferentes
- Quando o usuário acessa SMEPA/MS e visualiza a grid de listagem
- Então a grid exibe as colunas Referência, Tipo de declaração e Status, uma linha por transmissão
- E ao clicar em uma linha, abre o formulário em modo leitura com as abas Retorno e Detalhamento preenchidas
- E ao clicar em Novo, o formulário abre limpo para nova declaração
- E a grid não permite alterar ou excluir registros diretamente
- E ao trocar para filial sem transmissões, a grid aparece vazia
Resultado Esperado:
A grid lista corretamente o histórico de transmissões, permite abrir cada transmissão em modo leitura e iniciar nova declaração, sem permitir edição/exclusão direta.

## customfield_10051

Microsserviços relacionados
- backend/fiscal
- backend/database
- backend/viasoft
- backend/gestao-empresa
- frontend/nimitz
Informações técnicas
O sistema irá permitir que a filial do MS configure a Chave de Acesso SMEPA-MS (nova tela genérica Arquivos Digitais) e vincule o Código Produto SMEPA-MS a cada Item. A partir disso, irá apurar o saldo de estoque do período (reaproveitando a lógica de terceiros já usada no H010 do SPED), montar o payload exigido pela IAGRO-MS e transmitir a declaração via API SEGI-MS, mantendo um histórico de cada tentativa de envio.
Tabelas envolvidas
- CONFIGURACAO_ARQUIVO_DIGITAL — nova, genérica por filial (1:1), irá guardar a Chave de Acesso SMEPA-MS e futuras obrigações.
- PRODUTO_SMEPA_MS — nova, catálogo oficial IAGRO-MS (somente leitura no fiscal).
- ITEM / ITEM_AUD — irão receber a coluna ID_PRODUTO_SMEPA_MS (FK).
- DECLARACAO_SMEPA_MS / DECLARACAO_SMEPA_MS_ITEM — novas, irão registrar cada transmissão (JSON enviado/retorno, status, protocolo) e seus itens.
- MENU / MENU_ACAO — migrations do viasell criando os menus Arquivos Digitais, Produto SMEPA/MS e SMEPA/MS.
Classes e métodos alterados
- ConfiguracaoArquivoDigitalServiceImpl — buscaFilialLogada/preSave irão fazer upsert da configuração única por filial.
- DeclaracaoSmepaMsServiceImpl — gerar() (apuração somente leitura) e enviar() (persiste e transmite) irão ficar separados; enviar() executará apurar() novamente em transação própria antes de gravar.
- DeclaracaoSmepaMsNativeQueryImpl — findSaldosEstoque/findTerceirosEstoque irão apurar o saldo por item e localizar o terceiro pela nota fiscal mais recente (mesmo critério do H010).
- SmepaMsApiConfig.getAmbiente() — irá decidir produção x homologação consultando ClienteClient.ehClienteReal() (novo endpoint no gestao-empresa).
- SmepaMsTransmissorServiceImpl — irá autenticar via OAuth2 client_credentials e manter o token em cache em memória por ambiente até expirar.
- SmepaMsPayloadMapper — irá montar o JSON no formato exigido pela API (agrupando por produto e por IE de terceiro).
- Front-end — irão ser criados os módulos arquivosDigitais (config genérica), produtoSmepaMs (catálogo) e smepaMs (list/form/retorno/detalhamento); e a aba SMEPA/MS no Item Filial (Dados Adicionais).
Regra de negócio aplicada
- Haverá no máximo uma configuração de Arquivos Digitais por filial; salvar fará upsert dessa linha.
- SMEPA/MS só será oferecida como obrigação/aba quando a UF da filial for MS; obrigações federais aparecerão para todas as UFs.
- O ambiente de transmissão (produção/homologação) será determinado automaticamente pelo eh-cliente-real, para bases de teste não enviarem declarações reais.
- Itens sem terceiro localizado nas notas fiscais irão gerar impedimento e bloquear o envio da declaração.
- Cada tentativa de envio (sucesso ou erro) irá gerar um novo registro de histórico, sem sobrescrever tentativas anteriores.
---
Ambientes da API SMEPA-MS
- Em desenvolvimento e homologação, a API de produção da SMEPA-MS nunca será utilizada — o sistema sempre irá transmitir para a API de homologação nesses ambientes.
- Em produção, a API de produção só será utilizada quando o cliente tiver a flag CLIENTE_REAL marcada no cadastro de empresa (eh-cliente-real); demais clientes em produção continuarão sendo direcionados para a API de homologação.

## customfield_10082

⚠️ Aprovado com ressalvas — Revisão de Código | NMTZ-11468 | PRs: #11328, #6566, #653, #19084, #95, #704, #110, #148
A implementação cobre todos os requisitos principais da integração SMEPA-MS, incluindo configuração, cadastro de produto, apuração, transmissão e histórico, mas há dependência de migrations e arquivos de frontend não visíveis no diff, além de possíveis detalhes de UI e banco não verificáveis devido ao corte do diff.
---
Requisitos e regras de negócio
- Criar menu "Arquivos Digitais" com configuração da SMEPA/MS, incluindo CRUD, filtro por UF, campo Chave de Acesso, validação de unicidade, edição/inativação: ✅ Atendido
- → ConfiguracaoArquivoDigital.java: entidade criada com campo chaveAcessoSmepaMs e vínculo à filial
- → ConfiguracaoArquivoDigitalControllerImpl.java: CRUD e busca por filial logada
- → ConfiguracaoArquivoDigitalServiceImpl.java: lógica de filtro por UF, upsert, tipos disponíveis
- → TipoArquivoDigitalEnum.java: enumeração de obrigações digitais
- Adicionar campo “Código Produto SMEPA/MS” no cadastro do Item, visível apenas para filiais do MS, persistido, inteiro, não obrigatório para outros estados: ✅ Atendido
- → Item.java: campo produtoSmepaMs (ManyToOne) adicionado, não auditado
- → ProdutoSmepaMs.java: entidade catálogo de produtos SMEPA-MS
- Determinar automaticamente a posse do estoque (INDPROP) e a pessoa terceira (IDPESSPROP) conforme regras de TIPO_SALDO_ESTOQUE e notas fiscais, bloqueando envio se não localizado: ✅ Atendido
- → IndicadorPropriedadeSmepaMsEnum.java: enum com regras de mapeamento e naturezas
- → DeclaracaoSmepaMsServiceImpl.java: lógica de apuração, busca de terceiros, bloqueio com mensagem clara
- → DeclaracaoSmepaMsNativeQueryImpl.java: consulta SQL para apuração e busca de terceiros
- → findSaldosEstoque.sql: consulta saldo por tipo
- → findTerceiroEstoque.sql: consulta terceiro via nota fiscal
- Criar consulta de dados SMEPA-MS, parametrizada por estabelecimento e período, agrupando por produto e situação, ignorando itens sem código, separando sementes, detalhando terceiros, retornando três conjuntos de dados: ✅ Atendido
- → DeclaracaoSmepaMsNativeQueryImpl.java: implementação das queries
- → findSaldosEstoque.sql: consulta saldo agrupado
- → findTerceiroEstoque.sql: consulta terceiros
- Enviar Declaração SMEPA-MS, com validações (chave, código produto, período futuro), geração do payload, transmissão via API, armazenamento do envio e retorno, painel de filtros, detalhamento, download dos JSONs, bloqueio conforme regras: ✅ Atendido
- → DeclaracaoSmepaMsServiceImpl.java: validações, geração, transmissão, armazenamento, detalhamento, download JSON
- → SmepaMsApiConfig.java: configuração de ambiente, URLs, headers
- → SmepaMsTransmissorServiceImpl.java: obtenção de token, envio, interpretação do retorno, cache de token
- → SmepaMsPayloadMapper.java: montagem do payload conforme regras
- → messages.properties: mensagens de erro e sucesso
- Armazenar declarações SMEPA-MS enviadas, com tabela de histórico, consulta por filial/período, sem sobrescrever tentativas anteriores, exibindo na aba Retorno: 🔵 Pendente – (diff cortado por limite de tamanho; migrations e parte do frontend não visíveis)
- → (aguardando bloco visível das migrations e arquivos de frontend para confirmação total)
- Cadastrar Chave de Acesso SMEPA-MS na Filial, visível apenas para MS, persistido, recuperado, comprimento adequado: ✅ Atendido
- → ConfiguracaoArquivoDigital.java: campo chaveAcessoSmepaMs
- → ConfiguracaoArquivoDigitalServiceImpl.java: lógica de persistência e recuperação
- Cadastrar Código de Produto SMEPA-MS na Mercadoria, visível apenas para clientes com filial MS, inteiro, persistido, não obrigatório para outros estados: ✅ Atendido
- → Item.java: campo produtoSmepaMs
- → ProdutoSmepaMs.java: entidade catálogo
- Determinar automaticamente a posse do estoque (INDPROP) e a pessoa terceira (IDPESSPROP) conforme regras, bloqueando envio se não localizado: ✅ Atendido
- → DeclaracaoSmepaMsServiceImpl.java: lógica de apuração, bloqueio, mensagens
- Criar Query de Dados SMEPA-MS conforme regras, fonte ESTOQUE_SALDO, agrupamentos, filtros, detalhamento: ✅ Atendido
- → DeclaracaoSmepaMsNativeQueryImpl.java: queries implementadas
- → findSaldosEstoque.sql: consulta saldo
- → findTerceiroEstoque.sql: consulta terceiros
- Enviar Declaração SMEPA-MS, bloqueios, geração, transmissão, download JSON, detalhamento, exibição de status, histórico: 🔵 Pendente – (diff cortado por limite de tamanho; parte do frontend e migrations não visíveis)
- → (aguardando bloco visível dos arquivos de frontend e migrations para confirmação total)
- Armazenar declarações SMEPA/MS enviadas, histórico, consulta, exibição na aba Retorno: 🔵 Pendente – (diff cortado por limite de tamanho; migrations e frontend não visíveis)
- → (aguardando bloco visível das migrations e arquivos de frontend para confirmação total)
---
🗄️ Banco de dados e migrations
- [MÉDIO] (migrations não visíveis): Não foi possível verificar a criação das tabelas DECLARACAO_SMEPA_MS, DECLARACAO_SMEPA_MS_ITEM, CONFIGURACAO_ARQUIVO_DIGITAL, PRODUTO_SMEPA_MS, nem a adição de colunas em ITEM/ITEM_AUD, pois os arquivos .sql aparecem apenas na lista de arquivos, não no diff. → Sugerido revisar as migrations para garantir FKs, índices e constraints conforme especificação.
---
⚙️ Backend e orientação a objetos
- [MÉDIO] DeclaracaoSmepaMsServiceImpl.java: O método de apuração e transmissão está bastante acoplado e complexo, misturando lógica de negócio, validação e persistência. → Sugerido refatorar para separar claramente as responsabilidades (apuração, validação, transmissão, persistência) em métodos ou classes distintas para facilitar manutenção e testes.
- [MÉDIO] SmepaMsTransmissorServiceImpl.java: O cache de token OAuth2 é implementado em memória, o que pode causar problemas em ambientes clusterizados ou com múltiplas instâncias. → Sugerido documentar a limitação ou considerar cache distribuído se necessário para produção.
---
🖥️ Frontend
- [MÉDIO] (arquivos de frontend não visíveis): Não foi possível verificar a implementação completa dos fluxos de UI, filtros, detalhamento, exibição de mensagens e histórico, pois os arquivos aparecem apenas na lista, não no diff. → Sugerido revisar os componentes Angular para garantir aderência total à especificação, especialmente nos fluxos de confirmação, bloqueio e exibição de mensagens.
---
🧪 Qualidade, testes e clean code
- [BAIXO] SmepaMsPayloadMapper.java: O método normalizar(BigDecimal) pode ser extraído/utilizado como utilitário estático para evitar duplicação em outros pontos do sistema. → Sugerido avaliar refatoração para utilitário comum se houver uso recorrente.
