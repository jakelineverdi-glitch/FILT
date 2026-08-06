---
confluence_page_id: 5093326849
confluence_versao: 5
titulo: "Movimentações Fiscais » Entrada de Transferência"
status: ativa
sincronizado_em: 2026-08-05T13:27:32
---

# Movimentações Fiscais » Entrada de Transferência

Objetivo
Esta rotina foi desenvolvida para automatizar o processo de entrada de notas fiscais de transferência entre estabelecimentos da mesma empresa. Por meio dela, o estabelecimento de destino pode importar automaticamente a nota fiscal eletrônica de transferência emitida pelo estabelecimento de origem, eliminando a necessidade de lançamento manual da nota de entrada.
Acesso
 Processos » Movimentações Fiscais » Entrada de Transferência 
Índice
1.0 Pré-requisitos
Cadastros » Pessoas » Pessoa: Permite o cadastro de clientes, fornecedores, transportadoras e colaboradores. Aqui você define informações como nome, CNPJ/CPF, endereço, telefone, e dados complementares da pessoa física ou jurídica que irá interagir com o sistema. Como se trata de transferência, ao emitir uma nota fiscal, apenas os cadastros das empresas do grupo empresarial serão apresentadas para seleção.
Cadastros » Itens » Item: Neste menu são cadastrados os produtos ou serviços comercializados. Cada item recebe um código único e pode conter dados como descrição, unidade de medida, grupo, marca, preço de venda, custo, entre outros. É fundamental para o controle de vendas, estoque e faturamento.
Configurações » Documentos fiscais » Modelo/Série: Permite configurar os modelos e séries das notas fiscais emitidas pela empresa. A série é um número que identifica diferentes sequências de numeração de notas, sem essa configuração realizada não permitirá emitir notas, gerando um erro na emissão. Para transferência, somente é utilizada o modelo 55 - Nota Fiscal Eletrônica.
Configurações » Documentos fiscais » Certificado: Neste menu é feito o cadastro do certificado digital da empresa, utilizado para a assinatura eletrônica e transmissão de notas fiscais para a SEFAZ. O certificado deve estar válido e ser compatível com o sistema, do tipo A1.
Cadastros » Operações » Natureza de operação: A natureza define como será selecionada a tributação utilizada naquela movimentação, nesse cadastro também permite colocar regras de tipo de emissão ou cadastro, evitando erros dos usuários.
Cadastros » Operações » Operação fiscal: A operação fiscal define como será selecionada a contabilização e também define o CFOP utilizado na emissão ou cadastro de documentos fiscais.
Cadastros » Operações » Tributação: Aqui são definidos os parâmetros fiscais de cada produto ou serviço: ICMS, IPI, PIS, COFINS, entre outros tributos. Também permite personalizar a tributação conforme o estado, tipo de cliente ou regime tributário da empresa.
Configurações » Contábil » Contabilização: Esse cadastro define como será contabilizados os impostos, receita de venda, compra, estoque de mercadoria, entre outras opções dependendo da operação que será utilizada.
2.0 Entrada de Transferência
Uma vez que as transferências já foram emitidas, (pode ser verificado o passo a passo nesse link: Movimentações Fiscais » Nota Fiscal) ao acessar no estabelecimento destino a rotina Processos » Movimentação Fiscal » Entrada de Transferência o sistema apresentará uma listagem com todas as notas que foram emitidas.
[conteúdo visual omitido — ver página/tarefa original]
Para prosseguir com o registro da entrada, selecione as notas que deseja dar entrada e clique no botão 'Confirmar Recebimento' no canto superior direito.
2.1 Seção ‘Revisão’
Ao clicar em “Confirmar Recebimento”, o sistema exibirá uma janela contendo a relação detalhada dos itens que compõem a nota fiscal de transferência. Nessa tela, serão apresentados os produtos envolvidos na operação, permitindo a conferência das informações antes da efetivação do recebimento.
- Natureza de operação de Saída: Esse campo já vem pré-preenchido de acordo com a emissão da nota fiscal no estabelecimento de origem, não podendo ser alterado.
- Natureza de operação de Entrada: Neste campo deve ser definida a natureza de operação que será utilizada para registrar a nota fiscal de transferência como entrada no sistema. Essa configuração é fundamental para garantir que os impactos fiscais, financeiros, contábeis e de estoque ocorram de forma correta. Por se tratar de uma transferência entre estabelecimentos da mesma empresa, recomenda-se utilizar uma natureza de operação específica e compatível com esse tipo de movimentação, assegurando que a operação seja classificada adequadamente e esteja em conformidade com a legislação vigente.
- Itens: Quando o item estiver vinculado a uma categoria com controle de compartilhamento, ele será apresentado automaticamente como selecionado na janela de confirmação, não sendo permitida a alteração dessa seleção. Essa regra existe para garantir a rastreabilidade completa da mercadoria entre os estabelecimentos, assegurando que os itens controlados por compartilhamento mantenham a consistência das informações e o correto vínculo entre origem e destino.
[conteúdo visual omitido — ver página/tarefa original]
- Os itens que não possuírem categoria de compartilhamento configurada poderão ser selecionados livremente na tela de confirmação. Nesses casos, o sistema permite que o usuário defina quais produtos deverão ser considerados no recebimento, proporcionando maior flexibilidade no processo, sem impactar regras de rastreabilidade vinculadas ao compartilhamento de mercadorias. 
[conteúdo visual omitido — ver página/tarefa original]
Após definir a Natureza de Operação e selecionar os itens, quando aplicável, basta clicar em “Confirmar” para dar continuidade ao processo. O sistema irá redirecionar automaticamente para a tela de Nota Fiscal de Entrada, onde o documento será apresentado para conferência.
Nessa etapa, é importante revisar atentamente todas as informações fiscais, tributárias, valores, produtos e demais dados gerados a partir da transferência. Estando as informações corretas, o usuário deverá clicar em “Salvar” para efetivar o registro da nota fiscal no sistema.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2601
17/02/2026
Autor: Raquel Trombeta
