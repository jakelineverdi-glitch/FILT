---
confluence_page_id: 4987933454
confluence_versao: 2
titulo: "Receituário Agronômico » SISDEV (MT)"
status: ativa
sincronizado_em: 2026-08-05T13:27:38
---

# Receituário Agronômico » SISDEV (MT)

Objetivo
O Sistema de Defesa Vegetal (SISDEV) é uma plataforma desenvolvida pelo Instituto de Defesa Agropecuária do Estado de Mato Grosso (INDEA-MT) com o objetivo de monitorar e controlar as atividades relacionadas à comercialização e uso de sementes, mudas, agrotóxicos e afins no estado. Implementado conforme a Instrução Normativa INDEA nº 06/2018, o SISDEV visa assegurar a conformidade com a legislação vigente e promover práticas seguras e sustentáveis.
O sistema é utilizado por produtores rurais, comerciantes e prestadores de serviço que atuam no setor agrícola de Mato Grosso. Através do SISDEV, esses usuários podem realizar o cadastro de suas atividades, registrar movimentações de produtos e atender às exigências legais estabelecidas pelo INDEA-MT.
O uso adequado do SISDEV contribui para a transparência e eficiência na gestão das atividades agrícolas em Mato Grosso, promovendo a sustentabilidade e a responsabilidade ambiental no setor. 
Acesso
Processos » Receituário Agronômico » SISDEV (MT)
Índice
1.0 Pré-requisitos
Para gerar o arquivo SISDEV (MT) corretamente, é necessário realizar alguns cadastros e configurações prévias, garantindo que o envio seja realizado sem erros. 
1.1 Configurações
Inicialmente é necessário possuir a integração com o SISDEV (MT) devidamente configurada na filial, para isso é necessário acessar a rotina Configurações » Receituário Agronômico e incluir a integração com o SISDEV (MT) no campo ‘Integrações utilizadas’ na seção ‘Integrações estaduais’. 
Após selecionar a integração com o SISDEV (MT) serão evidenciados novos campos para preenchimento:
- ‘Ambiente’: campo para ser selecionado o ambiente ao qual a empresa irá utilizar para enviar os dados ao SISDEV, ou seja, em homologação ou produção. O envio em produção deverá ser utilizado pelas empresas quando todo o sistema estiver configurado e as notas fiscais emitidas também estiverem sendo emitidas em produção, dessa forma, atende-se a legislação estadual. Campo obrigatório; 
- ‘Usuário’: campo para a empresa informar o usuário cadastrado no INDEA para realizar a exportação dos arquivos ao SISDEV. Campo obrigatório;
- ‘Senha’: campo para a empresa informar a senha, conforme o ambiente selecionado, cadastrada no INDEA para realizar a exportação dos arquivos ao SISDEV. Caso seja cadastrada a senha de homologação para o ambiente de produção e vice-versa, não ocorrerá corretamente a comunicação com o órgão e não será possível transmitir os arquivos. Campo obrigatório;
- ‘HASH’: campo para ser informado o HASH que será utilizado para realizar a exportação dos dados, deverá ser informado conforme o ambiente selecionado (homologação ou produção). Campo obrigatório; 
- ‘Testar’: botão utilizado para testar que o usuário, senha e HASH cadastrados estão corretos, conforme o ambiente escolhido. Caso as informações estão corretas, será apresentada uma mensagem no canto superior direito indicando que os dados informados são válidos, caso contrário, seja apresentada uma mensagens indicando que o usuário/senha informados não estão corretos;
- ‘Naturezas para integrar como Saída de Defensivos’: campo para selecionar quais naturezas de operação serão enviadas como ‘SAÍDA DE DEFENSIVOS’ na exportação dos dados ao SISDEV. Caso uma natureza seja selecionada nesse campo, ela não deverá ser selecionada novamente nos campos ‘Naturezas para integrar como Entrada de Defensivos’ ou ‘Naturezas para integrar como Devolução de Saída de Defensivos’. Campo obrigatório; 
- ‘Naturezas para integrar como Entrada de Defensivos’: campo para selecionar quais naturezas de operação serão enviadas como ‘ENTRADA DE DEFENSIVOS’ na exportação dos dados ao SISDEV. Caso uma natureza seja selecionada nesse campo, ela não deverá ser selecionada novamente nos campos ‘Naturezas para integrar como Saída de Defensivos’ ou ‘Naturezas para integrar como Devolução de Saída de Defensivos’. Campo obrigatório; 
- ‘Naturezas para integrar como Devolução de Saída de Defensivos’: campo para selecionar quais naturezas de operação serão enviadas como ‘DEVOLUÇÃO DE SAÍDA DE DEFENSIVOS’ na exportação dos dados ao SISDEV. Caso uma natureza seja selecionada nesse campo, ela não deverá ser selecionada novamente nos campos ‘Naturezas para integrar como Saída de Defensivos’ ou ‘Naturezas para integrar como Entrada de Defensivos’. Campo obrigatório; 
[conteúdo visual omitido — ver página/tarefa original]
1.2 Cadastros
Posteriormente, será necessário ajustar os cadastros para garantir que o arquivo contenha todas as informações obrigatórias para exportação das notas fiscais e dos receituários agronômicos. 
- Cadastros » Pessoas » Pessoa: para os consulentes, será necessário informar os campos ‘Código da Propriedade no SISDEV’ e ‘Unid. Receb. Embalagens SISDEV’. O campo ‘Código da Propriedade no SISDEV’ está vinculado ao CPF da pessoa que está sendo cadastrada, dessa forma, é necessário que a pessoa possua cadastro juntamente ao INDEA da sua(s) propriedade(s). O campo ‘Unid. Receb. Embalagens SISDEV’ irá listar todas as empresas cadastradas no sistema, entretanto, é necessário que a empresa selecionada esteja devidamente cadastrada junto ao INDEA como uma empresa que faz o recebimento dessas embalagens. Esses campos somente serão evidenciados se a integração com o SISDEV (MT) estiver previamente cadastrada na rotina Configurações » Receituário Agronômico; 
[conteúdo visual omitido — ver página/tarefa original]
- Cadastros » Itens » Item: é necessário informar o ‘Código do produto’ na aba ‘SISDEV (MT)' da seção ‘Defensivo’ quando cadastrado um item que seja defensivo agrícola. Para ser apresentado o campo, é necessário selecionar um código do MA no campo ‘Registro MA’, caso o produto não tenha liberação no estado do Mato Grosso, será apresentada uma mensagem indicando que o produto não existe na base do SISDEV. Esse campo somente será evidenciado se a integração com o SISDEV (MT) estiver previamente cadastrada na rotina Configurações » Receituário Agronômico; 
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Diagnóstico: deverá ser informado o código do diagnóstico no SISDEV na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SISDEV para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Cultura: deverá ser informado o código da cultura no SISDEV na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SISDEV para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Tipo de Aplicação: deverá ser informado o código da aplicação no SISDEV na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SISDEV para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Unidade para Dose: deverá ser informado o código da unidade para dose no SISDEV na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SISDEV para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Receituário Padrão: deverá ser informado o código da unidade de medida do receituário padrão no SISDEV na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SISDEV para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
É importante que os itens comercializados sempre tenham controle de lote, uma vez que o envio do número do lote para o SISDEV é obrigatório, dessa forma na rotina Cadastros » Itens » Item no campo ‘Tipo lote’ os defensivos devem estar com a opção ‘Geral’ marcada. 
[conteúdo visual omitido — ver página/tarefa original]
2.0 Exportação dos dados
Após possuir a configuração e os cadastros todos ajustados, será possível exportar os dados referente as notas fiscais e receituários agronômicos para envio ao SISDEV (MT). Para isso, é necessário acessar a rotina Processos » Receituário Agronômico » SISDEV (MT). Será apresentado inicialmente um filtro, para que sejam informados os dados que serão buscados para envio. No filtro serão exibidos os seguintes campos: 
- ‘Estabelecimentos’: será possível filtrar um ou mais empresas cadastradas para realizar o envio dos arquivos. Por padrão, o filtro será preenchido com o estabelecimento logado. Campo obrigatório;
- ‘Status do envio’: nesse campo é possível selecionar todos, alguns ou apenas um status de envio para ser evidenciado. O status de envio é baseado no envio ou não daquela nota fiscal. Os status para filtro são:
- ‘Todos’: são filtrados todos os status de envio dos arquivos;
- ‘Não Enviada’: filtra apenas as notas que estão com status igual a ‘Não Enviada’, ou seja, notas que não foram enviadas nenhuma vez ao SISDEV;
- ‘Enviada’: filtra apenas as notas fiscais que estão com status igual a ‘Enviada', ou seja, notas que foram enviadas com sucesso ao SISDEV e já possuem seu código de identificação no órgão fiscalizador;
- ‘Cancelada’: filtra apenas notas fiscais que estão com status igual a ‘Cancelada’, ou seja, notas fiscais que tiveram seu envio cancelado junto ao SISDEV. Esse status apenas indica o status do envio da nota para o órgão fiscalizador, não tendo relação com o status da nota fiscal em questão; 
- ‘Rejeitada’: filtra apenas notas fiscais que estão com status igual a ‘Rejeitada’, ou seja, notas fiscais que tiveram problemas ao serem exportas ao SISDEV e retornaram erros. Esse status apenas indica o status do envio da nota para o órgão fiscalizador, não tendo relação com o status da nota fiscal em questão; 
- ‘Data inicial’: campo para filtrar a data inicial das notas fiscais que serão retornadas em tela e enviadas ao SISDEV;
- ‘Data final’: campo para filtrar a data final das notas fiscais que serão retornadas em tela e enviadas ao SISDEV; 
- ‘Operações de envio’: campo para selecionar se serão enviado uma ou todas as operações de envio. As operações de envio apresentadas são:
- ‘Devolução de saída de defensivos’: filtra apenas as notas com natureza de operação igual as informadas no campo ‘Naturezas para integrar como Devolução de Saída de Defensivo’ na rotina Configurações » Receituário Agronômico; 
- ‘Entrada de defensivos’: filtra apenas as notas com natureza de operação igual as informadas no campo ‘Naturezas para integrar como Entrada de Defensivo’ na rotina Configurações » Receituário Agronômico; 
- ‘Saída de defensivos’: filtra apenas as notas com natureza de operação igual as informadas no campo ‘Naturezas para integrar como Saída de Defensivo’ na rotina Configurações » Receituário Agronômico; 
[conteúdo visual omitido — ver página/tarefa original]
Após preencher todos os campos e filtrar as informações, será listado todas as notas que correspondem a esses dados. 
2.1 Dados listados
Na tela que apresenta as notas fiscais, será possível visualizar as seguintes informações:
- ‘Estabelecimento’: trará o código e o nome do estabelecimento conforme o que foi filtrado;
- ‘Número/Série’: trará o número e série da nota fiscal listada;
- ‘Tipo de envio’: trará qual envio é correspondente a nota listada, ou seja, se é ‘ENTRADA DE DEFENSIVOS’, ‘SAÍDA DE DEFENSIVOS’ ou ‘DEV. SAÍDA DE DEFENSIVOS’;
- ‘Emissão’: trará a data de emissão da nota fiscal listada; 
- ‘Pessoa’: trará a pessoa fornecedora (quando entrada) ou destinatária (quando saída) vinculada a nota fiscal; 
- ‘Status NF’: trará o status da nota fiscal conforme o apresentado na rotina Processos » Movimentações Fiscais » Nota Fiscal;
- ‘Ações’: nessa coluna será possível realizar três ações;
- ‘Avisos’: nesse ícone será evidenciado os avisos referente a nota fiscal, caso a mesma possua informações faltantes que irão ocasionar o erro de envio da nota fiscal, são validações realizadas previamente a exportação ao SISDEV;
- ‘Copiar JSON’: ao clicar sobre esse ícone será possível copiar o JSON que foi gerado para a nota fiscal;
- ‘Baixar JSON’: ao clicar sobre esse ícone será possível baixar o arquivo JSON que foi gerado para a nota fiscal; 
- ‘Retorno do SISDEV’: nessa coluna serão evidenciados os retornos do SISDEV, ou seja, caso o retorno apresente sucesso então nessa coluna será evidenciado o código verificador daquela nota fiscal no banco de dados do INDEA, caso retorne algum erro, será apresentada a mensagem retornada pelo SISDEV para realizar os ajustes necessários; 
[conteúdo visual omitido — ver página/tarefa original]
2.2 Validações prévias
Para garantir que os dados da empresa, pessoa e item estejam corretos, são feitas algumas validações prévias para que seja possível realizar os ajustes necessários antes de exportar o arquivo ao SISDEV. As validações são: 
- Estabelecimento sem integração configurada: caso o estabelecimento filtrado não possua a integração com o SISDEV (MT) cadastrada na rotina Configurações » Receituário Agronômico será apresentado um aviso indicando a necessidade de realizar a mesma; 
- Item sem código vinculado: caso item utilizado na nota fiscal não possua o código do produto cadastrado na rotina Cadastros » Itens » Item, então será apresentado um aviso indicando a necessidade de informar esse código; 
- Endereço do consulente sem o código da unidade recebedora de embalagens: caso a pessoa consulente da nota fiscal não possua o campo ‘Unid. Receb. Embalagens SISDEV’ preenchida no endereço utilizado na nota fiscal, será apresentado um aviso indicando a necessidade de informar esse código; 
- Endereço do consulente sem o código da propriedade: caso a pessoa consulente da nota fiscal não possua o campo ‘Código da Propriedade no SISDEV’ preenchida no endereço utilizado na nota fiscal, será apresentado um aviso indicando a necessidade de informar esse código; 
- Cultura vinculada ao receituário sem código do SISDEV: caso a cultura que está vinculada ao receituário agronômico daquela nota fiscal não possua o código do SISDEV preenchido na aba ‘Integrações’ da rotina Atualizações Automáticas » Receituário Agronômico » Culturas, será apresentada uma mensagem indicando a necessidade de informar esse código;
- Diagnóstico vinculado ao receituário sem código do SISDEV: caso o diagnóstico que está vinculado ao receituário agronômico daquela nota fiscal não possua o código do SISDEV preenchido na aba ‘Integrações’ da rotina Atualizações Automáticas » Receituário Agronômico » Diagnóstico, será apresentada uma mensagem indicando a necessidade de informar esse código;
- Tipo de aplicação vinculado ao receituário sem código do SISDEV: caso o tipo de aplicação que está vinculado ao receituário agronômico daquela nota fiscal não possua o código do SISDEV preenchido na aba ‘Integrações’ da rotina Atualizações Automáticas » Receituário Agronômico » Tipo de Aplicação, será apresentada uma mensagem indicando a necessidade de informar esse código;
- Receituário padrão vinculado ao receituário sem código do SISDEV: caso o receituário padrão selecionado no momento de gerar a receita daquela nota fiscal não possua o código do SISDEV preenchido na aba ‘Integrações’ da rotina Atualizações Automáticas » Receituário Agronômico » Receituário Padrão, será apresentada uma mensagem indicando a necessidade de informar esse código;
- Nota de origem da devolução de venda não foi enviada ao SISDEV: a nota de origem referenciada na nota de devolução de saída não tenha sido exportada para o SISDEV, será apresentada uma mensagem indicando a necessidade de realizar o envio dessa nota antes de exportar a nota de devolução; 
Será apresentada uma validação por vez. Após ajustar o erro indicado, ao filtrar novamente os dados, será possível verificar se a nota fiscal ficou correta ou se apresenta outros erros de validação. 
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
 2504
19/03/2025
Autor: Marina Cristina Pissáia
