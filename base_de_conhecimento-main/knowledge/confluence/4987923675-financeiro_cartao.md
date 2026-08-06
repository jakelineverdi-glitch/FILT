---
confluence_page_id: 4987923675
confluence_versao: 4
titulo: "Financeiro » Cartão"
status: ativa
sincronizado_em: 2026-08-05T13:27:08
---

# Financeiro » Cartão

Objetivo
A rotina de Cadastro de Cartão permite que a empresa configure as condições de recebimento via cartão de crédito ou débito, vinculando informações importantes como operadora, administradora, bandeira, tipo de cartão e dados financeiros por filial. Essa configuração é essencial para que o sistema contabilize corretamente as transações realizadas com cartões, bem como para facilitar o controle de recebíveis, conciliações e emissão de relatórios financeiros. A configuração detalhada dos cartões por filial também permite considerar taxas e contas contábeis distintas para cada unidade da empresa, garantindo precisão nos lançamentos contábeis e conformidade com as políticas internas.
Acesso
Cadastros » Financeiro » Cartão
Índice
1.0 Pré-requisitos
Para utilizar a rotina de Cadastro de Cartão eficientemente, algumas configurações são obrigatórias:
- Cadastros» Pessoas» Pessoa: para que uma administradora possa ser selecionada no cadastro de cartão, é necessário que a pessoa jurídica esteja previamente cadastrada com o Perfil Tributário definido como ‘Instituição Financeira’. Esse perfil habilita a listagem correta no campo “Administradora” da rotina.
- Cadastros» Financeiro» Conta Bancária/ Caixa: para que seja possível vincular a conta bancária responsável pelo recebimento das vendas com cartão, é necessário que as contas estejam previamente cadastradas no sistema.
- Cadastros » Contábil » Plano de Contas: para que seja possível configurar as contas contábeis de taxa e de cartão a receber, é necessário que essas contas estejam previamente cadastradas no plano de contas da empresa.
2.0 Cadastro do Cartão
A rotina exibe uma interface objetiva, que permite o cadastro e a manutenção dos cartões utilizados pela empresa. O correto preenchimento das informações garante a integração entre os setores financeiro e contábil, além de assegurar o recebimento adequado das vendas realizadas por meio de cartão.
Os campos estão organizados em duas categorias principais:
- Dados do Cartão
- Dados por Filial
2.1 Dados do Cartão
Para o cadastro de um novo cartão, clique no botão “NOVO” e preencha os seguintes campos:
- Descrição: nome ou identificador do cartão a ser cadastrado.
- Dias para Recebimento: prazo para recebimento das vendas efetuadas com o cartão. Esse prazo pode variar dependendo das condições negociadas com a operadora, administradora e bandeira do cartão.
- Operadora: selecione a operadora responsável pelas transações.
- Administradora: selecione a administradora previamente cadastrada como instituição financeira.
- Bandeira: escolha a bandeira do cartão (ex: Visa, MasterCard). A bandeira é responsável por definir as políticas de uso do cartão, limites de crédito e outros serviços disponíveis aos clientes.
- Selecione o tipo de cartão:
- Crédito: para configurar cartões de crédito.
- Débito: para configurar cartões de débito.
- Em seguida, selecione a modalidade:
- T.E.F (Transferência Eletrônica de Fundos): Esta modalidade de pagamento eletrônico identifica a transferência de valores entre contas bancárias de forma automática e segura, sem a necessidade do uso de maquininhas de cartão no momento da compra. O T.E.F é utilizado em ambientes empresariais, como em lojas ou comércios, para realizar vendas com cartão de crédito ou débito de forma mais segura e eficiente.
- P.O.S (Ponto de Venda): Point of sale ou Ponto de Venda. É uma modalidade de pagamento identifica as transações realizadas no ponto de venda, utilizado em conjunto com uma máquina POS para efetuar as transações com cartão. É mais comum em estabelecimentos comerciais menores, como lojas de rua, lanchonetes, restaurantes, entre outros, onde não há necessidade de transações financeiras em grande escala.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Dados por Filial
Clique em Dados por Filial para exibir as informações e preencha os campos:
- Filial: unidade da empresa onde o cartão será utilizado.
- Conta Bancária de Recebimento: conta que receberá os valores das vendas.
- Taxa do Cartão: taxa percentual cobrada pela operadora ou bandeira do cartão sobre as transações realizadas.
- Conta Contábil de Taxa do Cartão: conta para contabilização da taxa.
- Conta Contábil do Cartão a Receber: conta para contabilização dos valores a receber.
- Diferentes taxas de acordo com parcelamento: ao marcar essa caixa de seleção, serão abertas linhas para que seja informado percentuais de taxa  ao selecionar esta opção, serão disponibilizados campos para informar percentuais de taxa específicos para cada faixa de parcelamento. Dessa forma, a taxa aplicada poderá variar conforme a quantidade de parcelas da venda. Exemplo: para pagamentos em até 3 parcelas, será aplicada uma taxa de 2%; a partir de 4 parcelas, a taxa será de 3%. Sempre existirá a linha 999 para garantir que nenhuma forma de parcelamento fique sem a cobertura de taxa.
Para ativar ou inativar o cartão na filial, utilize o botão de alternância disponível na tela. Isso permite controlar a utilização do cartão sem necessidade de exclusão do cadastro.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Edição do Cartão
Para editar um cartão já cadastrado, localize o registro desejado na listagem principal da rotina e clique sobre a linha do cartão correspondente. O sistema abrirá a tela de cadastro com os dados preenchidos, permitindo alterações nas informações desejadas.
[conteúdo visual omitido — ver página/tarefa original]
É possível editar os seguintes campos:
- Descrição do cartão
- Dias para Recebimento
- Operadora, Administradora e Bandeira
- Tipo e Modalidade
- Dados por Filial, incluindo contas bancárias, taxas e contas contábeis
- Ativação ou inativação do cartão por filial
[conteúdo visual omitido — ver página/tarefa original]
Após realizar as alterações, clique no botão Salvar para aplicar as modificações.
Atenção: alterações em cartões já utilizados em transações podem impactar registros financeiros e contábeis vinculados. Recomenda-se revisar cuidadosamente os dados antes de confirmar a edição.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
14/04/2023
Autor: Ana Lucia Machado Cherobim
2501
18/12/2024
Autor: Rodrigo Rosa de Oliveira
2506
24/06/2025
Revisor: Edlaine Jovita
2606
25/06/2026
Revisor: Raquel Trombeta
