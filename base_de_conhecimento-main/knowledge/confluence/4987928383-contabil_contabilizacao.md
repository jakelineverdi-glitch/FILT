---
confluence_page_id: 4987928383
confluence_versao: 4
titulo: "Contábil » Contabilização"
status: ativa
sincronizado_em: 2026-08-05T13:27:23
---

# Contábil » Contabilização

Objetivo
A rotina Configuração da Contabilização tem como objetivo central permitir o mapeamento e a vinculação das contas contábeis que serão utilizadas em todas as movimentações fiscais, financeiras, documentais e operacionais do sistema ERP. Por meio dessa tela, o usuário pode parametrizar de forma detalhada as contas de débito e crédito vinculadas ao plano de contas, assegurando que cada operação realizada no sistema seja refletida corretamente na contabilidade.
A rotina é utilizada principalmente pelos setores contábil e financeiro, que podem configurar contas relacionadas a impostos (ICMS, PIS, COFINS, IPI, ISS e retenções), operações fiscais, movimentações financeiras (baixas, renegociações, cheques, comissões), documentos (entradas e saídas) e apontamentos de atividades. Essa configuração garante que todos os lançamentos automáticos sejam realizados de forma padronizada e conforme as normas contábeis, eliminando erros manuais e otimizando a integração entre os módulos do ERP.
Ao centralizar essas definições, a rotina oferece maior controle e segurança nas informações contábeis, além de agilizar a apuração de resultados e a geração de demonstrativos financeiros, contribuindo diretamente para a confiabilidade dos dados e a eficiência dos processos internos da empresa.
---
Acesso
ERP » Configurações » Contábil » Contabilização
Pré-requisitos
Para a utilização da rotina Contabilização, é necessário que as seguintes configurações, cadastros e permissões estejam devidamente ajustadas no sistema, garantindo o correto funcionamento dos lançamentos e vínculos contábeis automáticos:
- 1.1 – Cadastro de Usuário e Permissões
Caminho: Cadastros » Usuários
Descrição: O usuário deve estar cadastrado com permissão de acesso ao módulo Contábil, incluindo as ações de visualizar, incluir, editar e excluir configurações de contabilização.
- 1.2 – Grupo de Usuários
Caminho: Cadastros » Grupos de Usuários
Descrição: O usuário deve estar vinculado a um grupo que possua acesso liberado ao módulo Contábil, permitindo operar a rotina e salvar configurações.
- 1.3 – Plano de Contas
Caminho: Cadastros » Contábil » Plano de Contas
Descrição: O plano de contas contábil precisa estar previamente configurado, contendo todas as contas sintéticas e analíticas que serão utilizadas nos vínculos de contabilização.
- 1.4 – Centros de Custo
Caminho: Cadastros » Contábil » Centro de Custo
Descrição: Devem estar cadastrados os centros de custo que serão utilizados na parametrização contábil, para correta distribuição dos lançamentos.
- 1.5 – Configuração Contábil
Caminho: Configurações » Contábil » Configurações
Descrição: É necessário configurar as regras de integração entre os módulos Fiscal, Financeiro e Contábil, garantindo que os lançamentos automáticos sejam gerados corretamente a partir das movimentações de origem. É a partir do que tiver cadastrado aqui nesta rotina que vai filtrar corretamente la no Configurações » Contábil » Contabilização
-  
Tela inicial
A tela Contabilização apresenta a listagem das configurações cadastradas para o controle contábil do sistema, permitindo visualizar, organizar e gerenciar diferentes modelos de contabilização.
- O campo Código exibe o número identificador único atribuído a cada configuração registrada.
- O campo Descrição mostra o nome ou título da contabilização, facilitando a identificação de cada padrão cadastrado.
- A coluna Ações contém o ícone de lixeira, que permite excluir o registro selecionado de forma individual.
- O campo Linhas por página define a quantidade de registros exibidos simultaneamente na tabela, podendo ser ajustado conforme a necessidade do usuário.
- O botão Novo, localizado no canto superior direito da tela, é utilizado para incluir uma nova regra de contabilização, possibilitando o cadastro de novos modelos conforme as regras contábeis da empresa.
[conteúdo visual omitido — ver página/tarefa original]
Tela secundária
Ao clicar no botão Novo na tela principal de Contabilização, é aberta uma tela secundária destinada ao cadastro ou edição das configurações contábeis.
Nessa tela, estão disponíveis os seguintes botões:
- O botão Novo permite incluir uma nova configuração dentro da contabilização, possibilitando o registro de informações adicionais ou específicas conforme a necessidade contábil.
- O botão Salvar é utilizado para gravar as informações inseridas ou alteradas, garantindo que os dados sejam armazenados no sistema.
- O ícone de três pontinhos representa um menu de ações, no qual está disponível a opção Excluir, que permite remover a configuração selecionada de forma definitiva.
1.0 Primeira Seção: Imposto
Informação: dentro da primeira seção, são exibidos 20 campos a serem preenchidos, cada um com suas características e finalidades específicas.
Cada campo possui regras próprias de preenchimento, podendo ser obrigatório ou opcional, conforme o tipo de configuração contábil que está sendo criada.
Esses campos permitem detalhar as informações necessárias para o correto vínculo das contas contábeis e para a definição dos parâmetros que serão utilizados nos lançamentos automáticos do sistema.
Campo 1: Configuração da Contabilização
Este campo é o ponto de partida da rotina de configuração de contabilização. Ele serve para definir os parâmetros gerais que serão aplicados aos tributos e operações financeiras configuradas nos demais campos da tela.
- Descrição: Neste campo, o usuário pode registrar informações adicionais sobre a configuração contábil, como observações internas, finalidade da configuração ou particularidades de aplicação.
-  O usuário deve preencher a descrição de forma clara e objetiva, podendo incluir o nome da configuração ou detalhes que ajudem a identificar o propósito daquela parametrização. Este campo é opcional e não afeta diretamente os lançamentos contábeis, mas ajuda no controle interno e na organização das configurações.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 2: Impostos (ICMS)
O campo Impostos é utilizado para definir as contas contábeis referentes ao ICMS, garantindo que o sistema registre corretamente os débitos e créditos deste tributo. Todos os campos puxam informações do Plano de Contas.
- ICMS a Recuperar Débito*:
- Obrigatório: Sim
- Descrição: Conta contábil onde será registrado o ICMS que a empresa tem direito a recuperar em compras e entradas de mercadorias. 
- O usuário deve selecionar do Plano de Contas a conta que representa o ICMS a recuperar. É um campo obrigatório, portanto, não é possível salvar a configuração sem preenchê-lo.
- ICMS Sobre Compras Crédito:
- Descrição: Conta contábil que registra o crédito de ICMS gerado sobre compras.
- O usuário deve vincular a conta de crédito adequada do Plano de Contas. Se não houver crédito de ICMS aplicado, o campo pode permanecer vazio.
- ICMS Sobre Vendas Débito:
- Descrição: Conta contábil que registra o débito de ICMS sobre vendas de mercadorias ou serviços.
- Selecionar a conta de débito correspondente no Plano de Contas. É opcional, mas essencial caso a empresa contabilize ICMS sobre vendas separadamente.
- ICMS a Recolher Crédito:
- Descrição: Conta contábil que registra o ICMS que deve ser recolhido ao fisco.
- O usuário deve selecionar a conta de crédito correta no Plano de Contas. Esse campo garante que o ICMS seja registrado como passivo e controlado para pagamento futuro.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 3: ICMS-ST (Substituição Tributária)
O campo ICMS-ST é usado para configurar as contas contábeis relacionadas ao ICMS de Substituição Tributária, ou seja, o ICMS que é recolhido antecipadamente pelo remetente da mercadoria, mas que impacta o comprador nas operações de entrada e saída. Todos os campos também puxam informações do Plano de Contas.
- ICMS-ST a Recuperar Débito*:
- Obrigatório: Sim
- Descrição: Conta contábil que registra o ICMS-ST recuperável em operações de entrada de mercadorias com substituição tributária.
- Selecionar a conta de débito do Plano de Contas que representa o ICMS-ST a recuperar. Campo obrigatório.
- ICMS-ST Sobre Vendas Débito:
- Descrição: Conta que registra o débito de ICMS-ST nas vendas.
- Selecionar a conta de débito do Plano de Contas para registrar o ICMS-ST incidente sobre vendas realizadas pela empresa.
- ICMS-ST Sobre Compras Crédito:
- Descrição: Conta que registra o crédito do ICMS-ST sobre compras de mercadorias sujeitas à substituição tributária.
- Selecionar a conta de crédito apropriada no Plano de Contas.
- ICMS-ST a Recolher Crédito:
- Descrição: Conta que registra o ICMS-ST que a empresa deve recolher ao fisco.
- Selecionar a conta de crédito correta no Plano de Contas para controlar o passivo referente ao ICMS-ST.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 4: PIS
O campo PIS é responsável pela configuração das contas contábeis relacionadas ao Programa de Integração Social (PIS), tributo federal incidente sobre o faturamento. Essa configuração garante que o sistema registre corretamente os débitos e créditos de PIS conforme as operações de compra e venda.
- PIS a Recuperar Débito*
- Obrigatório: Sim
- Descrição: Conta contábil destinada ao registro do valor de PIS a recuperar nas operações de entrada de mercadorias e serviços.
-  O usuário deve selecionar no Plano de Contas a conta correspondente ao PIS a recuperar. Este campo é obrigatório e essencial para o correto controle de créditos tributários.
- PIS Sobre Vendas Débito
- Descrição: Conta utilizada para o registro do PIS incidente sobre as vendas realizadas pela empresa.
-  Selecionar a conta de débito referente ao PIS sobre vendas. Caso a empresa não esteja sujeita à tributação sobre vendas, o campo pode ser deixado em branco.
- PIS Sobre Compras Crédito
- Descrição: Conta contábil utilizada para registrar o crédito de PIS sobre as compras de mercadorias ou serviços.
-  Vincular a conta de crédito adequada do Plano de Contas, garantindo que o crédito seja devidamente contabilizado.
- PIS a Recolher Crédito
- Descrição: Conta responsável por registrar o valor de PIS que deve ser recolhido ao fisco.
-  Selecionar a conta de crédito correspondente no Plano de Contas, permitindo o controle do passivo referente ao recolhimento do tributo.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 5: COFINS
O campo COFINS trata da configuração das contas contábeis referentes à Contribuição para o Financiamento da Seguridade Social (COFINS). Assim como o PIS, incide sobre o faturamento e requer controle detalhado para garantir a apuração correta.
- COFINS a Recuperar Débito*
- Obrigatório: Sim
- Descrição: Conta utilizada para o registro dos créditos de COFINS recuperáveis sobre operações de entrada.
-  O usuário deve selecionar no Plano de Contas a conta contábil que representa o COFINS a recuperar. Campo obrigatório para o correto aproveitamento de créditos fiscais.
- COFINS Sobre Vendas Débito
- Descrição: Conta destinada ao registro do débito de COFINS sobre o faturamento de vendas.
-  Selecionar a conta de débito correspondente no Plano de Contas, possibilitando o controle do imposto devido sobre as receitas da empresa.
- COFINS Sobre Compras Crédito
- Descrição: Conta utilizada para o registro do crédito de COFINS sobre as compras efetuadas.
-  Vincular a conta de crédito apropriada no Plano de Contas.
- COFINS a Recolher Crédito
- Descrição: Conta responsável por registrar o valor de COFINS a recolher ao fisco.
-  Selecionar no Plano de Contas a conta que representa o passivo do tributo a ser recolhido.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 6: IPI
O campo IPI é voltado para a configuração do Imposto sobre Produtos Industrializados, tributo federal incidente sobre operações de industrialização e circulação de produtos.
- IPI a Recuperar Débito*
- Obrigatório: Sim
- Descrição: Conta contábil utilizada para registrar o valor do IPI a recuperar em operações de entrada de produtos industrializados.
-  O usuário deve selecionar no Plano de Contas a conta de débito correspondente ao IPI a recuperar. Este campo é obrigatório.
- IPI Sobre Vendas Débito
- Descrição: Conta destinada ao registro do IPI incidente sobre as vendas realizadas.
-  Selecionar a conta de débito correspondente no Plano de Contas.
- IPI Sobre Compras Crédito
- Descrição: Conta utilizada para o registro do crédito de IPI sobre compras de produtos.
-  Selecionar a conta de crédito adequada.
- IPI a Recolher Crédito
- Descrição: Conta contábil que registra o valor de IPI a recolher ao fisco.
-  Vincular a conta de crédito que representa o passivo fiscal do imposto.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 7: ISS
O campo ISS é destinado à configuração do Imposto Sobre Serviços, de competência municipal, aplicado a empresas prestadoras de serviços.
- ISS Sobre Vendas Débito
- Descrição: Conta contábil responsável por registrar o valor do ISS incidente sobre os serviços prestados.
-  Selecionar a conta de débito correspondente no Plano de Contas.
- ISS a Recolher Crédito
- Descrição: Conta contábil utilizada para registrar o valor do ISS devido ao município.
-  Selecionar no Plano de Contas a conta de crédito que representa o passivo referente ao recolhimento do imposto.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 8: ISS Retenção
O campo ISS Retenção controla as contas contábeis relacionadas ao ISS retido na fonte, que ocorre quando o tomador do serviço é responsável pelo recolhimento do imposto.
- ISS Retido Débito
- Descrição: Conta contábil utilizada para registrar o valor do ISS retido na fonte, debitando o valor do imposto que foi retido pelo tomador.
-  Selecionar no Plano de Contas a conta de débito correspondente.
- ISS Retido Crédito
- Descrição: Conta utilizada para registrar o crédito referente ao ISS retido, representando o valor a ser compensado ou controlado.
-  Selecionar a conta de crédito apropriada no Plano de Contas.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 9: PIS Retenção
O campo PIS Retenção tem por objetivo configurar as contas contábeis para o controle do PIS retido na fonte, aplicável em determinadas operações de prestação de serviços.
- PIS Retido Débito
- Descrição: Conta utilizada para registrar o valor do PIS retido na fonte.
-  Selecionar no Plano de Contas a conta de débito correspondente ao valor retido.
- PIS Retido Crédito
- Descrição: Conta contábil destinada ao registro do crédito referente ao PIS retido, normalmente compensável ou abatido de valores futuros.
-  Selecionar a conta de crédito correspondente no Plano de Contas.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 10: COFINS Retenção
O campo COFINS Retenção serve para a configuração das contas contábeis responsáveis pelo controle da COFINS retida na fonte, tributo que, assim como o PIS, pode ser retido pelo tomador de serviços em operações específicas.
- COFINS Retido Débito
- Descrição: Conta utilizada para registrar o valor do COFINS retido na fonte, representando a dedução do valor a receber pela empresa prestadora.
-  Selecionar no Plano de Contas a conta de débito correspondente.
- COFINS Retido Crédito
- Descrição: Conta contábil utilizada para registrar o crédito referente ao COFINS retido, passível de compensação ou controle posterior.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 11: CSLL Retenção
O campo CSLL Retenção é utilizado para configurar as contas contábeis relacionadas à Contribuição Social sobre o Lucro Líquido (CSLL) retida na fonte. Essa retenção ocorre quando o tomador de serviços é responsável pelo recolhimento do tributo.
- CSLL Retido Débito
- Descrição: Conta destinada ao registro do valor da CSLL retida pelo tomador de serviços, representando a dedução do valor a receber pela empresa prestadora.
-  O usuário deve selecionar no Plano de Contas a conta de débito correspondente ao valor retido.
- CSLL Retido Crédito
- Descrição: Conta contábil utilizada para registrar o crédito referente à CSLL retida, permitindo o controle e eventual compensação do valor.
-  Selecionar no Plano de Contas a conta de crédito apropriada.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 12: IRPJ
O campo IRPJ é destinado à configuração das contas contábeis do Imposto de Renda Pessoa Jurídica, especialmente em situações de retenção na fonte sobre serviços prestados.
- IRPJ Retido Débito
- Descrição: Conta que registra o valor do IRPJ retido na fonte, representando o imposto que foi retido pelo contratante.
-  Selecionar no Plano de Contas a conta de débito correspondente.
- IRPJ Retido Crédito
- Descrição: Conta utilizada para o controle do crédito referente ao valor do IRPJ retido, permitindo futura compensação.
-  Vincular a conta de crédito apropriada no Plano de Contas.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 13: IRRF Retenção
O campo IRRF Retenção trata da configuração das contas relacionadas ao Imposto de Renda Retido na Fonte (IRRF), aplicável em operações em que há retenção de imposto sobre pagamentos de serviços.
- IRRF Retido Débito
- Descrição: Conta contábil utilizada para registrar o valor do IRRF retido na fonte, representando o desconto realizado sobre o valor bruto do pagamento.
-  Selecionar no Plano de Contas a conta de débito que representará o imposto retido.
- IRRF Retido Crédito
- Descrição: Conta destinada ao registro do crédito relativo ao IRRF retido, que poderá ser compensado futuramente.
-  Vincular a conta de crédito adequada.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 14: INSS Retenção
O campo INSS Retenção é utilizado para configurar as contas contábeis responsáveis pelo registro das retenções previdenciárias incidentes sobre serviços sujeitos à contribuição do INSS.
- INSS Retido Débito
- Descrição: Conta contábil onde é registrado o valor do INSS retido na fonte pelo tomador do serviço.
-  Selecionar no Plano de Contas a conta de débito correspondente ao valor retido.
- INSS Retido Crédito
- Descrição: Conta utilizada para registrar o crédito referente ao INSS retido, permitindo o controle e compensação na apuração previdenciária.
-  Selecionar a conta de crédito correspondente.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 15: FUNRURAL
O campo FUNRURAL refere-se à configuração das contas contábeis relacionadas à contribuição do Fundo de Assistência ao Trabalhador Rural (Funrural), incidente sobre a receita bruta da comercialização da produção rural.
- Funrural Rat a Recolher
- Descrição: Conta contábil utilizada para registrar o valor referente à contribuição RAT (Riscos Ambientais do Trabalho) incluída no Funrural.
-  Selecionar a conta de crédito apropriada no Plano de Contas.
- Funrural Senar a Recolher
- Descrição: Conta responsável por registrar o valor da contribuição destinada ao Serviço Nacional de Aprendizagem Rural (SENAR).
-  Selecionar a conta de crédito correspondente.
- Funrural Contribuição Previdenciária a Recolher
- Descrição: Conta contábil que registra a contribuição previdenciária incidente sobre a comercialização rural.
-  Selecionar no Plano de Contas a conta de crédito responsável por este recolhimento.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 16: Royalties
O campo Royalties permite a configuração das contas contábeis utilizadas para o controle dos valores de royalties a serem recolhidos, geralmente relacionados a direitos autorais, marcas ou patentes.
- Royalties a Recolher
- Descrição: Conta contábil utilizada para registrar o passivo referente ao valor de royalties que a empresa deve recolher.
-  O usuário deve selecionar no Plano de Contas a conta de crédito correspondente ao valor a ser pago.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 17: FCP – Fundo de Combate à Pobreza
O campo FCP é utilizado para configurar as contas contábeis relacionadas ao Fundo de Combate à Pobreza, tributo complementar do ICMS, incidente sobre determinadas operações de circulação de mercadorias.
- FCP a Recuperar Débito
- Descrição: Conta contábil que registra o valor do FCP recuperável em operações de entrada.
-  Selecionar no Plano de Contas a conta de débito correspondente.
- FCP s/ Vendas Débito
- Descrição: Conta destinada ao registro do valor do FCP incidente sobre vendas.
-  Vincular a conta de débito adequada.
- FCP s/ Compras Crédito
- Descrição: Conta contábil utilizada para registrar o crédito do FCP sobre as compras realizadas.
-  Selecionar a conta de crédito correspondente.
- FCP a Recolher Crédito
- Descrição: Conta responsável por registrar o valor de FCP devido ao fisco, controlando o passivo a ser recolhido.
-  Selecionar a conta de crédito no Plano de Contas.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 18: DIFAL – Diferencial de Alíquota
O campo DIFAL é responsável pela configuração das contas contábeis utilizadas para o controle do Diferencial de Alíquota do ICMS (DIFAL), aplicável nas operações interestaduais destinadas a consumidores finais.
- Difal a Débito
- Descrição: Conta utilizada para o registro do valor do DIFAL devido nas operações de entrada ou saída de mercadorias interestaduais.
-  Selecionar a conta de débito apropriada no Plano de Contas.
- Difal a Crédito
- Descrição: Conta responsável por registrar o crédito correspondente ao DIFAL, utilizado para controle contábil do imposto.
-  Selecionar a conta de crédito correspondente.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 19: Outros Débitos e Créditos
O campo Outros Débitos e Créditos tem a finalidade de concentrar configurações adicionais de contas contábeis relacionadas a tributos diversos, permitindo o controle de lançamentos complementares que não se enquadram nos demais campos.
- ICMS Débito: Conta utilizada para registrar débitos de ICMS diversos.
- ICMS ST Débito: Conta que registra débitos de ICMS-ST não contemplados nas operações principais.
- ICMS Crédito: Conta utilizada para créditos diversos de ICMS.
- ICMS ST Crédito: Conta contábil de créditos de ICMS-ST complementares.
- PIS Débito: Conta destinada ao registro de débitos diversos de PIS.
- PIS Crédito: Conta para créditos adicionais de PIS.
- COFINS Débito: Conta contábil utilizada para registrar débitos eventuais de COFINS.
- COFINS Crédito: Conta para o registro de créditos adicionais de COFINS.
- IPI Débito: Conta utilizada para débitos complementares de IPI.
- IPI Crédito: Conta utilizada para créditos complementares de IPI.

