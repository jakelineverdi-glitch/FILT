---
confluence_page_id: 4987938116
confluence_versao: 7
titulo: "Arquivos Digitais » SPED Fiscal"
status: ativa
sincronizado_em: 2026-08-05T13:27:55
---

# Arquivos Digitais » SPED Fiscal

Objetivo
O principal objetivo do SPED Fiscal é promover a integração e racionalização dos processos de controle fiscal, simplificar as obrigações acessórias dos contribuintes e reduzir a burocracia. As empresas são obrigadas a enviar, de forma eletrônica, os arquivos com informações fiscais, como os registros de entradas e saídas de mercadorias, apuração dos impostos, inventários, entre outros.
Acesso
Processos » Arquivos Digitais » SPED Fiscal
Índice
1.0 Pré-requisitos
Para que seja possível gerar o SPED Fiscal, é obrigatório que os parâmetros abaixo estejam devidamente configurados no sistema:
- Cadastros » Fiscal » Regime Tributário: Neste campo deve ser informado o regime tributário da empresa (ex.: Simples Nacional, Lucro Presumido ou Lucro Real). Essa informação é indispensável para a emissão correta de notas fiscais, cálculo adequado dos tributos e geração do arquivo do SPED Fiscal em conformidade com a legislação.
- Configurações » Fiscal » Sped Fiscal: Nesta seção são definidos os parâmetros de geração do arquivo do SPED Fiscal, como layout do arquivo e informações complementares exigidas pela legislação.
2.0 Sped Fiscal
Ao acessar a rotina, o sistema já é redirecionado para a tela de geração do arquivo:
[conteúdo visual omitido — ver página/tarefa original]
2.1 Campos para preenchimento
- Data Inicial: informe o mês e ano inicial que deseja gerar o arquivo.
- Data Final: a data final será preenchida automaticamente, com a data final do mês informado na inicial.
- Arquivo Remessa: indique o tipo de arquivo:
- 0 - Original: primeira vez que está enviando referente esse período;
- 1 - Substituto: quando está realizando a retificação do arquivo já enviado anteriormente.
[conteúdo visual omitido — ver página/tarefa original]
- Indicador de Movimento: indique o tipo de arquivo:
- 0 - Com movimento: irá buscar dados de estoque, notas de entrada e notas de saída referente ao mês;
- 1 - Sem movimento: irá apenas informar para o fisco que não ocorreu movimentos nesse período.
[conteúdo visual omitido — ver página/tarefa original]
- Gerar inventário: 
- Se a opção estiver desmarcada:
- O sistema não gera o Bloco H, mantendo o comportamento padrão da empresa, que utiliza data fixa 31/12 do ano anterior.Gerar inventário: Ao marcar esse campo, o sistema irá gerar o arquivo do Sped Fiscal com inventário de acordo com a data informada.
- Se a opção estiver marcada:
- Abrirá o campo Motivo inventário: aqui deverá ser selecionada uma das opções abaixo:
- 1 - No final do período: para o envio do inventário do mês de fevereiro referente ao último dia do ano anterior, 31/12
- 2 - Na mudança de forma de tributação da mercadoria (ICMS): quando, por exigência da legislação ou por regime especial, houver alteração da forma de tributação da mercadoria. Neste caso, se a legislação determinar, o inventário pode ser parcial. Exemplo: mercadoria no sistema de tributação por conta corrente fiscal (crédito e débito) e a legislação passa a cobrar o ICMS por substituição tributária;
- 3 - Na solicitação da baixa cadastral paralisação temporário e outras situações
- 4 - Na alteração de regime de pagamento - condição contribuinte: quando o contribuinte muda de condição, alterando o regime de pagamento. Exemplo: Mudança da condição “Normal” por inclusão no “Simples Nacional” ou inclusão em “Regime Especial”;
- 5 - Por determinação dos fiscos: quando se tratar de solicitação específica da fiscalização. Exemplo: O Estado faz a exigência.
- 6 - Para controle das mercadorias sujeitas ao regime de substituição tributária - restituição/ressarcimento/complementação: apresentado conforme legislação definida pela UF de domicílio do contribuinte.
- Além do motivo do inventário, o campo “Data Final do Inventário” permite ao usuário informar uma data limite para a geração do inventário, podendo ser qualquer data até o último dia do mês corrente. Essa opção possibilita a exportação dos dados do inventário considerando diferentes datas, conforme a necessidade.
[conteúdo visual omitido — ver página/tarefa original]
- Gerar Registrar C170 para as saídas: no arquivo será gerada as informações de itens das notas fiscais de saída, depende da obrigação estadual ou da obrigação do contribuinte.
- Gerar Conta Sped: busca as contas SPED informadas no Plano de Contas no campo 'Conta exportação'. Utilizado geralmente quando o usuário faz a contabilidade terceirizada e precisa que as contas contábeis reflitam outro valor.
- Gerar Registros de Serviços Tomados: ao marcar essa opção, o sistema incluirá nos registros de entrada as notas fiscais de serviço tomado registradas dentro do período que o arquivo está sendo gerado.
[conteúdo visual omitido — ver página/tarefa original]
Ao selecionar os parâmetros desejados, basta clicar em 'Gerar' que o sistema disponibilizará o arquivo para download. Esse processo por demorar um pouco a depender do volume de movimentação fiscal do período.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
0523
30/05/2023
Autor: Marianne
0426
14/04/2026
Revisor: Raquel Trombeta
 
