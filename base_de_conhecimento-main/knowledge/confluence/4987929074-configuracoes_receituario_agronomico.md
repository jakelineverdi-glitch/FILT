---
confluence_page_id: 4987929074
confluence_versao: 2
titulo: "Configurações » Receituário Agronômico"
status: ativa
sincronizado_em: 2026-08-05T13:25:44
---

# Configurações » Receituário Agronômico

Objetivo
O Receituário Agronômico é um documento técnico e obrigatório que tem como objetivo orientar o uso correto e seguro de insumos agrícolas, como defensivos, fertilizantes e outros produtos. Ele é emitido por profissionais habilitados e serve para assegurar a aplicação adequada, promovendo a sustentabilidade ambiental, a saúde humana e a eficácia no manejo agrícola. Além disso, o receituário é uma exigência legal que regula o comércio e a utilização desses produtos, contribuindo para a rastreabilidade e o controle de qualidade nas práticas agrícolas.
Acesso
Configurações » Receituário Agronômico
Índice
1.0 Pré-requisitos
Para aproveitar ao máximo a rotina, é essencial realizar previamente alguns cadastros, como:
- Cadastro de ‘Pessoa’: possuir ao menos uma pessoa cadastrada com a atribuição ‘Responsável técnico’;
- Cadastro de ‘Responsabilidade técnica’: possuir uma responsabilidade cadastrada e com status ‘Aberta’ para o responsável técnico cadastrado.
2.0 Funcionalidade dos campos e botões
A seguir, uma breve descrição das funcionalidades dos campos e botões apresentados na rotina:
- Responsável técnico: campo para selecionar o responsável técnico padrão a ser utilizado na emissão dos receituários agronômicos. São listadas apenas pessoas que possuam a atribuição ‘Responsável técnico’ em seu cadastro. Caso o campo não seja preenchido, será necessário selecionar manualmente o responsável técnico nas rotinas que realizam a emissão do receituário agronômico. Campo não obrigatório;
- Tipo de Aplicação: campo para selecionar qual o tipo de aplicação padrão utilizado na aplicação dos defensivos agrícolas. Caso selecione ‘Terrestre’ ou ‘Aérea’, será sempre apresentada apenas a opção selecionada na emissão do receituário. Caso selecione a opção ‘Ambas’, então ao emitir o receituário, poderá ser selecionada a opção desejada;
- Valida Regras SIAGRO: campo para empresas localizadas no estado do Paraná setarem, com o intuito de validar as regras específicas do SIAGRO (Sistema de Monitoramento do Comércio e Uso de Agrotóxicos do Estado do Paraná);
- Nível de Calda: campo para selecionar qual o nível de calda padrão a ser utilizada na emissão dos receituários agronômicos;
- Nível de Dose: campo para selecionar qual o nível da dose padrão a ser utilizada na emissão dos receituários agronômicos;
- Altura de Voo: campo para selecionar qual a altura de voo para aplicações aéreas padrão a ser utilizada na emissão dos receituários agronômicos;
- Velocidade do Vento: campo para selecionar qual a velocidade do vento padrão a ser utilizada na emissão dos receituários agronômicos;
- Faixa de Deposição: campo para selecionar qual a faixa de deposição padrão a ser utilizada na emissão dos receituários agronômicos. A faixa de deposição é a área ou o intervalo de distância, geralmente em metros, em que o produto pode ser aplicado de forma segura e eficaz, considerando o vento, a topografia da área e a técnica de aplicação;
- Temperatura de Aplicação: campo para selecionar qual a temperatura padrão a ser utilizada na emissão do receituário agronômico;
- Registro SEAPI: campo a ser preenchido por empresas do Rio Grande do Sul para envio do arquivo SIG@. É o registro perante a Secretaria da Agricultura, Pecuária, Produção Sustentável e Irrigação. Campo não obrigatório;
- Receituário por Cultura?: quando a caixa de seleção estiver marcada, os receituários agronômicos serão emitidos sempre segregando os defensivos agrícolas com receituário padrão para a mesma cultura. Caso esteja desmarcado, então emitirá os receituários agronômicos sem realizar a segregação dos defensivos agrícolas por cultura. Em alguns estados é obrigatória a segregação por cultura;
- Obriga Equipamento de Aplicação?: quando a caixa de seleção estiver marcada, então será obrigatório selecionar um equipamento de aplicação no momento da emissão do receituário agronômico. Caso esteja desmarcada, então não obrigará a inclusão dessa informação; 
- Reutilizar numeração das receitas?: se essa opção estiver marcada juntamente com a opção “Excluir receituário quando a nota é cancelada?”, o sistema reutilizará a numeração do receituário agronômico caso a nota fiscal que possui vínculo com o receituário seja cancelada ou inutilizada. As numerações das receitas que poderão ser reutilizadas ficam armazenadas em uma tabela específica e a próxima receita emitida utiliza uma das numerações disponíveis. Esse parâmetro só pode ser utilizado quando os receituários não forem assinados digitalmente, uma vez que documentos com assinatura digital possuem rastreabilidade e não podem ser modificados; 
- Número máximo de defensivos por receituário: campo para preencher a quantidade máxima de defensivos que serão incluídos em um receituário. Alguns estados possuem limitação dessa quantidade. Campo obrigatório;
- Imprime Bico e Pressão: quando a caixa de seleção estiver marcada, os receituários agronômicos possuirão a informação do bico e da pressão para a aplicação do defensivo agrícola. Caso esteja desmarcada, então não serão evidenciadas essas informações na receita;
- Imprime Termo de Risco?: quando a caixa de seleção estiver marcada, quanto um receituário possuir o termo do princípio ativo, então o mesmo será impresso juntamente com a receita. Caso esteja desmarcada, então não será impresso o termo com a receita;
- Imprime Apenas a Frente do Receituário?: quando a caixa de seleção estiver marcada, então os receituários serão impressos apenas a frente, caso existam informações no verso do mesmo, essas não serão impressas. Caso esteja desmarcada, então serão impressas as informações de frente e verso da receita;
- Imprime Dados da Empresa?: quando a caixa de seleção estiver marcada, então sairá no cabeçalho os dados da empresa que está emitindo o receituário. Caso esteja desmarcada, então não apresentará os dados da que está emitindo a receita;
- Imprime Tarja na Ficha de Emergência?: quando a caixa de seleção estiver marcada, então será evidenciada a tarja nas laterais da ficha de emergência. Caso esteja desmarcada, então a tarja não será apresentada;
- Mensagem Receituário: campo para preencher uma mensagem padrão opcional nos receituários agronômicos;
- Mensagem Impressão no Verso: campo para preencher uma mensagem padrão opcional no verso dos receituários agronômicos;
- Excluir Receituário Quando Nota é Cancelada?: quando a caixa de seleção estiver marcada, então ao cancelar uma nota fiscal o receituário vinculado a essa nota será automaticamente deletado. Caso esteja desmarcada, então ao cancelar uma nota fiscal o receituário vinculado a essa nota, não será excluído;
- Listar Outros Responsáveis na Emissão do Receituário?: quando a caixa de seleção estiver marcada, então serão listadas todas as pessoas com atribuição ‘Responsável Técnico’ no momento de realizar a emissão de uma receita. Caso esteja desmarcada, então será listado apenas o responsável técnico preenchido no campo ‘Responsável Técnico’ da rotina;
- Informações complementares NF-e: campo para informar uma mensagem padrão opcional em notas fiscais que possuam itens que gerem receituário agronômico.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Integração SISDEV-MT
Na rotina ainda é possível configurar as informações necessárias para envio do SISDEV. O SISDEV é o sistema criado pelo INDEA, órgão público que regulamenta a fiscalização agropecuária no estado do Mato Grosso (MT), para realizar o controle das movimentações de defensivos agrícolas e sementes no estado. Toda movimentação realizada de sementes ou defensivos para o estado do MT devem ser informadas no SISDEV, seja manualmente ou via integração webservice. Para a integração webservice, os campos presentes na rotina devem ser preenchidos. 
3.1 Configuração
Para a integração webservice com o SISDEV funcionar efetivamente, é necessário informar os seguintes campos na seção ‘Integrações Estaduais' presente na rotina:
- Integrações utilizadas: selecionar a opção 'SISDEV-MT’;
Ao selecionar a opção mencionada, será aberta uma sub-seção chamada ‘SISDEV-MT’, devendo ser preenchido os seguintes campos:
- Usuário: campo para informar o usuário de acesso ao SISDEV-MT. Campo obrigatório para utilizar a integração;
- Senha: campo para informar a senha de acesso ao SISDEV-MT. Campo obrigatório para utilizar a integração;
- Ambiente: campo para selecionar se o ambiente é homologação ou produção. O campo ‘Senha’ está diretamente vinculado a essa informação, caso seja alterado o ambiente, o campo ‘Senha’ assumirá a senha correspondente. Campo obrigatório para utilizar a integração;
- Testar: botão para realizar o teste se o usuário e senha informados estão corretos e existem na base do SISDEV-MT;
- Hash: campo para incluir o hash de acesso ao SISDEV-MT do usuário. Campo obrigatório para utilizar a integração; 
- Naturezas para integrar como Saídas de Defensivos: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Saída’ ao SISDEV-MT. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Entrada de Defensivos: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Entrada’ ao SISDEV-MT. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Devolução de Saída de Defensivos: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Devolução de Saída’ ao SISDEV-MT. Campo obrigatório para utilizar a integração;
Não é possível incluir a mesma natureza de operação em campos diferentes, uma natureza de operação só poderá ser enviada em uma única integração.
4.0 Integração SIGEN-SC
Na rotina ainda é possível configurar as informações necessárias para envio ao SIGEN-SC. O SIGEN-SC é o sistema desenvolvido pela CIDASC, órgão responsável pela defesa sanitária agropecuária no estado de Santa Catarina (SC), que regulamenta e fiscaliza o trânsito de produtos agropecuários no estado. Toda movimentação de sementes, defensivos agrícolas ou produtos de interesse agropecuário com destino a Santa Catarina deve ser informada no SIGEN-SC, seja de forma manual ou por meio de integração via webservice. Para que a integração webservice funcione corretamente, é necessário o correto preenchimento dos campos disponíveis na rotina.
4.1 Configuração
Para a integração webservice com o SIGEN funcionar efetivamente, é necessário informar os seguintes campos na seção ‘Integrações Estaduais' presente na rotina:
- Integrações utilizadas: selecionar a opção 'SIGEN-SC’;
Ao selecionar a opção mencionada, será aberta uma sub-seção chamada ‘SIGEN-SC’, devendo ser preenchido os seguintes campos:
- Ambiente: campo para selecionar se o ambiente é homologação ou produção. O campo ‘Senha’ está diretamente vinculado a essa informação, caso seja alterado o ambiente, o campo ‘Senha’ assumirá a senha correspondente. Campo obrigatório para utilizar a integração;
- Número CIDASC: campo para inserir o número CIDASC para rastrear e autorizar movimentações de produtos agropecuários. Campo obrigatório para utilizar a integração; 
- Usuário: campo para informar o usuário de acesso ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Senha: campo para informar a senha de acesso ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Testar: botão para realizar o teste se o usuário e senha informados estão corretos e existem na base do SIGEN-SC;
- Naturezas para integrar como Venda: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Saída’, tipo de emissão ‘Própria’ e seja no modelo de Nota Fiscal Eletrônica(55) ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Devolução de Venda: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Entrada’, tipo de emissão ‘Própria’, no modelo de Nota Fiscal Eletrônica(55) e a finalidade da NF-e seja definida como ‘Devolução de mercadorias’ ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Transferência de Saída: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Saída’, tipo de emissão ‘Própria’ e seja no modelo de Nota Fiscal Eletrônica(55) ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Correção de Estoque de Saída: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Saída’, tipo de emissão ‘Própria’ e seja no modelo de Nota Fiscal Eletrônica(55) ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Uso/Consumo Próprio: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Saída’, tipo de emissão definida como ‘Própria’ e seja no modelo de Nota Fiscal Eletrônica(55) ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Compra: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Entrada’, tipo de emissão definida como ‘Terceiros’ e seja no modelo de Nota Fiscal Eletrônica(55) ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Devolução de Compra: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Saída’, tipo de emissão definida como ‘Própria’, seja no modelo de Nota Fiscal Eletrônica(55) e a finalidade da NF-e seja definida como ‘Devolução de mercadorias’  ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Transferência de Entrada: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Entrada’, tipo de emissão definida como ‘Terceiros’ e seja no modelo de Nota Fiscal Eletrônica(55) ao SIGEN-SC. Campo obrigatório para utilizar a integração;
- Naturezas para integrar como Correção de Estoque de Entrada: campo para selecionar todas as naturezas de operação que devem ser integradas como ‘Entrada’, tipo de emissão definida como ‘Própria’ e seja no modelo de Nota Fiscal Eletrônica(55) ao SIGEN-SC. Campo obrigatório para utilizar a integração;
Não é possível incluir a mesma natureza de operação em campos diferentes, uma natureza de operação só poderá ser enviada em uma única integração.
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2304
25/04/2023
Autor: Krupczak
2412
27/11/2024
Autor: Marina Cristina Pissáia
2505
06/05/2025
Autor: João Ricardo dos Santos
 
