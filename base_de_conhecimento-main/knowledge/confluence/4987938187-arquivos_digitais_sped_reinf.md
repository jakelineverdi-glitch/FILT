---
confluence_page_id: 4987938187
confluence_versao: 2
titulo: "Arquivos Digitais » SPED Reinf"
status: ativa
sincronizado_em: 2026-08-05T13:27:55
---

# Arquivos Digitais » SPED Reinf

Objetivo
Centralizar, digitalizar e padronizar a escrituração de informações fiscais relacionadas a retenções de tributos, principalmente da contribuição previdenciária, com maior controle, transparência e cruzamento de dados por parte da Receita Federal. Especificamente, o SPED REINF tem como metas substituir obrigações acessórias como: GFIP, DIRF, e parte de informações prestadas na EFD-Contribuições, padronizar e digitalizar dados, aprimorar a fiscalização e cruzamento de dados, e por fim, dar mais segurança jurídica, com informações com validade jurídica digital.
Acesso
Processos » Arquivos Digitais » SPED Reinf 
Índice
1.0 Pré-requisitos
Cadastros » Pessoas » Pessoa: Permite o cadastro de clientes, fornecedores, transportadoras e colaboradores. Aqui você define informações como nome, CNPJ/CPF, endereço, telefone, e dados complementares da pessoa física ou jurídica que irá interagir com o sistema. Esse cadastro é essencial para gerar pedidos, notas fiscais e movimentações financeiras.
Cadastros » Empresas » Matriz/Filial: Embora esse cadastro normalmente seja realizado automaticamente no momento da contratação da empresa, é por meio desta rotina que se define a pessoa responsável que será utilizada pelo SPED REINF para o envio das informações à Receita Federal.
Configurações » Documentos fiscais » DF-e: Neste menu é feito o cadastro do certificado digital da empresa, utilizado para a assinatura eletrônica e transmissão de notas fiscais para a SEFAZ. O certificado deve estar válido e ser compatível com o sistema, do tipo A1.
Configurações » Fiscal » SPED Reinf: Nesta rotina são definidas as configurações iniciais do SPED REINF, como a indicação da obrigatoriedade de entrega da ECD, o enquadramento da situação jurídica da empresa, e a aplicação ou não da desoneração da folha de pagamento. Também é possível alternar entre os ambientes de Produção Restrita (utilizado para testes) e Produção (utilizado para o envio oficial das informações à Receita Federal). Além disso, é nesta rotina que são cadastrados os processos administrativos e judiciais que impactam diretamente na obrigatoriedade ou dispensa de retenções tributárias.
Configurações » Fiscal » SPED ECD: Quando a empresa está obrigada à entrega da ECD, é necessário realizar uma configuração inicial para que a REINF reconheça e utilize o contador responsável como representante legal no envio das informações.
Processos » Movimentações Fiscais » Nota Fiscal: Nesta rotina são escrituradas as notas fiscais de serviços tomados e prestados, contemplando os casos com retenção de tributos, quando aplicável. As informações registradas servem de base para a geração dos eventos da série R-2000 (retenções e contribuições previdenciárias) e R-4000 (retenções de IR, CSLL, PIS e COFINS) da EFD-Reinf.
2.0 Primeiro acesso ao ‘SPED Reinf’
Ao acessar a rotina Processos » Arquivos Digitais » SPED Reinf, por ser o primeiro acesso o sistema irá redirecionar automaticamente para a tela de geração de eventos.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seção ‘Gerar Eventos’
- Data Inicial: Deve ser informado o mês e ano de início do período de apuração que se deseja gerar. Este campo define a competência fiscal da qual os eventos passarão a ser considerados. É especialmente importante nos primeiros envios ou em casos de regularização de períodos retroativos.
- Data Final: Deve ser preenchida quando se deseja limitar o período de geração dos eventos. É comum sua utilização em processos mensais, como a apuração rotineira de tributos, ou em situações específicas de retificação, exclusão ou reprocessamento de períodos anteriores.
Com base nessas datas, o sistema irá gerar os eventos aplicáveis (como R-2010, R-2020, R-2060, entre outros), conforme os dados registrados nos módulos fiscal, contábil ou de folha.
2.2 Seção ‘Selecione os Eventos’
Como se trata do primeiro acesso, é necessário enviar primeiramente o evento R-1000, que contém as informações cadastrais da empresa. Para isso, informe a 'Data Inicial', selecione o evento R-1000 na lista apresentada e clique em ‘Gerar’ para prosseguir com a criação do evento.
[conteúdo visual omitido — ver página/tarefa original]
Após gerar o evento R1000, o sistema apresentará uma tela para revisão dos dados da empresa e responsável antes da transmissão. 
[conteúdo visual omitido — ver página/tarefa original]
Uma vez que os dados foram conferidos e o evento está pronto para a transmissão, basta acessar no botão superior direito para fazer o envio.
[conteúdo visual omitido — ver página/tarefa original]
Uma vez que foi enviado, o botão para download do XML será habilitado e assim, é possível fazer o download do arquivo XML para armazenamento externo ou simples conferência.
[conteúdo visual omitido — ver página/tarefa original]
Durante todo o processo, é possível observar o status do evento através da margem colorida ao lado:
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.0 Consulta ao ‘SPED Reinf’
Quando já houver eventos transmitidos, ao acessar a rotina Arquivos Digitais » SPED REINF, o sistema exibirá um grid com os eventos previamente gerados. Serão apresentados dados como o estabelecimento de origem, data inicial e final do período, além do tipo de evento transmitido. Ao selecionar um dos registros, é possível consultar os detalhes do evento correspondente.
[conteúdo visual omitido — ver página/tarefa original]
4.0 Evento R-1000: Informações do Contribuinte
O evento R-1000 é o evento de abertura da série de eventos do SPED REINF e tem como finalidade prestar as informações cadastrais e de natureza jurídica do contribuinte perante a Receita Federal do Brasil. Ele deve ser enviado obrigatoriamente antes de qualquer outro evento da REINF, pois sua aceitação é pré-requisito para o envio dos eventos periódicos e não periódicos subsequentes. 
4.1 Objetivo
- Identificar o contribuinte (CNPJ, razão social, natureza jurídica, etc.);
- Informar dados de contato (telefone, e-mail) e endereço;
- Declarar o tipo de enquadramento tributário, como:
- Contribuição Previdenciária Substituída (CPRB);
- Desoneração da folha;
- Obrigatoriedade de ECD (Escrituração Contábil Digital);
- Informar se há acordos que impactem a retenção ou recolhimento de tributos;
- Indicar o responsável legal e o certificado digital (e-CNPJ ou e-CPF) utilizado para assinatura e transmissão;
- Sinalizar o ambiente de envio (Produção ou Produção Restrita).
4.2 Validade e atualizações
A validade do evento R-1000 tem início na data informada no campo “Data Inicial”. Pode ser substituído ou encerrado por um novo evento com alterações nos dados.
Toda mudança relevante nos dados cadastrais ou na situação jurídica da empresa exige o reenvio do R-1000 atualizado.
4.3 Quando deve ser enviado?
- Antes do primeiro envio de qualquer outro evento da REINF;
- No início da obrigatoriedade da empresa ao SPED REINF;
- Sempre que houver alteração nas informações cadastrais relevantes.
Para um passo-a-passo de como enviar o R-1000 pelo Filt, basta seguir as instruções do item 2.0.
5.0 Evento R-1070: Processos Administrativos e Judiciais
O evento R-1070 tem como finalidade registrar, na EFD-REINF, processos administrativos ou judiciais que impactem a apuração, retenção ou recolhimento de tributos federais, principalmente os relacionados à contribuição previdenciária.
Trata-se de um evento não periódico e vinculado, utilizado para informar à Receita Federal que determinado contribuinte possui decisão judicial ou administrativa vigente que autoriza o afastamento total ou parcial de exigências legais, como a não retenção de tributos, redução de base de cálculo, alíquota diferenciada ou suspensão de recolhimento.
5.1 Objetivo
O R-1070 serve para:
- Registrar informações detalhadas sobre processos ativos que influenciem obrigações tributárias declaradas na REINF;
- Vincular esses processos a eventos de retenção, como o R-2010 (serviços tomados), R-2020 (serviços prestados) ou R-2060 (CPRB);
- Garantir transparência e consistência nos dados transmitidos, assegurando que a Receita Federal possa validar a aplicação de isenções ou suspensões com base nos processos declarados.
5.2 Validade e atualizações
- Cada processo informado no R-1070 possui início e fim de validade, podendo ser:
- Incluído (evento de inclusão);
- Retificado (evento de alteração);
- Encerrado (quando a decisão perder efeito ou a ação for finalizada);
- A empresa é responsável por manter atualizados os dados sempre que houver mudança na situação do processo.
5.3 Importante!
A ausência do evento R-1070 implica que não há respaldo legal para o não recolhimento ou retenção, mesmo que a empresa tenha um processo em andamento.
Ele não substitui a obrigação de manter documentação jurídica acessível, mas é obrigatório para validar benefícios tributários declarados na REINF.
5.4 O R-1070 dentro do Filt
Para cadastrar um novo processo judicial, é necessário acessar a rotina Configurações » Fiscal » SPED Reinf. Nessa tela, na seção 'Processos Administrativos e Judiciais (R-1070)' clique no botão 'Adicionar':
[conteúdo visual omitido — ver página/tarefa original]
5.4.0 Aba 'Geral'
- Tipo do processo: Selecione entre as opções:
- Administrativo: Procedimento dentro da esfera da administração pública, em que o contribuinte contesta ou discute obrigações tributárias diretamente com órgãos fiscais.
- Judicial: Ação movida no Poder Judiciário, onde o contribuinte busca afastar a exigência de um tributo ou obter outro direito não reconhecido pela via administrativa.
- Descrição: Insira uma descrição que identifique o processo de forma clara. Essa informação facilita a visualização e o reconhecimento do processo em futuras consultas dentro do sistema.
- Número do processo: Para processos judiciais, é obrigatório seguir o padrão de numeração unificado do CNJ (Conselho Nacional de Justiça), que exige um formato mínimo de 20 caracteres, como por exemplo: 0000000-00.0000.0.00.0000. Para processos administrativos, não há validação de formato ou tamanho fixo, pois a numeração pode variar de acordo com o órgão ou instância administrativa responsável pelo julgamento.
- Autoria: 
- Próprio Contribuinte: Selecionar esta opção quando a ação foi proposta diretamente pela empresa ou pessoa jurídica declarante da EFD-REINF.
- Terceiro: Selecionar esta opção quando a ação foi movida por outra parte (ex: contratante, contratado, sindicato, fornecedores etc.), mas cujos efeitos recaem sobre as obrigações tributárias do contribuinte declarante.
- Data de início da validade: Data a partir da qual o processo informado começa a produzir efeitos para fins de apuração e declaração na EFD-REINF. Deve ser compatível com a data de vigência da decisão ou medida administrativa/judicial que fundamenta o afastamento ou suspensão da obrigação tributária.
- Data Final de Validade: Data em que cessam os efeitos do processo para fins da REINF, como no caso de decisão revogada, trânsito em julgado desfavorável ou extinção do processo. Este campo é opcional e só deve ser preenchido quando a validade do processo for encerrada.
- Identificação da Vara: Número ou denominação da vara onde tramita o processo judicial. Por exemplo: 2ª Vara Federal de Execuções Fiscais. Este campo deve ser preenchido somente para processos judiciais.
- UF da Vara: Unidade da Federação (Estado) onde está localizada a vara do processo judicial. Deve seguir o padrão de siglas oficiais dos estados brasileiros (ex: SP, RJ, MG).
- Município da Vara: Nome do município onde tramita o processo judicial. Assim como a UF, esse campo serve para identificar com precisão o juízo responsável pela ação.
- Observação: Campo livre para inserir informações adicionais relevantes ao processo, como número de protocolo interno, comentários sobre liminar ou prazo de validade da decisão. Não é obrigatório, mas pode ser útil para controle interno ou referência futura.
- Resumo do Processo: Descrição objetiva e resumida do conteúdo ou finalidade do processo, especialmente em relação ao impacto sobre obrigações acessórias ou principais.
Exemplo: Ação judicial com liminar que afasta a retenção de INSS sobre serviços prestados com cessão de mão de obra.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
5.4.1 Aba 'Suspensão de Exigibilidade'
Esta aba deve ser utilizada para informar os dados que comprovam a suspensão da exigibilidade do crédito tributário, conforme previsto no art. 151 do Código Tributário Nacional (CTN). O preenchimento desta aba é obrigatório quando se tratar de processo judicial, sendo necessário indicar a forma legal de suspensão (ex: liminar, tutela antecipada, depósito judicial etc.).
Para informar a modalidade, basta clicar em 'Adicionar':
- Data da Decisão: Data em que foi proferida a decisão judicial ou administrativa que suspendeu a exigibilidade do crédito tributário.
- Indicativo de Suspensão de Exigibilidade: deverá ser preenchido conforme a decisão atual do processo
- 01 - Liminar em mandado de segurança;
- 02 - depósito Judicial do montante integral;
- 04 - Antecipação de tutela;
- 05 - Liminar em medida cautelar;
- 08 - Sentença em mandado de segurança favorável ao contribuinte;
- 09 - Sentença em ação ordinária  favorável ao contribuinte e confirmada pelo TRF;
- 10 - Acórdão do TRF favorável ao contribuinte;
- 11 - Acórdão do STJ em recurso especial favorável ao contribuinte;
- 12 - Acórdão do SRF em recurso extraordinário favorável ao contribuinte;
- 13 - Sentença 1ª instância não transitada em julgado com efeito suspensivo.
- Indicativo de Depósito: Indica se há depósito judicial do valor do crédito tributário como garantia do juízo.
- Tipo: Informe os impostos contemplados com a decisão.
[conteúdo visual omitido — ver página/tarefa original]
Após informar os dados do processo, basta clicar em ‘Adicionar' e quando voltar a tela anterior, clicar em ‘Salvar’.
6.0 Evento R-2010: Retenção Contribuição Previdenciária Serviços Tomados
O evento R-2010 – Retenção Contribuição Previdenciária – Serviços Tomados é utilizado para registrar, na EFD-Reinf, informações referentes à contratação de serviços executados mediante cessão de mão de obra ou empreitada, quando há incidência de retenção da contribuição previdenciária (INSS), nos termos do art. 31 da Lei nº 8.212/91.
6.1 Objetivo
Registrar as informações relativas à contratação de serviços executados mediante cessão de mão de obra ou empreitada, com retenção da contribuição previdenciária (INSS), nos termos da legislação vigente (art. 31 da Lei nº 8.212/91).
O evento é de responsabilidade do tomador dos serviços, sendo obrigatório quando há a escrituração de notas fiscais de serviços com incidência de INSS retido.
6.2 Validações e atualizações
- Verificação da obrigatoriedade de envio apenas quando houver retenção previdenciária sobre o serviço contratado.
- Validação da consistência entre CNPJ/CPF do prestador e os dados da nota fiscal.
- Conferência da natureza do serviço, conforme Tabela 6 da EFD-Reinf.
- Checagem dos valores de base de cálculo, alíquota e valor da retenção, garantindo a conformidade com a legislação.
- Validação do código do município de ocorrência da prestação do serviço.
- Quando aplicável, exigência de informações da obra de construção civil, com referência ao número do CEI ou CAEPF.
- Integração com o evento R-2020 (declaração do prestador), para cruzamento e consistência das informações prestadas por ambos os lados.
- Atualização automática da apuração previdenciária mensal com base nas retenções informadas.
6.3 O R-2010 dentro do Filt
Após ter transmitido previamente o evento R-1000, será possível transmitir os demais eventos da Reinf. 
Para transmitir o R-2010, deverá acessar a rotina Processos » Arquivos Digitais » SPED Reinf e clique em ‘Novo'. Na nova tela, informe o período desejado, selecione o checkbox 'R-2010: Retenção contribuição previdenciária serviços tomados’ e clique em gerar.
Quando for redirecionado, será apresentado um grid com todas as notas fiscais tomadas com retenção de INSS:
[conteúdo visual omitido — ver página/tarefa original]
Para transmitir, basta selecionar o arquivo e clicar no botão à direita:
[conteúdo visual omitido — ver página/tarefa original]
Após a transmissão, a barra colorida à esquerda indicará o status do evento.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Após o envio do arquivo, é possível atualizar seu status clicando no botão:
[conteúdo visual omitido — ver página/tarefa original]
Por fim, após a transmissão com sucesso do evento, ao clicar no botão 'Download dos eventos selecionados', será disponibilizado para o usuário o arquivo de XML com o retorno da Receita Federal.
[conteúdo visual omitido — ver página/tarefa original]
7.0 Evento R-2055: Aquisição de Produtor Rural
O evento R-2055 - Aquisição de Produção Rural da EFD-Reinf é utilizado para declarar as aquisições de produção rural realizadas por pessoa jurídica junto a pessoa física ou segurado especial, com destaque para os tributos devidos sobre essas operações. Esse evento é obrigatório sempre que uma pessoa jurídica adquirir produtos agropecuários diretamente de produtores rurais não equiparados à pessoa jurídica. Nesses casos, há a obrigação de recolhimento do FUNRURAL (contribuição previdenciária patronal e do SENAR), calculado com base no valor bruto da comercialização.
7.1 Objetivo
Registrar as informações relativas à aquisição de produção rural de pessoa física ou segurado especial por parte de pessoa jurídica, com os devidos detalhamentos de valores e retenções previdenciárias previstas nos artigos 30, inciso IV e §1º, da Lei nº 8.212/91.
7.2 Validações e atualizações
- Validação do CPF do produtor rural adquirente com base nos dados cadastrais da nota.
- Verificação da obrigatoriedade de retenção do Funrural, conforme a natureza jurídica do vendedor e a classificação da produção.
- Validação do tipo de produtor (pessoa física, segurado especial ou cooperativa) e aplicação das respectivas regras de cálculo.
- Conferência da base de cálculo e alíquotas utilizadas para a contribuição do Funrural.
- Exigência do código do município de ocorrência da operação.
- Compatibilidade com as notas fiscais de entrada escrituradas no sistema.
- Atualização dos valores apurados na contribuição previdenciária mensal com base nas aquisições informadas.
- Integração com demais eventos da EFD-Reinf para consolidação da escrituração fiscal e previdenciária.
7.3 O R-2055 dentro do Filt
Após ter transmitido previamente o evento R-1000, será possível transmitir os demais eventos da Reinf. 
Para transmitir o R-2055, deverá acessar a rotina Processos » Arquivos Digitais » SPED Reinf e clique em ‘Novo'. Na nova tela, informe o período desejado, selecione o checkbox 'R-2055: Aquisição de Produção Rural’ e clique em gerar.
Quando for redirecionado, será apresentado um grid com todas as notas fiscais com retenção do Funrural:
Para transmitir, basta selecionar o arquivo e clicar no botão à direita e o comportamento do sistema segue a mesma lógica que o evento R-2010.
[conteúdo visual omitido — ver página/tarefa original]
8.0 Evento R-2099: Fechamento do Período
Esse evento indica que todos os eventos periódicos do contribuinte (para um determinado período de apuração) foram enviados e consolidados, e que a empresa está encerrando a escrituração daquele mês.
Principais características:
- Obrigatório para encerrar o período mensal.
- Após o envio, não é possível enviar ou retificar eventos daquele período sem antes reabrir com o R-2098.
- Gera as informações que serão transmitidas à DCTFWeb para apuração de tributos.
[conteúdo visual omitido — ver página/tarefa original]
9.0 Evento R-2098: Reabertura do Período
Esse evento é utilizado quando, após o envio do R-2099 (fechamento), percebe-se a necessidade de retificar, excluir ou incluir informações de eventos periódicos (como R-2010, R-2020 etc.).
Principais características:
- Permite reabrir um período de apuração que já havia sido fechado.
- Deve ser enviado antes da retificação dos eventos.
- É necessário refazer o fechamento (R-2099) após as correções.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2501
28/06/2025
Autor: Raquel Trombeta
 
