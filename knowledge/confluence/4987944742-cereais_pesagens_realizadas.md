---
confluence_page_id: 4987944742
confluence_versao: 2
titulo: "Cereais » Pesagens Realizadas"
status: ativa
sincronizado_em: 2026-08-05T13:28:44
---

# Cereais » Pesagens Realizadas

Objetivo
A tela de Pesagens Realizadas tem como objetivo apresentar um resumo detalhado das operações de entrada e saída na balança, permitindo ao usuário acompanhar os pesos brutos, líquidos e as classificações dos itens.
Nela é possível visualizar o total classificado por tipo de cereal, além da média dos percentuais de desconto aplicados, como umidade, impureza e outros parâmetros de qualidade. Também mostra a quantidade efetivamente descontada, garantindo conferência dos dados.
Este relatório auxilia no controle operacional, validação dos processos de pesagem, acompanhamento dos estoques e apoio à gestão, proporcionando mais segurança e transparência nas movimentações.
Acesso
Relatórios » Cereais » Pesagens Realizadas
Índice
1.0 Pré-requisito
Para utilizar a rotina de Pesagens realizadas, é necessário ter realizado pesagens, as pesagens podem ser feitas na rotina ERP » Processos » Cereais » Pesagem.
2.0 Pesagens Realizadas
[conteúdo visual omitido — ver página/tarefa original]
Nesta tela, para ser possível retornar dados, precisa realizar um filtro.
- Empresa: Campo para selecionar a empresa responsável pela operação.
Usado quando há mais de uma empresa cadastrada no sistema.
- Estabelecimentos: (Obrigatório) Seleção da(s) filial(is) onde a pesagem foi realizada. Permite selecionar uma ou mais.
- Data Inicial / Data Final: (Obrigatório) Período em que as pesagens foram realizadas. Define o intervalo de busca das pesagens.
- Status das Pesagens: (Obrigatório) Permite filtrar as pesagens de acordo com o status atual.
Exemplos: Pendente, Finalizada, Cancelada, entre outros.
- Tipo de Movimentação: (Obrigatório) Seleciona se a pesagem é de Entrada (produto chegando na empresa) ou de Saída (produto saindo da empresa).
- Tipos de Pesagem: Filtra por um ou mais tipos específicos de pesagem previamente cadastrados.
Exemplos: Entrada Produto, Saída Produto, Entrada Resíduo, Pesagem de Tara, etc.
- Pessoas: Permite filtrar pesagens associadas a uma pessoa específica, como produtores, motoristas ou fornecedores.
- Itens: Permite filtrar pelas pesagens de um item específico.
Exemplos: Soja RR, Milho, Trigo, Sorgo, entre outros.
- Botão Filtrar: Executa a pesquisa com os filtros selecionados.
- Botão Limpar: Limpa todos os campos preenchidos, permitindo iniciar uma nova busca do zero.
3.0 Relatório de Pesagens Realizadas
Ao realizar o filtro o usuário terá as seguintes informações retornadas:
[conteúdo visual omitido — ver página/tarefa original]
- Pesagem: Número da pesagem de acordo com o romaneio.
- Tipo: Tipo da movimentação (Entrada ou Saída).
- Data: Data da pesagem.
- Pessoa: Produtor, fornecedor ou cliente relacionado à pesagem.
- Item: Produto ou grão vinculado à pesagem.
- NFP: Informação se há Nota Fiscal do Produtor.
- NF-e gerada: Indica se foi gerada NF-e.
- Peso Bruto: Peso total da carga antes dos descontos.
- Peso Líquido: Peso total da carga após aplicação dos descontos.
Também é informado o quadro de classificações e de descontos:
Quadro de Classificações:
- Classificação: Tipo de classificação do produto na pesagem. Ex: soja, milho, trigo.
- Percentual: Percentual representado por essa classificação.
- Quantidade: Quantidade total vinculada a essa classificação
Quadro de Descontos:
- Classificação: Tipo de desconto aplicado (umidade, ardidos, etc.).
- Grau: Grau aplicado no desconto (nível de severidade ou categoria).
- Percentual: Percentual do desconto sobre o peso bruto.
- Quantidade: Peso descontado referente à classificação.
Ao final das pesagens encontrasse totalizadores, por Filial e Geral:
[conteúdo visual omitido — ver página/tarefa original]
- Peso Bruto: Representa o peso total recebido, antes de aplicar qualquer desconto de umidade, impureza ou outras classificações.
- Peso Líquido: É o peso final após a aplicação dos descontos de qualidade (umidade, impureza, etc.).
- Quantidade Classificada: Detalha quanto de cada tipo de produto (ex.: Soja RR, Soja RR2) foi classificado dentro daquele total de pesagem.
- Média % Desconto: Exibe a média percentual dos descontos aplicados sobre o total da pesagem, considerando fatores como:
- Umidade
- Impureza
- Quantidade Descontada: Mostra o total (em quilos) que foi descontado de cada fator de desconto, como:
- Umidade
- Impureza
4.0 Impressão dos Relatórios
Ao acessar os “3 pontinhos” ainda é possível exportar as informações do relatório em XSLX ou PDF.
[conteúdo visual omitido — ver página/tarefa original]
Download PDF:
Gera um arquivo no formato PDF contendo as informações da tela, relatório ou consulta atual.
Este formato é indicado para impressões, envio de relatórios fechados e apresentações formais, pois não permite alterações nos dados.
Download XLSX:
Gera um arquivo no formato Excel (.xlsx) contendo as informações da tela.
Ideal para quem deseja tratar, editar, analisar ou manipular os dados. Permite aplicar filtros, criar tabelas dinâmicas, realizar cálculos e outros ajustes diretamente no Excel.
PDF:
[conteúdo visual omitido — ver página/tarefa original]
XSLX: 
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
 2501
 06/02/2025
Autor: Igor José
2506
20/06/2025
Heloize Silveira
 
