---
confluence_page_id: 4987937387
confluence_versao: 6
titulo: "Contábil » Exportar Movimentação"
status: ativa
sincronizado_em: 2026-08-05T13:27:51
---

# Contábil » Exportar Movimentação

Objetivo
 A rotina de Exportar Movimentação tem como objetivo permitir que a empresa exporte suas movimentações para a contabilidade externa, facilitando os fechamentos contábeis.
Acesso
Contábil » Exportar Movimentação
Índice
1.0 Seção 'Formato do arquivo'
Nesta seção é possível fazer as configurações para exportar as movimentações, por meio desta seção é possível selecionar o layout do arquivo, os separadores de campo e o formato do arquivo.
Estão disponíveis os seguintes campos:
- Layout padrão: Campo destinado para selecionar o layout em que a exportação será gerada.
- Separador de campos: Campo destinado para selecionar o separador dos campos no arquivo, por padrão o separador é a barra lateral (|).
- Formato do arquivo: Campo destinado para selecionar o formato do arquivo, por padrão o formato é texto (.txt).
1.1 Informações para exportação
Esta seção é destinada para inserir as informações para realizar a exportação da movimentação. Estão disponíveis os seguintes campos:
- Data inicial: Campo destinado para informar a data inicial da movimentação.
- Data final: Campo destinado para informar a data final da movimentação.
- Conta Débito: Campo de seleção, quando selecionado irá exportar as contas de débito das movimentações exportadas.
- Conta Crédito: Campo de seleção, quando selecionado irá exportar as contas de crédito das movimentações exportadas.
- Valor Lançamento: Campo de seleção, quando selecionado irá exportar o valor dos lançamentos das movimentações exportadas.
- Histórico: Campo de seleção, quando selecionado irá exportar o histórico das movimentações exportadas.
2.0 Exportar Movimentação
Acesse a rotina:
[conteúdo visual omitido — ver página/tarefa original]
2.0.1 Definição das informações para exportação
Nesta seção, o usuário informa o período da movimentação e define os filtros que serão considerados na exportação.
Estão disponíveis os filtros por tipo de lançamento:
- Adiantamento à Pagar: quando marcado, considera apenas os lançamentos desse tipo.
- Adiantamento à Receber: quando marcado, considera apenas os lançamentos desse tipo.
- Cheque Emitido: quando marcado, considera apenas os lançamentos desse tipo.
- Cheque Recebido: quando marcado, considera apenas os lançamentos desse tipo.
- Duplicatas à Pagar: quando marcado, considera apenas os lançamentos desse tipo.
- Duplicatas à Receber: quando marcado, considera apenas os lançamentos desse tipo.
- Outros Débitos e Créditos: quando marcado, considera apenas os lançamentos desse tipo.
- Entrada: quando marcado, considera apenas os lançamentos desse tipo.
- Saída: quando marcado, considera apenas os lançamentos desse tipo.
Por padrão, os filtros por tipo de lançamento permanecem desmarcados ao abrir o painel.
2.0.2 Seleção de Lançamentos
Após informar os filtros e clicar em Gerar, o sistema exibe a tela Seleção de Lançamentos para conferência dos registros retornados. Essa etapa é aplicada aos layouts Padrão, Domínio Sistemas e Questor Sistemas Desktop.
O grid de lançamentos apresenta as seguintes colunas:
- Número de Lançamento: Exibe o número identificador do lançamento.
- Data Lançamento: Exibe a data do lançamento contábil.
- Data Inclusão: Exibe a data em que o lançamento foi incluído no sistema.
- Valor: Exibe o valor financeiro do lançamento.
- Filial: Exibe a filial associada ao lançamento.
- Histórico: Exibe o histórico do lançamento, quando disponível.
- Conta Débito: Exibe a conta contábil de débito relacionada ao lançamento.
- Conta Crédito: Exibe a conta contábil de crédito relacionada ao lançamento.
[conteúdo visual omitido — ver página/tarefa original]
Ao abrir a tela, os lançamentos retornados vêm marcados por padrão.
A seleção em massa dos registros é realizada exclusivamente pelo checkbox do cabeçalho do grid, posicionado ao lado da coluna N. Lançamento, permitindo marcar ou desmarcar todos os lançamentos exibidos.
A tela também disponibiliza:
- campo de pesquisa por histórico ou Nº do lançamento;
[conteúdo visual omitido — ver página/tarefa original]
- paginação dos registros;
botão Exportar para geração do arquivo.
 Ao clicar em Exportar, o sistema gera o arquivo contendo somente os lançamentos selecionados pelo usuário.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Layout Padrão
