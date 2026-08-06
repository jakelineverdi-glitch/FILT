---
confluence_page_id: 4987940032
confluence_versao: 5
titulo: "Implantação de Saldo » Tributos"
status: ativa
sincronizado_em: 2026-08-05T13:28:15
---

# Implantação de Saldo » Tributos

Objetivo
Esta rotina tem como finalidade permitir que o analista de implantação registre no sistema o saldo credor anterior de ICMS das empresas, garantindo que esses valores sejam considerados nas apurações fiscais subsequentes. A rotina também possibilita o cadastro de saldos de PIS e Cofins, organizando as informações de tributos de forma clara e objetiva para facilitar o controle e a consulta dos valores lançados. Dessa forma, contribui para a precisão das apurações fiscais e para a conformidade tributária da empresa.
Acesso
ERP » Processos » Implantação de Saldo » Tributos
Glossário de Ícones
Glossário de Ícones
Descrição do Processo
Acesse a rotina:
[conteúdo visual omitido — ver página/tarefa original]
1.0 Pré-requisitos:
Para utilizar esta rotina, é necessário que o módulo de Processos esteja habilitado no sistema e que o usuário possua permissão para acessar a área de Implantação de Saldo. Além disso, a alteração do nome do submenu para ‘Tributos’ deve estar implementada para garantir a correta navegação. Não há outras configurações prévias específicas para o uso desta rotina.
2.0 - Configuração e Uso da Rotina de Implantação de Saldo:
Esta seção detalha as alterações realizadas na interface e as funcionalidades implementadas para o cadastro dos saldos credores de tributos, incluindo a alteração do nome do submenu e a inclusão do card para seleção do tributo e período de referência. O processo envolve a escolha do tributo, o preenchimento dos campos específicos e a gravação dos dados para consulta e manutenção.
2.1 - Alteração do Nome do Submenu
Nesta etapa, o nome do submenu foi alterado para refletir melhor a finalidade da rotina.
- Nome do Submenu: Alterado de ‘Imposto PIS/COFINS’ para ‘Tributos’ para abranger os saldos de PIS, Cofins e ICMS.
- Validação Visual: A alteração deve ser validada nos temas claro e escuro para garantir a consistência visual da interface.
[conteúdo visual omitido — ver página/tarefa original]
2.2 - Inclusão do Card para Seleção de Tributo
Foi incluído um card denominado “Seleção de Tributo” na tela de Implantação de Tributos para organizar a entrada de dados conforme o tributo selecionado.
- Card Seleção de Tributo: Contém os campos para definição do tributo e do período de referência antes do preenchimento dos valores.
- Tributo: Campo de seleção única (radio button) entre as opções PIS, COFINS e ICMS. Este campo é obrigatório para definir qual tributo será lançado.
- Mês: Campo para seleção do mês de referência do saldo a ser implantado. Campo obrigatório.
- Ano: Campo numérico para informar o ano de referência. Campo obrigatório.
- Campos para PIS/COFINS: Ao selecionar PIS ou COFINS, são exibidos os campos já existentes, como Origem do Crédito, Tipo de Crédito, Valor do Crédito, Crédito Extemporâneo e Valor Total do Crédito.
- Campo para ICMS: Ao selecionar ICMS, é exibido apenas o campo Valor saldo credor, que é numérico, obrigatório e aceita duas casas decimais, representando o saldo credor de ICMS a ser utilizado nas apurações seguintes.
- Gravação dos Dados: Ao clicar em “Salvar”, os dados são gravados no sistema e exibidos em um grid para consulta.
- Manutenção dos Registros: Pelo botão de três pontos e diretamente no grid, o usuário pode Excluir ou Remover registros cadastrados.
- Inclusão de Novos Lançamentos: O botão “Novo” permanece disponível após salvar, permitindo a inclusão de novos registros.
[conteúdo visual omitido — ver página/tarefa original]
2.3 - Implantação de Saldo inicial PIS COFINS
Selecione o imposto: PIS ou COFINS
Selecione o mês e o ano que é referente esse saldo.
Origem do crédito: selecione entre as opções “Crédito decorrente de operações próprias” ou “Crédito transferido por pessoa jurídica sucedida”.
Tipo de crédito: selecione entre o Código do Tipo do Crédito, conforme Tabela
4.3.6
Valores
Valor do Crédito: Valor total do crédito apurado na Escrituração Fiscal Digital (Registro M100/M400)
Crédito Extemporâneo: Crédito extemporâneo é aquele cujo período de apuração ou competência do crédito se refere a período anterior ao da escrituração atual, mas que somente agora está sendo registrado.
Valor do Crédito utilizado mediante Desconto, em Período(s) Anterior(es): informar o valor do crédito utilizado mediante desconto no próprio período de apuração do crédito e em períodos subsequentes, anteriores ao da escrituração atual.
Valor do Crédito utilizado mediante Período de Ressarcimento, em Período(s) Anterior(es): informar o valor do crédito utilizando mediante Pedido de Ressarcimento em períodos subsequentes ao de apuração do crédito, anteriores ao da escrituração atual.
Valor do Crédito utilizado mediante Declaração de Compensação Intermediária (Crédito de Exportação), em Período(s) Anterior(es): informar o valor do crédito utilizando mediante Declaração de Compensação Intermediária (compensação específica para créditos de exportação, objeto de Dcomp transmitida no próprio trimestre de apuração do crédito) em períodos subsequentes ao de apuração do crédito, anteriores ao da escrituração atual.
Valor do Crédito descontado neste período de escrituração: informar o valor do crédito disponível, utilizado mediante desconto neste período de escrituração.
Valor do Crédito objeto de Ressarcimento (PER) neste período de escrituração: informar o valor do crédito utilizando mediante Pedido de Ressarcimento no período da atual escrituração.
Valor do Crédito utilizado mediante Declaração de Compensação Intermediária neste período de escrituração: informar o valor do crédito utilizando mediante Declaração de Compensação Intermediária (compensação específica para créditos de exportação, objeto de Dcomp transmitida no próprio trimestre de apuração do crédito) no período da escrituração atual.
Valor do Crédito transferido em evento de cisão, fusão ou incorporação: informar o valor do crédito transferido em evento de cisão, fusão ou incorporação. O valor deste campo deverá ser recuperado na escrituração da pessoa jurídica sucessora.
Valor do Crédito utilizado por outras formas: informar o valor do crédito utilizado por outras formas, conforme previsão legal.
[conteúdo visual omitido — ver página/tarefa original]
2.4 -  Implantação de Saldo inicial ICMS
Selecione a opção referente ao imposto ICMS.
Selecione o mês e o ano que é referente esse saldo.
Valor do Saldo Credor que representa o saldo credor de ICMS a ser utilizado nas apurações seguintes: Informe aqui o valor do saldo credor a ser implantado, este saldo será utilizaso nas apurações de ICMS como saldo credor do Período anterior.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
08/2023
27/07/2023
Autor: Marianne
06/2026
09/06/2026
Revisor: Jakeline Verdi
 
