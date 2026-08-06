---
confluence_page_id: 4987938549
confluence_versao: 3
titulo: "Cereais » Contrato"
status: ativa
sincronizado_em: 2026-08-05T13:28:10
---

# Cereais » Contrato

Objetivo
Nesta rotina é possível emitir contratos de compra ou venda de grãos, permitindo que a empresa registre formalmente os acordos comerciais com produtores e clientes. Os contratos podem ser gerados com valor fixado previamente ou baseados na cotação vigente do dia da futura fixação. Além disso, o sistema permite o controle detalhado de saldos, acompanhando quantidades contratadas, já entregues e o saldo remanescente, com baixa automática conforme as notas fiscais de entrada ou saída são emitidas.
A tela também permite consultar, editar e cancelar contratos, mantendo o histórico de movimentações e garantindo rastreabilidade e segurança nas negociações. Funcionalidades como vinculação de itens, acompanhamento de datas de entrega, tipos de contrato e condições de pagamento fazem parte do processo, oferecendo apoio à gestão comercial e ao setor de faturamento.
Acesso
Processos » Cereais » Contrato
Índice 
1.0 Pré-requisitos
Para que você consiga incluir um novo contrato de compra ou venda de grãos no sistema, é importante garantir que alguns cadastros básicos já estejam prontos. Abaixo, segue o passo a passo com o que precisa ser feito antes:
- A natureza de operação define se o contrato será de entrada (compra) ou saída (venda). Também determina os CFOPs e o comportamento fiscal das notas que futuramente irão baixar esse contrato. 
- Onde fazer: ERP » Cadastros » Operações » Natureza de Operações.
- Modelo de contrato, esse cadastro define o layout e o texto padrão que o sistema irá usar quando você quiser gerar ou imprimir o contrato. Nele ficam configuradas as cláusulas e demais informações contratuais.
- Onde fazer: ERP » Cadastros » Cereais » Modelo de Contrato.
- Item (Produto) O sistema precisa saber qual produto (ex.: soja, milho, trigo, etc.) você está negociando no contrato. 
- Onde fazer: ERP » Cadastros » Itens » Item.
- Cotação (Somente se o contrato for por cotação), Se o contrato não tiver o valor fixado, tem a opção de contrato por valor de cotação então o sistema buscará o preço na cotação vigente no dia do faturamento. Por isso, você precisa garantir que a cotação esteja registrada no sistema.
- Onde fazer:
- Cadastro da Cotação:
ERP » Cadastros » Cereais » Cotação.
- Lançamento dos valores da cotação:
ERP » Processos » Cereais » Lançamento de Cotação.
- Ter acesso administrador ou usuário normal.
- Configuração de Contrato.
- Acesso ao menu Movimentações Fiscais, para emissão de notas.
- Cadastro de Tipo de Documento liberado para o segmento Produtor Rural (necessário para utilização do card Anexos).
2.0 Contrato
A tela de “Classificação Grãos” se apresenta da seguinte forma:
[conteúdo visual omitido — ver página/tarefa original]
- Código: Número sequencial interno gerado automaticamente pelo sistema para identificar o contrato. Esse código é exclusivo por base.
- Natureza de operação: Exibe a natureza de operação associada ao contrato (Exemplo: Compra de Produtor, Venda, etc.). Determina o tipo fiscal do contrato (entrada ou saída).
- Número Empresa: Número gerado automaticamente, seguindo o padrão da empresa (ex.: prefixo + data + sequencial). Este número é usado como referência formal e visível para o cliente.
- Número Terceiro: Campo opcional usado para armazenar um número de contrato de terceiros, caso a negociação tenha uma numeração de controle externa (exemplo: número fornecido por um cliente ou parceiro comercial).
- Data de Emissão: Data em que o contrato foi gerado no sistema.
- Pessoa: Nome da pessoa ou empresa (cliente, fornecedor, etc.) vinculada ao contrato.
Observação: Os contratos assinados e pendentes você consegue verificar pela aba filtros ou dentro de cada contrato 
- Apenas contratos com status Assinado podem ser utilizados na emissão de notas fiscais.
- Contratos com status Assinatura Pendente não serão exibidos para seleção no vínculo de NF-e.
2.1 Ações disponíveis (coluna lateral direita) e Filtro:
- Ícone de Quadro de Indicadores: Apresenta um resumo rápido com as principais informações do contrato selecionado. Nele o usuário pode visualizar: quem é o cliente (contratante), o número interno do contrato na empresa, a safra vinculada, a quantidade de grãos contratada, o valor financeiro total, além das datas importantes como data de emissão, data de início da movimentação, data limite de entrega e data de vencimento financeiro. Também é possível ver a prioridade do contrato caso configurada. Tudo isso em um único painel, para facilitar a consulta rápida e a tomada de decisão.
- A tela de filtros permite localizar contratos rapidamente, aplicando diferentes critérios de busca. Os campos disponíveis são:
- Código: Número sequencial interno do contrato.
- Número do Contrato na Empresa: Identificação formal gerada pela empresa.
- Número do Contrato de Terceiros: Campo para informar ou localizar contratos vinculados a terceiros (ex.: cliente ou parceiro comercial).
- Data de Emissão: Intervalo de datas para localizar contratos emitidos em determinado período.
- Pessoa: Permite selecionar a pessoa física ou jurídica vinculada ao contrato.
- Natureza de Operação: Tipo de operação (ex.: Compra, Venda), conforme cadastro de natureza de operação.
- Status: Situação atual do contrato (Aberto, Assinado, Renegociado, Cancelado, etc.).
- Status Assinatura (novo):
- Assinado → Contratos válidos e aptos para baixa em notas fiscais.
- Assinatura Pendente → Contratos não assinados, bloqueados para uso em movimentações fiscais.
- Inativo: Exibe contratos que foram inativados.
- Todos: Lista todos os contratos, independentemente de status.
Botões disponíveis
- Filtrar: Aplica os critérios selecionados e exibe os resultados.
- Limpar: Reseta os campos do filtro para uma nova busca.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Gerar novo contrato
Para realizar o processo de inclusão de um novo Contrato é necessário acessar a rotina e clicar no botão “Novo”.
Em seguida será necessário preencher os campos obrigatórios, eles são cruciais para organizar, rastrear e gerenciar os contratos no sistema, garantindo uma gestão eficiente das operações contratuais da empresa.
3.1 Seção: Geral
[conteúdo visual omitido — ver página/tarefa original]
- Natureza de operação: Define se o contrato é de compra ou venda. Deve ser uma natureza de operação previamente cadastrada.
- Modelo: Indica o modelo de contrato (layout de impressão) que será usado na geração do documento. Configurado no cadastro de Modelos de Contrato.
- Controle de safra: Caso a empresa trabalhe com controle por safra, é possível vincular a safra correspondente ao contrato.
- Prioridade: Número para indicar a prioridade do contrato, podendo ser usado para ordenação ou destaque em relatórios.
- Número do contrato na empresa: Identificador interno único para o contrato. Normalmente gerado automaticamente pelo sistema.
- Número do contrato de terceiros: Número do contrato fornecido pelo cliente ou fornecedor, quando aplicável.
- Data de emissão: Data em que o contrato foi emitido.
- Data de vencimento financeiro: É a data prevista para o pagamento ou recebimento financeiro do contrato, conforme as condições de negociação acordadas com o produtor ou cliente. Esta data está geralmente vinculada ao preço fixado (ou cotado) e representa o prazo para liquidação financeira. Data deve ser superior ou igual a data inicio movimentação.
- Data limite de entrega: Última data permitida para a entrega dos produtos negociados no contrato, data deve ser maior ou igual a data de inicio movimentação.
- Data início movimentação: Data a partir da qual as baixas de estoque e faturamento podem ser feitas neste contrato.
- Contratado/Contratante: Pessoa (cliente ou fornecedor) que está vinculada ao contrato. Deve estar cadastrada previamente na base de Pessoas.
- Complemento: Campo opcional para alguma informação adicional sobre o contrato.
- Filiais que utilizam o contrato: Lista de filiais que poderão utilizar esse contrato nas suas operações (faturamento, recebimento, etc).
3.2 Seção: Item
[conteúdo visual omitido — ver página/tarefa original]
- Item: Produto (ex.: soja, milho) que está sendo negociado. Deve estar previamente cadastrado na rotina de Itens.
- Unidade: Unidade de medida usada no contrato (ex.: KG, SC, TON).
- Local de estoque: Define de qual local físico o estoque será movimentado quando o contrato for baixado. Cadastrado na rotina de locais de estoque.
- Preço utilizado: Escolha entre Valor Fixo (o valor já definido no momento do contrato) ou Cotação (valor a ser definido conforme a cotação vigente no momento da baixa).
- Quantidade: Quantidade total de produto contratada.
- Valor unitário / SC: Preço unitário por saca ou por unidade de medida definida.
- Valor total: Valor financeiro total do contrato (calculado com base na quantidade e valor unitário).
- Valor unitário indexado / SC: Campo destinado a contratos que utilizam moeda indexadora. Permite informar o preço unitário em moeda estrangeira (ex.: USD). Este campo é obrigatório apenas quando o contrato está configurado para usar moeda indexadora.
Comportamento condicional do campo "Valor unitário / sc": O comportamento deste campo varia conforme a configuração de moeda indexadora do contrato:
- Com moeda indexadora: O campo fica bloqueado (somente leitura) e não é obrigatório para salvamento do registro.
- Sem moeda indexadora: O campo permanece habilitado para edição e mantém sua obrigatoriedade normal.
Esta automatização ocorre sem necessidade de ação do usuário e não afeta o cálculo dos demais campos relacionados ao item.
3.3 Acerto Financeiro
Esta rotina existe para que o usuário possa cadastrar e gerenciar contratos de compra e venda de produtos agrícolas, com controle detalhado das condições comerciais, prazos, volumes e obrigações. Assim, garante-se rastreabilidade das negociações e apoio à gestão financeira e operacional
- Data de vencimento do acerto financeiro: Data limite de pagamento ou recebimento financeiro do contrato, independente da data de vencimento financeiro interno.
O preenchimento do campo é opcional; não é permitido cadastrar uma data anterior e igual à data de emissão do contrato. 
Caso isso ocorra, o sistema exibirá a mensagem: “Erro: data anterior à emissão.”
O campo está disponível tanto para contratos de entrada (compra) quanto de saída (venda).
O campo Vencimento será definido como “Personalizado”;
Caso não haja data cadastrada, os campos permanecem livres para preenchimento manual, conforme lógica atual do sistema.
3.3.1 Cadastro de modelo de contrato
O cadastro de modelo de contrato é um campo importante, pois nela deve ser informado e configurado os campos que devem aparecer na impressão do contrato.
O caminho para cadastro e a seguinte: Cadastros » Cereais » Modelo de Contrato;
Esta rotina existe para que Usuários possam configurar os modelos padrão de contratos comerciais, que serão utilizados para geração dos documentos redigidos assim garante-se que as informações comerciais e cláusulas sejam atualizadas de forma padronizada e com base nos dados operacionais.
O campo “Data de Vencimento do Acerto Financeiro” pode ser inserido no Texto do Contrato, em qualquer posição desejada. Para utilizá-lo, basta digitar @ e selecionar a função correspondente na lista exibida pelo sistema. Após salvar, ao imprimir o contrato, a data será automaticamente registrada no local definido pelo usuário.
[conteúdo visual omitido — ver página/tarefa original]
3.3.2 Data do acerto financeiro
[conteúdo visual omitido — ver página/tarefa original]
3.3.3 Reimprimir Contrato 
No campo lateral superior direito tem um botão com 3 pontos, este é o menu de ações, basta clicar no reimprimir contrato que abrira uma tela com o contrato para o usuário fazer o download. 
[conteúdo visual omitido — ver página/tarefa original]
Visualizando o contrato, é possível ver que nele consta o @ que selecionamos na etapa 3.3.1 no lugar determinado, caso deseje em outro lugar, basta altera-lo.
[conteúdo visual omitido — ver página/tarefa original]
3.4 Seção: Transporte e Pessoas
[conteúdo visual omitido — ver página/tarefa original]
- Tipo Frete: Informa quem será responsável pelo frete (Ex.: CIF, FOB).
- Pessoa transportadora: Nome da empresa transportadora responsável pela movimentação do produto.
- Pessoa de entrega/retirada: Indica a pessoa física ou jurídica que fará o processo de retirada ou entrega.
- Complemento de entrega/retirada: Campo para observações extras sobre a entrega ou retirada.
- Endereço de entrega/retirada: Endereço onde a mercadoria será entregue ou retirada.
- Lista de pessoas vinculadas: Aqui o usuário pode adicionar outros envolvidos no contrato, como compradores, vendedores ou representantes. Deve clicar em "Adicionar" para incluir os registros.
3.4.1 Seção: Observações
- Mensagem de contrato: Campo para adicionar alguma mensagem personalizada que será exibida na impressão do contrato.
3.4.2 Botões e Ações
- Salvar: Grava o contrato no sistema.
- Mais Opções (ícone de 3 pontos): Oferece outras ações disponíveis (dependendo da configuração do sistema).
- Voltar: Retorna para a tela de listagem de contratos.
3.4.3 Funções do Botão de Três Pontinhos
Ao acessar os três pontinhos é possível:
- Reimprimir Contrato: Permite gerar novamente a impressão do contrato no layout previamente definido. Útil para clientes ou áreas internas que precisem de uma nova via.
- Assinar: Disponibiliza a opção de assinar digitalmente o contrato dentro do sistema, garantindo rastreabilidade e validade do documento. (Obs.: Funcionalidade sujeita a configuração de certificado digital, se implementado).
- Renegociar: Abre a rotina de renegociação, permitindo ajustes de quantidade, valores, prazos ou demais cláusulas, sem a necessidade de cancelar o contrato.
- Cancelamento do Item: Permite ao usuário cancelar apenas itens específicos do contrato, mantendo os demais ativos.
- Inativar Cadastro: Permite inativar o contrato como um todo, bloqueando novas baixas e impedindo que o contrato seja utilizado em futuras operações.
- Justificativas: Apresenta o histórico de justificativas inseridas por usuários nas principais ações realizadas sobre o contrato (renegociação, cancelamento, etc.).
- Auditoria: Exibe o log completo de alterações feitas no contrato: campos alterados, usuários responsáveis e datas das alterações.
- Excluir: Permite excluir o contrato do sistema, caso ainda não existam movimentações (notas fiscais, baixas, etc.) vinculadas a ele.
3.5 Vinculação de Eventos Vinculados
Logo abaixo do campo pessoa, terá o campo eventos vinculado, onde como pré - requisito é necessário que o usuário tenha contratos cadastrados no sistema. 
Rotina: Cadastros > Cereais > Eventos Contratuais 
3.5.1 Janela “Eventos Vinculados”
Esta janela permite procurar e escolher os eventos que serão adicionados ao contrato.
Campos:
- Tipo de Faturamento: permite escolher se o evento será cobrado por contrato ou por nota fiscal.
- Contrato: o valor do evento é considerado dentro do próprio contrato,
- Notas Fiscais: o valor será lançado e cobrado conforme as notas fiscais emitidas.
- Tipo de Cálculo: permite escolher como o valor será calculado, como Percentual da operação, percentual total, percentual valor pauta, Peso ou Valor Fixo.
- Percentual da operação: o valor do evento é calculado como uma porcentagem apenas sobre aquela operação específica, ou seja, o cálculo é aplicado somente sobre o valor da venda ou do serviço relacionado.
- Percentual do total: o valor do evento é calculado como uma porcentagem sobre o valor total do contrato ou conjunto de operações, considerando todos os itens juntos.
- Percentual sobre valor de pauta: o valor do evento é calculado como uma porcentagem sobre um valor de referência pré-determinado (valor de pauta) definido pelo sistema ou por contrato, e não sobre o valor real da venda.
- Peso: o valor do evento é calculado com base no peso do produto, multiplicando o peso pelo valor unitário definido para o evento.
- Valor Fixo: o valor do evento é definido manualmente e não depende de porcentagem, peso ou qualquer outro cálculo; é um valor determinado previamente e constante.
- Descrição do Evento: permite buscar pelo nome do evento.
Observações sobre os filtros:
- Os filtros funcionam em sequência: escolher um filtro reduz as opções dos outros.
- Nenhum campo é obrigatório; é possível buscar apenas pelo nome do evento.
Botões:
- Filtrar: mostra os eventos de acordo com os filtros selecionados.
- Limpar: apaga todos os filtros.
- Adicionar: adiciona o evento escolhido à lista do contrato.
[conteúdo visual omitido — ver página/tarefa original]
3.5.2 Lista “Eventos Vinculados”
A lista mostra todos os eventos que foram adicionados ao contrato, com informações detalhadas e possibilidade de remoção.
O que cada informação mostra:
- Nome do Evento: o nome do evento vinculado, por exemplo “Entrega de grãos”.
- Tipo de Cálculo: indica como o valor será calculado, como Percentual, Peso ou Valor Fixo.
- Unidade: unidade de medida usada no cálculo, se aplicável, como kg ou ton.
- Índice UPF: mostra o índice ou a moeda vinculada, se aplicável, como UPF.
- Valor: mostra o valor do evento de acordo com o tipo de cálculo.
- Tipo de Faturamento: indica se o evento será cobrado por contrato ou por nota fiscal.
- Excluir: permite excluir o evento da lista, clicando no ícone de lixeira.
[conteúdo visual omitido — ver página/tarefa original]
3.6 Anexos
A rotina de Contratos agora possui um campo específico para anexos, permitindo armazenar documentos relacionados à negociação.
Funcionalidades disponíveis:
- Botão Adicionar → abre a janela “Anexar Documentos”.
- Campos da janela:
- Tipo de Documento (lista proveniente do cadastro: Cadastros » Financeiro » Tipo de documento).
- Upload do Documento (botão para selecionar arquivo na máquina do usuário).
- Após inclusão, os anexos aparecem em uma listagem com os campos:
- Tipo do Documento
- Descrição (nome do arquivo)
- Data de Inclusão
- Ações (Download / Exclusão)
Regras:
- A aba de anexos não é obrigatória. O contrato pode ser salvo sem anexos.
- Em casos de renegociação, a nova instância do contrato não carrega anexos anteriores (tela inicia vazia).
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.7 Saldos do contrato
Esse campo expansível, exibido no final da tela de Contratos, apresenta um resumo quantitativo e financeiro de tudo o que já foi movimentado ou baixado contra o contrato, além de mostrar o saldo disponível.
Permite ao usuário acompanhar, de forma rápida e consolidada, o andamento das baixas e o saldo restante do contrato, tanto em quantidade quanto em valor. Facilita o controle de execução do contrato ao longo do tempo.
[conteúdo visual omitido — ver página/tarefa original]
Informações apresentadas:
- Quantidade Baixada: Mostra o total de quantidade (em KG ou unidade de medida do contrato) que já foi baixada via notas fiscais vinculadas a esse contrato.
- Quantidade Cancelada: Exibe a soma das quantidades que foram canceladas em notas que originalmente baixaram o contrato.
- Quantidade Devolvida: Indica o total de quantidade que foi devolvida ao contrato (exemplo: devoluções de compra).
- Saldo Quantidade: Mostra a quantidade ainda disponível no contrato para ser utilizada em futuras notas fiscais ou movimentações.
- Valor Baixado: Exibe o valor financeiro total já utilizado nas notas que baixaram o contrato.
- Valor Cancelado: Mostra o valor financeiro correspondente às quantidades canceladas.
- Valor Devolvido: Indica o valor de devoluções financeiras que retornaram ao contrato (se houver devoluções de valor).
- Saldo Valor: Apresenta o saldo financeiro ainda disponível no contrato, ou seja, o quanto ainda pode ser faturado com base na quantidade e no valor original do contrato.
- Para contratos que utilizam moeda indexadora (cotação em dólar ou outra moeda estrangeira), a baixa do saldo segue uma regra específica para evitar inconsistências cambiais:
Baixa pelo valor em moeda estrangeira: A baixa do saldo é realizada utilizando o valor em moeda estrangeira (ex.: USD) faturado na nota fiscal, não o valor em reais. O sistema multiplica o valor em moeda estrangeira pela cotação do contrato original para calcular o valor em reais a ser baixado.
Exemplo prático:
```
Contrato: US$ 15.000,00
Cotação do contrato: R$ 5,00
Saldo em reais: R$ 75.000,00
Nota fiscal emitida com cotação R$ 6,00
(valor em reais: R$ 90.000,00)
```
Neste caso, a baixa será calculada como: US$ 15.000,00 × R$ 5,00 (cotação do contrato) = R$ 75.000,00, não R$ 90.000,00. Isso garante que o saldo do contrato feche corretamente ao final, mesmo com variações cambiais entre a cotação do contrato e das notas fiscais.
4.0 Bloqueio da Baixa Contratual em NF-e sem Assinatura
A regra de emissão de notas fiscais com vínculo a contratos segue a seguinte ordem:
- Apenas contratos com status Assinado serão listados na seleção de contratos.
- Contratos com status Assinatura Pendente não serão exibidos e não podem ser baixados.
- No filtro de contratos, foi incluído o status “Assinatura Pendente”.
- A baixa contratual ocorre normalmente para contratos válidos e assinados.
É possível verificar através do filtro ou dentro de cada contrato a informação a cerca da assinatura
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
5.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2307
28/07/2023
Autor: Ana Lucia
2506
30/06/2025
Heloize Silveira
2508
18/08/2025
Mayara Xavier Simões
2508
02/09/2025
Mayara Xavier Simões
2508
17/09/2025
Mayara Xavier Simões
 
