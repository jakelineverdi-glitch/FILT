---
confluence_page_id: 4987944489
confluence_versao: 2
titulo: "Cereais » Ficha do Produtor"
status: ativa
sincronizado_em: 2026-08-05T13:28:44
---

# Cereais » Ficha do Produtor

Objetivo
O relatório Ficha do Produtor foi desenvolvido para empresas cerealistas acompanharem os depósitos de grãos realizados por cada produtor rural de forma analítica, nota a nota detalhar quanto de saldo ele tinha.
Acesso
Relatórios » Cereais » Ficha do Produtor
Índice
- 1.0 Pré-Requisitos
- 2.0 Funcionalidade dos campos e botões
- 3.0 Relatório por apontamento
- 3.1 Apontamento de safra
- 3.2 Apontamento de patrimônio 
- 3.3 Vendas de produção
- 3.4 Totalizador geral
- 4.0 Rateio de valores
- 5.0 Versão do sistema documentado
1.0 Pré-requisitos
Para garantir a emissão correta do relatório, é fundamental existirem dados lançados nas rotinas abaixo:
- ‘Nota Fiscal’: Notas emitidas com naturezar que tem tipos de natureza que movimentam saldo do produtor, como A FIXAR, FIXAÇÃO, ENTRADA EM DEPÓSITO e DEV SIMBÓLICA;
ou
- ‘Implantação de saldo de produtor’: Caso tenha implantação de saldo de produtor, também listará no relatório como entrada;
2.0 Funcionalidade dos campos e botões
Ao acessar a rotina, será apresentado o filtro, onde haverá campos para seleção que serão utilizados para gerar corretamente o relatório:
- Estabelecimentos: campo para selecionar quais estabelecimento deseja filtrar os dados. Campo obrigatório;
- Locais de estoque: campo para selecionar os locais de estoque dos estabelecimentos selecionados, que deseja filtrar as movimentações de saldo de produtor;
- Produtores rurais: campo para filtrar as pessoas do sistema que tiveram movimentação de saldo de produtor;
- Complementos: campo para selecionar os complementos das pessoas selecionadas, filtrando por endereço dos produtores;
- Itens: campo para filtrar os itens cereais que tiveram movimentações de saldo do produtor;
- Tipo de saldo de produtor: Campo para filtrar pelo tipo de saldo movimentado como saldo do produtor (em depósito ou a fixar), ou todos;
- Naturezas de operação: campo para selecionar naturezas das notas que movimentaram saldo de produtor, filtrando por elas;
- Listar implantação de saldo: campo para definir se deve considerar implantações de saldo ou não;
- Data inicial/final: campo para definir o período das movimentações de saldo de produtor;
- Gerar relatório por: campo obrigatório que define as camadas de visualização do relatório, na ordem fixa: Estabelecimento » Local de estoque » Produtor rural » Complemento » Item » Tipo de saldo.
Nem todos precisam ser marcados, ao menos um deve ser. Dependendo de quais estiverem marcados, o sistema irá agrupar as informações pelo o que foi marcado;
[conteúdo visual omitido — ver página/tarefa original]
3.0 Relatório em tela
Ao clicar em Filtrar no relatório, havendo dados, o sistema irá apresentar em tela os dados do relatório. Se for mais de um checkbox marcado no campo Gerar relatório por, o sistema irá criar divisões agrupando pelo o que foi marcado, sendo possível clicar na flecha para navegar entre as divisões agrupadas:
[conteúdo visual omitido — ver página/tarefa original]
Será sempre apresentada o nome do agrupamento, como Produtor Rural no exemplo, separando pelos produtores que tem movimentações filtradas, o somatório do total de entradas, saídas e o saldo final do período filtrado. Conforme for clicando nas flechas, será criado e apresentado um caminho na parte superior do relatório, sendo possível voltar para camadas anteriores se desejar. Se for marcado só um checkbox no campo gerar relatório por, ou for a última camada selecionada, trará uma tabela com os dados:
[conteúdo visual omitido — ver página/tarefa original]
Neste exemplo a última camada foi ITEM, então é criado uma divisão para cada item, neste exemplo só tinha o item 14 - SOJA. Na tabela terão as movimentações, informando o número da pesagem de origem da nota que movimento o saldo do produtor (se houver), o número-série da nota fiscal, a data da movimentação do saldo, a descrição da natureza de operação, a quantidade de entrada que movimentou do saldo do produtor ou a de saída, e o saldo após esta operação. No final da tabela terá o totalizador de entradas, saídas e o saldo final do relatório.
4.0 Relatório em PDF e Excel
Após gerar o relatório em tela, caso queira ter uma visualização geral dos dados, pode clicar no botão com ícone de menu no canto superior direito da tela, e selecionar para baixar o PDF ou o Excel:
[conteúdo visual omitido — ver página/tarefa original]
Exemplo de PDF gerado:
[conteúdo visual omitido — ver página/tarefa original]
Da mesma forma que ocorre na tela, os dados são agrupados de forma dinâmica, porém no PDF são apresentados todos os dados de todos os grupos de uma única vez. No PDF também tem um totalizador por estabelecimento, e geral de todas as filiais, das entradas, saídas e saldo final.
Exemplo de Excel gerado:
[conteúdo visual omitido — ver página/tarefa original]
Neste formato, terá todas as informações de forma “crua”, podendo agrupar, filtrar e somar da forma que preferir, com todas as informações que o sistema usou para gerar o relatório.
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2412
13/12/2024
Autor: Tiago Cenci
 