O usuário deve selecionar no Plano de Contas as contas adequadas para cada tributo, conforme a natureza do débito ou crédito que deseja contabilizar. Este campo permite flexibilidade para ajustes e contabilizações adicionais que possam surgir em situações específicas de apuração fiscal.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 20: Operação Fiscal
O campo Operação Fiscal permite configurar as contas contábeis que serão utilizadas para registrar as movimentações financeiras e contábeis relacionadas às operações fiscais do sistema.
O campo Operador Fiscal define o identificador da operação e é vinculado diretamente ao plano de contas. Ele é responsável por relacionar cada tipo de operação fiscal (como entrada, saída, devolução ou transferência) com as contas contábeis apropriadas.
Os campos Conta Débito e Conta Crédito são utilizados para definir, respectivamente, as contas que receberão o lançamento de débito e crédito na operação. Ambas as informações são puxadas do plano de contas e são essenciais para o correto registro contábil das transações fiscais.
Em seguida, os campos Débito CMV e Crédito CMV são utilizados para contabilizar automaticamente os lançamentos relacionados ao Custo das Mercadorias Vendidas (CMV). Assim como os anteriores, ambos os campos são vinculados ao plano de contas e garantem a correta apuração do resultado da operação.
[conteúdo visual omitido — ver página/tarefa original]
Ao lado do campo há um botão “Adicionar”, que permite incluir novas operações fiscais personalizadas. Ao clicar neste botão, é aberta uma modal com os seguintes campos:
- Operação Fiscal*: campo obrigatório que possibilita a seleção da operação fiscal cadastrada no sistema;
- Conta Débito* e Conta Crédito*: também obrigatórios, ambos vinculam as contas correspondentes do plano de contas que serão usadas na contabilização;
- Débito CMV e Crédito CMV: campos auxiliares que permitem vincular as contas relacionadas ao custo das mercadorias vendidas;
- Complemento: campo livre utilizado para observações ou descrições adicionais sobre a configuração da operação.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado. O campo Operação é o único que vai direcionar o usuário para a rotina de operação fiscal
2.0 Segunda Seção: Financeira
Dentro da seção Financeira, estão agrupados diversos campos que tratam das configurações contábeis relacionadas a movimentações financeiras da empresa, como baixas, renegociações, cheques, devoluções e comissões. Todos os campos dessa seção se integram ao plano de contas, garantindo que as operações financeiras tenham reflexo direto na contabilidade.
Informação: dentro da primeira seção, são exibidos 05 campos a serem preenchidos, cada um com suas características e finalidades específicas.
Campo 21: Baixa
O campo Baixa concentra as contas utilizadas para registrar os efeitos financeiros de operações que envolvem liquidação de títulos, juros, multas e descontos.
- O campo Juros Recebidos é utilizado para vincular a conta de receita referente aos juros recebidos de clientes. Já o campo Juros Pagos define a conta de despesa para os juros pagos a fornecedores ou instituições financeiras.
- Os campos Multa Recebida e Multas Pagas são utilizados, respectivamente, para registrar as receitas de multas aplicadas e as despesas decorrentes de multas pagas.
- Por fim, os campos Descontos Obtidos e Descontos Concedidos são usados para contabilizar os descontos obtidos em negociações de pagamentos e os descontos concedidos a clientes, garantindo a consistência dos registros financeiros.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 22:  Renegociação
O campo Renegociação agrupa os campos responsáveis por definir as contas contábeis relacionadas a operações de renegociação de títulos.
- O campo Conta Renegociação identifica a conta principal utilizada na contabilização das renegociações. Já as Contas Transitórias de Renegociação a Receber e a Pagar permitem o controle temporário das operações renegociadas, segregando os valores a receber e a pagar até sua efetiva liquidação.
- Os campos Provisão de Juros Recebidos e Provisão de Juros Pagos são utilizados para registrar as previsões contábeis de receitas e despesas financeiras que ainda não foram efetivadas.
- O campo Apropriação de Juros define a conta responsável pelo reconhecimento contábil dos juros provisionados no período.
- Por fim, os campos Conta Renegociação Multa e Conta Renegociação Desconto permitem o controle das penalidades e bonificações envolvidas nas renegociações, vinculando-as ao plano de contas.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 23: Cheques
O campo Cheques é destinado ao controle contábil das movimentações de cheques emitidos ou recebidos pela empresa.
- O campo Cheques Depositados registra a movimentação contábil referente aos cheques recebidos e depositados. O campo Cheques Devolvidos é utilizado para contabilizar cheques que foram devolvidos por falta de fundos ou outros motivos.
- Já o campo Cheques 2ª Apresentação é usado quando há reapresentação de cheques anteriormente devolvidos, garantindo o registro correto da operação no plano de contas.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 24: Devolução
O campo Devolução é responsável por definir as contas contábeis que serão utilizadas em operações de devolução de mercadorias.
- O campo Crédito de Devolução de Clientes é vinculado à conta contábil que representa o crédito gerado pela devolução de vendas.
- Já o campo Crédito de Devolução de Fornecedores se refere à conta de crédito gerada quando a empresa devolve mercadorias aos fornecedores. Ambos os campos asseguram a correta reversão das operações de compra e venda no registro contábil.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 25: Comissão
O campo Comissão contém os campos necessários para o registro contábil das despesas e provisões relacionadas a comissões pagas.
- O campo Conta Despesas Comissão define a conta contábil onde serão lançadas as despesas com comissões efetivamente pagas.
- O campo Provisão da Comissão é utilizado para registrar o valor das comissões a pagar, garantindo o reconhecimento contábil da obrigação antes do seu pagamento efetivo.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
3. Terceira Seção:  Documentos
A seção Documentos agrupa os campos que tratam das contas contábeis vinculadas a despesas acessórias, fretes, seguros e descontos, tanto nas operações de entrada quanto nas de saída de documentos fiscais.
Informação: dentro da primeira seção, são exibidos 02 campos a serem preenchidos, cada um com suas características e finalidades específicas.
Campo 26: Entrada
O campo Entrada permite configurar as contas relacionadas a custos adicionais em notas de entrada.
- O campo Despesas Acessórias registra despesas complementares associadas à compra, como embalagens ou taxas administrativas.
- Os campos Seguro a Pagar e Frete a Pagar definem as contas de passivo correspondentes a valores de seguro e frete assumidos pela empresa na aquisição de mercadorias.
- Por fim, o campo Descontos Recebidos representa as reduções concedidas pelos fornecedores e deve estar vinculado à conta contábil de receita financeira ou redutora de custo, conforme a política contábil da empresa.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Campo 27: Saída
O campo Saída (ou de despesas acessórias de venda) define as contas contábeis utilizadas nas operações de faturamento que envolvem custos adicionais ou benefícios financeiros.
- O campo Despesas Acessórias registra valores adicionais cobrados ao cliente na operação de venda.
- Os campos Frete a Receber e Seguro a Receber representam valores a serem recebidos de clientes relacionados ao transporte ou seguro de mercadorias. Todos os campos são vinculados ao plano de contas e asseguram o correto reflexo contábil dessas receitas.
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
4. Quarta Seção:  Apontamento de Atividades
O campo Apontamento de Atividades é utilizado para configurar as contas contábeis aplicáveis aos registros de atividades operacionais dentro do sistema.
Informação: dentro da primeira seção, são exibidos 01 campos a serem preenchidos, cada um com suas características e finalidades específicas.
Campo 27: Apontamento de Atividades
- O campo Conta de Débito define a conta onde será lançado o custo ou despesa relacionada à atividade executada, enquanto o campo Conta de Crédito é utilizado para a contrapartida do lançamento, geralmente vinculada à origem dos recursos.
No campo temos um ponto de interrogação, ao passar o mouse por cima o usuário consegue identificar a informação que consta referente ao campo.
- Conta de débito: “Informe a conta de débito padrão para a contabilização de atividades relacionadas a bens e lavouras. Esta conta geralmente é uma conta de custos (diretos ou indiretos), onde o valor do insumo ou serviço apontado será debitado. Exemplo: '1.1.4.01 - Custos Indiretos a Apropriar'.”
- Conta de crédito: “Informe a conta de crédito padrão para a contabilização de atividades relacionadas a bens e lavouras. Esta conta geralmente é uma conta de estoque, onde o valor do insumo ou serviço apontado será creditado, representando a baixa do item.”
[conteúdo visual omitido — ver página/tarefa original]
Consta no canto direito de cada opção uma setinha, ela serve para redirecionar o usuário para o campo de onde puxa as informações presentes no campo de preenchimento, no caso da conta crédito e débito esta puxando diretamente do plano de contas cadastrado.
Versão
Data
Autor/Revisor
2510
27/10/2025
Autor: Mayara Xavier Simões