Nesse layout, é possível exportar a movimentação com separador de campos e formato de arquivo personalizado, a fim de atender diversos usos da movimentação contábil. É possível definir o separador de campos e escolher entre duas opções de formato de arquivo.
2.1.1 Separador de campos
Quando selecionada a opção do layout padrão, o formato do arquivo é personalizável, portanto, é possível selecionar a forma como os campos serão separados:
[conteúdo visual omitido — ver página/tarefa original]
2.1.2 Formato do arquivo
O tipo do arquivo também pode ser selecionado, entre arquivo de texto e CSV:
[conteúdo visual omitido — ver página/tarefa original]
2.1.3 Informações para exportação
Nessa seção, é possível definir o período dos lançamentos que serão exportados.
Após configurar a geração do arquivo e clicar em Gerar, o sistema apresenta a tela Seleção de Lançamentos para conferência dos registros retornados.
Ao clicar em “Exportar”, o sistema gera o arquivo no formato escolhido, contendo somente os lançamentos selecionados pelo usuário.
2.2 Layout Domínio Sistemas
Nesse layout, é possível exportar a movimentação financeira (registros 6000 e 6001) com os requisitos necessários para a importação no sistema Domínio, sendo formato de arquivo e separador de campos padrão para o layout.
[conteúdo visual omitido — ver página/tarefa original]
Informe a Data inicial e a Data final para a exportação. As opções de seleção desse layout não são editáveis, pois seguem o padrão exigido pelo sistema Domínio. Ao clicar em Gerar, o sistema apresenta a tela Seleção de Lançamentos para conferência dos registros retornados. Após a conferência e exportação dos registros selecionados, o arquivo gerado é compatível para importação no programa Domínio Contábil.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Layout Questor Sistemas Desktop
Seguindo o mesmo padrão do layout Domínio, a exportação inclui exclusivamente a movimentação financeira, atendendo aos critérios exigidos pelo Questor.
[conteúdo visual omitido — ver página/tarefa original]
- Tipo exportação: Esse campo é habilitado apenas para o arquivo do sistema Questor. Ao clicar nele, é possível gerar o arquivo em três modalidades:
- Empresa Individual (Sem filial): Nessa modalidade o arquivo é gerado seguindo os campos [Data], [Conta Débito], [Conta Crédito], [Valor], [Código do Histórico], [Complemento do histórico].
- Empresa Individual (Com filial): Nessa modalidade, é acrescido o código do estabelecimento que o usuário está logado. O arquivo é gerado seguindo os campos [Código da Filial], [Data], [Conta Débito], [Conta Crédito], [Valor], [Código do Histórico], [Complemento do histórico].
- Múltiplas Empresas: Já aqui, além do código da filial, é acrescido o CNPJ do estabelecimento logado. O arquivo é gerado seguindo os campos [CNPJ do Estabelecimento], [Código da Filial], [Data], [Conta Débito], [Conta Crédito], [Valor], [Código do Histórico], [Complemento do histórico].
O sistema só gera registros do estabelecimento em que está logado, não podendo incluir lançamentos de mais de um estabelecimento em um único arquivo.
[conteúdo visual omitido — ver página/tarefa original]
Ao selecionar esse layout e a modalidade do arquivo, apenas a data inicial e final são editáveis, sendo os demais campos desabilitados de edição a fim de atender ao padrão Questor.
Após definir o período a ser exportado, basta clicar em Gerar. O sistema apresenta a tela Seleção de Lançamentos para conferência dos registros retornados. Após a conferência e exportação dos registros selecionados, o arquivo é disponibilizado para download no padrão do layout Questor.
3.0 Lançamentos inconsistentes
Ao tentar gerar qualquer modelo de exportação, caso haja lançamentos contábeis inconsistentes será exibido um alerta, onde é possível verificar quais lançamentos apresentam inconsistência. 
Para conseguir gerar o arquivo, obrigatoriamente, todos os lançamentos devem estar consistidos.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2307
27/07/2023
Autor: Marianne
2601
26/01/2026
Revisor: Raquel Trombeta
2604
20/04/2026
Revisor: Jakeline de Oliveira Verdi
 
