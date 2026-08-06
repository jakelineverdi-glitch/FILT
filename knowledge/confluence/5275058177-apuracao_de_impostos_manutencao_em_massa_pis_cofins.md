---
confluence_page_id: 5275058177
confluence_versao: 8
titulo: "Apuração de Impostos » Manutenção em Massa PIS COFINS"
status: ativa
sincronizado_em: 2026-08-05T13:27:54
---

# Apuração de Impostos » Manutenção em Massa PIS COFINS

Objetivo
O objetivo da alteração em massa é permitir ao usuário realizar a alteração em massa das informações de PIS e COFINS de forma rápida e padronizada, garantindo que os dados fiscais estejam atualizados e consistentes conforme as regras vigentes. Esta rotina possibilita modificar simultaneamente os parâmetros de PIS e COFINS em múltiplos registros (como produtos ou cadastros), reduzindo a necessidade de alterações manuais e minimizando erros.
Acesso
Processos » Apuração de Impostos » Manutenção em Massa PIS COFINS
Índice
1.0 Pré-requisitos
- Cadastros » Operações » Tributação: Aqui são definidos os parâmetros fiscais de cada produto ou serviço: ICMS, IPI, PIS, COFINS, entre outros tributos. Também permite personalizar a tributação conforme o estado, tipo de cliente ou regime tributário da empresa.
- Processos » Movimentação Fiscal » Nota Fiscal: Nesta rotina, o usuário pode emitir e registrar notas fiscais, realizando o lançamento e controle das operações fiscais da empresa de forma organizada e conforme a legislação vigente.
2.0 Manutenção em Massa PIS COFINS
Esta rotina permite realizar a alteração da tributação de PIS e COFINS aplicada a notas fiscais já emitidas, inclusive de períodos anteriores, garantindo a correção das informações fiscais, a conformidade com a legislação vigente e a coerência na apuração dos impostos.
Ao acessar a rotina, o sistema exibirá todas as notas fiscais já emitidas, detalhadas por item, permitindo a edição individual de cada item conforme necessário. Todas as colunas podem ser ordenadas em ordem crescente ou decrescente, conforme a informação exibida, sendo também possível ajustar a largura de cada coluna conforme a necessidade do usuário.
Somente os campos Alíquota de PIS, Alíquota de COFINS, CST de PIS/COFINS e Detalhamento da Natureza estão disponíveis para edição. Ao realizar qualquer alteração em um desses campos, o sistema marcará automaticamente a caixa de seleção correspondente, tornando a nota elegível para aplicação e gravação das alterações.
- Data Entrada/Saída: Informa a data de entrada ou saída da nota fiscal, conforme o tipo da operação.
- Número da Nota: Número identificador da nota fiscal junto da série.
- Pessoa: Nome ou razão social do cliente, fornecedor ou participante vinculado à nota fiscal.
- Modelo: Modelo da nota fiscal (ex: NF-e, NFC-e, etc.). Hoje o sistema permite a alteração em massa para os documentos 55 -NF-e, 65 NFC-e e modelo 01 - Nota Fiscal (modelo 01).
- Item: Descrição do item/produto constante na nota fiscal. O item é exibido com o código de cadastro dele no sistema seguido da descrição.
- NCM: Código NCM (Nomenclatura Comum do Mercosul) do item.
- CFOP: Código Fiscal de Operações e Prestações que identifica a natureza da operação.
- Atualiza base conforme CST?: Define se a base de cálculo será ajustada automaticamente de acordo com o CST informado. Essa opção deve ser utilizada em situações em que a nota fiscal foi originalmente emitida com um CST não tributado (como, por exemplo, CST 06 – isenção) e precisa ser alterada para um CST tributado. Ao marcar esta opção, o sistema irá considerar a tributação de PIS e COFINS cadastrada no item e, com base na operação fiscal, recalcular automaticamente a base de cálculo conforme as regras configuradas.
- Importante: A CST definida na tributação de PIS e COFINS do item deve ser a mesma CST para a qual o usuário está realizando a alteração. É com base nessa informação que o sistema formará uma base para aplicação das alíquotas de PIS e COFINS.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Se não houver um CST configurado na tributação do item, uma mensagem solicitará o ajuste da tributação do PIS e COFINS antes da alteração. Exemplo: Erro ao processar esses itens e/ou Não foi possível obter nenhuma tributação do PIS/COFINS.
[conteúdo visual omitido — ver página/tarefa original]
- Base de Cálculo (R$): Valor utilizado como base para o cálculo do PIS e da COFINS.
- Alíquota PIS (%): Percentual aplicado para cálculo do PIS. Valor editável com até quatro casas decimais.
- Valor PIS (R$): Valor do PIS calculado com base na alíquota e na base de cálculo. Quando altera a alíquota, após a alteração ser realizada o sistema exibirá o valor do PIS recalculado com base na nova alíquota.
- Alíquota COFINS (%): Percentual aplicado para cálculo da COFINS. Valor editável com até quatro casas decimais.
- Valor COFINS (R$): Valor da COFINS calculado com base na alíquota e na base de cálculo. Quando altera a alíquota, após a alteração ser realizada o sistema exibirá o valor do PIS recalculado com base na nova alíquota.
- CST PIS COFINS: Código de Situação Tributária que define a tributação de PIS e COFINS. Esse campo é editável e o CST pode ser selecionado de acordo com a operação (entrada ou saída).
- Tipo Débito: Classificação do tipo de débito de PIS/COFINS na operação. Campo fixo, sem possibilidade de edição. Indica tipo de contribuição (não cumulativa, cumulativa, etc).
- Tipo Crédito: Classificação do tipo de crédito de PIS/COFINS na operação. Campo fixo, sem possibilidade de edição. Indica o código do crédito que será tomado (quando aplicado).
- Detalhamento Natureza: Descrição complementar que especifica a natureza da operação para fins fiscais. Utilizado geralmente, quando não há incidência ou redução de impostos em um item e é necessário justificar a não cobrança.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.0 Filtros
Ao clicar no ícone de filtro localizado no canto superior direito, o sistema exibirá um painel que permite realizar a busca de notas fiscais utilizando critérios mais específicos.
[conteúdo visual omitido — ver página/tarefa original]
- Estabelecimento: Indica o estabelecimento atualmente logado. Este campo não pode ser alterado, sendo possível visualizar e alterar apenas as notas fiscais vinculadas a esse estabelecimento.
- Tipo de Operação: Permite selecionar se a busca será realizada para notas de entrada ou saída.
- Data Inicial: Define a data inicial do período para a busca das notas fiscais.
- Data Final: Define a data final do período para a busca das notas fiscais.
- Pessoa: Permite filtrar pelo cliente ou fornecedor vinculado à nota fiscal.
- Item: Permite filtrar por um ou mais itens específicos presentes nas notas fiscais.
- Número da nota fiscal: Permite localizar notas fiscais pelo número do documento.
- Série da nota fiscal: Permite filtrar pelo número da série do documento fiscal.
- Modelo do Documento: Permite filtrar pelo modelo da nota fiscal, como:
- 55 – Nota Fiscal Eletrônica (NF-e)
- 65 – Nota Fiscal de Consumidor Eletrônica (NFC-e)
- 01 – Nota Fiscal
- CST PIS/COFINS: Permite filtrar por um ou mais códigos de situação tributária de PIS e COFINS.
- CFOP: Permite filtrar pelo Código Fiscal de Operações e Prestações utilizado no registro da nota.
[conteúdo visual omitido — ver página/tarefa original]
Após aplicar os filtros desejados e realizar as alterações nos campos permitidos, clique no botão “Alterar”, localizado no canto superior direito, para efetivar as modificações.
Após a realização da alteração em massa, caso o processo seja concluído com sucesso, o sistema executa automaticamente a recontabilização dos documentos.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2605
27/05/2026
Autor: Raquel Trombeta
