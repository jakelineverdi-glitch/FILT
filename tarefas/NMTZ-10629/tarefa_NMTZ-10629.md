---
chave: NMTZ-10629
tipo: Melhoria
area: fiscal
status: EM_ANDAMENTO
extraido_em: 2026-08-06
---

# NMTZ-10629 — Snapshot do Jira

> Gerado por `scripts/criar_pasta_tarefa.py` a partir do `jira_adapter`.
> Isto é um retrato do momento da extração — para o estado atual da
> tarefa, consulte o Jira diretamente. Rode com `--atualizar-jira` para
> regravar este arquivo com um snapshot mais recente.

## summary

FISCAL - Implementação base de cálculo e fórmula 

## description

1 - Rotina(s)
1.1 - Base de Cálculo
- Caminho: ERP>>Configurações>>Fiscal>>Base de Cálculo.
- Regra de negócio: Esta rotina existe para que o analista fiscal ou contador possa configurar regras dinâmicas de apuração de valores fiscais e contábeis, definindo filtros de documentos, variáveis de valores e fórmulas matemáticas parametrizáveis, assim permitindo que o sistema calcule automaticamente impostos, retenções ou indicadores fiscais conforme a legislação e as particularidades da empresa, reduzindo cálculos manuais e garantindo maior aderência às obrigações acessórias;
- Pré-requisitos: Para utilizar esta rotina, é necessário;
- Possuir cadastros previamente configuradores no sistema;
- Possuir movimentações fiscais ou contábeis registradas para que os cálculos possam buscar os valores.
- Como usar: <link do manual>
2 - História de usuário
Como um analista fiscal ou contador eu quero configurar regras dinâmicas de base de cálculo com filtros fiscais parametrizáveis, variáveis de valores e fórmulas matemáticas para que o sistema realize automaticamente a apuração de impostos, ajustes ou indicadores fiscais conforme a legislação e as regras específicas da empresa, eliminando cálculos manuais e garantindo rastreabilidade dos valores apurados.
3 - Requisitos
3.1 - Criar tela principal da rotina de Base de Cálculo
- Descrição: Neste requisito deve ser criada a tela principal da rotina de Base de Cálculo no módulo fiscal, responsável por listar, pesquisar e dar acesso ao gerenciamento das regras de cálculo cadastradas;
- Funcionalidades:
- Criar tela principal com cabeçalho "Base de Cálculo";
- Disponibilizar botão "Novo" para inclusão de novas bases;
- Disponibilizar botão Filtro/Pesquisa para localizar cadastros;
- Exibir tabela com os cadastros existentes.
- A tabela deverá conter as colunas:
- Código - Sequencial gerado automaticamente pelo sistema;
- Descrição - Identificação da base de cálculo;
- % sobre a base - Percentual aplicado na base configurada.
- O cadastro de Base de Cálculo é geral, ou seja, não está vinculado a um estabelecimento específico. Uma base cadastrada em qualquer estabelecimento (matriz ou filial) estará disponível para uso em todos os demais estabelecimentos da empresa.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Dependência: Nenhuma.
3.2 - Permitir incluir e editar cadastro de Base de Cálculo
- Descrição: Neste requisito deve ser implementado o modal de cadastro e edição de uma Base de Cálculo, exibido ao acionar o botão "Novo" ou ao editar um registro existente na tela principal. O modal deverá conter todos os campos e grupos de configuração da regra de cálculo;
- Funcionalidades:
- Campos obrigatórios:
- Descrição - Identificação da base de cálculo;
- % sobre o cálculo - Percentual aplicado sobre a base;
- N° de meses a retroagir - Quantidade de meses anteriores considerados no cálculo. Exemplo de comportamento: Se informado 2 meses, ao executar o cálculo o sistema deverá considerar:
- Saldo do mês atual e o saldo dos 2 meses anteriores.
- Campo de preenchimento não obrigatório;
- Ações disponíveis no modal:
- Salvar — persiste o cadastro
- Testar Base — executa o cálculo com base nas configurações
- Voltar — retorna à tela principal sem salvar.
- O modal deverá conter dois grupos de configuração:
- Parâmetros de Cálculo — onde serão definidos os filtros de documentos fiscais que comporão a base (detalhados nos requisitos 3.5, 3.6 e 3.7);
- Variáveis de Cálculo — onde será montada a fórmula de cálculo combinando bases e valores fixos (detalhado no requisito 3.10).
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Dependência: Requisito 3.1.
3.3 - Permitir testar a base de cálculo configurada (atualizado)
- Descrição: Neste requisito deve ser implementado o comportamento do botão "Testar Base", disponível no modal de cadastro e edição da Base de Cálculo. Ao ser acionado, o sistema deverá abrir um card em tela permitindo que o usuário informe o estabelecimento e o período desejado, visualize os filtros configurados na base, execute o cálculo e detalhe os documentos que compuseram o resultado.
- Funcionalidades:
- Ao clicar no botão "Testar Base", o sistema deverá abrir um card com os seguintes campos:
- Estabelecimento — campo obrigatório para informar de qual estabelecimento o sistema deve buscar as informações para execução do teste; permite seleção múltipla;
- Data Início — campo de data obrigatório para informar o início do período a ser considerado no teste;
- Data Fim — campo de data obrigatório para informar o fim do período a ser considerado no teste.
- Seção "Filtros aplicados" — exibida imediatamente ao abrir o card, antes mesmo da execução do cálculo. Apresenta um resumo dos filtros configurados na base de cálculo em edição, organizados por categoria. Exemplos de categorias exibidas: Geral (% sobre o cálculo), Operações, Modelo, Variáveis de Cálculo. O objetivo é permitir que o usuário confirme visualmente quais configurações serão consideradas antes de executar o teste.
- Ações disponíveis no card (antes de calcular):
- Calcular — executa o cálculo da base considerando o estabelecimento, período informado e as configurações definidas na Base de Cálculo;
- Fechar — fecha o card e retorna ao modal de cadastro sem realizar nenhuma alteração.
- Após a execução do cálculo:
- O card exibe o bloco "Resultado do cálculo" com o valor apurado pelo sistema, em formato numérico. Este campo é somente leitura, não sendo permitida edição manual;
- A seção "Filtros aplicados" permanece visível;
- O botão "Detalhar" é habilitado, permitindo que o usuário visualize os documentos fiscais que compuseram o cálculo.
- Ao acionar o botão "Detalhar":
- O card se expande para tela cheia, exibindo uma tabela paginada com os documentos que participaram do cálculo;
- A tabela deve conter as colunas: Estabelecimento, Nº Nota, Série, Emissão, Movimentação, Modelo, CFOP, CST, Pessoa, Item e Valor Contábil;
- O campo Nº Nota deve ser exibido como link, permitindo ao usuário navegar diretamente ao documento fiscal correspondente.
- O teste deve considerar exatamente as configurações salvas ou pendentes do cadastro em edição (parâmetros, filtros e variáveis de cálculo).Protótipo: 
- [conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Dependência: Este requisito depende da conclusão dos seguintes requisitos: 3.2, 3.5, 3.6, 3.7, 3.8, 3.9 e 3.10.
3.4 - Implementar comportamento do campo "N° de meses a retroagir"
- Descrição: Neste requisito deve ser implementado o comportamento do campo "N° de meses a retroagir", disponível no modal de cadastro e edição da Base de Cálculo. Quando informado, o sistema deverá ampliar o período de apuração, somando ao mês de execução os saldos dos meses anteriores conforme a quantidade configurada;
- Funcionalidades:
- O campo "N° de meses a retroagir" é de preenchimento não obrigatório;
- Quando não informado, o sistema deve considerar apenas o saldo do mês de execução da base;
- Quando informado, o sistema deverá:
- Considerar o saldo do mês de execução da base;
- Somar o saldo dos N meses anteriores ao mês de execução, conforme o valor configurado no campo;
- O período retroativo deve ser calculado a partir do mês imediatamente anterior ao mês de execução, retrocedendo a quantidade de meses informada.
- Exemplo de comportamento:
- Mês de execução: Janeiro/2025 (01/2025);
- N° de meses a retroagir: 2;
- O sistema deverá considerar:
- Saldo de Janeiro/2025 (mês de execução);
- Saldo de Dezembro/2024 (1° mês retroativo);
- Saldo de Novembro/2024 (2° mês retroativo);
- Total: somatório dos saldos dos 3 meses (mês de execução + 2 meses anteriores).
- A retroatividade deve ser aplicada tanto para os valores provenientes de documentos fiscais (configurados nos Parâmetros de Cálculo) quanto para os valores de contas contábeis (quando habilitados);
- O período retroativo deve respeitar a virada de ano, ou seja, ao retroagir além de janeiro, o sistema deve considerar os meses do ano anterior corretamente.
- Protótipo: Não se aplica
- Dependência: Este requisito depende da conclusão dos seguintes requisitos: 3.2, 3.5, 3.6, 3.7, 3.8 e 3.9.
3.5 - Permitir configurar Parâmetros de Cálculo por Documentos
- Descrição: Neste requisito deve ser implementada, dentro do grupo Parâmetros de Cálculo, a aba Documentos, onde serão definidos os filtros fiscais que determinarão quais movimentações serão consideradas na apuração da base de cálculo. Cada sub-aba representa um critério de filtro independente e opcional;
- Funcionalidades:
- A aba Documentos deverá conter as seguintes sub-abas, cada uma com seu critério de filtro específico:
- Operações; Modelo; Séries; Tributações; Class. Trib.; Nat. Oper. de Isenção; Naturezas; Itens; NCM; Serviços; Pessoas; Valores; Cidades; C195; C197.
- Cada sub-aba deverá possuir:
- Checkbox "Configuração Ativa" — quando desmarcado, o sistema deve ignorar completamente aquele filtro na execução do cálculo;
- Tabela de seleção com os registros disponíveis no sistema;
- Coluna "Ativo" — checkbox para marcar quais registros da tabela participarão do cálculo; apenas os marcados como Ativo deverão ser considerados quando a Configuração Ativa estiver habilitada.
- Protótipo: 
- Dependência: Nenhuma.
3.6 - Permitir configurar filtros por Operações fiscais
- Descrição: Neste requisito deve ser implementada a sub-aba Operações, dentro da aba Documentos, onde o usuário definirá quais tipos de operações fiscais serão considerados na apuração da base de cálculo, funcionando como filtro sobre os documentos fiscais existentes no sistema;
- Funcionalidades:
- Exibir checkboxes permitindo ao usuário selecionar os tipos de operação desejados:
- Entrada — considera apenas documentos fiscais de entrada (notas de compra ou devoluções recebidas), com base no campo "Entrada/Saída" da nota;
- Saída — considera apenas documentos fiscais de saída (notas de venda ou remessa), com base no campo "Entrada/Saída" da nota;
- Normal — considera apenas operações classificadas como normal no cadastro da operação fiscal (checkbox "Normal" marcado);
- Devolução — considera apenas operações classificadas como devolução no cadastro da operação fiscal (checkbox "Devolução" marcado);
- Transferência — considera apenas operações de transferência entre estabelecimentos (campo "Tipo Transferência" marcado no cadastro da operação fiscal);
- Serviço — considera apenas operações de prestação de serviços (campo "Prestação Serviço" marcado no cadastro da operação fiscal).
- Quando nenhum checkbox acima estiver selecionado e a Configuração Ativa estiver habilitada, o sistema deverá permitir a seleção manual de operações por CFOP, exibindo tabela com as colunas:
- Ativo — checkbox de seleção;
- Operação — código da operação fiscal;
- Descrição — descrição da operação fiscal;
- Movimentação — indicador E (Entrada) ou S (Saída);
- CFOP — código fiscal da operação.
- Apenas os registros marcados como Ativo deverão ser considerados no cálculo da base.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Dependência: Nenhuma.
3.7 - Permitir configurar filtros fiscais adicionais para documentos
- Descrição: Neste requisito deve ser implementado o comportamento das demais sub-abas de filtro presentes na aba Documentos, cada uma permitindo que o usuário restrinja quais documentos fiscais comporão a base de cálculo com base em critérios específicos. Quando a Configuração Ativa de uma sub-aba estiver desmarcada, o sistema deve ignorar completamente aquele filtro.
- Funcionalidades:
- Modelo — filtra documentos por modelo fiscal (NF-e, NFC-e, CT-e etc.); tabela com colunas Ativo, Código e Descrição; origem: Atualização Automática » Modelo de Documento;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Séries — filtra documentos por série fiscal; diferente das demais sub-abas, esta aba não exibe uma tabela com as séries existentes no sistema para seleção. O comportamento é o seguinte:
- Ao habilitar o checkbox "Configuração Ativa", o sistema exibe um campo de texto "Nova série" acompanhado do botão "Adicionar";
- O usuário deve informar manualmente o código da série no campo e clicar em "Adicionar" para incluí-la na configuração;
- As séries adicionadas são listadas em uma tabela com as colunas:
- Série — código da série informada pelo usuário;
- Ações — botão para excluir a série da configuração.
- Apenas as séries presentes nessa listagem serão consideradas como filtro na execução do cálculo;
- Quando a Configuração Ativa estiver desmarcada, o filtro de séries é completamente ignorado no cálculo.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Tributações — filtra documentos pela situação tributária dos itens; o que antes era uma única sub-aba foi dividido em duas sub-abas independentes:
- Tributação ICMS — filtra documentos pelo CST de ICMS dos itens; exibe tabela com as colunas Ativo (checkbox de seleção), CST e Descrição; origem: Atualização Automática » CST ICMS. Disponibiliza campo Filtrar para localizar registros na listagem. Apenas os registros marcados como Ativo serão considerados no cálculo quando a Configuração Ativa estiver habilitada;
- Tributação PIS/COFINS — filtra documentos pelo CST de PIS/COFINS dos itens; exibe tabela com as colunas Ativo (checkbox de seleção), CST e Descrição; origem: Atualização Automática » CST PIS/COFINS. Disponibiliza campo Filtrar para localizar registros na listagem. Apenas os registros marcados como Ativo serão considerados no cálculo quando a Configuração Ativa estiver habilitada.
- Ambas as sub-abas possuem o checkbox "Configuração Ativa" — quando desmarcado, o filtro correspondente é completamente ignorado na execução do cálculo, independentemente dos registros marcados.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Class. Trib. — filtra documentos por classificação tributária; tabela com colunas Ativo, Classificação Tributária e CST IBS/CBS; origem: Atualização Automática » Classificação Tributária;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Nat. Oper. de Isenção — filtra documentos que possuam natureza de isenção de PIS/COFINS; tabela com colunas Ativo, CST, Natureza de Op. Isenção e Descrição; origem: Atualização Automática » Natureza Isenção PIS/COFINS;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Naturezas — filtra documentos por natureza de operação; tabela com colunas Ativo, Natureza de Operação, Tipo Documento e Descrição; origem: Cadastro » Natureza de Operação;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Itens — filtra documentos por produtos específicos; tabela com colunas Ativo, Item e Descrição; origem: Cadastro » Itens;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- NCM — filtra documentos pela classificação fiscal do produto; tabela com colunas Ativo, NCM e Descrição; origem: Atualização Automática » NCM;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Serviços — filtra documentos por código de serviço; tabela com colunas Ativo, Código, Serviço e Descrição; origem: Atualização Inteligente » Código de Serviços;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Pessoas — filtra documentos por cliente ou fornecedor; tabela com colunas Ativo, Pessoa, Nome e CNPJ/CPF; origem: Cadastro » Pessoa;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Cidades — filtra documentos por localidade; tabela com colunas Ativo, UF e Nome; origem: Atualização Automática » Cidade;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- C197 — filtra documentos por ajuste fiscal utilizado no registro C197 do SPED Fiscal; tabela com colunas Ativo, Cód. Ajuste, Descrição Cód., Base ICMS, Alíquota ICMS e Valor Ajuste; origem: Atualização Automática » Ajustes e Informação 5.3 e campos da aba ICMS dos itens da nota;
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
3.8 - Permitir configurar variáveis de valores fiscais
- Descrição: Neste requisito deve ser implementada a sub-aba Valores, dentro da aba Documentos, permitindo que o usuário selecione quais valores fiscais e contábeis dos documentos serão disponibilizados como variáveis para composição da base de cálculo. Deverá conter duas abas principais: Gerais e IVA;
- Funcionalidades:
- Aba Gerais — valores provenientes dos documentos e itens fiscais, organizados nos seguintes modais:
- Modal Gerais — Valor Frete, Desconto Geral, Valor Seguro, Valor Funrural e Dif. Alíquota do documento fiscal;
- Modal Itens — Valor Contábil, Desc. Unitário e Dif. Alíq. dos itens;
- Modal FCP — FCP-ST e Valor FCP;
- Modal DIFAL — ICMS Interestadual e ICMS Partilha Destino dos itens;
- Modal PIS — Base de Cálculo e Valor do Imposto de PIS dos itens;
- Modal COFINS — Base de Cálculo e Valor do Imposto de COFINS dos itens;
- Modal IPI — Base de Cálculo, Valor do Imposto e Isentas do IPI dos itens;
- Modal ICMS — Matriz com linhas de tipo de valor (Base de Cálculo, Valor do Imposto, Isentas e Outros) cruzadas com colunas de tributação (Normal, Substituição Tributária, Não Tributado, Diferidas e Suspensas).
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
- Aba IVA — valores relacionados à Reforma Tributária (IBS/CBS):
- Modal CBS — Base de Cálculo e Valor do Imposto da CBS, obtidos na aba IBS/CBS dos itens da nota;
- Modal IBS — Base de Cálculo e Valor do Imposto do IBS, obtidos na aba IBS/CBS dos itens da nota.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
3.9 - Permitir configurar variáveis de contas contábeis
- Descrição: Neste requisito deve ser implementada a aba Contas Contábeis dentro dos Parâmetros de Cálculo, permitindo que o usuário inclua saldos contábeis do plano de contas da empresa como variáveis na composição da base de cálculo. Quando a opção estiver desabilitada, o sistema deve ignorar completamente os dados contábeis no cálculo;
- Essa funcionalidade possibilita que a base de cálculo seja composta não apenas por valores fiscais de documentos, mas também por informações contábeis, ampliando a flexibilidade das regras.
- Funcionalidades:
- Exibir checkbox "Considerar valores por contas":
- Marcado — habilita a configuração e considera as contas no cálculo;
- Desmarcado — ignora completamente os dados contábeis na execução.
- Quando habilitado, exibir tabela de Contas Contábeis com as colunas:
- Sintética — código da conta sintética do plano de contas (visualização e agrupamento);
- Analítica — código da conta analítica que possui movimentação contábil;
- Descrição — descrição da conta contábil;
- % — campo editável; percentual a ser aplicado sobre o saldo da conta no cálculo;
- Saldo Ant. Transf.? — seleção SIM/NÃO; define se o saldo considerado é antes (SIM) ou após (NÃO) a transferência de resultado;
- Do Saldo — define qual tipo de saldo será recuperado: Inicial, Final, Débito, Crédito, Mês ou Ano Anterior;
- Red. Sintética — código reduzido da conta sintética;
- Tipo de Saldo — seleção entre "Da Conta" (saldo direto da conta) e "Centro de Resultado" (saldo filtrado pelo centro vinculado);
- Centro de Resultado — centro de resultado vinculado à conta; considerado apenas quando Tipo de Saldo for "Centro de Resultado".
- Origem dos dados: Plano de Contas da empresa (contas sintéticas e analíticas), lançamentos contábeis para apuração dos saldos e Centros de Resultado vinculados às contas.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
3.10 - Permitir configurar variáveis de cálculo
- Descrição: Neste requisito deve ser implementado o modal Variáveis de Cálculo, onde o usuário poderá construir a fórmula de apuração da base de cálculo combinando bases já cadastradas e valores fixos por meio de operadores matemáticos. O sistema deverá interpretar a fórmula configurada, substituir cada variável pelo valor apurado e calcular o resultado final;
- Funcionalidades:
- Exibir área de variáveis disponíveis contendo:
- Bases de Cálculo — listagem de todas as bases cadastradas no sistema, identificadas por código e descrição, disponíveis para arrastar à área de fórmula;
- Valor Fixo — opção que, ao ser arrastada para a área de fórmula, cria um campo editável para que o usuário informe um valor numérico fixo.
- Exibir área de montagem da fórmula, onde o usuário poderá:
- Arrastar e ordenar variáveis (bases ou valores fixos);
- Aplicar operadores matemáticos entre as variáveis: Soma (+), Subtração (−), Multiplicação (×) e Divisão (÷);
- Remover, reordenar e editar variáveis já inseridas na fórmula.
- Exemplos de fórmulas suportadas: Base A + Base B | Base A * 10% | (Base A + Base B) / Base C
- Regra de variável sem valor: caso uma variável utilizada na fórmula não retorne valor (nula ou sem movimentação no período), o sistema deverá considerá-la como zero, sem interromper o cálculo;
- O resultado final da fórmula deverá compor a base utilizada no cálculo do percentual configurado no cabeçalho do cadastro.
- Origem dos dados:
- As variáveis disponíveis deverão ser obtidas a partir:
- Base de Cálculo cadastradas na rotina "Base de Cálculo";
- Valor Fixo informado manualmente pelo usuário no momento da configuração.
- Regra importante: caso uma variável utilizada na fórmula não retorne valor (nula ou sem movimento), o sistema deverá considerar valor zero.
- Protótipo: 
[conteúdo visual omitido — ver página/tarefa original]
4 - Critérios de aceite
4.1 - Validar tela principal e cadastro
- A tela principal deve listar todos os cadastros de Base de Cálculo com as colunas Código, Descrição e % sobre a base;
- O botão "Novo" deve abrir o modal de cadastro corretamente;
- O botão de pesquisa deve filtrar registros pelo texto informado;
- Ao salvar um novo cadastro, o código deve ser gerado automaticamente e o registro deve aparecer na listagem;
- O cadastro deve ser geral, ou seja, uma base criada em qualquer estabelecimento deve estar disponível e visível para todos os demais estabelecimentos da empresa (matriz e filiais).
4.2 - Validar filtros de documentos (atualizado)
- Cada sub-aba de filtro deve respeitar o comportamento do checkbox Configuração Ativa:
- Desmarcada → o filtro é completamente ignorado no cálculo, independentemente dos registros marcados na tabela;
- Marcada → apenas os registros com coluna Ativo selecionada devem participar do cálculo.
- A sub-aba Operações deve filtrar corretamente por tipo de operação (Entrada, Saída, Normal, Devolução, Transferência e Serviço) com base nos campos do cadastro da operação fiscal;
- Quando nenhum tipo de operação for selecionado e a Configuração Ativa estiver marcada, a tabela de CFOP deve ser exibida para seleção manual;
- A sub-aba Séries deve permitir que o usuário informe manualmente o código da série e a adicione via botão "Adicionar"; apenas as séries presentes na listagem devem ser consideradas no cálculo quando a Configuração Ativa estiver marcada; o usuário deve conseguir excluir séries adicionadas;
- A sub-aba Tributação ICMS deve exibir a listagem de CSTs de ICMS e filtrar o cálculo apenas pelos registros marcados como Ativo quando a Configuração Ativa estiver habilitada;
- A sub-aba Tributação PIS/COFINS deve exibir a listagem de CSTs de PIS/COFINS e filtrar o cálculo apenas pelos registros marcados como Ativo quando a Configuração Ativa estiver habilitada;
- O campo Filtrar disponível nas sub-abas Tributação ICMS e Tributação PIS/COFINS deve localizar registros na listagem pelo código CST ou descrição.
4.3 - Validar botão Testar Base (atualizado)
- Ao clicar no botão "Testar Base", o card deve ser aberto corretamente com os campos Estabelecimento, Data Início e Data Fim;
- Os campos Estabelecimento, Data Início e Data Fim devem ser obrigatórios para execução do teste;
- A seção "Filtros aplicados" deve ser exibida imediatamente ao abrir o card, antes mesmo da execução do cálculo, listando corretamente os filtros configurados na base (ex.: Geral, Operações, Modelo, Variáveis de Cálculo);
- Ao acionar o botão "Calcular", o sistema deve calcular a base com as configurações definidas e o período informado, exibindo o resultado no bloco "Resultado do cálculo";
- O campo Resultado do cálculo deve ser somente leitura, não permitindo edição manual;
- Após o cálculo, o botão "Detalhar" deve ser habilitado;
- Ao acionar o botão "Detalhar", o card deve se expandir para tela cheia exibindo a tabela paginada com os documentos que compuseram o cálculo, contendo as colunas: Estabelecimento, Nº Nota, Série, Emissão, Movimentação, Modelo, CFOP, CST, Pessoa, Item e Valor Contábil;
- O campo Nº Nota deve ser exibido como link navegável ao documento fiscal correspondente;
- Ao acionar o botão "Fechar", o card deve ser encerrado sem realizar nenhuma alteração no cadastro.
4.4 - Validar N° de meses a retroagir
- Quando o campo não for informado, o sistema deve considerar apenas o saldo do mês de execução da base;
- Quando informado, o sistema deve somar o saldo do mês de execução com os saldos dos N meses anteriores conforme o valor configurado;
- A retroatividade deve respeitar a virada de ano, considerando corretamente os meses do ano anterior;
- A retroatividade deve ser aplicada tanto para valores de documentos fiscais quanto para valores de contas contábeis.
4.5 - Validar variáveis de valores fiscais
- Os valores exibidos em cada modal da aba Gerais devem corresponder aos campos corretos da nota fiscal e de seus itens;
- Os valores da aba IVA (CBS e IBS) devem ser obtidos corretamente da aba IBS/CBS dos itens da nota;
- A seleção de uma variável de valor deve disponibilizá-la para uso na fórmula de cálculo do grupo Variáveis de Cálculo.
4.6 - Validar variáveis de contas contábeis (atualizado)
- Com "Considerar valores por contas" desmarcado: a tabela de Contas Contábeis não deve ser exibida em tela e o sistema não deve considerar nenhum dado contábil na execução do cálculo;
- Com "Considerar valores por contas" marcado: a tabela de Contas Contábeis deve ser exibida imediatamente, permitindo a inclusão e configuração das contas;
- Com contas configuradas e checkbox marcado, o sistema deve recuperar o saldo da conta conforme o tipo de saldo configurado (Inicial, Final, Débito, Crédito, Mês ou Ano Anterior), respeitando a configuração de Saldo Ant. Transf. e o percentual informado;
- Quando Tipo de Saldo for "Centro de Resultado", o saldo deve ser filtrado pelo centro de resultado vinculado à conta.
4.7 - Validar montagem e execução da fórmula
- O usuário deve conseguir arrastar variáveis e montar fórmulas com os quatro operadores disponíveis (+, −, ×, ÷);
- A ordem das operações deve seguir a sequência definida pelo usuário na montagem;
- Variáveis sem valor no período devem ser tratadas como zero, sem interromper o cálculo;
- O botão "Testar Base" deve executar o cálculo com as configurações definidas e exibir o resultado para validação antes de salvar.

## comment

 especificar de onde o sistema vai buscar essas informações dos Tipos de operações. Seria importante especificar a origem dos dados para as tabelas operações, espécie, tributação, etc. 
---
Testes realizados em Homologação Master:
[conteúdo visual omitido — ver página/tarefa original]
---
Testes realizados em produção:
[conteúdo visual omitido — ver página/tarefa original]

## customfield_10068

1. Menu
ERP » Configurações » Fiscal » Base de Cálculo
---
2. Objetivo
Permitir a criação de regras dinâmicas para o cálculo automatizado de impostos, ajustes e indicadores fiscais, possibilitando o rastreamento dos valores apurados com base em documentos fiscais e/ou saldos de contas contábeis.
---
3. Alteração
3.1 Tela Principal
Implementada a nova rotina de Base de Cálculo no módulo fiscal, com uma tela principal que exibe os cadastros existentes em uma tabela contendo Código, Descrição e % sobre a base. A tela permite listar, pesquisar e gerenciar as regras, e disponibiliza o botão "Novo" para inclusão.
⚠️ Os cadastros de Base de Cálculo são gerais: uma base criada em qualquer estabelecimento fica disponível para uso em todos os demais estabelecimentos da empresa.
---
3.2 Cadastro e Edição
Implementada a janela de cadastro e edição de Base de Cálculo, acessível pelo botão "Novo" ou ao selecionar um registro existente. A janela apresenta os seguintes campos:
Campo
Descrição
Descrição *
Nome da base de cálculo (obrigatório)
% sobre o cálculo *
Percentual aplicado sobre o resultado (obrigatório)
Nº de meses a retroagir
Quantidade de meses anteriores a considerar no cálculo (opcional)
A janela disponibiliza os botões Salvar, Testar Base e Voltar, e está organizada em dois grupos de configuração: Parâmetros de Cálculo e Variáveis de Cálculo. Em um novo cadastro, as abas de seleção exibem os dados imediatamente, permitindo que todas as configurações sejam definidas antes do primeiro salvamento.
---
3.3 Grupo: Parâmetros de Cálculo
Define a origem e os filtros dos valores que compõem a base. É possível selecionar uma ou mais origens:
- Documentos: considera os valores dos documentos fiscais emitidos e recebidos.
- Contas Contábeis: considera saldos de contas do plano de contas contábil.
Abas de filtro para Documentos
Cada aba possui a opção "Configuração Ativa": quando habilitada, apenas os registros marcados na tabela são considerados; quando desabilitada, o filtro é ignorado.
Aba
Descrição
Operações
Filtra por tipo: Entrada, Saída, Normal, Devolução, Transferência e Serviço. Se nenhum tipo for selecionado com Configuração Ativa habilitada, exibe a tabela de CFOPs para seleção manual.
Modelo
Filtra por modelo de documento fiscal.
Séries
Permite adicionar e remover séries manualmente.
Tributação ICMS
Filtra por CST de ICMS. Possui campo de busca por código ou descrição.
Tributação PIS/COFINS
Filtra por CST de PIS/COFINS. Possui campo de busca por código ou descrição.
Class. Tributária
Filtra por classificação tributária dos itens.
Nat. Oper. de Isenção
Filtra por natureza de operação de isenção.
Naturezas
Filtra por natureza de operação.
Valores
Define o campo e a origem do valor a ser utilizado no cálculo (ex: Base de Cálculo ICMS, Valor Contábil).
Itens
Filtra por itens específicos.
NCM
Filtra por código NCM.
Serviços
Filtra por serviços.
Pessoas
Filtra por clientes ou fornecedores específicos.
Cidade
Filtra por cidade do documento.
C197
Filtra por código de ajuste C197.
Configuração de Contas Contábeis
Quando a origem "Contas Contábeis" está ativa, é exibida uma tabela para configuração das contas. Para cada conta, o usuário define:
- Conta contábil (sintética ou analítica).
- Tipo de saldo: Inicial, Final, Débito, Crédito, Mês Anterior ou Ano Anterior.
- Percentual de participação da conta no cálculo.
- Se deve ou não considerar o saldo anterior a transferências.
- Tipo: Da Conta ou Centro de Resultado.
Para contas sintéticas, o sistema agrega automaticamente os saldos de todas as contas analíticas vinculadas, respeitando a estrutura hierárquica do plano de contas.
---
3.4 Grupo: Variáveis de Cálculo
Permite compor uma fórmula matemática combinando outras bases de cálculo cadastradas. Quando uma fórmula é definida, ela substitui o cálculo direto dos Parâmetros de Cálculo e seu resultado é o valor final da base.
O usuário monta a fórmula arrastando variáveis (outras bases de cálculo) para a área de montagem e utilizando os operadores do painel "Operadores": adição , subtração (−), multiplicação (×), divisão (÷), parênteses e valores numéricos fixos.
⚠️ A fórmula respeita a precedência matemática padrão: multiplicação e divisão são calculadas antes de adição e subtração. Use parênteses para controlar a ordem de avaliação.
---
3.5 Nº de Meses a Retroagir
Quando preenchido com valor maior que zero, o sistema soma o resultado do mês de execução com os saldos dos meses anteriores indicados. Essa regra se aplica tanto para documentos fiscais quanto para saldos de contas contábeis, respeitando a virada de ano.
Exemplo: com o valor 1, o cálculo considera o mês atual mais o mês imediatamente anterior.
---
3.6 Testar Base
Acessível pelo botão "Testar Base" na janela de cadastro. Ao acionar, um modal é exibido com os campos obrigatórios Estabelecimento (seleção múltipla), Data Início e Data Fim.
Antes da execução, a seção "Filtros aplicados" resume as configurações ativas da base: percentual geral, operações selecionadas, contas contábeis configuradas, fórmula de Variáveis de Cálculo e demais filtros ativos.
Após clicar em "Calcular", o campo "Resultado do cálculo" exibe o valor apurado (somente leitura) e o botão "Detalhar" é habilitado.
Detalhar
Ao acionar "Detalhar", o modal expande para tela cheia exibindo o detalhamento do cálculo por origem:
- Nome da base calculada e resultado final (Bruto × % = Valor).
- Fórmula aplicada com o nome de cada variável e o valor que ela contribuiu.
- Seção Notas Próprias (origem Documentos): colunas Campo, Origem, Bruto × Peso e Valor, com o total agregado dos documentos do período.
- Seção Contas Contábeis: colunas Conta, Reduzido, Saldo × % e Valor, com total por conta e total geral.
- Quando a base usa Variáveis de Cálculo, cada variável referenciada é exibida como um bloco expandido com seu próprio detalhamento (Notas Próprias e/ou Contas Contábeis).
---
4. Configurações Necessárias
Para criar uma nova Base de Cálculo:
- Acesse ERP » Configurações » Fiscal » Base de Cálculo e clique em "Novo".
- Preencha a Descrição e o % sobre o cálculo.
- No grupo Parâmetros de Cálculo, selecione a origem dos valores (Documentos e/ou Contas Contábeis).
- Configure os filtros desejados nas abas disponíveis. Para que um filtro seja considerado, habilite "Configuração Ativa" na respectiva aba e marque os registros desejados.
- Para bases que combinam outras bases, use o grupo Variáveis de Cálculo para montar a fórmula arrastando variáveis e aplicando os operadores.
- Clique em "Salvar" e utilize "Testar Base" para validar o resultado antes de utilizar a base em regras fiscais.

## customfield_10059

🔧 Alterações Realizadas – NMTZ-10629 | PR #914
Resumo das alterações
- Implementado o novo endpoint /saldo-conta para cálculo de saldo agregado de contas contábeis.  ↳ Este endpoint permite que o módulo fiscal consulte o saldo de contas analíticas ou sintéticas, agregando valores conforme a necessidade de cálculo de base.
- Criado o DTO SaldoContaRequest para padronizar os parâmetros de consulta de saldo.  ↳ Este objeto define os dados necessários para solicitar o saldo, como filial, período, tipo de saldo e identificadores de conta.
- Adicionada lógica para calcular o saldo de contas analíticas, incluindo agregação por contas sintéticas.  ↳ O sistema agora pode somar os saldos de todas as contas analíticas que pertencem a uma conta sintética selecionada, considerando sua estrutura hierárquica.
- Permitida a consulta de saldo por diferentes opções, como INICIAL, FINAL, DEBITO, CREDITO, MES_ANTERIOR e ANO_ANTERIOR.  ↳ O usuário pode especificar qual tipo de saldo deseja obter para o período, facilitando a geração de relatórios fiscais.
- Suporte para cálculo de saldo com ou sem transferência (saldoAntTransferencia) e por Centro de Resultado (tipoSaldo).  ↳ A consulta de saldo pode ser refinada para incluir ou excluir transferências e para filtrar por um centro de resultado específico.
- Adicionada uma query para buscar IDs de contas analíticas dentro da hierarquia de uma conta sintética.  ↳ Esta consulta otimiza a busca por todas as contas analíticas que compõem uma conta sintética, essencial para a agregação de saldos.
🔧 Alterações Realizadas – NMTZ-10629 | PR #6480
Resumo das alterações
- Criadas tabelas BASE_CALCULO e BASE_CALCULO_FORMULA para o cadastro principal e sua expressão de cálculo.  ↳ Permite definir e armazenar as regras e a fórmula para o cálculo da base.
- Criada a tabela BASE_CALCULO_ABA para gerenciar a ativação das abas de configuração.  ↳ Controla quais seções de critérios de filtro estão ativas para cada base de cálculo.
- Criadas tabelas de detalhe para BASE_CALCULO para critérios de filtro como CST_ICMS, PESSOA, MODELO_DOCUMENTO, NATUREZA_OPERACAO, ITEM, NCM, CODIGO_AJUSTE_DOCUMENTO_FISCAL (C197), CLASSIFICACAO_TRIBUTARIA_IBS_CBS, SERVICO, CIDADE, SERIE, CST_PIS_COFINS e NATUREZA_ISENCAO.  ↳ Permite especificar os filtros detalhados que serão usados para determinar quais documentos e itens entram no cálculo da base.
- Criada a tabela BASE_CALCULO_OPERACAO para configurar os tipos de operação fiscal considerados.  ↳ Define se o cálculo deve incluir operações de entrada, saída, normal, devolução, transferência ou serviço.
- Criada a tabela BASE_CALCULO_OPERACAO_CFOP para selecionar {{CFOP}}s específicos.  ↳ Permite filtrar o cálculo por Códigos Fiscais de Operações e Prestações específicos.
- Criada a tabela BASE_CALCULO_CONTA para incluir contas contábeis no cálculo, com percentuais e tipos de saldo.  ↳ Integra dados contábeis ao cálculo, permitindo usar saldos de contas específicas com pesos definidos.
- Substituída a tabela BASE_CALCULO_OPERACAO_CFOP pela BASE_CALCULO_OPERACAO_FISCAL para vincular a OPERACAO_FISCAL.  ↳ Atualiza a forma de filtrar operações, utilizando o cadastro de Operações Fiscais em vez de CFOPs diretos.
- Criada a tabela BASE_CALCULO_VALOR para armazenar percentuais de peso por campo de cálculo.  ↳ Permite atribuir um peso percentual a diferentes campos de valor que compõem a base de cálculo.
- Criada a tabela BASE_CALCULO_CONTA_CENTRO para vincular contas contábeis a múltiplos centros de resultado.  ↳ Permite que uma conta contábil seja considerada no cálculo para um ou mais centros de resultado específicos.
- Inserido o item de menu Base de Cálculo no caminho "ERP >> Configurações >> Fiscal".  ↳ Adiciona a nova funcionalidade de cadastro de Base de Cálculo ao menu do sistema para acesso pelos usuários.
---
🔧 Alterações Realizadas – NMTZ-10629 | PR #11202
Resumo das alterações
- Implementação do cadastro de Base de Cálculo (BaseCalculo) com suas sub-abas de configuração e fórmula.  ↳ Permite criar e gerenciar diferentes bases de cálculo fiscais, definindo quais dados e regras serão usados para calcular valores específicos.
- Criação da funcionalidade de execução de Base de Cálculo (BaseCalculoExecutor) para calcular, detalhar notas e gerar memorial de cálculo.  ↳ Permite que o sistema execute as bases de cálculo configuradas, mostrando o valor final, as notas fiscais que contribuíram para esse valor e um detalhamento de como o cálculo foi composto.
- Desenvolvimento de serviços de seleção (BaseCalculoSelecaoService) para gerenciar o estado das abas e itens selecionados.  ↳ Facilita a interface do usuário ao carregar e exibir os itens que já foram configurados para uma base de cálculo específica, como tributações, modelos de documento, etc.
- Definição de enumeradores para abas (AbaBaseCalculo), campos de cálculo (CampoBaseCalculo, GrupoCampoBaseCalculo) e tipos de saldo (TipoSaldoConta, TipoSaldoOpcao).  ↳ Padroniza e organiza as opções disponíveis para configuração das bases de cálculo, tornando o sistema mais consistente e fácil de manter.
- Integração com o módulo contábil para obtenção de saldos de contas através do SaldoContabilClient.  ↳ Permite que as bases de cálculo utilizem saldos de contas contábeis como parte de suas fórmulas, buscando esses dados diretamente do sistema de contabilidade.
- Criação de builders de filtro (BaseCalculoFilterBuilder e suas implementações) para a execução da base de cálculo.  ↳ Permite que cada sub-aba da base de cálculo contribua com critérios específicos para filtrar os documentos e itens que serão considerados no cálculo.
- Implementação de um resolvedor de fórmulas (FormulaResolver) para processar expressões matemáticas complexas.  ↳ Habilita a criação de fórmulas personalizadas para as bases de cálculo, permitindo que os usuários definam como os diferentes campos e outras bases de cálculo devem ser combinados.
- Ajuste no cadastro de Base de Cálculo para permitir a configuração das abas mesmo em um registro novo (com id=0), sem exigir que o cadastro seja salvo previamente.  ↳ Melhora a usabilidade, permitindo que o usuário configure todas as abas de uma nova base de cálculo antes de salvá-la pela primeira vez.
---
🔧 Alterações Realizadas – NMTZ-10629 | PR #18906
Resumo das alterações
- Implementada a funcionalidade de Base de Cálculo, incluindo cadastro, listagem e edição de parâmetros.
- Criadas sub-abas dinâmicas para seleção de parâmetros de cálculo, como Operações, Modelos, Séries, Tributações (ICMS e PIS/COFINS), Classificações Tributárias, Naturezas de Isenção, Naturezas, Itens, NCM, Serviços, Pessoas, Valores e Cidades.
- Desenvolvida a aba Contas Contábeis para configuração de valores por conta, incluindo percentual, saldo anterior, tipo de saldo e centros de resultado.
- Adicionado um modal Testar Base para simular o cálculo da Base de Cálculo com filtros específicos.
- Implementado o Memorial de Cálculo com visualização recursiva das fontes de valor e bases de cálculo aninhadas.
- Integrada a Base de Cálculo como uma variável genérica (BASE_CALCULO) no componente de montagem de fórmulas.
- Corrigido o carregamento de catálogos em abas de cadastro novo, permitindo seleção em memória antes de salvar.  ↳ Em um novo cadastro de Base de Cálculo, as abas de seleção agora carregam os dados de catálogo imediatamente, sem a necessidade de salvar o registro principal primeiro.
- Ajustado o evento onChange na aba Valores
Resumo das alterações
- Criação do endpoint /saldo-conta para cálculo de saldo agregado de contas contábeis.  ↳ Permite que o módulo fiscal consulte o saldo de contas analíticas ou sintéticas, agregando os valores conforme a necessidade de cálculo.
- Implementação do DTO SaldoContaRequest para padronizar os parâmetros de consulta de saldo.  ↳ Define a estrutura de dados para solicitar saldos, incluindo filtros por filial, período, tipo de saldo e conta.
- Adição de lógica para agregação de saldos de contas analíticas pertencentes a uma conta sintética.  ↳ Permite obter o saldo consolidado de um grupo de contas analíticas que fazem parte de uma conta sintética, seguindo a hierarquia contábil.
- Desenvolvimento da funcionalidade de cálculo de saldo com base em diferentes opções (INICIAL, FINAL, DEBITO, CREDITO, MES_ANTERIOR, ANO_ANTERIOR).  ↳ Oferece flexibilidade para o módulo fiscal ao solicitar o saldo, permitindo escolher o tipo de saldo desejado para a base de cálculo.
- Inclusão de uma nova query findIdsAnaliticasDaSintetica para identificar analíticas de um subtree de sintética.  ↳ Facilita a busca por todas as contas analíticas relacionadas a uma conta sintética específica, essencial para a agregação de saldos.
- Configuração do endpoint /saldo-conta com authenticationType=PROTECTED para acesso por módulos externos.  ↳ Garante que o módulo fiscal possa acessar o endpoint de saldo mesmo sem ter as permissões específicas do módulo contábil, desde que o usuário esteja autenticado.
---
Resumo das alterações
- Implementada a funcionalidade completa de cadastro de Base de Cálculo (BC), incluindo cabeçalho, abas de seleção de filtros, campos de valores e configuração de fórmula.  ↳ Permite criar e gerenciar diferentes regras para calcular valores fiscais, definindo quais documentos e campos devem ser considerados.
- Desenvolvido o motor de execução para calcular, detalhar e gerar o memorial de cálculo de uma Base de Cálculo.  ↳ Habilita a obtenção do resultado de uma BC para um período e filiais específicos, com a possibilidade de ver as notas fiscais que compuseram o cálculo e um resumo da composição do valor.
- Adicionada a validação de sintaxe para as fórmulas configuradas na Base de Cálculo, utilizando a classe FormulaResolver.  ↳ Garante que as fórmulas inseridas pelos usuários sejam válidas antes de serem salvas, prevenindo erros no cálculo.
- Corrigida a projeção de valores para os campos IBS_BC, CBS_BC, IBS_VALOR e CBS_VALOR no CampoBaseCalculo.  ↳ Assegura que os valores relacionados ao IBS e CBS (impostos da reforma tributária) sejam corretamente considerados nos cálculos.
- Excluídas do cálculo as notas fiscais com status de rejeitada, cancelada, denegada ou inutilizada (COD_SIT 02, 03, 04, 05) no BaseCalculoExecutor.  ↳ Garante que apenas documentos fiscais válidos e autorizados entrem na composição dos valores da Base de Cálculo.
- Implementado o tratamento para referências externas em abas de seleção (como Pessoas, Itens) no BaseCalculoServiceImpl, garantindo a correta persistência de entidades com @Version.  ↳ Resolve um problema onde entidades referenciadas em abas filhas não eram salvas corretamente, evitando erros de chave estrangeira nula.
- Adicionada a funcionalidade de listar e marcar itens em abas de seleção (como Tributação ICMS, NCM, Pessoas) para cadastros novos de Base de Cálculo (ID=0).  ↳ Permite configurar as abas de filtro de uma nova Base de Cálculo antes mesmo de salvá-la pela primeira vez.
- Criada a lógica para identificar e prevenir ciclos de referência entre Bases de Cálculo (BC-de-BC) no BaseCalculoServiceImpl.  ↳ Impede que uma Base de Cálculo referencie a si mesma ou crie um loop infinito de referências, garantindo a integridade e a capacidade de cálculo.
- Implementado o filtro de pesquisa para o CRUD de Base de Cálculo no BaseCalculoRepositoryImpl, permitindo buscar por ID, descrição e status de inativo.  ↳ Melhora a usabilidade da tela de cadastro de Base de Cálculo, facilitando a localização de registros.
Resumo das alterações
- Implementar o cadastro completo da Base de Cálculo, incluindo formulário, listagem e componentes de abas.
- Adicionar a funcionalidade de Testar Base com modal e memorial de cálculo detalhado.
- Criar a estrutura de abas para seleção de parâmetros (Operações, Modelos, Séries, Tributações, Itens, NCM, Serviços, Pessoas, Valores, Cidades, C197, Classificação Tributária, Natureza de Isenção).
- Desenvolver a aba de Contas Contábeis com configuração de percentual, saldo e tipo de saldo por conta.
- Integrar o montador de fórmula genérica BASE_CALCULO para definição de cálculos personalizados.
- Refatorar a estrutura de modelos da Base de Cálculo, movendo interfaces para arquivos dedicados em model/.
- Ajustar a paginação das grades da Base de Cálculo para incluir a opção Linhas por página.
- Corrigir a sobreposição de colunas nas grades da Base de Cálculo utilizando [autoLayout]="true".
- Permitir o uso das abas de seleção em cadastros novos, carregando catálogos sem a necessidade de salvar previamente.
- Garantir que IDs nulos sejam ignorados na montagem dos filhos das abas de seleção para evitar referências inválidas.
---
Resumo das alterações
- Criadas as tabelas BASE_CALCULO e BASE_CALCULO_FORMULA para o cadastro principal e sua expressão de cálculo.
- Implementada a tabela BASE_CALCULO_ABA para gerenciar a ativação de configurações por aba.
- Adicionadas diversas tabelas filhas para critérios de cálculo, como BASE_CALCULO_TRIBUTACAO_CST, BASE_CALCULO_PESSOA, BASE_CALCULO_MODELO, BASE_CALCULO_NATUREZA, BASE_CALCULO_ITEM, BASE_CALCULO_NCM, BASE_CALCULO_C197, BASE_CALCULO_CLASSIFICACAO_TRIBUTARIA, BASE_CALCULO_SERVICO, BASE_CALCULO_CIDADE, BASE_CALCULO_SERIE, BASE_CALCULO_NATUREZA_ISENCAO e BASE_CALCULO_TRIBUTACAO_CST_PIS_COFINS.
- Criada a tabela BASE_CALCULO_OPERACAO para definir os tipos de operação fiscal considerados.
- Criada a tabela BASE_CALCULO_CONTA para vincular contas contábeis ao cálculo da base.
- Substituída a tabela BASE_CALCULO_OPERACAO_CFOP pela BASE_CALCULO_OPERACAO_FISCAL para referenciar o cadastro de OPERACAO_FISCAL.  ↳ A forma de filtrar operações fiscais foi atualizada para usar o cadastro de Operação Fiscal, que é mais abrangente que apenas o CFOP.
- Substituída a estrutura de valores por uma nova tabela BASE_CALCULO_VALOR para armazenar percentuais por campo.  ↳ Agora é possível atribuir um peso percentual a cada campo de valor que compõe a base de cálculo, em vez de apenas selecioná-los.
- Criada a tabela BASE_CALCULO_CONTA_CENTRO para permitir o vínculo de múltiplas contas da base de cálculo a centros de resultado.
- Inserido o item de menu Base de Cálculo no módulo Fiscal do sistema.

## customfield_10049

4.1 - Validar tela principal e cadastro
- A tela principal deve listar todos os cadastros de Base de Cálculo com as colunas Código, Descrição e % sobre a base;
- O botão "Novo" deve abrir o modal de cadastro corretamente;
- O botão de pesquisa deve filtrar registros pelo texto informado;
- Ao salvar um novo cadastro, o código deve ser gerado automaticamente e o registro deve aparecer na listagem;
- O cadastro deve ser geral, ou seja, uma base criada em qualquer estabelecimento deve estar disponível e visível para todos os demais estabelecimentos da empresa (matriz e filiais).
4.2 - Validar filtros de documentos
- Cada sub-aba de filtro deve respeitar o comportamento do checkbox Configuração Ativa:
- Desmarcada → o filtro é completamente ignorado no cálculo, independentemente dos registros marcados na tabela;
- Marcada → apenas os registros com coluna Ativo selecionada devem participar do cálculo.
- A sub-aba Operações deve filtrar corretamente por tipo de operação (Entrada, Saída, Normal, Devolução, Transferência e Serviço) com base nos campos do cadastro da operação fiscal;
- Quando nenhum tipo de operação for selecionado e a Configuração Ativa estiver marcada, a tabela de CFOP deve ser exibida para seleção manual.
4.3 - Validar botão Testar Base
- Ao clicar no botão "Testar Base", o card deve ser aberto corretamente com os campos Estabelecimento, Data Inicial, Data Final e Resultado;
- Os campos Estabelecimento, Data Inicial e Data Final devem ser obrigatórios para execução do teste;
- Ao acionar o botão "Executar", o sistema deve calcular a base com as configurações definidas e o período informado, exibindo o resultado no campo Resultado;
- O campo Resultado deve ser somente leitura, não permitindo edição manual;
- Ao acionar o botão "Fechar", o card deve ser encerrado sem realizar nenhuma alteração no cadastro.
4.4 - Validar N° de meses a retroagir
- Quando o campo não for informado, o sistema deve considerar apenas o saldo do mês de execução da base;
- Quando informado, o sistema deve somar o saldo do mês de execução com os saldos dos N meses anteriores conforme o valor configurado;
- A retroatividade deve respeitar a virada de ano, considerando corretamente os meses do ano anterior;
- A retroatividade deve ser aplicada tanto para valores de documentos fiscais quanto para valores de contas contábeis.
4.5 - Validar variáveis de valores fiscais
- Os valores exibidos em cada modal da aba Gerais devem corresponder aos campos corretos da nota fiscal e de seus itens;
- Os valores da aba IVA (CBS e IBS) devem ser obtidos corretamente da aba IBS/CBS dos itens da nota;
- A seleção de uma variável de valor deve disponibilizá-la para uso na fórmula de cálculo do grupo Variáveis de Cálculo.
4.6 - Validar variáveis de contas contábeis
- Com "Considerar valores por contas" desmarcado: o sistema não deve considerar nenhum dado contábil na execução do cálculo;
- Com "Considerar valores por contas" marcado: o sistema deve recuperar o saldo da conta conforme o tipo de saldo configurado (Inicial, Final, Débito, Crédito, Mês ou Ano Anterior), respeitando a configuração de Saldo Ant. Transf. e o percentual informado;
- Quando Tipo de Saldo for "Centro de Resultado", o saldo deve ser filtrado pelo centro de resultado vinculado à conta.
4.7 - Validar montagem e execução da fórmula
- O usuário deve conseguir arrastar variáveis e montar fórmulas com os quatro operadores disponíveis (+, −, ×, ÷);
- A ordem das operações deve seguir a sequência definida pelo usuário na montagem;
- Variáveis sem valor no período devem ser tratadas como zero, sem interromper o cálculo;
- O botão "Testar Base" deve executar o cálculo com as configurações definidas e exibir o resultado para validação antes de salvar.

## customfield_10050

Cenário 1 – Listar cadastros de Base de Cálculo na tela principal com colunas corretas
```
Dado que existem bases de cálculo cadastradas no sistema com códigos sequenciais, descrições e percentuais configurados
Quando o analista fiscal acessa a tela principal "Base de Cálculo" no módulo fiscal
Então o sistema exibe uma tabela listando todos os cadastros de base de cálculo
E a tabela apresenta as colunas Código, Descrição e % sobre a base corretamente preenchidas
```
Resultado Esperado:
A tela principal lista todas as bases de cálculo com as colunas Código, Descrição e % sobre a base visíveis e preenchidas conforme os dados cadastrados.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 2 – Abrir modal de cadastro ao clicar no botão "Novo"
```
Dado que o analista fiscal está na tela principal da rotina "Base de Cálculo"
Quando ele clica no botão "Novo"
Então o sistema abre o modal de cadastro de Base de Cálculo com os campos Descrição, % sobre o cálculo e N° de meses a retroagir
E os grupos Parâmetros de Cálculo e Variáveis de Cálculo estão disponíveis para configuração
```
Resultado Esperado:
O modal de cadastro é exibido corretamente com todos os campos e grupos para configuração da base de cálculo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 3 – Salvar novo cadastro de Base de Cálculo e verificar código gerado
```
Dado que o analista fiscal preenche o modal de cadastro com Descrição "Base ICMS" e % sobre o cálculo 18.00
E deixa o campo N° de meses a retroagir vazio
Quando ele clica no botão "Salvar"
Então o sistema persiste o cadastro, gera automaticamente um código sequencial para a base
E a nova base aparece listada na tela principal com o código, descrição e percentual informados
```
Resultado Esperado:
Novo cadastro é salvo com código automático e listado corretamente para todos os estabelecimentos da empresa.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 4 – Pesquisar bases de cálculo pelo texto na tela principal
```
Dado que existem múltiplos cadastros de Base de Cálculo com descrições variadas
Quando o analista fiscal digita "ICMS" no campo de pesquisa e aciona o filtro
Então o sistema exibe somente as bases de cálculo cujas descrições contêm o texto "ICMS"
```
Resultado Esperado:
A listagem é filtrada corretamente pelo texto informado, exibindo apenas os cadastros correspondentes.
[conteúdo visual omitido — ver página/tarefa original]
Cenário 5 – Validar que cadastro de Base de Cálculo é geral para todos os estabelecimentos
```
Dado que o analista fiscal criou uma base de cálculo na matriz da empresa
Quando um usuário acessa a rotina Base de Cálculo em uma filial da mesma empresa
Então o sistema exibe a base cadastrada na matriz disponível e visível na listagem da filial
```
Resultado Esperado:
Bases de cálculo cadastradas em qualquer estabelecimento são visíveis e utilizáveis em todos os demais estabelecimentos da empresa.
[conteúdo visual omitido — ver página/tarefa original]
Cenário 6 – Configurar filtro da sub-aba Operações com tipos de operação selecionados
```
Dado que o analista fiscal acessa o grupo Parâmetros de Cálculo > aba Documentos > sub-aba Operações
E marca a Configuração Ativa
Quando ele seleciona os checkboxes Entrada e Saída
Então o sistema considera apenas documentos fiscais de entrada e saída para o cálculo da base
```
Resultado Esperado:
O filtro de operações considera corretamente os tipos Entrada e Saída conforme seleção.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 7 – Configurar filtro da sub-aba Operações sem tipos selecionados e Configuração Ativa marcada
```
Dado que o analista fiscal acessa a sub-aba Operações com Configuração Ativa marcada
E nenhum tipo de operação está selecionado
Quando ele visualiza a tabela de CFOP para seleção manual
Então o sistema exibe a tabela com colunas Ativo, Operação, Descrição, Movimentação e CFOP
E somente os CFOPs marcados como Ativo participam do cálculo
```
Resultado Esperado:
Sistema exibe tabela de CFOP para seleção manual quando nenhum tipo de operação é selecionado.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 8 – Desativar filtro de uma sub-aba e verificar que é ignorado no cálculo
```
Dado que o analista fiscal desmarca o checkbox Configuração Ativa na sub-aba Operações que está filtrando a operação 5101
Quando o cálculo da base for executado
Então o sistema ignora completamente o filtro de Operações, independentemente dos registros marcados como Ativo
```
Resultado Esperado:
Filtro desativado não influencia no cálculo da base.
[conteúdo visual omitido — ver página/tarefa original]
Cenário 9 – Executar teste de base com campos obrigatórios preenchidos
```
Dado que o analista fiscal está no modal de cadastro da Base de Cálculo com configurações definidas
Quando ele clica no botão "Testar Base"
Então o sistema exibe o card de teste com os campos Estabelecimento, Data Inicial, Data Final e Resultado
E o analista preenche Estabelecimento "TESTE RAQUEL", Data Inicial "01/06/2026" e Data Final "30/06/2026"
Quando ele clica no botão "Executar"
Então o sistema calcula a base conforme configuração e período informado
E exibe o resultado no campo Resultado, que é somente leitura
```
Resultado Esperado:
Teste de base é executado com sucesso e resultado é exibido corretamente sem possibilidade de edição manual.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 10 – Validar obrigatoriedade dos campos Estabelecimento, Data Inicial e Data Final no teste de base
```
Dado que o analista fiscal abre o card de teste de base
Quando ele tenta executar o cálculo sem preencher Estabelecimento
Então o sistema impede a execução e exibe mensagem de erro informando que Estabelecimento é obrigatório
Quando ele tenta executar sem preencher Data Inicial
Então o sistema impede a execução e exibe mensagem de erro informando que Data Inicial é obrigatório
Quando ele tenta executar sem preencher Data Final
Então o sistema impede a execução e exibe mensagem de erro informando que Data Final é obrigatório
```
Resultado Esperado:
Sistema valida obrigatoriedade dos campos e impede execução do teste sem preenchimento.
[conteúdo visual omitido — ver página/tarefa original]
Obrigatoriedade de estabelecimento:
[conteúdo visual omitido — ver página/tarefa original]
Obrigatoriedade da Data inicial:
[conteúdo visual omitido — ver página/tarefa original]
Obrigatoriedade da data final:
[conteúdo visual omitido — ver página/tarefa original]
Cenário 11 – Fechar card de teste de base sem salvar alterações
```
Dado que o card de teste de base está aberto no modal de cadastro
Quando o analista fiscal clica no botão "Fechar"
Então o sistema fecha o card e retorna ao modal de cadastro sem alterar nenhuma configuração
```
Resultado Esperado:
Card de teste é fechado sem alterações no cadastro.
[conteúdo visual omitido — ver página/tarefa original]
Cenário 12 – Executar cálculo com campo N° de meses a retroagir vazio
```
Dado que o analista fiscal configura uma base de cálculo com N° de meses a retroagir vazio
E executa o cálculo para o mês de execução Janeiro/2025
Quando o cálculo é realizado
Então o sistema considera somente o saldo do mês de execução Janeiro/2025
```
Resultado Esperado:
Cálculo considera apenas o saldo do mês corrente quando o campo está vazio.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 13 – Executar cálculo com N° de meses a retroagir igual a 2 e respeitando virada de ano
```
Dado que o analista fiscal configura N° de meses a retroagir como 2
E executa o cálculo para o mês de execução Janeiro/2025
Quando o cálculo é realizado
Então o sistema considera o saldo de Janeiro/2025, Dezembro/2024 e Novembro/2024
E soma os saldos dos três meses para compor o resultado da base
```
Resultado Esperado:
Sistema aplica retroatividade de 2 meses corretamente, respeitando a virada de ano.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 14 – Aplicar retroatividade para valores de documentos fiscais e contas contábeis
```
Dado que o analista fiscal configura N° de meses a retroagir como 1
E habilita a opção "Considerar valores por contas" marcando contas contábeis para cálculo
Quando o cálculo da base é executado para o período Fevereiro/2026
Então o sistema soma o saldo do mês de execução Fevereiro/2026 e o saldo do mês anterior Janeiro/2026 para documentos fiscais e contas contábeis
```
Resultado Esperado:
Retroatividade é aplicada corretamente para ambos os valores fiscais e contábeis.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 15 – Selecionar variáveis de valores fiscais na aba Gerais e IVA
```
Dado que o analista fiscal acessa a aba Documentos > Valores
Quando ele seleciona variáveis na aba Gerais como Valor Frete, Valor Contábil e Base de Cálculo PIS/COFINS
E seleciona variáveis na aba IVA como Base de Cálculo CBS e Valor IBS
Então as variáveis selecionadas ficam disponíveis para uso na fórmula de cálculo no grupo Variáveis de Cálculo
```
Resultado Esperado:
Variáveis fiscais selecionadas nas abas Gerais e IVA são disponibilizadas para composição da fórmula.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 16 – Desmarcar "Considerar valores por contas" e validar que dados contábeis não são considerados
```
Dado que o analista fiscal desmarca o checkbox "Considerar valores por contas" na aba Contas Contábeis
Quando o cálculo da base é executado
Então o sistema não considera nenhum dado contábil na apuração do valor da base
```
Resultado Esperado:
Dados contábeis são ignorados quando a opção está desabilitada.
[conteúdo visual omitido — ver página/tarefa original]
Cenário 17 – Marcar "Considerar valores por contas" e configurar contas com diferentes tipos de saldo
```
Dado que a BC "BC SAIDA" tem 2 contas contábeis configuradas:
    | Conta        | Saldo   | Saldo Ant. Transf. | %    |
    | 2 — PASSIVO  | Crédito | NÃO                | 100% |
    | 3 — RESULTADO| Inicial | SIM                | 50%  |
  E o campo "Nº de meses a retroagir" é "0"
  Quando o analista executa "Testar Base" para TESTE RAQUEL em 01/06/2026 a 30/06/2026
  Então o resultado exibido é "737.017,07"
  E o Detalhar confirma:
    | 2 — PASSIVO   | 17.702,27 × 100%   | 17.702,27  |
    | 3 — RESULTADO | 1.405.134,03 × 50% | 702.567,02 |
    | Total Contas Contábeis             | 720.269,29 |
```
Resultado Esperado:
Sistema considera corretamente os saldos das contas conforme tipo de saldo, saldo anterior e centro de resultado.
[conteúdo visual omitido — ver página/tarefa original]
Cenário 18 – Fórmula com redução proporcional de créditos de entrada sobre base de saída
```
Dado que a base "BASE VARIÁVEL DE CÁLCULO" está configurada com:
    | Fórmula | BC SAÍDAS - (BC ENTRADAS / 2) |
    | Valores | Base de Cálculo (100%)        |

  Quando o usuário executa "Testar Base" no TESTE RAQUEL para 01/03/2026 a 31/03/2026
  Então o resultado exibe R$ 159.594,52

  Quando o usuário clica em "Detalhar"
  Então a fórmula exibida é: BC SAÍDAS (393.140,53) - (BC ENTRADAS (467.092,03) / 2)
    E as Notas Próprias exibem Base de Cálculo: 860.232,56 × 100% = 860.232,56
    E as Bases de Cálculo detalham:
      | BC SAÍDAS   | 393.140,53 |
      | BC ENTRADAS | 467.092,03 |
    E o resultado 159.594,52 é consistente com 393.140,53 - (467.092,03 / 2)
```
Resultado Esperado:
Fórmula é montada corretamente com variáveis e operadores conforme a ordem definida pelo usuário.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
enário 19 – Calcular base composta por fórmula combinando Documentos e Contas Contábeis
```
Dado que existe a base "BC SAIDA" com:
    | Origem dos Valores | Documentos         |
    | Campo              | Base de Cálculo    |
    | Origem do Campo    | Campo do Item      |
    | Operações          | Entrada / Saída    |
  E que existe a base "TESTE CONFIGURAÇÃO CONTÁBIL" com:
    | Origem dos Valores | Contas Contábeis   |
    | Conta 2 – PASSIVO  | Saldo Crédito 100% |
    | Conta 3 – RESULTADO| Saldo Inicial 50%  |
    | Meses a retroagir  | 0                  |
  E que existe a base "VARIÁVEIS DE CALCULO" com:
    | Origem dos Valores | Documentos / Contas Contábeis         |
    | Operações          | Entrada / Saída                       |
    | Fórmula            | BC SAIDA + TESTE CONFIGURAÇÃO CONTÁBIL|
    | Meses a retroagir  | 0                                     |

  Quando o usuário clica em "Testar Base" na base "VARIÁVEIS DE CALCULO"
    E informa o estabelecimento "TESTE RAQUEL"
    E informa o período de 01/05/2026 a 31/05/2026
    E clica em "Calcular"
  Então o campo "Resultado do cálculo" exibe R$ 708.062,35
    E os filtros aplicados exibem:
      | Geral                 | % sobre o cálculo: 100        |
      | Operações             | Entrada / Saída               |
      | Variáveis de Cálculo  | BC_2 + BC_6                   |

  Quando o usuário clica em "Detalhar"
  Então o detalhamento exibe:
    | Fórmula                       | BC SAIDA (1.605,28) + TESTE CONFIGURAÇÃO CONTÁBIL (706.457,07) |
    | BC SAIDA – Notas Próprias     | Base de Cálculo × 100% = 1.605,28                              |
    | PASSIVO – Saldo Crédito × 100%| 457,10 × 100% = 457,10                                         |
    | RESULTADO – Saldo Inicial × 50%| 1.411.999,94 × 50% = 705.999,97                              |
    | Total Contas Contábeis        | 706.457,07                                                     |
    | Resultado final               | 708.062,35
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 20 – Executar botão "Testar Base" para validar fórmula antes de salvar
```
Dado que o analista acessa o grupo "Variáveis de Cálculo" em uma nova BC
  Quando arrasta "BC SAIDA", aplica "×" e o valor fixo "3"
  E aplica "+" seguido de "BC ENTRADAS", aplica "×" e o valor fixo "2"
  E executa "Testar Base" para TESTE RAQUEL em 01/05/2026 a 31/05/2026

  Então a fórmula exibida é "BC SAIDA * 3 + BC ENTRADAS * 2"
  E o resultado do cálculo é "7.956,86"
  # (BC SAIDA 1.605,28 × 3 = 4.815,84) + (BC ENTRADAS 1.570,51 × 2 = 3.141,02) = 7.956,86
```
Resultado Esperado:
Botão "Testar Base" executa cálculo e exibe resultado para validação sem alterar cadastro salvo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 21 – Filtro por Pessoa Específica na Base de Cálculo de Documentos
```
Dado que a base "BC SAIDA" está configurada com:
    | Origem dos Valores      | Documentos              |
    | Campo                   | Base de Cálculo         |
    | Origem do Campo         | Campo do Item           |
    | Operações               | Entrada / Saída         |
    | Aba Pessoas – Config. Ativa | Ativada             |
    | Pessoa selecionada      | CLIENTE 04 |
    | Meses a retroagir       | 0                       |

  Quando o usuário clica em "Testar Base"
    E informa o estabelecimento "TESTE RAQUEL"
    E informa o período 01/06/2026 a 30/06/2026
    E clica em "Calcular"
  Então o campo "Resultado do cálculo" exibe R$ 10.105,28
    E o resultado considera apenas os documentos vinculados ao CLIENTE 04

  Quando o usuário clica em "Detalhar"
  Então as Notas Próprias exibem apenas documentos do CNPJ 01183014031
    E o valor total reflete somente as operações desse cliente no período
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 22 – Calcular Valor Contábil de Notas de Entrada por Fornecedor Específico
```
Dado que existe uma base de cálculo configurada com:
    | Origem dos Valores          | Documentos                    |
    | Campo                       | Valor Contábil                |
    | Origem do Campo             | Campo do Item                 |
    | Operações                   | Entrada                       |
    | Aba Pessoas – Config. Ativa | Ativada                       |
    | Pessoa selecionada          | FORNECEDOR 01 (02156145000101)|
    | Meses a retroagir           | 0                             |

  Quando o usuário clica em "Testar Base"
    E informa o estabelecimento "TESTE RAQUEL"
    E informa o período 01/03/2026 a 31/03/2026
    E clica em "Calcular"
  Então o campo "Resultado do cálculo" exibe R$ 37.664,40
    E os filtros aplicados exibem:
      | Operações | Entrada                       |
      | Pessoas   | FORNECEDOR 01 (02156145000101)|

  Quando o usuário clica em "Detalhar"
  Então as Notas Próprias exibem:
    | Campo  | Valor Contábil                                      |
    | Origem | Campo do Item                                       |
  E os documentos listados pertencem exclusivamente ao FORNECEDOR 01
  E o valor total corresponde à soma dos valores contábeis
    das notas de entrada do fornecedor no período 03/2026
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 23 – Notas de saída com status inválido não compõem a base de cálculo
```
Dado que existem notas de saída no período 01/05/2026 a 31/05/2026 com status:
    Autorizada, Cancelada, Inutilizada e Rejeitada
  E uma base configurada com Origem: Documentos | Operações: Saída | Campo: Valor Contábil
  Quando o usuário executa "Testar Base" na empresa TESTE RAQUEL para 01/06/2026 a 30/06/2026
  Então o resultado considera apenas as notas autorizadas
  Quando o usuário clica em "Detalhar"
  Então nenhuma nota cancelada, inutilizada ou rejeitada aparece nas Notas Próprias
    E o valor total corresponde exclusivamente à soma dos valores contábeis das notas autorizadas
```
Notas Rejeitadas:
[conteúdo visual omitido — ver página/tarefa original]
Notas Canceladas:
[conteúdo visual omitido — ver página/tarefa original]
Notas autorizadas:
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 24 – Filtro C197 aplicado em notas de entrada
```
Dado que existem notas de entrada no período 01/06/2026 a 30/06/2026
    com e sem ajustes C197 associados
  E uma base configurada com:
    | Origem dos Valores      | Documentos        |
    | Operações               | Entrada           |
    | Campo                   | Valor Contábil    |
    | Aba C197 – Config. Ativa| Ativada           |
    | Código C197 selecionado | PR20000001|

  Quando o usuário executa "Testar Base" no TESTE RAQUEL para 01/06/2026 a 31/06/2026
  Então o resultado considera apenas as notas de entrada que possuem o ajuste C197 selecionado

  Quando o usuário clica em "Detalhar"
  Então as Notas Próprias listam somente documentos vinculados ao código C197 configurado
    E notas sem esse ajuste não aparecem no detalhamento
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 25 – Filtro combinado Class. Trib. + Pessoa + Item em notas de saída
```
Dado uma base configurada com:
    | Operações        | Saída             |
    | Campo            | Valor Contábil    |
    | Class. Trib.     | 000001 (ativa)    |
    | Pessoa           | PESSOA DO RJ      |
    | Item             | ITEM GENÉRICO  01   |

  Quando o usuário executa "Testar Base" no TESTE RAQUEL para 01/06/2026 a 30/06/2026
  Então o resultado considera apenas notas de saída que atendam
    simultaneamente aos três filtros

  Quando clica em "Detalhar"
  Então as Notas Próprias listam somente documentos da PESSOA DO RJ
    com Class. Trib. 000001 e ITEM GENÉRICO
    E notas que não atendam qualquer um dos critérios não aparecem
```
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Cenário 26 – Legibilidade e compreensão do detalhamento da base de cálculo
```
Dado que uma base de cálculo foi calculada com resultado maior que zero
  Quando o usuário clica em "Detalhar"
  Então o detalhamento deve exibir:
    | Informação                        | Comportamento esperado                              |
    | Nome da base                      | Exibido de forma destacada no topo do bloco         |
    | Fórmula aplicada                  | Exibida com os nomes das variáveis e valores        |
    | Origem de cada valor              | Identificada (Notas Próprias ou Contas Contábeis)   |
    | Colunas de Notas Próprias         | Campo, Origem, Bruto × Peso e Valor legíveis        |
    | Colunas de Contas Contábeis       | Conta, Reduzido, Saldo × % e Valor legíveis         |
    | Total                             | Destacado ao final de cada bloco                    |
    | Resultado final                   | Consistente com o valor exibido em "Resultado do cálculo" |
```
[conteúdo visual omitido — ver página/tarefa original]
Cenário 26 – Paginação no detalhamento da base de cálculo
```
Dado que uma base de cálculo retornou resultado com mais registros
    do que o limite de linhas por página do detalhamento
  Quando o usuário clica em "Detalhar"
  Então o detalhamento exibe apenas [N] registros na primeira página
    E os controles de paginação são exibidos (anterior, próxima, número de página)
    E o total de registros é indicado
  Quando o usuário navega para a próxima página
  Então os registros seguintes são exibidos corretamente
    E os dados da página anterior não se repetem
  Quando o usuário navega para a última página
  Então apenas os registros restantes são exibidos
    E o total acumulado é consistente com o "Resultado do cálculo"
```
[conteúdo visual omitido — ver página/tarefa original]

## customfield_10051

 Contexto e objetivo
História de usuário (do Jira):
Como um analista fiscal ou contador, eu quero configurar regras dinâmicas de base de cálculo com filtros fiscais parametrizáveis, variáveis de valores e fórmulas matemáticas, para que o sistema realize automaticamente a apuração de impostos, ajustes ou indicadores fiscais conforme a legislação e as regras específicas da empresa, eliminando cálculos manuais e garantindo rastreabilidade dos valores apurados.
Conceito em uma frase:
Um cadastro com 1 cabeçalho + N tabelas filhas onde o usuário define um "perfil de Base de Cálculo", com filtros declarativos sobre documentos fiscais e contas contábeis, mais uma fórmula matemática que combina valores apurados.
---
3. Estrutura modernizada (NMTZ-10629)
3.1 Cabeçalho simplificado
Apenas três campos:
- descricao
- percentual
- mesesRetroagir
25+ flags *BC eliminadas — viraram propriedade ("Configuração Ativa") de cada sub-aba.
3.2 Sub-abas Documentos (15)
Tributações foi separada em duas (Tributação ICMS e Tributação PIS/COFINS) e o IPI removido (decisão 2026-06-01, com o analista).
Padrão de UI de todas as sub-abas de seleção: listar TODOS os cadastros (globais) + marcar quais estão selecionados — ver §3.2.2.
Sub-aba Jira
Filha legado
Origem dos dados
Operações 
FBCOPER 
Cadastro OperacaoFiscal ✅ 
Modelo 
FBCESPEC 
Atualização Automática » Modelo de Documento 
Séries 
FBCSERIE 
— 
Tributação ICMS 
FBCTRIB 
Atualização Automática » CST ICMS (BASE_CALCULO_TRIBUTACAO_CST) 
Tributação PIS/COFINS 
FBCTRIB 
Atualização Automática » CST PIS/COFINS (BASE_CALCULO_TRIBUTACAO_CST_PIS_COFINS) 
Class. Trib. 
FBCCLASSTRIB 
Atualização Automática » Classificação Tributária 
Nat. Oper. de Isenção 
FBCNATOP 
Atualização Automática » Natureza Isenção PIS/COFINS 
Naturezas 
FBCNAT 
Cadastro » Natureza de Operação 
Itens 
FBCMERCA 
Cadastro » Itens — tipo do item (SPED 0200) ≠ '09' (não-serviço) 
NCM 
FBCNCM 
Atualização Automática » NCM 
Serviços 
FBCSERVI 
Mesmo cadastro Item, mas tipo do item (SPED 0200) = '09' (serviço) 
Pessoas 
FBCPESSO 
Cadastro » Pessoa 
Valores 
FBCVALOR 
— (composição interna) 
Cidades 
(parcial FBCUF) 
Atualização Automática » Cidade 
C197 
🆕 nova 
CodigoAjusteDocumentoFiscal (5.3) + colunas *_C197 — ver §3.2.1 
❌ C195 removido (decisão 2026-05-29): o registro C195 é só descrição/observação (texto), não tem valor numérico nem faz sentido como filtro de base. Por isso saiu das sub-abas. C197 permanece (tem BC/alíquota/valor).
3.2.1 C197 — mapeamento (investigado)
✅ Investigado no código em 2026-05-29. Não precisa de tabelas/campos novos — tudo já existe em NotaFiscalItemImposto (entidade OneToOne com NotaFiscalItem, tabela NOTA_FISCAL_ITEM_IMPOSTO). C195 foi removido (só descrição — §3.2).
C197 — Ajustes/Outras Obrigações (Tabela 5.3):
Campo
Java
Coluna
Tipo
Código de ajuste (COD_AJ) 
codigoAjusteDocumentoFiscalC197 (FK) 
ID_CODIGO_AJUSTE_DOCUMENTO_FISCAL_C197 
→ CodigoAjusteDocumentoFiscal (5.3) 
Descrição complementar 
descricaoComplementarAjusteC197 
DESCRICAO_COMPLEMENTAR_AJUSTE_C197 
String(200) 
BC ICMS (VL_BC_ICMS) 
valorBaseCalculoIcmsC197 
VALOR_BASE_CALCULO_ICMS_C197 
BigDecimal(15,2) 
Alíquota (ALIQ_ICMS) 
aliquotaIcmsC197 
ALIQUOTA_ICMS_C197 
BigDecimal(5,2) 
Valor ajuste (VL_ICMS) 
valorIcmsC197 
VALOR_ICMS_C197 
BigDecimal(15,2) 
Outros (VL_OUTROS) 
valorOutrosC197 
VALOR_OUTROS_C197 
BigDecimal(15,2) 
→ A sub-aba C197 filtra por código de ajuste e os campos de valor (BC/Valor/Outros) entram no enum CampoBaseCalculo (grupo C197).
Ainda pendente (Fiscal): confirmar quais desses 3-4 campos C197 cada empresa quer somar — mas o caminho técnico está definido.
3.2.2 Padrão de seleção das sub-abas (listar + marcar)
Decisão de design 2026-05-29 — responde "como o front lista tudo e descobre o que está marcado".
Modelo de dados (Opção C — decidido 2026-05-31):
- A flag configuracaoAtiva de todas as abas fica numa tabela genérica única BASE_CALCULO_ABA (colunas: ID_BASE_CALCULO, ABA enum, CONFIGURACAO_ATIVA; UNIQUE(ID_BASE_CALCULO, ABA)). Isso mantém o cabeçalho BASE_CALCULO sem flags (decisão §3.1) e evita 14 tabelas de config.
- Os itens selecionados de cada aba ficam em tabelas tipadas próprias (1 por aba), com FK direto para BASE_CALCULO + FK para o cadastro de origem (ex.: BASE_CALCULO_TRIBUTACAO_CST → CST_ICMS). Guardam só os marcados (modelo enxuto), nunca uma linha por item disponível.
- Total: 1 tabela genérica de flags + 14 tabelas de itens (~15), em vez de ~28.
Como o front monta a grade (listar todos + marcar): o backend devolve, por aba, a lista completa do cadastro de origem já anotada com selecionado: boolean — um LEFT JOIN entre o cadastro global e a seleção desta BC. Assim o front só renderiza a grade e os checkboxes; não cruza nada no cliente.
```
POST /base-calculo/{id}/aba/{aba}/itens?page&size   (body: filtro de busca)
→ Page<{ id, codigo, descricao, ..., selecionado }>
```
- Paginado + busca server-side — essencial para abas grandes (Itens, NCM, Pessoas), que podem ter milhares de registros. O conjunto selecionado é pequeno, então cabe carregar inteiro junto com a BC.
- Ao salvar, o front envia só os IDs marcados de cada aba (a filha é sincronizada via orphanRemoval).
- Abas pequenas (Modelo, Séries) podem usar o caminho simples: front carrega a lista global e marca a partir do Set de selecionados já presente na BC. Mesmo contrato, sem paginação.
⚠️ Listagem é GLOBAL (decisão 2026-05-29 — coerente com o cadastro global). A grade de cada aba lista o item geral: os cadastros de origem (Itens, Pessoas, NCM, etc.) são globais — sem filtro de filial nem de empresa. Como a entidade BaseCalculo não tem Filial, o auto-scoping do framework (temFilial()) não dispara; e a query de listagem usa findAll/page puro, sem findAllByFilialId.
3.3 Sub-aba Operações (3.6 do Jira)
Checkboxes de tipo de operação:
- Entrada (NF.ENTRADA_SAIDA = 'E')
- Saída (NF.ENTRADA_SAIDA = 'S')
- Normal (operação com flag "Normal")
- Devolução (operação com flag "Devolução")
- Transferência (operação com "Tipo Transferência")
- Serviço (operação com "Prestação Serviço")
Quando nenhum checkbox marcado e Configuração Ativa: tabela CFOP para seleção manual com colunas Ativo, Operação, Descrição, Movimentação, CFOP.
3.4 Sub-aba Valores (3.8 do Jira)
Aba Gerais:
- Modal Gerais: Frete, Desconto Geral, Seguro, Funrural, Dif. Alíquota
- Modal Itens: Valor Contábil, Desc. Unitário, Dif. Alíq.
- Modal FCP: FCP-ST, Valor FCP
- Modal DIFAL: ICMS Interestadual, ICMS Partilha Destino
- Modal PIS / COFINS: BC (única, compartilhada), Valor PIS, Valor COFINS
- Modal IPI: BC, Valor
- Modal ICMS: cada campo é uma coluna física — ICMS BC, ICMS Valor, ST BC, ST Valor, Isentas, Outras, Diferido. Sem matriz por CST (o recorte por CST vem da sub-aba Tributações, não daqui).
Aba IVA (Reforma):
- Modal CBS: BC, Valor
- Modal IBS: BC, Valor
~31 campos no enum CampoBaseCalculo — cada um é só grupo + coluna (sem filtro; §4.3).
3.5 Contas Contábeis (3.9 do Jira)
Aba separada com checkbox "Considerar valores por contas". Quando habilitada, tabela com colunas:
Coluna
Tipo
Sintética 
string (Plano de Contas) 
Analítica 
string 
Descrição 
derivada 
% 
numérico editável 
Saldo Ant. Transf.? 
SIM/NÃO 
Do Saldo 
enum (Inicial/Final/Débito/Crédito/Mês/Ano Anterior) 
Red. Sintética 
derivada 
Tipo de Saldo 
enum (Da Conta / Centro de Resultado) 
Centro de Resultado 
FK (quando "Centro de Resultado") 
Refunde 6 tabelas legado (FBCANALI, FBCANACTB, FBCANACTBCC, FBCSINTE, FBCSINCTB, FBCSINCTBCC) em uma só.
3.6 Fórmula — Variáveis de Cálculo (3.10 do Jira)
- Drag-and-drop visual em vez de string livre
- Operadores: +, −, ×, ÷
- Variáveis arrastáveis:
- Outras Bases de Cálculo cadastradas (BC-de-BC)
- Valor Fixo manual
- Regra de variável sem valor = zero (sem interromper o cálculo) — regra explícita
- BC pode referenciar outras BCs → DAG + memoização + detecção de ciclo
3.7 Testar Base (3.3 do Jira)
Modal sobreposto com:
- Estabelecimento (obrigatório)
- Data Inicial (obrigatório)
- Data Final (obrigatório)
- Resultado (readonly, preenchido pelo sistema)
Botões: Executar | Fechar.
Retorna apenas o valor numérico final. Sem breakdown na tela de teste.
3.8 Nº meses retroagir (3.4 do Jira)
- Campo opcional
- Quando vazio: só mês de execução
- Quando informado N: mês de execução + N meses anteriores
- Aplica em documentos fiscais E contas contábeis
- Respeita virada de ano
Exemplo: Execução em 01/2025 com retroagir = 2 → considera Janeiro/2025 + Dezembro/2024 + Novembro/2024.
---
4. Modelo de dados
4.1 Estrutura sugerida no Java
```
fiscal/src/main/java/br/com/viasoft/fiscal/baseCalculo/
├── BaseCalculo.java                       (entity @Table("BASE_CALCULO"))
├── BaseCalculoData.java                   (JpaRepository)
├── BaseCalculoFiltro.java                 (DTO pesquisa)
├── BaseCalculoRepository.java             (interface JpaCrudRepository)
├── BaseCalculoRepositoryImpl.java         (Criteria/JPQL)
├── BaseCalculoService.java                (interface JpaCrudService)
├── BaseCalculoServiceImpl.java            (extends JpaCrudServiceImpl)
├── BaseCalculoControllerImpl.java         (@RestController /base-calculo)
├── enumeration/
│   ├── CampoBaseCalculo.java              (~31 entradas: grupo + coluna, SEM filtro)
│   ├── GrupoCampoBaseCalculo.java         (GERAIS/ITENS/FCP/DIFAL/PIS/COFINS/IPI/ICMS/C197/CBS/IBS)
│   ├── AbaBaseCalculo.java                (14 abas: OPERACOES, MODELO, ... , C197)
│   ├── TipoSaldoConta.java                (DA_CONTA, CENTRO_RESULTADO)
│   └── TipoSaldoOpcao.java                (INICIAL, FINAL, DEBITO, CREDITO, MES_ANTERIOR, ANO_ANTERIOR)
├── filho/
│   ├── BaseCalculoAba.java + Data         (⭐ genérica: flag configuracaoAtiva de TODAS as abas)
│   └── <aba>/                             (itens selecionados por aba — 1 tabela tipada cada)
│       ├── tributacao/BaseCalculoTributacaoCst.java + Data   (✅ implementado)
│       ├── BaseCalculoItem.java + ...
│       ├── BaseCalculoNcm.java + ...
│       ├── BaseCalculoPessoa.java + ...
│       ├── ... (demais abas)
│       ├── BaseCalculoC197.java + ...     (filtro por código de ajuste 5.3)
│       └── BaseCalculoConta.java + ...    (única tabela contábil)
├── formula/
│   ├── BaseCalculoFormula.java            (AST estruturada JSON OU string)
│   ├── ComponenteFormula.java             (variavel | valor fixo)
│   ├── OperadorFormula.java               (SOMA, SUBTRACAO, MULTIPLICACAO, DIVISAO)
│   └── FormulaResolver.java
└── execucao/
    ├── BaseCalculoExecutor.java
    ├── BaseCalculoFilterBuilder.java       (interface base)
    ├── builder/                            (15 implementations)
    ├── DagResolver.java
    ├── NotaContribuicaoDTO.java
    ├── ContaContribuicaoDTO.java
    └── DetalhamentoCabecalhoDTO.java
```
4.2 Entidade BaseCalculo (cabeçalho)
⚠️ Cadastro GLOBAL — sem vínculo com filial (decisão 2026-05-29). A BC é geral, usada por qualquer filial. Não há @ManyToOne Filial. A filial entra apenas em tempo de execução (BaseCalculoExecucaoFiltro.filialId), nunca no cadastro. Consequências: o findAll/page do framework não auto-escopa por filial (não dispara temFilial()), o preSave não seta filial, e a listagem é a mesma para todos.
```
@Entity
@Table(name = "BASE_CALCULO")
public class BaseCalculo {
    @Id @GeneratedValue Long id;

    String descricao;
    BigDecimal percentual;            // PORCENTO
    Integer mesesRetroagir;           // NMESES, opcional

    // SEM Filial — cadastro global

    // Filhas (cada uma com seu @OneToMany + configuracaoAtiva)
    @OneToMany BaseCalculoOperacaoConfig operacao;
    @OneToMany BaseCalculoModeloConfig modelos;
    // ... 12 outras filhas (C195 removido)

    BaseCalculoFormula formula;

    @OneToMany List<BaseCalculoConta> contas;
    Boolean considerarValoresPorContas;
}
```
Cada filha-configuração tem padrão:
```
@Entity
class BaseCalculoOperacaoConfig {
    @Id Long id;
    @ManyToOne BaseCalculo baseCalculo;
    Boolean configuracaoAtiva;
    // tipos de operação (3.6)
    Boolean entrada, saida, normal, devolucao, transferencia, servico;
    @OneToMany Set<BaseCalculoOperacaoItem> cfops;  // quando nenhum tipo marcado
}
```
4.3 Enum CampoBaseCalculo (~31 entradas)
⚠️ Enum SEM filtro (decisão 2026-05-29). Cada entrada é apenas grupo + coluna (qual valor somar). A filtragem de quais documentos entram é feita pelas sub-abas do cadastro (Tributações filtra CST, Operações filtra CFOP/tipo, etc.) — não pelo enum. Logo, não existe condicaoExtra e a "matriz ICMS" deixa de usar CASE WHEN CST_ICMS IN (...): cada célula (Normal/ST/Diferido/Isentas/Outras) mapeia para a coluna física correspondente que já existe em NOTA_FISCAL_ITEM_IMPOSTO.
```
public enum CampoBaseCalculo {
    // Gerais (documento)
    FRETE              (GERAIS, "NF.VALOR_FRETE"),
    DESCONTO_GERAL     (GERAIS, "NF.VALOR_DESCONTO"),
    SEGURO             (GERAIS, "NF.VALOR_SEGURO"),
    FUNRURAL           (GERAIS, "NF.VALOR_FUNRURAL"),
    DIF_ALIQUOTA       (GERAIS, "NF.VALOR_DIF_ALIQUOTA"),

    // Itens
    VALOR_CONTABIL     (ITENS,  "NFI.VALOR_CONTABIL"),
    DESCONTO_UNITARIO  (ITENS,  "NFI.VALOR_DESCONTO"),
    DIF_ALIQ_ITEM      (ITENS,  "NFII.VALOR_DIFERENCIAL_ICMS"),

    // FCP / DIFAL
    FCP_ST             (FCP,    "NFII.VALOR_FCP_ST"),
    VALOR_FCP          (FCP,    "NFII.VALOR_FCP"),
    ICMS_INTERESTADUAL (DIFAL,  "NFII.VALOR_ICMS_INTERESTADUAL"),
    ICMS_PARTILHA_DEST (DIFAL,  "NFII.VALOR_ICMS_PARTILHA_DESTINO"),

    // PIS / COFINS — base ÚNICA compartilhada
    PIS_COFINS_BC      (PIS,    "NFII.VALOR_BASE_CALCULO_PIS_COFINS"),
    PIS_VALOR          (PIS,    "NFII.VALOR_PIS"),
    COFINS_VALOR       (COFINS, "NFII.VALOR_COFINS"),

    // IPI
    IPI_BC             (IPI,    "NFII.VALOR_BASE_CALCULO_IPI"),
    IPI_VALOR          (IPI,    "NFII.VALOR_IPI"),

    // ICMS — cada célula = coluna física (sem filtro de CST no enum)
    ICMS_BC            (ICMS,   "NFII.VALOR_BASE_CALCULO_ICMS"),
    ICMS_VALOR         (ICMS,   "NFII.VALOR_ICMS"),
    ICMS_ST_BC         (ICMS,   "NFII.VALOR_BASE_CALCULO_ICMS_ST"),
    ICMS_ST_VALOR      (ICMS,   "NFII.VALOR_ICMS_ST"),
    ICMS_ISENTAS       (ICMS,   "NFII.VALOR_ISENTA_NAO_TRIBUTADA"),
    ICMS_OUTRAS        (ICMS,   "NFII.VALOR_OUTRAS"),
    ICMS_DIFERIDO      (ICMS,   "NFII.VALOR_ICMS_DIFERIDO"),

    // CBS / IBS (Reforma)
    CBS_BC             (CBS,    "NFII.VALOR_BASE_CALCULO_CBS"),
    CBS_VALOR          (CBS,    "NFII.VALOR_CBS"),
    IBS_BC             (IBS,    "NFII.VALOR_BASE_CALCULO_IBS"),
    IBS_VALOR          (IBS,    "NFII.VALOR_IBS");

    private final GrupoCampoBaseCalculo grupo;
    private final String coluna;   // único atributo — sem condição/filtro
}
```
---
5. Arquitetura de execução
Recomendação: híbrido — Specifications para o WHERE + Criteria multiselect para projeção dinâmica de SUM(CASE WHEN).
5.1 Fluxo
```
┌──────────────────────────────────────────────────────────────┐
│ BaseCalculoExecutor.calcular(bcId, periodo, filialId)        │
│                                                              │
│  1. Carrega BaseCalculo + filhas (EntityGraph)               │
│                                                              │
│  2. Resolve DAG das BCs dependentes                          │
│     - Detecta ciclo (já validado no save, mas re-checa)      │
│     - Ordem topológica                                       │
│                                                              │
│  3. Para cada BC em ordem topológica:                        │
│     a. Specification<NotaFiscalItem> combinando 15 builders  │
│        ativos                                                │
│     b. Identifica campos referenciados pela fórmula          │
│     c. SELECT SUM(CASE WHEN..) com Criteria multiselect      │
│        + periodo (com mesesRetroagir aplicado)               │
│     d. Soma contas contábeis (se habilitado)                 │
│     e. FormulaResolver.resolve() — mxparser                  │
│        - Variável sem valor = 0                              │
│  4. Aplica × percentual / 100                                │
│                                                              │
│  5. Retorna BigDecimal                                       │
└──────────────────────────────────────────────────────────────┘
```
5.2 Camada 1 — Filter builders (Specifications)
```
public interface BaseCalculoFilterBuilder {
    boolean isAtivo(BaseCalculo bc);
    Specification<NotaFiscalItem> build(BaseCalculo bc);
}

@Component
class OperacaoFilterBuilder implements BaseCalculoFilterBuilder {
    public boolean isAtivo(BaseCalculo bc) {
        return bc.getOperacao() != null && bc.getOperacao().isConfiguracaoAtiva();
    }
    public Specification<NotaFiscalItem> build(BaseCalculo bc) {
        return (root, q, cb) -> {
            var preds = new ArrayList<Predicate>();
            var cfg = bc.getOperacao();
            // tipos de operação (E/S, Normal, Devolução, Transferência, Serviço)
            if (cfg.getEntrada()) preds.add(cb.equal(root.get("notaFiscal").get("entradaSaida"), "E"));
            // ... outros tipos
            // se nenhum tipo marcado, usa cfops da lista
            if (preds.isEmpty() && !cfg.getCfops().isEmpty()) {
                preds.add(root.get("operacaoFiscal").get("cfop").in(cfops));
            }
            return cb.or(preds.toArray(new Predicate[0]));
        };
    }
}
// ... 14 outros builders
```
Orquestrador:
```
Specification<NotaFiscalItem> spec = builders.stream()
    .filter(b -> b.isAtivo(bc))
    .map(b -> b.build(bc))
    .reduce(Specification::and)
    .orElseGet(() -> Specification.where(null));

spec = spec.and(periodoEFilial(periodo, filialId, bc.getMesesRetroagir()));
```
Importante: quando um filtro não está ativo, retornar (r,q,cb) -> cb.conjunction(), nunca null (.and(null) quebra).
5.3 Camada 2 — Projeção dinâmica
```
// raiz = NotaFiscalItemImposto (onde estão os valores); join p/ NotaFiscalItem/NotaFiscal qdo necessário
public Tuple executar(Specification<NotaFiscalItemImposto> spec, Set<CampoBaseCalculo> campos) {
    var cq = cb.createQuery(Tuple.class);
    var root = cq.from(NotaFiscalItemImposto.class);

    var selecoes = campos.stream()
        .map(campo -> buildSumExpression(root, campo).alias(campo.name()))
        .toList();

    cq.multiselect(selecoes);
    cq.where(spec.toPredicate(root, cq, cb));

    return em.createQuery(cq).getSingleResult();
}

// Sem condição/filtro no enum: cada campo é só uma coluna a somar.
// A filtragem (CST, CFOP, etc.) já está no WHERE via Specifications das sub-abas.
private Expression<BigDecimal> buildSumExpression(Root<?> root, CampoBaseCalculo campo) {
    Expression<BigDecimal> col = pathFromString(root, campo.getColuna());
    return cb.sum(cb.coalesce(col, BigDecimal.ZERO));
}
```
Uma query, todos os SUMs. Para 5M de itens × 10 campos = 1 scan, não 10.
5.4 Camada 3 — Contas contábeis
✅ Investigado no código (2026-05-29). O saldo contábil mora no módulo contabil, não no fiscal. Detalhes em §5.4.1.
```
public BigDecimal somaContas(BaseCalculo bc, Periodo p) {
    if (!bc.getConsiderarValoresPorContas()) return BigDecimal.ZERO;
    return bc.getContas().stream()
        .map(c -> {
            // via SaldoContabilClient (Feign → contabil), agregando os meses do período
            BigDecimal saldo = saldoContabilClient.getSaldoConta(
                c.getContaAnalitica().getId(),
                p.getFilialId(),
                c.getTipoSaldoOpcao(),        // INICIAL/FINAL/DEBITO/CREDITO/MES_ANT/ANO_ANT
                c.getSaldoAntTransferencia(),
                c.getCentroResultado() != null ? c.getCentroResultado().getId() : null,
                p
            );
            return saldo.multiply(c.getPercentual()).divide(CEM);
        })
        .reduce(BigDecimal.ZERO, BigDecimal::add);
}
```
5.4.1 Reuso do saldo contábil (investigado)
O que existe
Onde
Service de saldo por conta/mês — SaldoDiaAnaliticaService.findAllSaldosMes(filialId, analiticaId, anoMes) retorna List<SaldoDiaAnaliticaSimples> (saldo inicial, débito, crédito). Granularidade ideal para a BC. 
contabil/.../saldoDiaAnalitica/SaldoDiaAnaliticaService.java 
Agregador de balancete (árvore sintética/analítica c/ saldoInicial, débito, crédito, saldoFinal, saldoExercício, flag listarSaldoAntesTransferencia) — BalanceteService.getBalancete(BalanceteFiltro) 
relatorio/.../balancete/BalanceteService.java 
Entidades: PlanoConta, PlanoContaSintetica, PlanoContaAnalitica, CentroResultado, SaldoDiaAnalitica 
módulo contabil (pacotes planoConta*, centroResultado, saldo.dia.saldoDiaAnalitica) 
Pontos de atenção (impactam esforço):
- findAllSaldosMes NÃO está exposto por REST — SaldoDiaAnaliticaControllerImpl não publica esse método. → criar endpoint novo no contabil (ex: GET /saldo-dia-analitica/saldo-conta?...).
- fiscal não depende de contabil (sem maven dep, zero imports). O padrão do projeto é Feign client via Zuul (já há 3 clients fiscal→contabil: configuracaoContabil, configuracaoRateio, configuracaoContabilizacaoOperacao). → criar SaldoContabilClient (@FeignClient ... url="${zuul.url}/contabil/...") no fiscal.
- TipoSaldoOpcao (INICIAL/FINAL/DÉBITO/CRÉDITO/MÊS_ANT/ANO_ANT) não existe pronto — os dados base (saldo inicial, débito, crédito por mês) existem em SaldoDiaAnaliticaSimples; a derivação dessas 6 opções + "Saldo Ant. Transf." precisa ser implementada (no contabil, expondo já calculado, ou no fiscal, a partir dos saldos mensais).
- mesesRetroagir → iterar findAllSaldosMes por YearMonth ao longo do período efetivo e somar.
5.5 Camada 4 — Fórmula
```
public class FormulaResolver {
    public BigDecimal resolve(BaseCalculoFormula formula, Map<String, BigDecimal> vars) {
        // Regra: variável sem valor = zero (Jira 3.10)
        for (var ref : formula.getReferenciasVariaveis()) {
            vars.computeIfAbsent(ref, k -> BigDecimal.ZERO);
        }

        var args = vars.entrySet().stream()
            .map(e -> new Argument(e.getKey(), e.getValue().doubleValue()))
            .toArray(Argument[]::new);

        Expression expr = new Expression(formula.toExpression(), args);
        double r = expr.calculate();
        if (Double.isNaN(r)) throw new WarningException("Fórmula inválida");
        return BigDecimal.valueOf(r);
    }
}
```
5.6 Camada 5 — DAG Resolver (BC-de-BC)
```
public BigDecimal calcular(Long bcId, Periodo p, Long filialId) {
    var grafo = buildDependencyGraph(bcId);
    detectaCiclo(grafo);
    var ordem = topologicalSort(grafo);

    Map<Long, BigDecimal> cache = new HashMap<>();
    for (Long id : ordem) {
        cache.put(id, executarUma(id, p, filialId, cache));
    }
    return cache.get(bcId);
}
```
Detecção de ciclo acontece também no save (validador antes de persistir).
5.7 Camada 6 — Cache
❌ Sem cache por enquanto (decisão João/tech lead, 2026-05-29). Todo cálculo é sempre ao-vivo.
Esboço mantido para referência futura, caso a performance exija. A ideia era cachear apenas período fechado (período corrente sempre recalcula):
```
@Cacheable(value = "baseCalculo",
           key = "#bcId + '-' + #periodo + '-' + #filialId",
           condition = "@configFiscal.isPeriodoFechado(#periodo)")
public BigDecimal calcular(Long bcId, Periodo p, Long filialId) { ... }
```
5.8 Anti-padrões evitados
Anti-padrão
Por quê evitado
Template SQL armazenado em tabela (igual SPED) 
Trágico para debug; SPED já sofre 
String concat + "AND ..." 
Volta ao problema do legado, sem type-safety 
Uma query por campo 
N × milhões = inviável 
@OneToMany fetch=EAGER em todas as filhas 
N+1 monstro ao listar BCs 
Avaliar fórmula sem cache para BC-de-BC 
Mesma sub-BC avaliada N vezes 
Specifications retornando null 
Quebra .and(null) 
Eval genérico 
Risco de execução arbitrária; usar mxparser fechado 
7. Detalhamento de notas
Decidido com o João:
- Entra no MVP
- Execução sempre ao-vivo (re-executa)
- Export XLSX
- Colunas: principais da nota + campos de valores
- Contas: sub-objeto na resposta com os valores
7.1 Estrutura do JSON
```
{
  "cabecalho": {
    "baseCalculoId": 7,
    "descricao": "BC Difal Uso Consumo",
    "periodo": { "inicio": "2025-01-01", "fim": "2025-01-31" },
    "periodoEfetivo": { "inicio": "2024-11-01", "fim": "2025-01-31" },
    "mesesRetroagir": 2,
    "formula": "(ICMS_BC + FRETE) * 0.18",
    "percentualSobreBase": 18.00,
    "totaisPorCampo": {
      "FRETE": 14200.00,
      "ICMS_BC": 220000.00
    },
    "valorBrutoFormula": 234200.00,
    "resultadoFinal": 42156.00,
    "executadoEm": "2026-05-29T10:23:45"
  },
  "notas": {
    "content": [
      {
        "idNotaFiscalItem": 12345,
        "numeroNota": "000123",
        "serie": "1",
        "dataEmissao": "2025-01-15",
        "entradaSaida": "S",
        "modeloDocumento": "55",
        "cfop": "5102",
        "cstIcms": "00",
        "pessoa": "FORNECEDOR XYZ LTDA",
        "cnpjCpf": "12.345.678/0001-90",
        "itemCodigo": "PROD-001",
        "itemDescricao": "Mercadoria X",
        "quantidade": 10.000,
        "valorItem": 1000.00,
        "valores": {
          "FRETE": 120.00,
          "ICMS_BC": 1000.00
        }
      }
    ],
    "page": 0,
    "size": 50,
    "totalElements": 4823,
    "totalPages": 97
  },
  "contas": [
    {
      "sintetica": "3.1.01",
      "analitica": "3.1.01.001",
      "descricao": "Receita de Vendas",
      "percentual": 100.00,
      "saldoAntTransferencia": "NAO",
      "tipoSaldo": "DA_CONTA",
      "tipoSaldoOpcao": "CREDITO",
      "centroResultado": null,
      "saldoOriginal": 50000.00,
      "valorContribuicao": 50000.00
    }
  ]
}
```
10.A Repositórios alterados
E:\\nimitz é um workspace multi-repo: cada pasta de topo é um git repo independente. A feature toca 4 repositórios (2 com a maior parte do trabalho, 2 menores).
Repo
Tipo de alteração
Esforço
Detalhe
fiscal 
🟢 Núcleo (novo) 
Alto 
Novo pacote br.com.viasoft.fiscal.baseCalculo (entity pai global, sem filial + 14 filhas + enums + execução + fórmula + DAG + executor + controllers + DTOs request/response locais). Padrão segue configuracaoCiap. Lê (sem alterar) notaFiscal, notaFiscalItem/notaFiscalItemImposto, operacaoFiscal, codigoAjusteDocumentoFiscal (5.3). Novo SaldoContabilClient (Feign). 
contabil 
🟡 Endpoint novo 
Baixo-médio 
Expor findAllSaldosMes/saldo-por-conta via REST em SaldoDiaAnaliticaControllerImpl + (provável) lógica de derivação das 6 opções de TipoSaldoOpcao e "Saldo Ant. Transf.". 
database 
🟡 Migrations 
Baixo 
DDL Flyway das tabelas BASE_CALCULO* em database/src/main/resources/db/migration/basePadrao/ (padrão V<timestamp>__create_base_calculo*.sql; última versão observada V20250731_085102__...). 
front 
🟢 UI Angular 
Alto 
Telas em front/packages/nimitz/src/app/fiscal/baseCalculo/ (lista, form, 14 sub-abas no padrão "listar+marcar", valores, contas, modal testar, detalhamento, export). Drag-and-drop da fórmula (referência: app/fiscal/montagemDeFormula/). Rota em fiscal-routing.module.ts. 

## customfield_10082

✅ Aprovado — Revisão de Código | NMTZ-10629 | PRs: #6480, #18906, #914, #11202
Implementação completa e robusta da rotina de Base de Cálculo fiscal, cobrindo cadastro, filtros, fórmulas, contas contábeis, execução e memorial, com migrations e frontend adequados.
---
Requisitos e regras de negócio
- Criar tela principal da rotina de Base de Cálculo (listagem, pesquisa, cadastro global): ✅ Atendido
- → baseCalculo.list.component.html: grid com colunas, filtro, botão novo
- → baseCalculo.list.component.ts: lógica de listagem, filtro, ação testar
- → baseCalculo.component.ts: roteamento entre lista e form
- → baseCalculo.service.ts: integração backend
- Permitir incluir e editar cadastro de Base de Cálculo (modal, campos obrigatórios, grupos de configuração): ✅ Atendido
- → baseCalculo.form.component.html: formulário com campos, abas, grupos de configuração
- → baseCalculo.form.component.ts: lógica de coleta e validação dos campos e abas
- Permitir testar a base de cálculo configurada (modal, campos obrigatórios, execução, resultado readonly): ✅ Atendido
- → baseCalculo.testar.component.html: modal com campos Estabelecimento, Data Inicial/Final, Resultado
- → baseCalculo.testar.component.ts: lógica de execução e exibição do resultado
- Implementar comportamento do campo "N° de meses a retroagir" (considerar meses anteriores): ✅ Atendido
- → baseCalculo.form.component.html: campo mesesRetroagir
- → baseCalculo.form.component.ts: lógica de coleta e envio do campo
- → evidência de backend (não incluído neste diff, mas citado em arquivos de service)
- Permitir configurar Parâmetros de Cálculo por Documentos (abas, sub-abas, filtros): ✅ Atendido
- → baseCalculo.form.component.html: abas de parâmetros, sub-abas
- → baseCalculo.aba-selecao.component.html: grid genérico de seleção
- → baseCalculo.aba-selecao.component.ts: lógica de seleção e ativação
- Permitir configurar filtros por Operações fiscais (tipos, CFOP manual): ✅ Atendido
- → baseCalculo.operacoes.component.html: checkboxes de tipos, grid de operações fiscais
- → baseCalculo.operacoes.component.ts: lógica de seleção de tipos e operações
- Permitir configurar filtros fiscais adicionais para documentos (Modelos, Séries, Tributações, etc.): ✅ Atendido
- → baseCalculo.aba-selecao.component.html: grid genérico de seleção
- → baseCalculo.aba-selecao.component.ts: lógica de seleção e ativação
- Permitir configurar variáveis de valores fiscais (aba Valores, percentuais, agrupamentos): ✅ Atendido
- → baseCalculo.valores.component.html: cards de grupos, campos percentuais
- → baseCalculo.valores.component.ts: lógica de coleta e emissão dos percentuais
- Permitir configurar variáveis de contas contábeis (aba Contas, percentuais, tipos de saldo, centros): ✅ Atendido
- → baseCalculo.contas.component.html: grid de contas, campos editáveis, autocomplete de centro
- → baseCalculo.contas.component.ts: lógica de coleta, autocomplete, emissão
- Permitir configurar variáveis de cálculo (montagem de fórmula, drag-and-drop, operadores): ✅ Atendido
- → montagemDeFormula.component.html: área de montagem, operadores, variáveis
- → montagemDeFormula.component.ts: lógica de montagem, validação, retorno da fórmula
- → baseCalculo.form.component.ts: integração com montagem de fórmula
- Validar tela principal e cadastro (listagem, filtro, cadastro global): ✅ Atendido
- → baseCalculo.list.component.html: grid, filtro
- → baseCalculo.list.component.ts: lógica de filtro e listagem
- Validar filtros de documentos (Configuração Ativa, seleção, aplicação): ✅ Atendido
- → baseCalculo.aba-selecao.component.ts: lógica de ativação e seleção
- → baseCalculo.operacoes.component.ts: lógica de tipos e seleção manual
- Validar botão Testar Base (modal, campos obrigatórios, execução, resultado): ✅ Atendido
- → baseCalculo.testar.component.html: modal, campos, botão executar
- → baseCalculo.testar.component.ts: lógica de execução e exibição
- Validar N° de meses a retroagir (aplicação correta, virada de ano): ✅ Atendido
- → baseCalculo.form.component.html: campo mesesRetroagir
- → baseCalculo.form.component.ts: coleta e envio
- Validar variáveis de valores fiscais (campos corretos, seleção): ✅ Atendido
- → baseCalculo.valores.component.html: campos agrupados, seleção
- → baseCalculo.valores.component.ts: lógica de coleta
- Validar variáveis de contas contábeis (considerar flag, tipos de saldo, centros): ✅ Atendido
- → baseCalculo.contas.component.html: grid, campos, autocomplete
- → baseCalculo.contas.component.ts: lógica de coleta, autocomplete, emissão
- Validar montagem e execução da fórmula (drag-and-drop, operadores, variáveis nulas como zero): ✅ Atendido
- → montagemDeFormula.component.ts: lógica de montagem, operadores, tratamento de variáveis nulas
- → baseCalculo.form.component.ts: integração e validação
---
🗄️ Banco de dados e migrations
- [ALTO] V20260601_090000__cria_tabela_base_calculo.sql: Uso de AUTO_INCREMENT e tipos específicos (ex: ${ID_INT}, ${BOOLEAN}) pode não ser compatível com Oracle puro → Recomenda-se garantir que variáveis de template sejam corretamente substituídas para cada SGBD alvo e evitar AUTO_INCREMENT em Oracle, usando SEQUENCE + TRIGGER.
- [MÉDIO] V20260601_090002__cria_tabela_base_calculo_aba.sql e demais: FKs e índices bem definidos, mas ausência de ON DELETE CASCADE pode gerar órfãos em deleção de base_calculo → Avaliar necessidade de ON DELETE CASCADE para facilitar manutenção.
- [BAIXO] V20260601_090021__altera_base_calculo_valor_para_percentual.sql: NOT NULL DEFAULT 0 em percentual pode causar problemas se houver dados antigos sem valor → Garantir migração limpa ou script de atualização.
