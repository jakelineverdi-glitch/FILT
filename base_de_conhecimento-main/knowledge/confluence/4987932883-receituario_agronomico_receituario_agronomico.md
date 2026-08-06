---
confluence_page_id: 4987932883
confluence_versao: 3
titulo: "Receituário Agronômico » Receituário Agronômico"
status: ativa
sincronizado_em: 2026-08-05T13:27:37
---

# Receituário Agronômico » Receituário Agronômico

Objetivo
Esta rotina permite visualizar todos os receituários agronômicos emitidos a partir de notas fiscais geradas em pedidos de venda. A tela oferece uma listagem centralizada dos receituários, permitindo consultas rápidas, conferência de informações e apoio a processos fiscais e agronômicos. Além disso, é possível criar novos receituários diretamente pela tela, agilizando o processo de emissão. A funcionalidade contribui para a organização e rastreabilidade das emissões, garantindo segurança jurídica e operacional.
Acesso
Processos » Receituário Agronômico » Receituário Agronômico
Índice
1.0 Pré-requisitos
Para utilizar a rotina de Receituários Agronômicos, é necessário:
- Ter o módulo Receituário Agronômico habilitado na base padrão;
- Possuir pelo menos um responsável técnico cadastrado no sistema, podendo ser Engenheiro Agrônomo ou Técnico Agrícola;
- Ter uma responsabilidade técnica cadastrada, sendo ART (Anotação de Responsabilidade Técnica) ou TRT (Termo de Responsabilidade Técnica);
- Ter pelo menos um cadastro de Pessoa com a atribuição de Consulente;
- Ter pelo menos um item cadastrado como Defensivo.
2.0 Receituário Agronômico
Nesta rotina, serão exibidos todos os receituários agronômicos gerados de forma automática pelo sistema, a partir da inclusão de um pedido de venda e posterior emissão de uma nota fiscal de saída.
Esses receituários são preenchidos conforme as informações do pedido e da nota, garantindo a rastreabilidade e conformidade dos dados exigidos pelas legislações vigentes.
Além dos receituários agronômicos automáticos, nesta seção, é possível fazer a inclusão de receituários manuais, permitindo ao usuário maior flexibilidade para atender demandas específicas que não estejam vinculadas a uma venda direta.
Para adicionar clique em “Novo”:
[conteúdo visual omitido — ver página/tarefa original]
A seguinte tela será aberta:
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Responsável Técnico: Campo destinado à seleção da pessoa responsável técnica pela emissão do receituário agronômico.
- Registro Responsabilidade Técnica: Campo no qual será informado o número do registro da Anotação de Responsabilidade Técnica (ART) ou do Termo de Responsabilidade Técnica (TRT).
- Série: Campo de preenchimento automático, no qual será exibido a série a qual o receituário pertence, de acordo com a série que foi informada no cadastro da Responsabilidade Técnica.
- Número Receituário:  Número do documento que autoriza a compra e o uso de agrotóxicos e produtos afins na atividade agrícola.
- Se, no menu Configurações » Receituário Agronômico, as opções “Excluir receituário quando nota é cancelada?” e “Reutilizar numeração das receitas?” estiverem habilitadas e o receituário não for assinado digitalmente, será reutilizado, de forma automática, a reutilização da numeração do receituário agronômico ao cancelar ou inutilizar uma nota fiscal. 
- Gleba: Refere-se à área da propriedade rural onde será realizada a aplicação dos produtos agronômicos.
- Consulente: Campo destinado à selecionar a pessoa para quem será recomendado o defensivo.
- Complemento do Consulente: Complemento que está vinculado ao endereço do consulente onde será realizada a aplicação do defensivo.
- Nota Fiscal: Campo no qual será informado o código da nota fiscal.
- Defensivo: Informações sobre o produto defensivo agrícola que será utilizado. Devem ser preenchidos o nome comercial ou técnico do produto, sua dosagem, número de aplicações, época de aplicação e demais características relevantes. Também são informadas a quantidade do produto, tamanho da área a ser tratada e informações diagnósticas (cultura, diagnostico, modalidade de aplicação etc.)
Para adicionar o defensivo, é necessário obrigatoriamente incluir uma nota fiscal e clicar no botão ‘Carregar’, então, os dados serão gerados e será possível inserir os dados necessários.
Após preencher esses campos, clique em “Salvar” para concluir o lançamento do receituário.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Receituário Agronômico automático
Quando é selecionado um receituário agronômico que foi gerado automaticamente a partir de um pedido de venda/nota fiscal, são exibidas as informações dos campos citados anteriormente. Além disso, caso a responsabilidade técnica possua controle de contrato, será exibido também um campo informando a qual contrato o receituário agronômico pertence.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Receituário agronômico de Santa Catarina
De acordo com a Resolução da Diretoria da CIDASC nº 01, de 23 de junho de 2020, todo receituário agronômico emitido para o estado de Santa Catarina (SC) deve seguir um padrão específico de numeração. Esse padrão é obrigatório para documentos que prescrevem, autorizam e orientam tecnicamente o uso de agrotóxicos ou produtos afins no estado. Quando o endereço do consulente (quem recebe a recomendação técnica) estiver localizado em SC e o responsável técnico possuir o campo “Número registro CIDASC” preenchido no cadastro (em: ERP » Cadastros » Pessoas » Pessoas), o número do receituário deverá obedecer ao seguinte formato:
Formato: UFAAPPPPPRRRRR
Exemplo: 42201987800001
A estrutura desse número é composta da seguinte forma:
- UF (42): Os dois primeiros dígitos representam o código IBGE do estado de Santa Catarina.
→ Este valor é fixo: sempre será 42.
- AA (20): O terceiro e quarto dígitos correspondem ao ano em exercício, com dois dígitos.
→ Exemplo: 20 para o ano de 2020, 25 para 2025, e assim por diante.
- PPPPP (19878): Os próximos cinco dígitos são o número de cadastro do responsável técnico junto à CIDASC.
→ Esse número deve ser informado no campo “Número registro CIDASC” do cadastro do responsável técnico no sistema.
- RRRRR (00001): Os últimos cinco dígitos representam a sequência numérica do receituário.
→ Essa sequência é contínua e reiniciada todo ano, a partir de 00001 no dia 1º de janeiro.
3.2 Menu três pontos
[conteúdo visual omitido — ver página/tarefa original]
- Impressão Receituário: Ao selecionar essa opção, será impresso o receituário agronômico em formato PDF.
- Impressão Ficha de Emergência: Ao selecionar essa opção, será impressa a ficha de emergência do defensivo agrícola. Nesse documento está descrito informações como aspecto do defensivo, nome comercial e técnico, informações de classificação de risco (classe e subclasse) além de informações sobre riscos relacionados à fogo, saúde e meio ambiente incluindo procedimentos de segurança em caso de incidentes.
- Impressão Guia de Aplicação: Ao selecionar essa opção, será impressa a guia de aplicação do defensivo. Esse documento contém informações e orientações quanto à forma de aplicação e precauções de uso.
- Nota Fiscal de Origem: Ao selecionar essa opção, o sistema redirecionará para a tela de registro da nota fiscal vinculada ao receituário.
4.0 Seção filtros
Ao clicar no botão Filtrar, será aberta uma aba lateral onde é possível preencher informações que serão utilizadas para refinar a busca pelos receituários agronômicos emitidos.
[conteúdo visual omitido — ver página/tarefa original]
- Código: Permite informar o código do receituário para busca. É possível inserir apenas um código por vez
- Responsável Técnico: Campo destinado à seleção do responsável técnico associado ao(s) receituário(s) a serem localizados.
- Consulente: Permite selecionar o consulente vinculado ao receituário.
- Número Receituário: Permite informar o número do receituário. Assim como no campo de código, apenas uma numeração por vez pode ser informada.
- Data emissão: Campo para inserção de um período (data inicial e final) referente à emissão do receituário.
- Botão Limpar: Ao acionar este botão, o sistema limpa todas as informações preenchidas nos filtros, permitindo a reinicialização da busca.
- Botão Filtrar: Após o preenchimento dos campos desejados, ao clicar neste botão, o sistema realizará a busca e exibirá apenas os receituários que atendam aos critérios informados.
5.0 Impressão de receituário agronômico
Ao clicar em um dos receituários agronômicos listados, o usuário será redirecionado para uma tela detalhada contendo todas as informações registradas no processo. Nessa tela, é possível visualizar dados como o responsável técnico, número do receituário, data de emissão, cultura tratada, defensivos utilizados e diagnósticos relacionados. Para realizar o download do receituário, basta clicar no menu localizado no canto superior direito da tela (ícone com três pontinhos) e selecionar a opção "Impressão Receituário". Ao selecionar essa opção, o sistema abrirá um arquivo em PDF contendo o receituário agronômico completo. Caso o processo exija assinatura digital, o download do PDF será iniciado automaticamente para que o documento possa ser assinado e armazenado conforme necessário.
[conteúdo visual omitido — ver página/tarefa original]
5.1 Cabeçalho – Identificação do Receituário Agronômico
- Revenda / Empresa: Nome e endereço da empresa responsável pela emissão do receituário.
- Número do Receituário: Identificador único do receituário no sistema.
- A.R.T. (Anotação de Responsabilidade Técnica): Número da ART vinculada ao responsável técnico.
- Receita SC: Código de controle estadual da receita, exigido por órgãos reguladores (como a CIDASC em SC). OBS: O campo só é exibido no receituário agronômico para consulentes com endereço no estado de Santa Catarina.
5.2 Informações do Aplicador e Local de Aplicação
- Usuário: Nome do responsável pela aplicação do produto.
- Aplicador: Nome do profissional ou responsável pela execução da aplicação.
- Local de Aplicação / Bairro / Município: Endereço completo onde será feita a aplicação.
- Latitude e Longitude: Coordenadas geográficas do ponto de aplicação.
- CPF: Documento de identificação do aplicador (ou proprietário da área).
Informações do Aplicador e Local de Aplicação 
- Usuário: Nome do responsável pela aplicação do produto.
- Aplicador: Nome do profissional ou responsável pela execução da aplicação.
- Local de Aplicação / Bairro / Município: Endereço completo onde será feita a aplicação.
- Latitude e Longitude: Coordenadas geográficas do ponto de aplicação (podem ser padrões se não forem informadas pelo sistema).
- CPF: Documento de identificação do aplicador (ou proprietário da área).
5.3 Recomendações Técnicas
- Cultura: Planta cultivada que será protegida pelo defensivo (ex: Algodão).
- Diagnóstico: Indica as pragas, doenças ou plantas daninhas presentes na área (ex: arroz-vermelho).
- Produto: Nome do defensivo agrícola recomendado. Pode incluir sua composição e classificação (como tipo físico e toxicidade).
- Dose de Aplicação: Quantidade do produto a ser aplicada por hectare (ex: 1,25 L/Ha).
- Nº de Aplicações: Quantas vezes o produto será aplicado no ciclo da cultura.
- Equipamento de Aplicação: Tipo de equipamento recomendado (ex: Costal Manual).
- Época de Aplicação: Estágio da planta daninha ou praga em que a aplicação deve ser feita.
- Carência (Intervalo de Segurança): Período que deve ser respeitado entre a última aplicação e a colheita (em dias).
- Classe Toxicológica (Cl. tox): Categoria de toxicidade do produto, conforme a Anvisa (ex: Categoria 4 – Levemente Tóxico).
- Quantidade: Volume total do produto a ser utilizado.
- Área a Tratar (Quant. a tratar): Tamanho da área onde a aplicação será realizada.
- Calda de Aplicação: Volume da mistura entre produto e água a ser aplicado (não preenchido neste exemplo, mas costuma vir em L/ha).
5.4 Modalidade / Instruções de Uso
Explica como o produto deve ser aplicado, em que momento da cultura, e quais cuidados devem ser tomados. Informa se o uso é pré-emergente, pós-emergente, e se é necessário respeitar intervalo entre as aplicações.
5.5 Manejo de Pragas e Resistência
Orienta o usuário sobre práticas sustentáveis, evitando o uso repetido de produtos com o mesmo mecanismo de ação, recomendando o uso de rotação de ingredientes ativos e outras técnicas como controle biológico e cultural.
5.6 Observações
Campo reservado para informações adicionais ou recomendações específicas. No exemplo, reforça o uso de EPIs e o cuidado no caso de transbordo do produto.
[conteúdo visual omitido — ver página/tarefa original]
5.7 Ficha de emergência: novo layout e telefones úteis
A ficha de emergência passou a ter um layout atualizado (com melhor apresentação da logo, das margens e das tarjas). Além disso, agora é possível imprimir uma página com os telefones úteis / de emergência no verso de cada ficha.
[conteúdo visual omitido — ver página/tarefa original]
Como ativar os telefones úteis: marque a opção "Imprime telefones úteis na ficha de emergência?" em Configurações » Receituário Agronômico. Essa opção fica ao lado de "Imprime ficha de emergência separadamente?" e vem desmarcada por padrão.
[conteúdo visual omitido — ver página/tarefa original]
Como funciona a impressão:
- Com a opção marcada, ao gerar a ficha de emergência, cada ficha vem seguida de uma página com os telefones úteis. Assim, se a impressão for em frente e verso, os telefones ficam no verso da ficha.
- Quando a nota tem mais de um defensivo, é gerada uma ficha por defensivo, e cada uma vem seguida da sua própria página de telefones úteis, na sequência correta.
- Com a opção desmarcada, apenas a ficha de emergência é gerada, sem a página de telefones.
- A tarja (verde ou vermelha) continua sendo impressa quando a opção "Imprime Tarja na Ficha de Emergência?" estiver marcada.
- A ficha de emergência pode ser impressa nas telas de pedido de venda, nota fiscal e receituário agronômico.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2306
29/06/2023
Autor: Ana Lucia
2505
28/04/2025
Revisor: Maria Carolina
2505
11/07/2025
Autor: João Ricardo dos Santos
2506
28/07/2026
Toni Roger
