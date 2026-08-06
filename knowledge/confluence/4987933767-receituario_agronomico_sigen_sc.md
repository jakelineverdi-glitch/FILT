---
confluence_page_id: 4987933767
confluence_versao: 2
titulo: "Receituário Agronômico » SIGEN (SC)"
status: ativa
sincronizado_em: 2026-08-05T13:27:38
---

# Receituário Agronômico » SIGEN (SC)

Objetivo
Esta rotina foi desenvolvida para possibilitar a geração do arquivo digital contendo os receituários agronômicos emitidos no sistema SIGEN-SC, conforme o padrão exigido pela Companhia Integrada de Desenvolvimento Agrícola de Santa Catarina (CIDASC).
A CIDASC é o órgão responsável pela fiscalização do uso e comercialização de agrotóxicos no estado de Santa Catarina, garantindo que os receituários agronômicos estejam em conformidade com a legislação estadual vigente.
De acordo com a regulamentação local, os receituários que autorizam a aplicação e a venda de agrotóxicos devem ser devidamente registrados na CIDASC, assegurando a rastreabilidade, a segurança e o controle do uso desses produtos no território catarinense.
Acesso
Processos » Receituário Agronômico » SIGEN(SC) 
Índice
1.0 Pré-requisitos
Para gerar o arquivo SIGEN(SC) corretamente, é necessário realizar alguns cadastros e configurações prévias, garantindo que o envio seja realizado sem erros.
1.1 Configurações
Inicialmente é necessário possuir a integração com o SIGEN(SC) devidamente configurada na filial, para isso é necessário acessar a rotina Configurações » Receituário Agronômico e incluir a integração com o SIGEN (SC) no campo ‘Integrações utilizadas’ na seção ‘Integrações estaduais’.
Após selecionar a integração com o SIGEN (SC) serão evidenciados novos campos para preenchimento:
- ‘Ambiente’: campo para ser selecionado o ambiente ao qual a empresa irá utilizar para enviar os dados ao SIGEN, ou seja, em homologação ou produção. O envio em produção deverá ser utilizado pelas empresas quando todo o sistema estiver configurado e as notas fiscais emitidas também estiverem sendo emitidas em produção, dessa forma, atende-se a legislação estadual. Campo obrigatório;
- ‘Número CIDASC’: campo para ser informado o número CIDASC. Obrigatório.
- ‘Usuário’: campo para a empresa informar o usuário cadastrado no CIDASC para realizar a exportação dos arquivos ao SIGEN. Campo obrigatório;
- ‘Senha’: campo para a empresa informar a senha, conforme o ambiente selecionado, cadastrada no CIDASC para realizar a exportação dos arquivos ao SIGEN. Caso seja cadastrada a senha de homologação para o ambiente de produção e vice-versa, não ocorrerá corretamente a comunicação com o órgão e não será possível transmitir os arquivos. Campo obrigatório;
- ‘Testar’: botão utilizado para testar se o usuário e senha cadastrados estão corretos, conforme o ambiente escolhido. Caso as informações estão corretas, será apresentada uma mensagem no canto superior direito indicando que os dados informados são válidos, caso contrário, será apresentada uma mensagem indicando que o usuário/senha informados não estão corretos;
- Naturezas para integrar como Venda: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Venda’ ao SIGEN-SC, serão apresentadas apenas naturezas de operação de ‘Saída’, do tipo de emissão ‘Própria’ e modelo de Nota Fiscal Eletrônica (55). Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Devolução de Venda: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Devolução de Venda’, serão apresentadas apenas naturezas de operação de 'Entrada’, do tipo de emissão ‘Própria’, modelo de Nota Fiscal Eletrônica (55) e a finalidade da NF-e seja definida como ‘Devolução de mercadorias’. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Transferência de Saída: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Transferência de Saída’ ao SIGEN-SC, serão apresentadas apenas naturezas de operação de ‘Saída’, do tipo de emissão ‘Própria’ e modelo de Nota Fiscal Eletrônica (55). Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Correção de Estoque de Saída: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Correção de Estoque de Saída’ ao SIGEN-SC, serão apresentadas apenas naturezas de operação de ‘Saída’, do tipo de emissão ‘Própria’ e modelo de Nota Fiscal Eletrônica (55). Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Uso/Consumo Próprio: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Uso/Consumo Próprio’ ao SIGEN-SC, serão apresentadas apenas naturezas de operação de ‘Saída’, do tipo de emissão definida como ‘Própria’ e modelo de Nota Fiscal Eletrônica. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Compra: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Compra’ ao SIGEN-SC, serão apresentadas apenas naturezas de operação de ‘Entrada’, do tipo de emissão definida como ‘Terceiros’ e modelo de Nota Fiscal Eletrônica (55). Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Devolução de Compra: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Devolução de Compra’ ao SIGEN-SC, serão apresentadas apenas naturezas de operação de ‘Saída’, do tipo de emissão definida como ‘Própria’, modelo de Nota Fiscal Eletrônica (55) e a finalidade da NF-e seja definida como ‘Devolução de mercadorias’. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Transferência de Entrada: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Transferência de Entrada’ ao SIGEN-SC, serão apresentadas apenas naturezas de operação de ‘Entrada’, do tipo de emissão definida como ‘Terceiros’ e modelo de Nota Fiscal Eletrônica (55). Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Correção de Estoque de Entrada: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Correção de Estoque de Entrada’ ao SIGEN-SC, serão apresentadas apenas naturezas de operação de ‘Entrada', do tipo de emissão definida como ‘Própria’ e modelo de Nota Fiscal Eletrônica (55). Campo obrigatório para utilizar a integração;
[conteúdo visual omitido — ver página/tarefa original]
1.2 Cadastros
- Cadastros » Pessoas » Pessoa: para os consulentes, será necessário informar os campos 'Tipo logradouro SIGEN’ e ‘Localidade SIGEN’ na aba de endereço (a UF precisa ser Santa Catarina). Para que os campos sejam exibidos com sucesso, é necessário com que a opção SIGEN(SC) esteja devidamente configurada em Configurações » Receituário Agronômico.
- O campo ‘Tipo logradouro SIGEN’ apresentará todos os tipos de logradouro (identificador e descrição) possíveis de serem utilizadas no receituário. 
- O campo ‘Localidade SIGEN’ apresentará todas as localidades (identificador, descrição do município, código do IBGE do município e descrição da localidade) possíveis de serem utilizadas no receituário.
[conteúdo visual omitido — ver página/tarefa original]
- Cadastros » Itens » Item: é necessário informar o ‘Código de embalagem’ na aba ‘SIGEN(SC)' da seção ‘Defensivo’ quando cadastrado um item que seja defensivo agrícola. Para ser apresentado o campo, é necessário selecionar um código do MA no campo ‘Registro MA'. A aba SIGEN(SC) só será evidenciada se a integração com o SIGEN(SC) estiver previamente cadastrada na rotina Configurações » Receituário Agronômico;
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Diagnóstico: deverá ser informado o código do diagnóstico no SIGEN na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SIGEN para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Cultura: deverá ser informado o código da cultura no SIGEN na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SIGEN para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Unidade para Dose: deverá ser informado o código da unidade para dose no SIGEN na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SIGEN para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
- Atualizações Automáticas » Receituário Agronômico » Receituário Padrão: deverá ser informado o código da unidade de medida do receituário padrão no SIGEN na aba ‘Integrações’. Alguns cadastros já possuem um vínculo com um código do SIGEN para essa tabela, entretanto, é possível ser alterada a informação apresentada. Ao realizar essa edição, será salvo no banco de dados do cliente esse novo código que será utilizado para realizar a exportação das notas fiscais e receituários agronômicos, ao acionar o botão ‘Restaurar padrão’ que fica evidente na tela quando existe a edição desse campo, a informação é atualizada para o dado padrão cadastrado na base geral da VIASOFT;
[conteúdo visual omitido — ver página/tarefa original]
- É importante que os itens comercializados sempre tenham controle de lote, uma vez que o envio do número do lote para o SIGEN (SC) é obrigatório, dessa forma na rotina Cadastros » Itens » Item no campo ‘Tipo lote’ os defensivos devem estar com a opção ‘Geral’ marcada.
[conteúdo visual omitido — ver página/tarefa original]
2.0 Exportação de dados
Após possuir a configuração e os cadastros todos ajustados, será possível exportar os dados referente as notas fiscais e receituários agronômicos para envio ao SIGEN(SC). Para isso, é necessário acessar a rotina Processos » Receituário Agronômico » SIGEN (SC). Será apresentado inicialmente um filtro, para que sejam informados os dados que serão buscados para envio. No filtro serão exibidos os seguintes campos:
- Empresa: Campo para filtrar um grupo empresarial cadastrado. 
- Estabelecimento: Campo para selecionar um estabelecimento que deseja filtrar as notas fiscais. Caso seja filtrada uma ‘Empresa’ serão apenas apresentados os estabelecimentos vinculados a essa.
- ‘Status dos envios’: nesse campo é possível selecionar todos, alguns ou apenas um status de envio para ser evidenciado. O status de envio é baseado no envio ao SIGEN e não no status da nota fiscal. Os status para filtro são:
- ‘Enviado’: Filtra apenas as notas fiscais que estão com status igual a ‘Enviado', ou seja, notas que foram enviadas com sucesso ao SIGEN e já possuem seu código de identificação no órgão fiscalizador;
- ‘Não enviado’: Filtra apenas as notas que estão com status igual a ‘Não enviado’, ou seja, notas que não foram enviadas nenhuma vez ao SIGEN;
- ‘Inconsistente’: Filtra apenas notas fiscais que estão com status igual a ‘Inconsistente’, ou seja, notas fiscais que tiveram problemas ao serem exportadas ao SIGEN e retornaram com inconsistências. Esse status apenas indica o status do envio da nota para o órgão fiscalizador, não tendo relação com o status da nota fiscal em questão;
- ‘Cancelado’: Filtra apenas notas fiscais que estão com status igual a ‘Cancelada’, ou seja, notas fiscais que tiveram seu envio cancelado junto ao SIGEN. Esse status apenas indica o status do envio da nota para o órgão fiscalizador, não tendo relação com o status da nota fiscal em questão;
- Tipos de envio: Informa qual será o tipo de envio que será realizado ao SIGEN (SC). A escolha que você realizar, irá mudar as escolhas do filtro. Atualmente duas opções estão disponíveis:
- Notas fiscais e receituários:
- Data inicial: Campo para filtrar a data inicial das notas fiscais que serão retornadas em tela e enviadas ao SIGEN;
- Data final: campo para filtrar a data final das notas fiscais que serão retornadas em tela e enviadas ao SIGEN;
- Pessoas: Campo para filtrar as pessoas vinculadas a notas fiscais, múltiplas pessoas podem ser selecionadas no campo.
- Responsável técnico: Campo para selecionar e filtrar o responsável técnico vinculado a nota fiscal do defensivo.
- Operações de envio: Campo para filtras a operação de envio das notas fiscais, são as naturezas de operação que estão configuradas em Configurações » Receituário Agronômico » Integrações Utilizadas » SIGEN (SC).
- Status da nota: Status da nota fiscal que será enviada ao SIGEN (Autorizada, cadastrada ou cancelada);
[conteúdo visual omitido — ver página/tarefa original]
- Saldo inicial:
- Data base: Campo utilizado para definir a data de referência na pesquisa de lotes no sistema.
- Nível de grupo: Permite refinar a busca com base no nível hierárquico dos grupos cadastrados. Essa filtragem é útil para consultas mais direcionadas, especialmente quando há uma grande quantidade de grupos organizados em diferentes níveis.
- Grupos: Campo destinado à seleção do grupo ao qual o item pertence. A escolha de um grupo específico facilita a visualização e localização dos itens associados.
- Item: Utilizado para pesquisar os lotes vinculados a um determinado item. Ao informar o código ou descrição do item, o sistema retornará apenas os dados relacionados àquele produto específico.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Notas fiscais e receituários
Ao aplicar o filtro "Notas Fiscais e Receituários", o sistema exibirá todos os envios de notas fiscais que pessoal item defensivo agrícola registradas. Essa opção permite ao usuário visualizar de forma centralizada todos os documentos fiscais emitidos por meio do sistema, facilitando o acompanhamento e a conferência das informações enviadas.
- Botão exportar: Este botão realiza o envio das notas fiscais selecionadas ao SIGEN (SC). Ele é ativado somente quando uma ou mais notas estão marcadas. Ao clicar, o sistema transmite os dados fiscais (e receituários, quando aplicável) para o SIGEN, conforme o padrão exigido pelo órgão;
- Botão cancelar envio: Este botão permite cancelar o envio de notas fiscais já transmitidas ao SIGEN (SC). Ao cancelar, o status da nota é alterado para "Cancelado" e ela deixa de ser considerada nas integrações com o SIGEN;
- Caixa de seleção: Localizada na primeira coluna da tabela, a caixa de seleção permite selecionar uma ou mais notas fiscais exibidas na listagem;
- Status do envio: Indica a situação atual da nota fiscal dentro do processo de envio ao SIGEN (SC). Os possíveis status incluem:
- Não enviado: A nota ainda não foi encaminhada ao SIGEN.
- Inconsistente: O envio apresentou erros ou divergências.
- Enviado: A nota foi transmitida com sucesso.
- Cancelado: A nota foi anulada e não será considerada no SIGEN.
- Série/Número: Exibe o número da nota fiscal e sua respectiva série. Esse identificador é único e essencial para o rastreamento da nota;
- Data emissão/entrada: Data em que a nota fiscal foi emitida (para vendas) ou registrada (em casos como entrada por correção de estoque);
- Pessoa: Refere-se à pessoa física ou jurídica envolvida na transação registrada na nota fiscal;
- Tipo de envio: Informa a natureza da movimentação registrada na nota;
- Retorno SIGEN: Exibe o retorno recebido após o envio da nota ao SIGEN (SC). Pode indicar:
- Envio realizado: Nota transmitida com sucesso.
- Inconsistência: Indica que o envio teve problemas e precisa ser revisado.
- Ações: Ícones que permitem realizar ações específicas, como:
- Visualizar o conteúdo da nota.
- Analisar inconsistências ou erros detectados.
- Corrigir ou reenviar informações, quando aplicável.
[conteúdo visual omitido — ver página/tarefa original]
As notas fiscais exibidas na tabela do SIGEN (SC) podem ser expandidas para exibir mais informações sobre o envio, bastando clicar na seta localizada à esquerda de cada linha. Ao expandir uma nota, são exibidos dados adicionais relacionados ao item comercializado e ao receituário agronômico, conforme abaixo:
- Item: Nome e descrição do produto comercializado;
- Registro MA: Código de registro do produto no Ministério da Agricultura (MAPA), utilizado para identificação oficial;
- Lote: Identificação do lote do produto, importante para rastreabilidade e controle de estoque;
- Quantidade: Volume ou unidade do produto informado na nota fiscal. Caso o item seja cadastrado em litro, quilogramas, gramas e etc., será realizada a conversão desse item em quantidade de embalagem conforme o valor informado no campo “Multiplicador” da seção “Movimentação” na rotina Cadastros » Itens » Item;
- Receituário Agronômico: Número do receituário vinculado à venda, quando aplicável;
- Responsável Técnico: Nome do profissional agrônomo responsável pela prescrição do produto;
- Nº ART/TRT: Número da Anotação de Responsabilidade Técnica ou Termo de Responsabilidade Técnica, conforme exigência legal;
- Cultura: Cultura que foi vinculada ao receituário;
- Diagnóstico: Diagnóstico que foi vinculado ao receituário (praga, planta daninha ou doença);
- Quantidade a tratar: Área onde o produto será aplicado, conforme receituário.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Saldo inicial
Nesta seção, o sistema apresenta os saldos de produtos agrícolas vinculados ao estabelecimento, permitindo o controle e o envio das informações ao SIGEN (SC). A tabela é composta pelos seguintes campos:
- Botão exportar: Este botão realiza o envio do saldo inicial dos itens selecionadas ao SIGEN (SC). Ele é ativado somente quando um ou mais itens estão marcadas. Ao clicar, o sistema transmite saldos dos lotes dos itens para o SIGEN, conforme o padrão exigido pelo órgão;
- Caixa de seleção: Localizada na primeira coluna da tabela, a caixa de seleção permite selecionar um ou mais itens exibidos na listagem;
- Status do envio: Informa a situação do envio do saldo do produto para o SIGEN (SC). Os possíveis status são:
- Enviado: O saldo já foi transmitido com sucesso.
- Não enviado: O saldo ainda não foi enviado.
- Inconsistente: Houve erro ou divergência no envio, exigindo correção.
- Item: Nome do produto, incluindo código e apresentação;
- Grupo: Grupo ao qual o item está vinculado (por exemplo: Defensivos);
- Lote: Identificação do lote do produto armazenado. Importante para rastreabilidade e conferência de estoque;
- Saldo enviado: Quantidade do produto que foi efetivamente enviada ao SIGEN (SC);
- Saldo atual: Quantidade atual do produto em estoque, ainda disponível no sistema. Serve como base para validação e envio;
- Retorno SIGEN: Exibe a resposta do SIGEN (SC) após o envio. Pode conter:
- Código da movimentação (quando o envio foi aceito).
- Mensagem de erro ou ajuste (quando há inconsistências no saldo).
- Ações: Ícones que permitem interações específicas com a linha do item:
- Copiar JSON do envio.
- Download do JSON.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Envio de Dados
Após selecionar as notas fiscais que deseja exportar para o SIGEN marcando as caixas de seleção correspondentes na listagem, ao clicar no botão “Exportar”, o sistema apresentará automaticamente uma nova tela em formato de modal com o título “Conferência de dados”. Essa tela tem o objetivo de oferecer ao usuário uma oportunidade para revisar todas as notas que foram previamente selecionadas antes de confirmar o envio definitivo.
Na tela de conferência são exibidas informações importantes de cada nota selecionada, como:
- Série/Número da nota fiscal;
- Data de emissão/entrada;
- Número do Receituário Agronômico (quando aplicável).
Essa revisão é fundamental para garantir que nenhuma nota fiscal seja enviada de forma indevida ou equivocada. O usuário pode, neste momento, verificar inconsistências, corrigir seleções incorretas e até fechar a tela para retornar à etapa anterior, sem que o envio seja realizado. Pois a modal fornece uma visão ampliada de todas as seleções que foram realizadas entre as páginas.  Após a conferência, o usuário poderá:
- Clicar em “Confirmar” para concluir a exportação das notas listadas; ou
- Clicar em “Fechar” para cancelar o envio temporariamente e realizar eventuais correções ou ajustes.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Validações prévias
O sistema realiza validações automáticas antes de permitir o envio das notas fiscais ao SIGEN. Caso alguma nota não atenda aos critérios exigidos, o envio é bloqueado. Essas situações são sinalizadas com um ícone de exclamação ao lado da nota, indicando que há pendências que precisam ser corrigidas antes do envio. Algumas das validações prévias estão:
3.1 Estabelecimento não configurado
- Mensagem exibida: O estabelecimento [ID - Nome Fantasia] não está configurado para a integração com o SIGEN. Acesse as configurações do receituário desta filial e conclua a configuração da integração.
- Como solucionar: Para a remoção do bloqueio, a base precisa estar devidamente configurada para suportar a integração, para fazer isso basta acessar Configurações » Receituário Agronômico e ir até o campo ‘Integrações utilizadas’ e inserir a opção “SIGEN-SC”, realizando o preenchimento completo dos campos. Após isso, basta salvar e acessar a página novamente.
3.2 Defensivo sem código SIGEN
- Mensagem exibida: Defensivo [ID - Nome do defensivo] não possui o código SIGEN cadastrado. Acesse o cadastro dessa defensivo e na aba integrações informe o código correspondente.
- Como solucionar: Para a remoção do bloqueio basta acessar o defensivo mencionado através do painel Atualizações Automáticas » Receituário Agronômico » Defensivo (o redirecionamento pode ser feito de maneira automática caso clique sobre a mensagem), acessar a aba integrações e adicionar um diagnóstico no campo “SIGEN (SC)”.
3.3 Endereço de pessoa não possuí logradouro/localidade
- Mensagem exibida: Endereço da pessoa [47 - Nome da pessoa] informado na nota fiscal não possui o tipo logradouro SIGEN cadastrado. Acesse o cadastro da pessoa e informe o código correspondente.
- Como solucionar: Será necessário acessar o cadastro da pessoa informada através da rotina Cadastros » Pessoas » Pessoa (o redirecionamento pode ser feito de maneira automática caso clique sobre a mensagem) e ir até a aba de endereços e editar o que já existe no sistema e preencher o campo “Tipo logradouro SIGEN”.
- Mensagem exibida: Endereço da pessoa [47 - Nome da pessoa] informado na nota fiscal não possui o código da localidade SIGEN cadastrado. Acesse o cadastro da pessoa e informe o código correspondente.
- Como solucionar: Será necessário acessar o cadastro da pessoa informada através da rotina Cadastros » Pessoas » Pessoa (o redirecionamento pode ser feito de maneira automática caso clique sobre a mensagem) e ir até a aba de endereços e editar o que já existe no sistema e preencher o campo “Localidade SIGEN”.
3.4 Diagnóstico não possuí código SIGEN
-  Mensagem exibida: Diagnóstico [ID - Diagnóstico] não possui o código SIGEN cadastrado. Acesse o cadastro desse diagnóstico e na aba integrações informe o código correspondente.
- Como solucionar: Para a remoção do bloqueio basta acessar a cultura mencionada através da rotina Atualizações Automáticas » Receituário Agronômico » Diagnóstico (o redirecionamento pode ser feito de maneira automática caso clique sobre a mensagem), acessar a aba integrações e adicionar um diagnóstico no campo “SIGEN (SC)”.
3.5 Item não possuí código SIGEN cadastrado
- Mensagem exibida: O item [ID - Descrição do item] não possui um código de produto SIGEN cadastrado. Acesse o cadastro do item e informe o código correspondente.
- Como solucionar: Para a remoção do bloqueio basta acessar o item mencionado através da rotina Cadastros » Item » Item  (o redirecionamento pode ser feito de maneira automática caso clique sobre a mensagem), acessar a aba “SIGEN (SC)” que é habilitado dentro do card “Defensivo” e atribuir um valor no campo “Código da embalagem”.
3.6 Medida de área não possuí código SIGEN
- Mensagem exibida: Medida da área do receituário padrão [ID - Descrição - Cultura - Diagnóstico] não possui o código SIGEN cadastrado. Acesse o cadastro desse receituário e na aba integrações informe o código correspondente.
- Como solucionar: Para a remoção do bloqueio basta acessar o receituário padrão mencionado através da rotina Atualizações Automáticas » Receituário Agronômico » Receituário padrão (o redirecionamento pode ser feito de maneira automática caso clique sobre a mensagem), acessar a aba integrações e adicionar uma área no campo “SIGEN (SC)”.
3.7 Unidade para dose não possuí código SIGEN
- Mensagem exibida: Unidade para dose [ID - Nome da unidade para dose] não possui o código SIGEN cadastrado. Acesse o cadastro dessa unidade para dose e na aba integrações informe o código correspondente.
- Como solucionar: Para a remoção do bloqueio basta acessar a unidade mencionada através da rotina Atualizações Automáticas » Receituário Agronômico » Unidade para dose (o redirecionamento pode ser feito de maneira automática caso clique sobre a mensagem), acessar a aba integrações e adicionar uma unidade no campo “SIGEN (SC)”.
3.8 Cultura não possuí código SIGEN
- Mensagem exibida: Cultura [ID - Nome da cultura] não possui o código SIGEN cadastrado. Acesse o cadastro dessa cultura e na aba integrações informe o código correspondente.
- Como solucionar: Para a remoção do bloqueio basta acessar a cultura mencionada através da rotina Atualizações Automáticas » Receituário Agronômico » Culturas (o redirecionamento pode ser feito de maneira automática caso clique sobre a mensagem), acessar a aba integrações e adicionar uma cultura no campo “SIGEN (SC)”.
3.9 Item não possuí lote
- Mensagem exibida: O [ID - Nome do item] não possui lote vinculado. Ajuste o mesmo para ser possível realizar o envio da nota fiscal.
- Como solucionar: Apenas itens com lotes podem ser enviados para o SIGEN, o procedimento correto a se realizar é fazer com que o item passe a controlar lote em seu cadastro, e adicionar um lote a nota de entrada cadastrada posteriormente. Para notas fiscais de saída, a mudança não pode ser feita manualmente, para estes casos, será necessário fazer o cancelamento e fazer uma nova emissão com o lote correto.
4.0 Inconsistências SIGEN
Durante o processo de envio das notas fiscais, o SIGEN pode retornar mensagens de rejeição quando os dados enviados não estão de acordo com as regras estabelecidas pelo sistema. Essas rejeições impedem a conclusão do envio até que as devidas correções sejam realizadas.
4.1 Unidade de medida incorreta
Esse erro indica que a unidade de medida do item, informada na configuração do SIGEN, está incorreta ou não segue o padrão exigido. Para corrigir, é necessário acessar o Registro MA e verificar qual unidade está cadastrada para o item. Com essa informação, ajuste o campo “Código da embalagem” para um valor equivalente e compatível, evitando divergências no envio. Por exemplo, se a unidade for litro, você pode utilizar formatos como 1L, 5L, 10L, entre outros no campo código código embalagem.
4.2 Lote não existente
Esse erro indica que o lote mencionado ainda não possui uma entrada registrada no SIGEN. Em outras palavras, não é possível realizar uma saída de um item sem que ele tenha sido previamente registrado por meio de uma nota fiscal de entrada. Para resolver o problema, é necessário localizar e enviar ao SIGEN a nota fiscal de entrada que referencia o lote informado na mensagem de erro. Após o envio dessa nota de entrada, será possível reenviar a nota de saída normalmente.
4.3 Movimentação de entrada só pode ser cancelada no SIGEN+
Notas fiscais de entrada não podem ser canceladas diretamente pelo sistema FILT. Essa limitação ocorre porque o cancelamento desse tipo de nota deve ser feito exclusivamente pelo portal SIGEN+, seguindo as regras definidas pelo próprio sistema estadual. Caso seja necessário cancelar uma nota de entrada, o usuário deverá acessar o portal SIGEN+ com suas credenciais, localizar a nota fiscal em questão utilizando os filtros disponíveis (como número da nota, CNPJ, ou data de emissão) e realizar o cancelamento manualmente por lá. É importante garantir que todas as informações da nota estejam corretas e que ela realmente precise ser cancelada, evitando inconsistências futuras no controle de estoque e movimentações.
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2505
10/07/2025
Autor: João Ricardo dos Santos
2505
07/08/2025
Autor: João Ricardo dos Santos
