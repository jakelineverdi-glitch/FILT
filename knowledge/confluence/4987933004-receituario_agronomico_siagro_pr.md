---
confluence_page_id: 4987933004
confluence_versao: 2
titulo: "Receituário Agronômico » SIAGRO (PR)"
status: ativa
sincronizado_em: 2026-08-05T13:27:37
---

# Receituário Agronômico » SIAGRO (PR)

Objetivo
O Sistema de Monitoramento do Comércio e Uso de Agrotóxicos do Estado do Paraná (SIAGRO), é uma ferramenta informatizada onde profissionais que emitem receituários agronômicos e empresas que comercializam agrotóxicos, cumprem os deveres de encaminhar informações sobre o comércio e uso, conforme exigência da legislação paranaense (Fonte: ADAPAR - SIAGRO).
Conforme o Decreto Estadual nº 6.107 de 19 de janeiro de 2010, publicado no Diário Oficial nº 8143 de 19/01/2010 e Portarias publicadas pela ADAPAR (órgão responsável pela fiscalização), o envio das informações para o SIAGRO é semanal, portanto atrasos no envio poderão ser passíveis de processo administrativo e multa (Fonte: ADAPAR - SIAGRO).
Com o objetivo de atender à legislação vigente e aos clientes que comercializam defensivos agrícolas no estado do Paraná, o Filt oferece uma rotina específica para gerar os arquivos de vendas e receituários destinados ao envio ao SIAGRO.
O arquivo de receituários contém todas as informações relacionadas aos receituários agronômicos emitidos. Já o arquivo de vendas reúne os dados referentes às notas fiscais emitidas na comercialização de defensivos agrícolas.
Índice
1.0 Obrigações
Inicialmente, é necessário possuir o cadastro no “Governo Digital” implementado pelo Governo do Paraná, para ser possível possuir acesso ao SIAGRO. Existem diferentes perfis de acesso para usuários do SIAGRO, sendo que os níveis de acesso são diferenciados, sendo eles: Administrador, Fiscal ADAPAR, Fiscal CREA-PR, Profissional, Comerciante, e Tecnologia de Informação (TI).  
Aos comerciantes, existem as seguintes obrigações:
- Enviar informações de vendas em no máximo uma semana após a data da venda;
- Comunicar a ADAPAR, através da Unidade Local de Sanidade Agropecuária (ULSA) quando não ocorrerem vendas num período máximo de 7 dias;
- Manter atualizados os dados da empresa, do Responsável Técnico (RT) e usuários cadastrados junto ao SIAGRO;
- Cumprir e acompanhar as informações na página inicial do SIAGRO;
- Manter atualizado o cadastro de funcionários com senha.
2.0 Restrições 
O SIAGRO possui algumas restrições em relação ao envio dos dados via “upload” visando a performance do sistema e tendo por finalidade minimizar problemas operacionais. Abaixo são listadas as restrições:
- Tamanho do arquivo e horários para upload:
Arquivos que possuam até 1000 (mil) registros (linhas no arquivo .csv) poderão ser enviados em qualquer horário. Porém, arquivos acima deste limite, somente são recebidos entre às 19h e às 23h, sendo que mesmo dentro deste período o arquivo não poderá ultrapassar 10 MB.
- Número de usuários vinculados a uma empresa:
Visando preservar informações e aumentar a segurança do sistema, um usuário somente poderá estar vinculado a apenas uma empresa, o que, na prática, representa que apenas o funcionário autorizado pela empresa terá acesso às informações daquele CNPJ.
- Prazos para envio de dados:
O Decreto Estadual n.º 6.107 de 19/01/2010 estabelece na alínea 12 que as informações deverão ser encaminhadas até o primeiro dia útil de cada semana. Prevendo que podem ocorrer situações de ordem técnica que impeçam o envio, o sistema ficará aberto para recebimento do arquivo por até quinze dias, contados a partir da data da nota fiscal mais antiga que componha o arquivo. No entanto, deve-se salientar a extrapolação do prazo não deve ser tomada como rotina, e sim apenas em casos excepcionais, que serão objeto de investigação fiscal. Assim, deve ficar claro que o desrespeito ao prazo estipulado pelo Decreto 6.107/10, poderá ser punido com multa. 
3.0 Configurações gerais
Para gerar corretamente o arquivo a ser enviado ao SIAGRO, é necessário realizar inicialmente algumas configurações. 
3.1 Cadastro do Item
Visando atender da as exigências PORTARIA CONJUNTA IAT/ADAPAR Nº 02/2023, DE 31 DE JULHO DE 2023, que estabelece a inclusão de informações sobre a tipologia da embalagem de agrotóxico quando do registro de declaração de venda no Sistema de Controle do Comércio e Uso de Agrotóxicos no Estado do Paraná - SIAGRO, devem ser realizadas as seguintes configurações no cadastro de itens do tipo “Defensivo”:
ERP » Cadastros » Itens » Item
- Preencher os campos “Tipo de material” e “Característica”.
- Caso o item seja cadastrado em unidade de medida do tipo embalagem (ex.: balde, galão, pacote, etc.) necessário preencher o campo “Embalagem para conversão do receituário agronômico”, visando o correto preenchimento no receituário agronômico e no arquivo de vendas;
- Caso o item seja cadastro em unidade de medida final (ex.: litro, kg, grama, etc.) necessário preencher o campo “Multiplicador”, visando o correto preenchimento no receituário agronômico e no arquivo de vendas;
- Preencher o campo “Tipo lote” coma opção “Geral”.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.2 Receituário Agronômico
O SIAGRO estabelece que a emissão de receituário agronômico no Paraná poderá ser feita com até cinco produtos defensivos agrícolas, desde que para a mesma propriedade e cultura. Dessa forma, é necessário realizar a seguinte configuração:
ERP » Configurações » Receituário Agronômico
- Preencher o campo “Quantidade de agrotóxico por receituário” com o número “5”.
- Selecionar o checkbox do campo “Receituário por cultura?”, indicando que o receituário será segregado por cultura igual.
- Os demais campos poderão ser preenchidos conforme critério de cada comerciante.
[conteúdo visual omitido — ver página/tarefa original]
3.3 Cadastro da Pessoa
Conforme a Portaria nº 188 de 24 de junho de 2019, tornou-se obrigatório a inclusão da coordenada geográfica referente à localização da propriedade em receituário agronômico. O ponto geográfico não é necessariamente o local da aplicação. Dessa forma, para que o arquivo seja enviado sem erros, é necessário informar no cadastro da pessoa, quando atribuição igual a “Consulente”, as coordenadas geográficas da propriedade, no formato geodésico decimal.
ERP » Cadastros » Pessoa » Pessoas
- No complemento, informar os campos “Latitude” e “Longitude”.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Arquivo receita.csv
O nome do arquivo para upload de receitas deve ser OBRIGATORIAMENTE receita.csv. Podem, no entanto, haver outros caracteres entre “receita” e “.csv”.
Este arquivo é o primeiro a ser enviado, pois inicialmente são contabilizadas as receitas, para posteriormente vincular as vendas referentes a cada receita agronômica emitida. 
4.1 Layout do arquivo
O arquivo é composto por duas linhas, sendo uma que se inicia em R ou r e outra que se inicia em P ou p. A linha R fornece os dados obrigatórios da receita agronômica, separadas por ponto e vírgula ( ; ). A linha P fornece os dados relativos ao produto, separadas por ponto e vírgula ( ; ).
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
a) Abaixo exemplo de registro de receituário completo com as duas linhas:
```
R;123;00837154980;1111;Marcelo José da Silva;00751758980;Fazenda Alvorada;100;BR-116; 4106902;;2528419;4917258;50;60;Diagnostico;24/11/2009;Modalidade_Epoca_Aplicação;Intervalo_seguranca ;Precauções_Uso;Orientações;EPI;Outras;2;;;M;T;
P;123;00731754980;101;100;10;1;
```
b) Caso uma receita possua dois produtos, deverão ser repetidos os campos referentes a localização e alterando-se os dados sobre o produto que forem necessários. A numeração será separada utilizando-se #A e #B:
```
R;12345#A;02386753131;;Marcelo José da Silva;43477709306;Fazenda Alvorada;100;BR-16;4106902;;2528419;4917258;531;1720;Presença de praga tal;23/05/2014;Modalidade_Época-deAplicação;Intervalo de segurança;Precauções de uso;orientações;EPI;outras;2;;;M;T;
P;12345#A;02386753131;1830;100;10;3;
R;12345#B;02386753131;;Marcelo José da Silva;43477709306;Fazenda Alvorada;100;BR-16;4106902;;2528419;4917258;531;1720;Presença de praga tal;23/05/2014;Modalidade_Época-deAplicação;Intervalo de segurança;Precauções de uso;orientações;EPI;outras;1;;;M;T;
P;12345#B;02386753131;1940;100;10;1;
```
Observação: O sistema SIAGRO está preparado para aceitas apenas numerações de receitas que sejam compostas exclusivamente por algarismos numéricos. A exceção será para o uso dos caracteres #A até #E ao seu final quando se tratar de dois produtos com a mesma receita.
4.2 Upload do arquivo
Para enviar o arquivo de receitas, é necessário acessar o Sistema SIAGRO, na opção “Upload” e “Receituário”. Deve ser escolhido o arquivo baixado. Ao clicar em “Enviar” o arquivo será enviado diretamente ao SIAGRO. Ao clicar em “Validar Arquivo sem Enviar”, o arquivo apenas será validado, mas não será enviado. Esse botão é apenas utilizado para verificar se o arquivo contém erros. Após enviado o arquivo, o SIAGRO retornará a quantidade de receitas recebidas e caso apresente erros, informará a linha a ser ajustada. 
[conteúdo visual omitido — ver página/tarefa original]
4.3 Assinatura digital
Quando o receituário agronômico for assinado digitalmente, os campos 24, 25 e 26 possuirão uma distinção. Nesses casos, os campos 24 e 25 serão preenchidos conforme o link do repositório e HASH apresentados no receituário emitido e o campo 26 assumirá a letra ‘D' indicando que a assinatura do mesmo é digital. Caso o receituário seja emitido com assinatura manual, então os campos 24 e 25 ficarão em branco e o campo 26 assumirá a letra 'M’ indicando a assinatura manual. 
[conteúdo visual omitido — ver página/tarefa original]
5.0 Arquivo venda.csv 
O nome do arquivo para upload das vendas deve ser OBRIGATORIAMENTE venda.csv. Podem, no entanto, haver outros caracteres entre “venda” e “.csv”.
5.1 Layout do arquivo
O arquivo será composto por apenas uma linha. A numeração do receituário deverá ser informada por todos os caracteres que o componham (ex.: 5425#A, 5425#B, …). 
[conteúdo visual omitido — ver página/tarefa original]
Observações: quando uma nota fiscal possuir mais de uma receita, repetir os dados do registro da venda alterando somente o número da receita e o volume vendido efetivamente.
a) Exemplo de registro de veda com embalagem:
```
V;123#A;00731754980;1001;AA;PR;04/07/2011;06280186000166;20;1;1;1;20;4;01/2024;
V;123#A;00731754980;1001;AA;PR;04/07/2011;06280186000166;30;2;2;3;10;3;02/2024;
V;124#A;00731754980;1002;AA;PR;04/07/2011;06280186000166;50;1;2;5;15;2;03/2024;
```
5.2 Upload do arquivo
Para enviar o arquivo de receitas, é necessário acessar o Sistema SIAGRO, na opção “Upload” e “Venda de Agrotóxico”. Deve ser escolhido o arquivo baixado. Ao clicar em “Enviar” o arquivo será enviado diretamente ao SIAGRO. Ao clicar em “Validar Arquivo sem Enviar”, o arquivo apenas será validado, mas não será enviado. Esse botão é apenas utilizado para verificar se o arquivo contém erros. 
[conteúdo visual omitido — ver página/tarefa original]
6.0 Geração do arquivo SIAGRO
Para realizar a geração dos arquivos “receitas.csv” e “venda.csv” é necessário acessar a seguinte rotina no sistema:
ERP » Processos » Receituário Agronômico » SIAGRO (PR)
A primeira etapa será preencher as informações no filtro, que abrirá automaticamente. 
- Empresa: Refere-se ao nome ou identificação da empresa responsável pela geração do arquivo. Não é obrigatório selecionar esse campo para filtrar as informações;
- Estabelecimento: Indica o local específico ou unidade de produção associada ao receituário agronômico. É obrigatório selecionar dados nesse campo para filtrar as informações;
- Data Inicial: É a data de início do período para o qual o arquivo do receituário agronômico está sendo gerado. É obrigatório informar a data inicial para filtrar as informações;
- Data Final: É a data de término do período para o qual o arquivo do receituário agronômico está sendo gerado. É obrigatório informar a data final para filtrar as informações;
- Responsável Técnico: Indica o profissional técnico, geralmente um engenheiro agrônomo ou técnico agrícola, responsável pela elaboração e supervisão do receituário agronômico. Esse profissional é especializado em conhecimentos sobre manejo de culturas, uso de defensivos agrícolas, fertilizantes e outras práticas relacionadas à produção agrícola. Não é obrigatório selecionar esse campo para filtrar as informações;
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar em “Filtrar” os dados serão apresentados em tela para posteriormente realizar o download. Para realizar o download dos arquivos receitas.csv e venda.csv é necessário clicar no botão “Download Arquivos”.
[conteúdo visual omitido — ver página/tarefa original]
7.0 Erros apresentados durante o upload
Os seguintes erros podem ser apresentados no momento do upload.
7.1 CPF ou CNPJ não cadastrados
Significa que o estabelecimento comerciante e/ou o profissional não estão cadastrados no SIAGRO. Para solucionar este problema, deve-se:
a) Para registro de estabelecimento comerciante: entrar em contato com a unidade local da ADAPAR que atenda seu município. Dúvidas podem ser dirimidas pelo e-mail gat.consulta@adapar.pr.gov.br;
b) Profissionais: Para solicitar cadastro entrar em contato pelo e-mail siagro@adapar.pr.gov.br.
7.2 CPF ou CNPJ do usuário do agrotóxico não encontrado no arquivo
Significa que o número do CPF ou CNPJ estão errados ou inexistem. Geralmente esse erro está associado a falta de dígitos nos referidos números. A formatação dos arquivos receita.csv ou venda.csv deverão seguir rigorosamente o layour padronizado. Entrar em contato com o suporte do programa que gera os arquivos.
7.3 Vendas já cadastradas ou receituários já cadastrados
Significa que estes arquivos já foram lançados no SIAGRO. Quando existirem no arquivo a ser enviado, informações que já estão em sistema, misturadas com informações não enviadas, o SIAGRO recusará todo o arquivo, sendo necessário excluir as linhas de informação já existente no sistema.
Para separar arquivos “enviados” dos “não enviados”, proceder da seguinte forma:
a) Fazer upload do arquivo;
b) Caso o sistema relate “Erro ao processar arquivo”, será indicada a linha do arquivo, a “Descrição do erro” e na terceira coluna o “Valor encontrado no arquivo”;
No exemplo a seguir, onde existem “Receituário já cadastrado” o valor que se refere são o número da receita e o CPF do profissional emissor.
[conteúdo visual omitido — ver página/tarefa original]
Para que se possa enviar o arquivo, deve-se excluir aquelas informações que já existem no sistema:
a) Abrir o arquivo com o bloco de notas (ou outro visualizador de texto puro);
[conteúdo visual omitido — ver página/tarefa original]
b) Deverão ser comparadas as linhas indicadas no SIAGRO com aquelas do arquivo aberto, excluindo-se as já existentes, sempre de baixo para cima, para manter a numeração das linhas (no caso do arquivo receita.csv deverão ser excluídas as linhas “P” e “R” que compõem a receita);
[conteúdo visual omitido — ver página/tarefa original]
c) Apagar os espaços que ficaram pela exclusão e clicar em “Salvar” no bloco de notas para que as alterações tenham efeito. Após esse procedimento efetuar o upload novamente. Caso não reste nenhum erro o arquivo é aceito pelo sistema.
[conteúdo visual omitido — ver página/tarefa original]
Para separar as vendas “enviadas” das “não enviadas”, proceda da seguinte forma:
a) Fazer upload do arquivo de vendas normalmente no SIAGRO e verificar a lista das linhas que constam como “venda já cadastrada”;
[conteúdo visual omitido — ver página/tarefa original]
b) O sistema relatará as vendas já cadastradas, mostrando o CNPJ, número da nota fiscal, série e estado;
c) Abrir o arquivo de vendas com o bloco de notas;
d) Apagar as linhas indicadas pelos erros indicados, comparando o arquivo a ser enviada com as informações de erros mostrada pelo SIAGRO;
[conteúdo visual omitido — ver página/tarefa original]
e) Apagar os espaços que restaram ao se excluir as linhas já enviadas e clicar em “Salvar” para que as alterações tenham efeito;
f) Após este procedimento efetuar o upload novamente. Caso não reste nenhum erro, o arquivo é aceito pelo sistema e retorna a mensagem de quantos arquivos foram enviados.
[conteúdo visual omitido — ver página/tarefa original]
7.4 Intervalo dos dados maior do que 15 dias
Não é essencialmente um erro, e sim uma trava do sistema caso a empresa não atenda o prazo de envio. Neste caso, entrar em contato com a Unidade da ADAPAR que atende a região e informar que possui arquivo em atraso, juntamente com sua justificativa.
7.5 Relação cultura/alvo/agrotóxico inexistente
Esse erro aparece somente no envio de receitas e demonstra que os dados constantes no arquivo estão divergentes com as informações do cadastro de agrotóxicos, ou seja, o alvo ou a cultura ou o agrotóxicos estão incorretos. O suporte para esse tipo de erro deverá ser buscado junto a empresa que presta suporte ao programa de receitas contratado pela empresa.
7.6 O nome do arquivo deve ser “venda.csv”
O nome do arquivo para upload de vendas deve ser OBRIGATORIAMENTE venda.csv. Podem, no entanto, haver outros caracteres entre “venda” e “.csv”.
7.7 O nome do arquivo deve ser “receita.csv”
O nome do arquivo para upload de receitas deve ser OBRIGATORIAMENTE receita.csv. Podem, no entanto, haver outros caracteres entre “receita” e “.csv”.
7.8 A linha deve conter 9 campos
Esse erro aparece somente no envio de vendas, e demonstra que a formatação do arquivo venda.csv está diferente do layout exigido pelo SIAGRO. Entre em contato com o desenvolvedor do software que gera o arquivo venda.csv.
7.9 A linha deve conter 27 campos
Esse erro aparece somente no envio de receitas, demonstra que a formatação do arquivo receita.csv está diferente do layout exigido pelo SIAGRO. Entre em contato com o desenvolvedor do software que gera o arquivo receita.csv.
7.10 Volume superior a 5000 Kg/L
Foi necessário limitar em 5000 a quantidade relatada de agrotóxicos em virtude que muitos profissionais ou programas não estavam realizando a conversão das unidades no momento de efetuar os envios ao SIAGRO (ex.: 5000 gramas devem ser informadas como 5 Kg).
Caso a receita realmente tenha uma quantidade superior a 5000 Kg ou L, a mesma deverá ser escaneada e encaminhada para o fiscal da ADAPAR que atende a região a fim de ser lançada no sistema. Opcionalmente, pode-se efetuar 2 (duas) ou mais receitas com valores inferiores a 5000 Kg ou L.
8.0 Pesquisa e exclusão de dados do SIAGRO
8.1 Receituário
Uma vez que o receituário agronômico esteja cadastrado no SIAGRO não será permitida sua exclusão, pois parte-se do princípio que existem documentos físicos no campo (produtor) e comerciante, além de que o trabalho técnico já foi executado pelo profissional (diagnóstico).
Desta forma, solicita-se total atenção ao profissional ao enviar seu receituário. Se ainda assim, for configurado algum erro, a receita não deve ser entregue ao agricultor, devendo ser emitida nova receita sem erro, ficando as receitas erradas “em aberto”, ou seja, sem vendas vinculadas a ela. Casos omissos poderão ser objeto de verificação e modificações, pela coordenação do sistema.
8.2 Vendas
Para a exclusão de vendas lançadas no SIAGRO, deverá ser feita uma solicitação junto ao fiscal que atende o comerciante, justificando o motivo para a exclusão. O fiscal deverá solicitar documentação que comprove a necessidade desta exclusão, anexando cópias destes documentos ao processo administrativo, acompanhado do parecer fiscal.
9.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2306
07/06/2023
Autor: Ana Lucia
2408
15/08/2024
Autor: Marina Cristina Pissáia
2501
22/01/2025
Autor: Marina Cristina Pissáia
