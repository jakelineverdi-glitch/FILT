---
confluence_page_id: 4987921460
confluence_versao: 6
titulo: "Operações » Tributação"
status: ativa
sincronizado_em: 2026-08-05T13:27:02
---

# Operações » Tributação

Objetivo
A rotina de cadastro de tributação tem como objetivo centralizar e organizar as regras tributárias aplicáveis aos itens, garantindo que os impostos sejam corretamente calculados nas operações fiscais, como emissão de notas fiscais e apurações tributárias. Essa funcionalidade permite configurar detalhes específicos de tributação, vinculados a itens e suas operações, de forma a atender às exigências legais e otimizar os processos contábeis e fiscais da empresa. 
Acesso
Cadastros » Operações » Tributação
Índice 
1.0 Pré-requisitos
Obrigatórios
Configurações » Fiscal » SPED Contribuições: Configurar as naturezas de crédito para definir nas tributações de entrada.
Cadastros » Operações » Operação Fiscal: Cadastrar os CFOPs que serão utilizados nas tributações.
Cadastros » Operações » Natureza de operação: Cadastrar as naturezas que serão utilizadas nas tributações e farão vínculo com a nota fiscal.
Não obrigatórios:
Cadastros » Fiscal » Observação Complementar: Cadastrar informações que serão geradas automaticamente nas “Observações complementares” dos documentos fiscais quando selecionada essa tributação.
Cadastros » Fiscal » Informação Complementar: Cadastrar informações que serão geradas automaticamente nas “Observações complementares” dos documentos fiscais quando selecionada essa tributação.
Cadastros » Cereais » Classificação Cereais: Utilizado nos Royalties para definir a classificação dos itens das notas que são emitidas através do romaneio. 
2.0 Seção ‘Tributação’
Nesta seção, o usuário irá configurar as regras gerais de tributação aplicáveis ao item. Os campos apresentados são os seguintes:
- Tipo de documento: Definir o tipo de documento fiscal ao qual a tributação será aplicada. Selecione a opção correspondente ao tipo de documento fiscal utilizado nas operações. Por exemplo, escolha "NF-e" para operações que envolvam Nota Fiscal Eletrônica.
- Opções existentes: NF-e e CT-e.
- Tributo: Determinar o tipo de imposto que será configurado na tributação. Os tributos que podem ser configurados nessa rotina são: IPI, ICMS, PIS/COFINS, ISS, Funrural, Retido, Royalties.
- Descrição: Fornecer uma descrição clara e objetiva sobre o tributo configurado. Insira uma descrição que facilite a identificação do imposto. Por exemplo: "ICMS para operações internas SP".
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção ‘Detalhe’
A configuração de detalhes varia conforme o tributo selecionado na seção anterior. Esta é a parte mais detalhada do cadastro e deve ser preenchida com atenção. A lista de tributação segue uma ordem de prioridade, sendo as regras mais específicas listadas no topo.
Ordem de busca: Durante a emissão de documentos fiscais, o sistema busca a tributação seguindo a ordem definida na lista. Regras mais específicas devem estar no topo, enquanto regras gerais devem ser posicionadas mais abaixo.
Alterar sequência: Para ajustar a ordem, clique no ícone de três linhas ao lado da linha desejada e arraste para a nova posição.
Adicionar tributação: Clique no botão "Adicionar tributação" para abrir a janela de configuração. Os campos apresentados dependerão do tributo selecionado.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Tributo ‘ICMS’
3.1.1 Aba “Condições”
- Operação: Define se a operação é de "entrada" ou "saída". Este campo não é obrigatório, pois é preenchido automaticamente ao selecionar o Tipo de Operação. Porém, se selecionar alguma opção, no campo “Tipo de operação” trará apenas as opções que condizem com essa informação. 
- Sequência: Campo desabilitado. Preenchido automaticamente após salvar a tributação. A sequência pode ser alterada arrastando a linha na lista de detalhes.
- Data inicial e Data final: Configurar o período de vigência da tributação. Informe as datas conforme a legislação aplicável. O preenchimento facilita quando ocorre uma alteração na legislação vigente, podendo criar a nota com antecedência, evitando erros na emissão de documentos futuros. 
- Perfil tributário: selecione a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de uma ou mais pessoas. O preenchimento desse campo deixa a linha de tributação mais especifica, buscando apenas para aquele tipo de pessoa que é indicada no perfil tributário. É possível selecionar mais de um perfil tributário nesse campo.
- NCM: Classificação fiscal do item, vinculada à tributação. Se informado deixa a tributação mais especifica, sendo utilizada apenas nos itens que possuem esse NCM. É possível escolher mais de uma opção nesse campo.
- Tipo de operação: campo obrigatório, caso tenha selecionado a operação no inicio do cadastro irá trazer operações referentes aquele tipo de operação de entrada ou saída. O vinculo do tipo de operação se encontra nas naturezas de operação, preenchendo apenas esse campo deixa a tributação “geral” então todas as naturezas que possuem esse vinculo irão buscar essa linha de tributação. É possível selecionar mais de um tipo de operação.
- Natureza de operação: informando esse campo deixa a linha da tributação mais específica, apenas as naturezas definidas receberão essa tributação. Porém, apenas as naturezas que possuem vínculo com o tipo de operação serão listadas para a busca. A natureza de operação é a primeira seleção na emissão da nota fiscal, então esse campo é vinculado diretamente ao documento fiscal. É possível escolher mais de uma natureza de operação. 
- UF Origem: apenas os estados definidos no campo irão receber essa tributação. É possível escolher mais de um estado.
- UF Destino: apenas os estados destinatários definidos no campo irão receber essa tributação. É possível escolher mais de um estado. 
- Manter dados após adicionar: se o campo for marcado sempre que clicar em “Adicionar” para salvar o detalhe da tributação, a janela é aberta automaticamente, facilitando o preenchimento das demais linhas dessa tributação.
[conteúdo visual omitido — ver página/tarefa original]
3.1.2 Aba “ICMS”
É um imposto estadual que incide sobre a circulação de mercadorias e sobre a prestação de serviços específicos, como transporte interestadual e intermunicipal e comunicação. O ICMS é recolhido em quase todas as etapas da cadeia produtiva, mas permite crédito tributário (o imposto pago em uma etapa pode ser descontado na seguinte). Alíquota varia conforme o estado e o produto. Por exemplo, itens essenciais podem ter alíquota reduzida, enquanto bens supérfluos têm alíquotas mais altas.
- Operação fiscal: essa informação é vinculada ao item, é possível cadastrar novas operações no “Cadastros » Operações » Operação fiscal”, nela são vinculados os CFOPs. A operação fiscal define o comportamento da tributação dos itens de uma NF: se pertencem à empresa de origem ou de destino, o pagamento, os lançamentos contábeis e movimentação física dos produtos.
- CST/CSOSN: informe o Código de Situação Tributária (CST) ou o Código de Situação da Operação no Simples Nacional (CSOSN), conforme o regime tributário aplicável ao item. Esse código identifica a forma como o ICMS será tratado na operação fiscal e determina que o detalhamento configurado será válido exclusivamente para as operações que utilizarem o CST ou CSOSN selecionado;
- Base de cálculo: o percentual de base de cálculo indica quanto do valor daquele item será tributado pelo ICMS. É um campo obrigatório e caso não possua informação (isento) deve ser preenchido com zero. 
- Base isentas: o percentual de base isentas indica quanto do valor daquele item será é isento do imposto de ICMS. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Base outras: o percentual de base outras indica quanto do valor daquele item não possui tributação, mas também não se comporta como isenção de ICMS, é apenas uma exclusão do valor do item que não sofre cobrança de imposto. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota: esse percentual é definido pelos órgãos estaduais e ele é aplicado no valor da base de cálculo, gerando o valor de ICMS referente os produtos da nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota FCP: referente o Fundo de Combate a Pobreza cobrada por alguns estados em determinados itens, através de outras informações esse percentual é utilizado para calcular o FCP da operação. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota interna destino: algumas operações interestaduais é necessário recolher o valor referente DIFAL, essa alíquota servirá para fazer esse calculo automaticamente pelo sistema na emissão do documento fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Diferencial alíquota: O principal objetivo do DIFAL é garantir que o estado de destino da mercadoria ou serviço receba parte do ICMS gerado na operação. Antes do DIFAL, apenas o estado de origem da mercadoria arrecadava o imposto, o que era considerado desigual, especialmente com o aumento do comércio eletrônico. Esse percentual será utilizado para calcular a DIFAL caso aquele item, operação e estado obrigar esse recolhimento. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Diferimento: é um benefício fiscal aplicado em algumas operações que envolvem o ICMS. O pagamento do imposto devido na operação inicial é "adiado" para um momento futuro, geralmente para a etapa subsequente da cadeia produtiva. Isso significa que o ICMS não é recolhido no momento da venda ou da prestação do serviço, mas sim em uma etapa posterior, quando ocorre outra operação que encerra o ciclo. A definição se o item e operação possui diferimento é realizada pelo estado de destino da mercadoria. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Percentual ICMS desonerado: O ICMS desonerado ocorre quando há uma isenção ou redução do imposto, total ou parcial, concedida pela legislação tributária. Nesse caso, o valor do ICMS deixa de ser cobrado em determinadas operações ou produtos, normalmente com o objetivo de incentivar setores econômicos, baratear produtos essenciais ou estimular a competitividade de algumas atividades. Esse campo deve ser informado apenas se a operação possui esse benefício fiscal. 
Embora o imposto não seja cobrado, a operação deve ser registrada de forma a evidenciar a desoneração e atender às exigências fiscais.
- Motivo desoneração: informar um dos motivos de desoneração listados pela receita federal, essa informação será preenchida na nota fiscal.
- Desconta financeiro desonerado: ao marcar este campo, o valor calculado do ICMS desonerado será abatido do total do documento fiscal, resultando em uma nota fiscal com valor inferior ao total dos produtos.
- Calcular desonerado por dentro: ao marcar este campo, o valor calculado do ICMS desonerado irá realizar a fórmula obrigatória de alguns estados onde faz o cálculo por dentro do imposto. O cálculo por dentro e por fora dos impostos determina como o valor do imposto será calculado em relação à base tributável, influenciando o valor final da operação. Por fora (padrão do sistema): O desonerado será calculado sobre a base de cálculo definida, sem considerar o próprio imposto como parte da base. Deixar campo desmarcado. Por dentro: Ao marcar esta opção, o sistema ajustará a base de cálculo para incluir o valor do desonerado no cálculo, semelhante ao que ocorre com o ICMS em algumas operações. Fórmula utilizada: vICMSDeson = Preço_NF * (1 - (AlíqN * (1 - pRedBC))) / (1 - AlíqN) - Preço NF
- Exemplo:
- Cálculo do ICMS desonerado - vICMSDeson = Preço_NF * (1 - (AlíqN * (1 - pRedBC))) / (1 - AlíqN) - Preço NF
vICMSDeson = 1.000,00 * (1 - (0,17 * (1 – 0,882353))) / (1 – 0,17) – 1.000,00
vICMSDeson = 1.000,00 * (1 - (0,17 * 0,117647)) / 0,83) – 1.000,00
vICMSDeson = 1.000,00 * (1 - 0,02) / 0,83 – 1.000,00
vICMSDeson = 1.000,00 * 0,98 / 0,83 – 1.000,00
vICMSDeson = 980,00 / 0,83 – 1.000,00
vICMSDeson = 1.180,72 – 1.000,00
vICMSDeson = 180,72.
- Soma IPI na base: quando este campo está marcado, o valor calculado do IPI será incluído na base de cálculo do ICMS. Isso significa que o ICMS será calculado sobre o valor total da operação, que inclui o valor dos produtos somado ao valor do IPI.
- Soma frete na base: quando este campo está marcado, o valor do frete informado será adicionado à base de cálculo do ICMS. Dessa forma, o imposto será calculado sobre o valor total da operação, incluindo o valor dos produtos e o valor do frete.
- Soma despesas acessórias na base: ao marcar esse campo, o valor informado como despesas acessórias será adicionado à base de cálculo do ICMS. Isso significa que o imposto será calculado considerando o valor total dos produtos acrescido das despesas acessórias.
- Soma seguro na base: Ao marcar este campo, o valor informado do seguro será incluído na base de cálculo do ICMS. Assim, o imposto será calculado com base no valor total dos produtos somado ao valor do seguro.
- Soma ICMS ST no total da nota: marcando esse campo, o valor calculado do ICMS Substituição Tributária (ST) será incorporado ao total do documento fiscal, ajustando o valor final da nota fiscal.
- Calcular DIFAL por dentro: O cálculo por dentro e por fora dos impostos determina como o valor do imposto será calculado em relação à base tributável, influenciando o valor final da operação. Por fora (padrão do sistema): O DIFAL será calculado sobre a base de cálculo definida, sem considerar o próprio imposto como parte da base. Deixar campo desmarcado. Por dentro: Ao marcar esta opção, o sistema ajustará a base de cálculo para incluir o valor do DIFAL no cálculo, semelhante ao que ocorre com o ICMS em algumas operações. Marcar o campo.
Diferença entre cálculo por dentro e por fora:
Cálculo por fora (regra geral): O imposto é calculado sobre a base de cálculo, sem que o próprio valor do imposto seja incluído nessa base. Esse método é mais direto e transparente.
Fórmula básica: Imposto = Base de cálculo × Alíquota 
Exemplo:
Base de cálculo: R$ 1.000,00
Alíquota: 18%
Imposto = R$ 1.000,00 × 18% = R$ 180,00
Cálculo por dentro: O imposto integra sua própria base de cálculo, ou seja, o valor do imposto está "embutido" no preço final. Isso ocorre no ICMS, onde o próprio imposto compõe a base de cálculo, tornando o cálculo mais complexo.
Fórmula básica: Imposto = (Base de cálculo / (1 - Alíquota)) × Alíquota
Exemplo:
- Base de cálculo "inicial": R$ 1.000,00
- Alíquota: 18%
- Base de cálculo "ajustada" = R$ 1.000,00 ÷ (1 - 0,18) = R$ 1.219,51
- Imposto = R$ 1.219,51 × 18% = R$ 219,51
- Credita ICMS: Essa caixa de seleção somente será disponibilizada quando o CST selecionado for o 10. Essa opção serve para os usuários que tomam crédito de ICMS regular de notas fiscais de entrada com substituição tributária. Dessa forma, se marcado, o sistema considerará o ICMS normal na apuração como crédito, e ao deixar de marcá-la, caso a nota possua valores de ICMS regular, estes serão exibidos, mas não considerados na apuração. Independente da caixa de seleção estar marcada ou não, a apuração de ICMS ST não sofre nenhuma interferência.
- Observação Complementar C195: permite incluir informações adicionais na nota fiscal, conforme exigências específicas da legislação estadual. A observação registrada será exportada para o campo correspondente no SPED Fiscal, garantindo a conformidade com as obrigações fiscais. As observações complementares devem ser previamente configuradas no sistema, acessando o menu “Cadastros » Fiscal » Observação Complementar”. Ao preencher o campo de observação complementar na nota fiscal, outros campos relacionados (não obrigatórios) serão habilitados abaixo, permitindo maior detalhamento, caso necessário.
- Código ajuste: refere-se a um código estabelecido pela Receita Federal, utilizado para detalhar outras obrigações tributárias, ajustes ou informações adicionais relacionadas aos valores do documento fiscal no registro C195 do SPED Fiscal. O código de ajuste é aplicado para registrar situações específicas que possam impactar ou não o cálculo do imposto, como: Correções de valores, compensações tributárias, exclusões ou inclusões de valores relacionados ao ICMS ou outras operações fiscais. Os códigos de ajuste são definidos em tabelas padronizadas pela Receita Federal ou pelos estados, e sua aplicação deve seguir a legislação fiscal vigente. Em alguns casos, o ajuste pode modificar o valor final do imposto (como em uma exclusão de base de cálculo). Em outros, serve apenas para detalhamento informativo, sem alteração nos cálculos.
- Descrição complemento do ajuste doc. fiscal: deve ser preenchido com uma descrição detalhada sempre que forem informados códigos genéricos de ajuste no documento fiscal. A descrição complementar serve para esclarecer o motivo e a natureza do ajuste, especialmente quando o código selecionado não for autoexplicativo.
- Base de cálculo do ICMS: deve ser preenchido com o valor em percentual que representa a base de cálculo para o ICMS, conforme as regras fiscais específicas da operação. A base de cálculo é o montante sobre o qual a alíquota do ICMS será aplicada.
- Alíquota de ICMS: deve ser informada a alíquota percentual do ICMS que será aplicada sobre a base de cálculo. A alíquota pode variar de acordo com a operação e o estado, sendo utilizada para calcular o valor do imposto devido.
- Outros valores: Este campo, em reais, é destinado para informar outros valores que possam impactar a apuração do ICMS, mas que não fazem parte da base de cálculo direta. Esses valores podem incluir descontos, acréscimos ou ajustes específicos que alteram o valor final do ICMS a ser apurado, sem modificar a base de cálculo diretamente.
Ao finalizar o preenchimento clique em “Adicionar” para a tributação ser inserida na última colocação da lista, caso necessário “arraste” a linha na sequência correta. 
[conteúdo visual omitido — ver página/tarefa original]
3.2 Tributo ‘PIS/COFINS’
3.2.1 Aba “Condições”
- Operação: Define se a operação é de "entrada" ou "saída". Este campo não é obrigatório, pois é preenchido automaticamente ao selecionar o Tipo de Operação. Porém, se selecionar alguma opção, no campo “Tipo de operação” trará apenas as opções que condizem com essa informação. 
- Sequência: Campo desabilitado. Preenchido automaticamente após salvar a tributação. A sequência pode ser alterada arrastando a linha na lista de detalhes.
- Data inicial e Data final: Configurar o período de vigência da tributação. Informe as datas conforme a legislação aplicável. O preenchimento facilita quando ocorre uma alteração na legislação vigente, podendo criar a nota com antecedência, evitando erros na emissão de documentos futuros. 
- Perfil tributário: selecione a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de uma ou mais pessoas. O preenchimento desse campo deixa a linha de tributação mais especifica, buscando apenas para aquele tipo de pessoa que é indicada no perfil tributário. É possível selecionar mais de um perfil tributário nesse campo.
- NCM: Classificação fiscal do item, vinculada à tributação. Se informado deixa a tributação mais especifica, sendo utilizada apenas nos itens que possuem esse NCM. É possível escolher mais de uma opção nesse campo.
- Tipo de operação: campo obrigatório, caso tenha selecionado a operação no inicio do cadastro irá trazer operações referentes aquele tipo de operação de entrada ou saída. O vinculo do tipo de operação se encontra nas naturezas de operação, preenchendo apenas esse campo deixa a tributação “geral” então todas as naturezas que possuem esse vinculo irão buscar essa linha de tributação. É possível selecionar mais de um tipo de operação.
- Natureza de operação: informando esse campo deixa a linha da tributação mais específica, apenas as naturezas definidas receberão essa tributação. Porém, apenas as naturezas que possuem vinculo com o tipo de operação serão listadas para a busca. A natureza de operação é a primeira seleção na emissão da nota fiscal, então esse campo é vinculado diretamente ao documento fiscal. É possível escolher mais de uma natureza de operação. 
- UF Origem: apenas os estados definidos no campo irão receber essa tributação. É possível escolher mais de um estado.
- UF Destino: apenas os estados destinatários definidos no campo irão receber essa tributação. É possível escolher mais de um estado. 
- Manter dados após adicionar: se o campo for marcado sempre que clicar em “Adicionar” para salvar o detalhe da tributação, a janela é aberta automaticamente, facilitando o preenchimento das demais linhas dessa tributação.
[conteúdo visual omitido — ver página/tarefa original]
3.2.2 Aba “PIS/COFINS”
São contribuições federais destinadas ao financiamento da seguridade social (saúde, previdência e assistência social). Existem dois regimes de apuração: Cumulativo: Alíquota menor (PIS: 0,65% e COFINS: 3%), mas não há possibilidade de crédito tributário e Não cumulativo: Alíquota maior (PIS: 1,65% e COFINS: 7,6%), mas permite crédito tributário.
- CST/CSOSN: informe o Código de Situação Tributária (CST), conforme o regime tributário aplicável ao item. Esse código identifica a forma como o PIS/COFINS será tratado na operação fiscal e determina que o detalhamento configurado será válido exclusivamente para as operações que utilizarem o CST selecionado;
- Base de cálculo: o percentual de base de cálculo indica quanto do valor daquele item será tributado pelo PIS/COFINS. É um campo obrigatório e caso não possua informação (isento) deve ser preenchido com zero. 
- Alíquota PIS: esse percentual é definido pela federação e ele é aplicado no valor da base de cálculo, gerando o valor de PIS/COFINS referente os produtos da nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. Permite o cadastro de até 4 casas decimais.
- Alíquota COFINS: esse percentual é definido pela federação e ele é aplicado no valor da base de cálculo, gerando o valor de PIS/COFINS referente os produtos da nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. Permite o cadastro de até 4 casas decimais.
- Conversão base quantidade: a base de quantidade na apuração de PIS/COFINS é utilizada em situações onde o tributo é calculado com base em uma unidade de medida específica (como peças, litros, quilos, etc.) em vez de ser calculado sobre o valor monetário da operação. Em alguns setores ou produtos, o PIS/COFINS pode ser apurado considerando a quantidade de unidades do produto comercializado, em vez de ser feito sobre o valor da venda. A base de quantidade serve para converter essa unidade de medida em uma base que permita calcular o valor do tributo devido, de acordo com o valor por unidade de produto ou serviço.
- Valor PIS: informar a o valor da alíquota em reais a ser aplicado no campo conversão da base.
- Valor COFINS: informar a o valor da alíquota em reais a ser aplicado no campo conversão da base.
- Código da contribuição apurada: campo fica visível na tributação apenas quando selecionado uma operação do tipo saída, utilizado para identificar qual o regime de apuração e a natureza da contribuição que está sendo calculada e informada no SPED Contribuições. É fundamental para a correta classificação das operações tributárias e para garantir que o PIS e COFINS sejam apurados de acordo com as regras fiscais aplicáveis.
- Configuração do tipo de crédito: campo fica visível na tributação apenas quando selecionado uma operação do tipo entrada, deve ser informado os tipos de créditos permitidos na rotina Configurações » Fiscal » SPED Contribuições. Essa informação é apresentada no SPED Contribuições e é necessária para identificar que tipo de crédito está sendo utilizado pela empresa. 
- Natureza de crédito: campo fica visível na tributação apenas quando selecionado uma operação do tipo entrada, é apresentada no SPED Contribuições e é necessária para identificar qual a natureza de crédito está sendo utilizado pela empresa. 
- Soma frete na base: quando este campo está marcado, o valor do frete informado será adicionado à base de cálculo do PIS/COFINS. Dessa forma, o imposto será calculado sobre o valor total da operação, incluindo o valor dos produtos e o valor do frete.
- Soma ICMS-ST base: quando este campo está marcado, o valor calculado do ICMS-ST será incluído na base de cálculo do PIS/COFINS. Isso significa que o PIS/COFINS será calculado sobre o valor total da operação, que inclui o valor dos produtos somado ao valor do ICMS-ST.
- Soma Despesas Acessórias na Base: ao marcar esse campo, o valor informado como despesas acessórias será adicionado à base de cálculo do PIS/COFINS. Isso significa que o imposto será calculado considerando o valor total dos produtos acrescido das despesas acessórias.
- Soma IPI na base: quando este campo está marcado, o valor calculado do IPI será incluído na base de cálculo do PIS/COFINS. Isso significa que o PIS/COFINS será calculado sobre o valor total da operação, que inclui o valor dos produtos somado ao valor do IPI.
- Soma Seguro: Ao marcar este campo, o valor informado do seguro será incluído na base de cálculo do PIS/COFINS. Assim, o imposto será calculado com base no valor total dos produtos somado ao valor do seguro.
- Deduz ICMS da base: ao marcar esse campo o valor de ICMS calculado na operação é descontado da base de cálculo do PIS/COFINS. 
Ao finalizar o preenchimento clique em “Adicionar” para a tributação ser inserida na última colocação da lista, caso necessário “arraste” a linha na sequência correta. 
[conteúdo visual omitido — ver página/tarefa original]
3.3 Tributo ‘Funrural’
3.3.1 Aba “Condições”
- Operação: Define se a operação é de "entrada" ou "saída". Este campo não é obrigatório, pois é preenchido automaticamente ao selecionar o Tipo de Operação. Porém, se selecionar alguma opção, no campo “Tipo de operação” trará apenas as opções que condizem com essa informação. 
- Sequência: Campo desabilitado. Preenchido automaticamente após salvar a tributação. A sequência pode ser alterada arrastando a linha na lista de detalhes.
- Data inicial e Data final: Configurar o período de vigência da tributação. Informe as datas conforme a legislação aplicável. O preenchimento facilita quando ocorre uma alteração na legislação vigente, podendo criar a nota com antecedência, evitando erros na emissão de documentos futuros. 
- Perfil tributário: selecione a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de uma ou mais pessoas. O preenchimento desse campo deixa a linha de tributação mais especifica, buscando apenas para aquele tipo de pessoa que é indicada no perfil tributário. É possível selecionar mais de um perfil tributário nesse campo.
- NCM: Classificação fiscal do item, vinculada à tributação. Se informado deixa a tributação mais especifica, sendo utilizada apenas nos itens que possuem esse NCM. É possível escolher mais de uma opção nesse campo.
- Tipo de operação: campo obrigatório, caso tenha selecionado a operação no inicio do cadastro irá trazer operações referentes aquele tipo de operação de entrada ou saída. O vinculo do tipo de operação se encontra nas naturezas de operação, preenchendo apenas esse campo deixa a tributação “geral” então todas as naturezas que possuem esse vinculo irão buscar essa linha de tributação. É possível selecionar mais de um tipo de operação.
- Natureza de operação: informando esse campo deixa a linha da tributação mais específica, apenas as naturezas definidas receberão essa tributação. Porém, apenas as naturezas que possuem vinculo com o tipo de operação serão listadas para a busca. A natureza de operação é a primeira seleção na emissão da nota fiscal, então esse campo é vinculado diretamente ao documento fiscal. É possível escolher mais de uma natureza de operação. 
- UF Origem: apenas os estados definidos no campo irão receber essa tributação. É possível escolher mais de um estado.
- UF Destino: apenas os estados destinatários definidos no campo irão receber essa tributação. É possível escolher mais de um estado. 
- Manter dados após adicionar: se o campo for marcado sempre que clicar em “Adicionar” para salvar o detalhe da tributação, a janela é aberta automaticamente, facilitando o preenchimento das demais linhas dessa tributação.
[conteúdo visual omitido — ver página/tarefa original]
3.3.2 Aba “Funrural”
O FUNRURAL (Fundo de Assistência ao Trabalhador Rural) é uma contribuição previdenciária destinada ao financiamento da seguridade social, mais especificamente à previdência dos trabalhadores rurais no Brasil. Ele incide sobre a receita bruta da comercialização da produção rural e é pago pelos produtores rurais e empresas que comercializam produtos rurais, como indústrias agrícolas.
É calculado com base na receita bruta da venda da produção rural. A alíquota varia conforme a categoria do contribuinte e a legislação vigente, mas, em geral, ela é aplicada da seguinte forma:
Produtores rurais pessoa física: Normalmente, a alíquota do FUNRURAL para pessoa física é de 1,5% sobre a receita bruta da comercialização da produção.
Empresas rurais: As empresas geralmente pagam uma alíquota maior, que pode ser de 2,0% a 3,0% sobre a receita bruta da comercialização dos produtos.
3.3.2.1 Seção “Funrural RAT”
O RAT é uma contribuição que visa financiar o seguro de acidentes de trabalho, especificamente voltado para trabalhadores rurais. Ele é destinado a cobrir custos relacionados à previdência social no caso de acidentes de trabalho que envolvam riscos à saúde ou à segurança dos trabalhadores.
- Base de cálculo: o percentual de base de cálculo indica quanto do valor daquele item será tributado pelo RAT. É um campo obrigatório e caso não possua informação (isento) deve ser preenchido com zero. 
- Base isenta: o percentual de base isentas indica quanto do valor daquele item será é isento do RAT. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota Funrural RAT: esse percentual é definido pela federação e ele é aplicado no valor da base de cálculo, gerando o valor de RAT referente os produtos da nota fiscal. O campo já vem preenchido com a alíquota vigente para produtores rurais pessoa física, no valor de 0,10%, mas é possível realizar a alteração. 
[conteúdo visual omitido — ver página/tarefa original]
3.3.2.2 Seção “Funrural SENAR”
O SENAR é uma contribuição destinada a financiar o Serviço Nacional de Aprendizagem Rural, que promove a qualificação e a formação profissional dos trabalhadores e empresários do setor rural.
- Base de cálculo: o percentual de base de cálculo indica quanto do valor daquele item será tributado pelo SENAR. É um campo obrigatório e caso não possua informação (isento) deve ser preenchido com zero. 
- Base isenta: o percentual de base isentas indica quanto do valor daquele item será é isento do SENAR. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota Funrural SENAR: esse percentual é definido pela federação e ele é aplicado no valor da base de cálculo, gerando o valor de SENAR referente os produtos da nota fiscal. O campo já vem preenchido com a alíquota vigente para produtores rurais pessoa física, no valor de 0,20%, mas é possível realizar a alteração. 
[conteúdo visual omitido — ver página/tarefa original]
3.3.2.3 Seção “Funrural Contrib. Previdenciária (CP)”
A Contribuição Previdenciária (CP) dentro do contexto do FUNRURAL é um dos encargos que os produtores rurais devem pagar para financiar a previdência social e garantir que os trabalhadores rurais tenham acesso aos benefícios da seguridade social, como aposentadoria, pensão por morte, auxílio-doença, entre outros.
- Base de cálculo: o percentual de base de cálculo indica quanto do valor daquele item será tributado pelo CP. É um campo obrigatório e caso não possua informação (isento) deve ser preenchido com zero. 
- Base isenta: o percentual de base isentas indica quanto do valor daquele item será é isento do CP. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota Funrural CP: esse percentual é definido pela federação e ele é aplicado no valor da base de cálculo, gerando o valor de CP referente os produtos da nota fiscal. O campo já vem preenchido com a alíquota vigente para produtores rurais pessoa física, no valor de 1,20%, mas é possível realizar a alteração. 
[conteúdo visual omitido — ver página/tarefa original]
3.3.2.4 Seção “Mensagem”
- Código da mensagem: essa mensagem será inserida na nota fiscal quando utilizado um item e uma operação que possua essa tributação vinculada. Ela deve ser cadastrada na rotina Cadastros » Fiscal » Informação complementar e então ser vinculada. 
[conteúdo visual omitido — ver página/tarefa original]
Ao finalizar o preenchimento clique em “Adicionar” para a tributação ser inserida na última colocação da lista, caso necessário “arraste” a linha na sequência correta. 
3.4 Tributo ‘IPI’
3.4.1 Aba “Condições”
- Operação: Define se a operação é de "entrada" ou "saída". Este campo não é obrigatório, pois é preenchido automaticamente ao selecionar o Tipo de Operação. Porém, se selecionar alguma opção, no campo “Tipo de operação” trará apenas as opções que condizem com essa informação. 
- Sequência: Campo desabilitado. Preenchido automaticamente após salvar a tributação. A sequência pode ser alterada arrastando a linha na lista de detalhes.
- Data inicial e Data final: Configurar o período de vigência da tributação. Informe as datas conforme a legislação aplicável. O preenchimento facilita quando ocorre uma alteração na legislação vigente, podendo criar a nota com antecedência, evitando erros na emissão de documentos futuros. 
- Perfil tributário: selecione a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de uma ou mais pessoas. O preenchimento desse campo deixa a linha de tributação mais especifica, buscando apenas para aquele tipo de pessoa que é indicada no perfil tributário. É possível selecionar mais de um perfil tributário nesse campo.
- NCM: Classificação fiscal do item, vinculada à tributação. Se informado deixa a tributação mais especifica, sendo utilizada apenas nos itens que possuem esse NCM. É possível escolher mais de uma opção nesse campo.
- Tipo de operação: campo obrigatório, caso tenha selecionado a operação no inicio do cadastro irá trazer operações referentes aquele tipo de operação de entrada ou saída. O vinculo do tipo de operação se encontra nas naturezas de operação, preenchendo apenas esse campo deixa a tributação “geral” então todas as naturezas que possuem esse vinculo irão buscar essa linha de tributação. É possível selecionar mais de um tipo de operação.
- Natureza de operação: informando esse campo deixa a linha da tributação mais específica, apenas as naturezas definidas receberão essa tributação. Porém, apenas as naturezas que possuem vinculo com o tipo de operação serão listadas para a busca. A natureza de operação é a primeira seleção na emissão da nota fiscal, então esse campo é vinculado diretamente ao documento fiscal. É possível escolher mais de uma natureza de operação. 
- UF Origem: apenas os estados definidos no campo irão receber essa tributação. É possível escolher mais de um estado.
- UF Destino: apenas os estados destinatários definidos no campo irão receber essa tributação. É possível escolher mais de um estado. 
- Manter dados após adicionar: se o campo for marcado sempre que clicar em “Adicionar” para salvar o detalhe da tributação, a janela é aberta automaticamente, facilitando o preenchimento das demais linhas dessa tributação.
[conteúdo visual omitido — ver página/tarefa original]
3.4.2 Aba “IPI”
É um imposto federal que incide sobre produtos industrializados, nacionais ou importados. A alíquota varia conforme o tipo de produto e sua essencialidade. Por exemplo, itens de necessidade básica têm alíquota menor, enquanto bens de luxo têm alíquota maior. Empresas podem usar o crédito do IPI pago nas etapas anteriores.
- CST/CSOSN: informe o Código de Situação Tributária (CST), conforme o regime tributário aplicável ao item. Esse código identifica a forma como o PIS/COFINS será tratado na operação fiscal e determina que o detalhamento configurado será válido exclusivamente para as operações que utilizarem o CST selecionado;
- Base de cálculo: o percentual de base de cálculo indica quanto do valor daquele item será tributado pelo IPI. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota PIS: esse percentual é definido pela federação e ele é aplicado no valor da base de cálculo, gerando o valor de IPI referente os produtos da nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Código da mensagem: essa mensagem será inserida na nota fiscal quando utilizado um item e uma operação que possua essa tributação vinculada. Ela deve ser cadastrada na rotina Cadastros » Fiscal » Informação complementar e então ser vinculada. 
- Código enquadramento IPI: é uma informação obrigatória utilizada para classificar as operações relacionadas ao IPI. Esse código é aplicado no momento da emissão da nota fiscal e define o tratamento tributário que o produto ou operação receberá no âmbito do IPI, de acordo com a legislação vigente.
- Soma frete na base: quando este campo está marcado, o valor do frete informado será adicionado à base de cálculo do IPI. Dessa forma, o imposto será calculado sobre o valor total da operação, incluindo o valor dos produtos e o valor do frete.
- Soma Despesas Acessórias na Base: ao marcar esse campo, o valor informado como despesas acessórias será adicionado à base de cálculo do PIS/COFINS. Isso significa que o imposto será calculado considerando o valor total dos produtos acrescido das despesas acessórias.
- Soma Seguro: Ao marcar este campo, o valor informado do seguro será incluído na base de cálculo do PIS/COFINS. Assim, o imposto será calculado com base no valor total dos produtos somado ao valor do seguro.
- Deduz desconto na base: quando este campo está marcado, o valor de desconto não será incluso na base de IPI, sendo a base o valor líquido da operação. 
- Soma ICMS-ST base: quando este campo está marcado, o valor calculado do ICMS-ST será incluído na base de cálculo do IPI. Isso significa que o IPI será calculado sobre o valor total da operação, que inclui o valor dos produtos somado ao valor do ICMS-ST.
Ao finalizar o preenchimento clique em “Adicionar” para a tributação ser inserida na última colocação da lista, caso necessário “arraste” a linha na sequência correta. 
[conteúdo visual omitido — ver página/tarefa original]
3.5 Tributo ‘ISS’
3.5.1 Aba “Condições”
- Operação: Define se a operação é de "entrada" ou "saída". Este campo não é obrigatório, pois é preenchido automaticamente ao selecionar o Tipo de Operação. Porém, se selecionar alguma opção, no campo “Tipo de operação” trará apenas as opções que condizem com essa informação. 
- Sequência: Campo desabilitado. Preenchido automaticamente após salvar a tributação. A sequência pode ser alterada arrastando a linha na lista de detalhes.
- Data inicial e Data final: Configurar o período de vigência da tributação. Informe as datas conforme a legislação aplicável. O preenchimento facilita quando ocorre uma alteração na legislação vigente, podendo criar a nota com antecedência, evitando erros na emissão de documentos futuros. 
- Perfil tributário: selecione a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de uma ou mais pessoas. O preenchimento desse campo deixa a linha de tributação mais especifica, buscando apenas para aquele tipo de pessoa que é indicada no perfil tributário. É possível selecionar mais de um perfil tributário nesse campo.
- NCM: Classificação fiscal do item, vinculada à tributação. Se informado deixa a tributação mais especifica, sendo utilizada apenas nos itens que possuem esse NCM. É possível escolher mais de uma opção nesse campo.
- Tipo de operação: campo obrigatório, caso tenha selecionado a operação no inicio do cadastro irá trazer operações referentes aquele tipo de operação de entrada ou saída. O vinculo do tipo de operação se encontra nas naturezas de operação, preenchendo apenas esse campo deixa a tributação “geral” então todas as naturezas que possuem esse vinculo irão buscar essa linha de tributação. É possível selecionar mais de um tipo de operação.
- Natureza de operação: informando esse campo deixa a linha da tributação mais específica, apenas as naturezas definidas receberão essa tributação. Porém, apenas as naturezas que possuem vinculo com o tipo de operação serão listadas para a busca. A natureza de operação é a primeira seleção na emissão da nota fiscal, então esse campo é vinculado diretamente ao documento fiscal. É possível escolher mais de uma natureza de operação. 
- UF Origem: apenas os estados definidos no campo irão receber essa tributação. É possível escolher mais de um estado.
- UF Destino: apenas os estados destinatários definidos no campo irão receber essa tributação. É possível escolher mais de um estado. 
- Manter dados após adicionar: se o campo for marcado sempre que clicar em “Adicionar” para salvar o detalhe da tributação, a janela é aberta automaticamente, facilitando o preenchimento das demais linhas dessa tributação.
[conteúdo visual omitido — ver página/tarefa original]
3.5.2 Aba “ISS”
É um imposto municipal que incide sobre a prestação de serviços. É cobrado em serviços definidos pela Lista de Serviços da Lei Complementar nº 116/2003. Alíquota varia de 2% a 5%, dependendo do município e do serviço prestado. O ISS não gera crédito tributário, diferentemente do ICMS.
- Operação fiscal: essa informação é vinculada ao item, é possível cadastrar novas operações no “Cadastros » Operações » Operação fiscal”, nela são vinculados os CFOPs. A operação fiscal define o comportamento da tributação do serviço.
- Base de cálculo: o percentual de base de cálculo indica quanto do valor daquele item será tributado pelo ISS. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota ISS: esse percentual é definido pelos órgãos municipais e ele é aplicado no valor da base de cálculo, gerando o valor de ISS referente os serviços da nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
Ao finalizar o preenchimento clique em “Adicionar” para a tributação ser inserida na última colocação da lista, caso necessário “arraste” a linha na sequência correta. 
[conteúdo visual omitido — ver página/tarefa original]
3.6 Tributo ‘Royalties’
3.6.1 Aba “Condições”
- Operação: Define se a operação é de "entrada" ou "saída". Este campo não é obrigatório, pois é preenchido automaticamente ao selecionar o Tipo de Operação. Porém, se selecionar alguma opção, no campo “Tipo de operação” trará apenas as opções que condizem com essa informação. 
- Sequência: Campo desabilitado. Preenchido automaticamente após salvar a tributação. A sequência pode ser alterada arrastando a linha na lista de detalhes.
- Data inicial e Data final: Configurar o período de vigência da tributação. Informe as datas conforme a legislação aplicável. O preenchimento facilita quando ocorre uma alteração na legislação vigente, podendo criar a nota com antecedência, evitando erros na emissão de documentos futuros. 
- Perfil tributário: selecione a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de uma ou mais pessoas. O preenchimento desse campo deixa a linha de tributação mais especifica, buscando apenas para aquele tipo de pessoa que é indicada no perfil tributário. É possível selecionar mais de um perfil tributário nesse campo.
- NCM: Classificação fiscal do item, vinculada à tributação. Se informado deixa a tributação mais especifica, sendo utilizada apenas nos itens que possuem esse NCM. É possível escolher mais de uma opção nesse campo.
- Tipo de operação: campo obrigatório, caso tenha selecionado a operação no inicio do cadastro irá trazer operações referentes aquele tipo de operação de entrada ou saída. O vinculo do tipo de operação se encontra nas naturezas de operação, preenchendo apenas esse campo deixa a tributação “geral” então todas as naturezas que possuem esse vinculo irão buscar essa linha de tributação. É possível selecionar mais de um tipo de operação.
- Natureza de operação: informando esse campo deixa a linha da tributação mais específica, apenas as naturezas definidas receberão essa tributação. Porém, apenas as naturezas que possuem vinculo com o tipo de operação serão listadas para a busca. A natureza de operação é a primeira seleção na emissão da nota fiscal, então esse campo é vinculado diretamente ao documento fiscal. É possível escolher mais de uma natureza de operação. 
- UF Origem: apenas os estados definidos no campo irão receber essa tributação. É possível escolher mais de um estado.
- UF Destino: apenas os estados destinatários definidos no campo irão receber essa tributação. É possível escolher mais de um estado. 
- Classificação do cereal: deve ser cadastrada na rotina Cadastros » Cereais » Classificação Cereais, onde será definido uma classificação para os itens que irão receber esse tributo. 
- Manter dados após adicionar: se o campo for marcado sempre que clicar em “Adicionar” para salvar o detalhe da tributação, a janela é aberta automaticamente, facilitando o preenchimento das demais linhas dessa tributação.
[conteúdo visual omitido — ver página/tarefa original]
3.6.2 Aba “Royalties”
Royalties são compensações financeiras pagas aos detentores dos direitos de propriedade intelectual sobre as tecnologias utilizadas nas sementes, como: Melhoramento genético (cultivares com características superiores) e Tecnologias transgênicas (resistência a pragas, tolerância a herbicidas, etc.). Quando o produtor adquire sementes certificadas, o valor dos royalties já está embutido no preço da semente. Em alguns casos, é exigido o pagamento de royalties na venda dos grãos produzidos com sementes protegidas, principalmente se: O produtor utilizou sementes salvas (replantio de sementes colhidas) e/ou o contrato de uso da tecnologia da semente prevê essa cobrança. 
Os royalties são pagos porque o desenvolvimento dessas tecnologias envolve altos investimentos em pesquisa e inovação, e os direitos sobre as sementes são protegidos por leis de propriedade intelectual e patentes.
- Base de cálculo: o percentual de base de cálculo indica quanto do valor daquele item terá cobrança de Royalties. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Base outras: o percentual de base outras indica quanto do valor daquele item não possui tributação, é apenas uma exclusão do valor do item que não sofre cobrança de Royalties. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota: esse percentual é aplicado no valor da base de cálculo, gerando o valor de Royalties referente os produtos da nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero.
- Informação complementar: essa mensagem será inserida na nota fiscal quando utilizado um item e uma operação que possua essa tributação vinculada. Ela deve ser cadastrada na rotina Cadastros » Fiscal » Informação complementar e então ser vinculada. 
Ao finalizar o preenchimento clique em “Adicionar” para a tributação ser inserida na última colocação da lista, caso necessário “arraste” a linha na sequência correta. 
[conteúdo visual omitido — ver página/tarefa original]
3.7 Tributo ‘Retidos’
3.7.1 Aba “Condições”
- Operação: Define se a operação é de "entrada" ou "saída". Este campo não é obrigatório, pois é preenchido automaticamente ao selecionar o Tipo de Operação. Porém, se selecionar alguma opção, no campo “Tipo de operação” trará apenas as opções que condizem com essa informação. 
- Sequência: Campo desabilitado. Preenchido automaticamente após salvar a tributação. A sequência pode ser alterada arrastando a linha na lista de detalhes.
- Data inicial e Data final: Configurar o período de vigência da tributação. Informe as datas conforme a legislação aplicável. O preenchimento facilita quando ocorre uma alteração na legislação vigente, podendo criar a nota com antecedência, evitando erros na emissão de documentos futuros. 
- Perfil tributário: selecione a categorização ou configuração utilizada para identificar e agrupar as particularidades fiscais e tributárias de uma ou mais pessoas. O preenchimento desse campo deixa a linha de tributação mais especifica, buscando apenas para aquele tipo de pessoa que é indicada no perfil tributário. É possível selecionar mais de um perfil tributário nesse campo.
- NCM: Classificação fiscal do item, vinculada à tributação. Se informado deixa a tributação mais especifica, sendo utilizada apenas nos itens que possuem esse NCM. É possível escolher mais de uma opção nesse campo.
- Tipo de operação: campo obrigatório, caso tenha selecionado a operação no inicio do cadastro irá trazer operações referentes aquele tipo de operação de entrada ou saída. O vinculo do tipo de operação se encontra nas naturezas de operação, preenchendo apenas esse campo deixa a tributação “geral” então todas as naturezas que possuem esse vinculo irão buscar essa linha de tributação. É possível selecionar mais de um tipo de operação.
- Natureza de operação: informando esse campo deixa a linha da tributação mais específica, apenas as naturezas definidas receberão essa tributação. Porém, apenas as naturezas que possuem vinculo com o tipo de operação serão listadas para a busca. A natureza de operação é a primeira seleção na emissão da nota fiscal, então esse campo é vinculado diretamente ao documento fiscal. É possível escolher mais de uma natureza de operação. 
- UF Origem: apenas os estados definidos no campo irão receber essa tributação. É possível escolher mais de um estado.
- UF Destino: apenas os estados destinatários definidos no campo irão receber essa tributação. É possível escolher mais de um estado. 
- Classificação do cereal: deve ser cadastrada na rotina Cadastros » Cereais » Classificação Cereais, onde será definido uma classificação para os itens que irão receber esse tributo. 
- Manter dados após adicionar: se o campo for marcado sempre que clicar em “Adicionar” para salvar o detalhe da tributação, a janela é aberta automaticamente, facilitando o preenchimento das demais linhas dessa tributação.
[conteúdo visual omitido — ver página/tarefa original]
3.7.2 Aba “Retido”
Os impostos retidos na fonte de uma nota fiscal são tributos que o tomador do serviço (quem contrata) desconta e recolhe diretamente ao governo em nome do prestador do serviço (quem emite a nota fiscal). Essa prática garante que os impostos sejam pagos de forma correta e no momento do pagamento da nota fiscal.
1. IRPJ (Imposto de Renda da Pessoa Jurídica): Imposto federal que incide sobre o lucro das empresas. É retido na prestação de serviços de pessoas jurídicas, o tomador pode reter uma parte do valor da nota para pagamento do IRPJ, dependendo da atividade e do regime tributário.
2. IRRF (Imposto de Renda Retido na Fonte): Imposto federal que pode incidir sobre pagamentos feitos a pessoas físicas e, em alguns casos, a pessoas jurídicas. Retenção ocorre em algumas prestações de serviços, como consultorias e aluguéis.
3. INSS (Instituto Nacional do Seguro Social): Contribuição previdenciária federal destinada à aposentadoria e outros benefícios do INSS. É retido na prestação de serviços com mão de obra (como construção civil ou limpeza).
4. ISS (Imposto Sobre Serviços): Imposto municipal que incide sobre a prestação de serviços. É retido sempre que uma empresa presta serviços para outra localizada em um município que exige a retenção do ISS.
5. PIS (Programa de Integração Social): Contribuição federal destinada ao financiamento de benefícios sociais para trabalhadores. É retido na emissão de notas fiscais de serviços em algumas atividades econômicas, especialmente no regime de lucro presumido.
6. COFINS (Contribuição para o Financiamento da Seguridade Social): Contribuição federal, usada para custear a seguridade social, como saúde, previdência e assistência social. Assim como o PIS, ocorre na emissão de notas fiscais de serviços em algumas atividades econômicas.
7. CSLL (Contribuição Social sobre o Lucro Líquido): Contribuição federal calculada sobre o lucro das empresas, destinada a financiar a seguridade social. É retido na emissão de notas fiscais de serviços, dependendo da atividade e regime tributário.
Como funciona a retenção:
- O prestador emite a nota fiscal de serviços pelo valor bruto.
- O tomador do serviço calcula e desconta os impostos devidos (retenções) antes de pagar ao prestador.
- O tomador recolhe os valores retidos aos órgãos competentes, e o prestador pode utilizar os comprovantes para abatimento ou compensação.
- Base de cálculo IRPJ: o percentual de base de cálculo indica quanto do valor daquela operação será tributada pelo IRPJ. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota IRPJ: esse percentual é definido pelos órgãos federais e ele é aplicado no valor da base de cálculo, gerando o valor de IRPJ referente a nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Forma apuração IRPJ: selecione para definir a forma que é apurado esse imposto, se ele é pago mensal ou quinzenal, é um campo obrigatório.
- Código Receita Federal IRPJ: é um campo obrigatório e essa informação será utilizada para realizar a apuração dos impostos retidos. O código da Receita Federal é um identificador numérico usado para especificar a natureza do tributo ou contribuição que está sendo recolhido. Ele é fundamental para garantir que o pagamento seja alocado corretamente no sistema da Receita Federal, evitando erros ou cobranças indevidas.
- Base de cálculo IRRF: o percentual de base de cálculo indica quanto do valor daquela operação será tributada pelo IRRF. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota IRRF: esse percentual é definido pelos órgãos federais e ele é aplicado no valor da base de cálculo, gerando o valor de IRRF referente a nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Forma apuração IRRF: selecione para definir a forma que é apurado esse imposto, se ele é pago mensal ou quinzenal, é um campo obrigatório.
- Código Receita Federal IRRF: é um campo obrigatório e essa informação será utilizada para realizar a apuração dos impostos retidos. O código da Receita Federal é um identificador numérico usado para especificar a natureza do tributo ou contribuição que está sendo recolhido. Ele é fundamental para garantir que o pagamento seja alocado corretamente no sistema da Receita Federal, evitando erros ou cobranças indevidas.
- Base de cálculo INSS: o percentual de base de cálculo indica quanto do valor daquela operação será tributada pelo INSS. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota INSS: esse percentual é definido pelos órgãos federais e ele é aplicado no valor da base de cálculo, gerando o valor de INSSreferente a nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Forma apuração INSS: selecione para definir a forma que é apurado esse imposto, se ele é pago mensal ou quinzenal, é um campo obrigatório.
- Base de cálculo ISS: o percentual de base de cálculo indica quanto do valor daquela operação será tributada pelo ISS. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota ISS: esse percentual é definido pelos órgãos municipais e ele é aplicado no valor da base de cálculo, gerando o valor de ISS referente a nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Código Receita ISS: é um campo obrigatório e essa informação será utilizada para realizar a apuração do ISS. O código da Receita é um identificador numérico usado para especificar a natureza do ISS que está sendo recolhido. Ele é fundamental para garantir que o pagamento seja alocado corretamente no sistema do município, evitando erros ou cobranças indevidas.
- Base de cálculo PIS: o percentual de base de cálculo indica quanto do valor daquela operação será tributada pelo PIS. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota PIS: esse percentual é definido pelos órgãos federais e ele é aplicado no valor da base de cálculo, gerando o valor de PIS referente a nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Forma apuração PIS: selecione para definir a forma que é apurado esse imposto, se ele é pago mensal ou quinzenal, é um campo obrigatório.
- Código Receita Federal PIS: é um campo obrigatório e essa informação será utilizada para realizar a apuração dos impostos retidos. O código da Receita Federal é um identificador numérico usado para especificar a natureza do tributo ou contribuição que está sendo recolhido. Ele é fundamental para garantir que o pagamento seja alocado corretamente no sistema da Receita Federal, evitando erros ou cobranças indevidas.
- Base de cálculo COFINS: o percentual de base de cálculo indica quanto do valor daquela operação será tributada pelo COFINS. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota COFINS: esse percentual é definido pelos órgãos federais e ele é aplicado no valor da base de cálculo, gerando o valor de COFINS referente a nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Forma apuração COFINS: selecione para definir a forma que é apurado esse imposto, se ele é pago mensal ou quinzenal, é um campo obrigatório.
- Código Receita Federal COFINS: é um campo obrigatório e essa informação será utilizada para realizar a apuração dos impostos retidos. O código da Receita Federal é um identificador numérico usado para especificar a natureza do tributo ou contribuição que está sendo recolhido. Ele é fundamental para garantir que o pagamento seja alocado corretamente no sistema da Receita Federal, evitando erros ou cobranças indevidas.
- Base de cálculo CSLL: o percentual de base de cálculo indica quanto do valor daquela operação será tributada pelo CSLL. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Alíquota CSLL: esse percentual é definido pelos órgãos federais e ele é aplicado no valor da base de cálculo, gerando o valor de CSLL referente a nota fiscal. É um campo obrigatório e caso não possua informação deve ser preenchido com zero. 
- Forma apuração CSLL: selecione para definir a forma que é apurado esse imposto, se ele é pago mensal ou quinzenal, é um campo obrigatório.
- Código Receita Federal CSLL: é um campo obrigatório e essa informação será utilizada para realizar a apuração dos impostos retidos. O código da Receita Federal é um identificador numérico usado para especificar a natureza do tributo ou contribuição que está sendo recolhido. Ele é fundamental para garantir que o pagamento seja alocado corretamente no sistema da Receita Federal, evitando erros ou cobranças indevidas.
Ao finalizar o preenchimento clique em “Adicionar” para a tributação ser inserida na última colocação da lista, caso necessário “arraste” a linha na sequência correta. 
[conteúdo visual omitido — ver página/tarefa original]
4.0 Base padrão
Na rotina de cadastro de tributação, existem tributações criadas com a informação Tributação Padrão, que contém os tributos já cadastrados para PIS/COFINS e IPI federais e para o ICMS dos estados Pará, Rio Grande do Norte, Piauí, Maranhão, Tocantins, Pernambuco, Minas Gerais, Bahia, Goiás, Mato Grosso do Sul, Mato Grosso, São Paulo, Santa Catarina, Rio Grande do Sul e Paraná. Além disso, o ICMS do Simples Nacional também já está cadastrado.
Essa base padrão foi criada para facilitar o processo de ativação e permite que o usuário faça uma cópia e ajuste a tributação conforme as necessidades específicas da empresa. É fundamental que o responsável pela área fiscal ou o contador valide as informações das tributações padrões antes de utilizá-las.
Para realizar uma cópia, basta acessar a tributação desejada, clicar no menu de três pontos no canto superior direito da tela e selecionar a opção "Copiar". É importante ressaltar que as tributações padrões não podem ser alteradas diretamente; qualquer modificação deve ser feita na cópia criada.
[conteúdo visual omitido — ver página/tarefa original]
Nesse mesmo menu 3 pontos, possui a opção de inativar o cadastro da tributação caso não for mais utilizado pela empresa.
Tributações fornecidas pela Viasoft:
[conteúdo visual omitido — ver página/tarefa original]
Tributações copiadas ou novas feitas pelo usuário:
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2501
13/01/2025
Autor: Marianne
2604
14/04/2026
Revisor: Raquel Trombeta
