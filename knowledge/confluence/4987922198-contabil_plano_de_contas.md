---
confluence_page_id: 4987922198
confluence_versao: 2
titulo: "Contábil » Plano de Contas"
status: ativa
sincronizado_em: 2026-08-05T13:27:03
---

# Contábil » Plano de Contas

Objetivo
A tela de Plano de Contas tem como objetivo fornecer uma estrutura contábil organizada e padronizada, permitindo o cadastro, a manutenção e a hierarquização das contas contábeis utilizadas pela empresa. Essa estrutura é fundamental para o correto registro das movimentações financeiras, possibilitando a geração de demonstrativos precisos e o suporte à tomada de decisões gerenciais, fiscais e contábeis.
Acesso
Cadastros » Contábil »Plano de Contas
Índice
1.0 Pré-requisitos
Não existem pré-requisitos específicos para utilizar a rotina.
2.0 Plano de Contas
A tela de consulta do Plano de Contas, responsável por listar e organizar os planos de contas cadastrados no sistema. Permite ao usuário visualizar, criar e gerenciar diferentes estruturas contábeis utilizadas na empresa.
[conteúdo visual omitido — ver página/tarefa original]
- Título da tela: Exibe o nome da rotina – Plano de Contas – indicando que o usuário está na área destinada ao gerenciamento da estrutura contábil.
- Botão "Novo": Localizado no canto superior direito, permite iniciar o cadastro de um novo plano de contas.
- Botão de filtro (ícone de funil): Disponível ao lado do botão "Novo", serve para aplicar filtros personalizados na listagem dos planos de contas, facilitando a localização de registros específicos.
- Tabela de listagem: Contém as seguintes colunas:
- Código: número identificador do plano de contas;
- Descrição: nome atribuído ao plano de contas (ex: “Plano de Contas Padrão”);
- Ações: ícone de lixeira para exclusão do registro (se permitido).
- Navegação de páginas: Disponível na parte inferior da tabela, permite navegar entre as páginas da listagem, caso existam muitos registros.
- Controle de linhas por página: O usuário pode definir quantas linhas deseja visualizar por página, aumentando ou diminuindo conforme sua preferência.
O sistema já disponibiliza um plano de contas padrão, o qual não permite edições. Caso seja necessário utilizar uma estrutura personalizada, deve-se clicar no botão "Novo" para criar um novo plano de contas.
2.1 Edição de Plano de Contas
A tela de edição de Plano de Contas, onde o usuário pode visualizar, editar e cadastrar a estrutura contábil da empresa, organizada de forma hierárquica (em árvore). Essa estrutura permite classificar e agrupar contas contábeis com base em suas naturezas, funções e finalidades, sendo essencial para organização financeira e geração de relatórios contábeis e fiscais.
[conteúdo visual omitido — ver página/tarefa original]
Seções principais:
- Cabeçalho
- Descrição: Nome do plano de contas. Pode ser editado se for uma cópia do plano padrão.
- Máscara: Define o padrão de estrutura dos códigos das contas (ex: 1.01.01.01.0001), indicando os níveis de hierarquia.
- Detalhes
- Exibe a árvore de contas contábeis com níveis agrupados por natureza (ex: Ativo, Passivo, Receitas, Despesas).
- O usuário pode expandir ou recolher os grupos e visualizar todas as contas vinculadas ao plano.
- Ações
- Novo: Cria um novo Plano de Contas.
- Salvar: Salva alterações feitas no plano de contas.
- Definir Máscara: Permite configurar a estrutura da numeração das contas (quantidade de dígitos por nível).
- O que é a Máscara do Plano de Contas?
A máscara do plano de contas é um formato padrão (modelo) que define como será a estrutura numérica (ou alfanumérica) das contas contábeis no sistema. Ela indica a quantidade de níveis hierárquicos e o tamanho de cada nível dentro do código da conta.
Exemplo de máscara: 1.1.01.01.0001
- 1 → Ativo
- 1 → Circulante
- 01 → Caixa e Equivalentes
- 01 → Conta Caixa Matriz
- 0001 → Detalhamento específico (ex: Caixa Filial)
A máscara define como esses níveis serão organizados, respeitando uma lógica padronizada de agrupamento.
- Objetivo da Máscara do Plano de Contas
- Padronizar a Estrutura de Codificação das contas contábeis dentro do sistema.
- Controlar a Hierarquia (Grupo, Subgrupo, Conta Sintética, Conta Analítica).
- Facilitar a Validação dos Códigos na hora de cadastrar novas contas (impede cadastros fora do padrão).
- Permitir Explosões e Consolidações em relatórios contábeis (ex: DRE e Balancete por nível de detalhamento).
- Atender a Estrutura do SPED Contábil, garantindo a integridade das informações nos arquivos fiscais.
- Imprimir: Gera uma versão impressa do plano de contas.
Ao incluir um novo plano de contas o usuário deve informar uma descrição e definir a máscara para este plano.
2.2 Criação de um novo Plano de Contas
A tela de criação de um novo Plano de Contas no ERP. Ela permite ao usuário estruturar a base contábil da empresa, definindo os grupos e subgrupos de contas que serão utilizados para o registro e controle financeiro e fiscal. Essa estrutura é essencial para categorizar corretamente os lançamentos contábeis, gerar demonstrativos e atender exigências legais (como o SPED).
[conteúdo visual omitido — ver página/tarefa original]
2.2.1 Plano de Contas (Cabeçalho)
- Descrição *: Campo obrigatório onde se define o nome do plano de contas que está sendo criado (ex: “Plano Matriz 2025”).
- Máscara: Indica o padrão de numeração das contas contábeis, representando os níveis da hierarquia contábil. Ex: 1, 1.01, 1.01.01, etc.
- Botão "Definir Máscara": Permite configurar a estrutura da máscara (quantos dígitos por nível da conta contábil).
- Botão "Salvar": Grava o plano de contas que está sendo criado ou editado.
Apresenta a estrutura do plano em forma de árvore, separando os três grandes grupos:
- Ativo
- Passivo
- Resultado
Cada um desses grupos pode conter contas sintéticas (grupos) e contas analíticas (para lançamentos). A hierarquia será construída conforme os dados preenchidos nos campos da lateral direita.
2.2.2 Campos Laterais (Cadastro de conta contábil sintética)
- Conta: Define se a conta será:
- Sintética: usada para agrupar outras contas (não permite lançamentos diretos);
- Analítica: permite lançamentos diretos.
- Natureza do Saldo: Indica se a conta será utilizada:
- Fiscal: Para fins fiscais (obrigatórios para obrigações legais);
- Societário: será apresentado somente em relatórios contábeis, não fará parte dos relatórios fiscais.
- Classificação (obrigatório): Código hierárquico da conta contábil, que segue a estrutura definida na máscara. Exemplo: 1.01.01.0001.
- Descrição (obrigatório): Nome descritivo da conta contábil, como por exemplo: “Bancos”, “Fornecedores”, “Despesas com Energia”.
- Código Reduzido: Um código alternativo (mais curto) para facilitar a identificação e consulta da conta.
- Tipo Conta: Determina a natureza funcional da conta:
- Receita: Conta usada para registrar entradas de recursos (ex: Vendas, Receitas Financeiras).
- Despesa: Conta usada para registrar saídas ou consumos de recursos (ex: Despesas Administrativas, Despesas com Pessoal).
- Natureza: Classificação contábil da conta conforme o grupo ao qual pertence:
- Ativo: Recursos controlados pela empresa (ex: Caixa, Estoques, Imobilizado).
- Passivo: Obrigações da empresa (ex: Fornecedores, Empréstimos).
- Patrimônio liquido: Capital próprio da empresa (ex: Capital Social, Lucros Acumulados).
- Resultado: Contas que impactam diretamente o lucro/prejuízo (ex: Receita de Vendas, Despesa com Aluguel).
- Compensação: Contas usadas para controle de informações não patrimoniais, como garantias, contratos, etc.
- Grupo (obrigatório): Indica o grupo principal ao qual essa conta estará vinculada, como:
- Ativo: Todas as contas de bens e direitos da empresa.
- Passivo: Todas as obrigações e dívidas e Patrimônio Líquido.
- Resultado: Todas as contas de receitas e despesas (que afetam o lucro/prejuízo do período).
- Conta Exportação SPED (opcional): Campo usado para informar o número da conta do sistema do contador, ela será utilizada para montar o SPED e para gerar a exportação de movimentação contábil.
- Quando o usuário interage (clique com botão direito do mouse) sobre um grupo de contas no Plano de Contas. O menu oferece duas ações principais:
[conteúdo visual omitido — ver página/tarefa original]
- Incluir Conta: Permite adicionar uma nova conta contábil subordinada ao grupo selecionado (por exemplo, adicionar uma conta ao grupo "1 ATIVO").
Ao selecionar essa opção, o sistema abre os campos laterais para preenchimento dos dados da nova conta.
- Incluir Sub-conta: adicionar uma nova contá contábil que ficará abaixo na classificação da sintética selecionada.
- Excluir: Permite remover o grupo ou conta selecionado, desde que não haja vínculos impeditivos (como lançamentos contábeis ou contas-filhas).
Em geral, essa ação requer confirmação por parte do usuário para evitar exclusões acidentais.
2.2.2 Campos Laterais (Cadastro de conta contábil analítica)
- Conta: Define se a conta será:
- Sintética: usada para agrupar outras contas (não permite lançamentos diretos);
- Analítica: permite lançamentos diretos.
- Natureza do Saldo: Indica se a conta será utilizada:
- Fiscal: Para fins fiscais (obrigatórios para obrigações legais);
- Societário: será apresentado somente em relatórios contábeis, não fará parte dos relatórios fiscais.
- Classificação (obrigatório): Código hierárquico da conta contábil, que segue a estrutura definida na máscara. Exemplo: 1.01.01.0001.
- Descrição (obrigatório): Nome descritivo da conta contábil, como por exemplo: “Bancos”, “Fornecedores”, “Despesas com Energia”.
- Código Reduzido: Um código alternativo (mais curto) para facilitar a identificação e consulta da conta.
- Tipo saldo: informe qual tipo de saldo a conta contábil irá permitir o recebimento. 
- Qualquer saldo: indica irá aceitas zero, saldos positivos ou negativos.
- Positivo (inclusive 0): apenas saldos positivos incluíndo o zero
- Negativo (inclusive 0): apenas saldos negativos incluindo zero
- Positivo (> 0): apenas saldos positivos não permitindo zero
- Negativo(< 0): apenas saldos negativos não permitindo zero 
- Se selecionado outra coisa além de “qualquer saldo” caso determinado lançamento fique diferente do selecionado irá bloquear não permitindo lançar. 
- Caixa seleção “Utiliza no financeiro”: indica se a conta contábil analítica selecionada será utilizada como conta financeira na empresa, se marcado irá habilitar o campo “Tipo acerto financeiro”.
- Tipo acerto financeiro: selecione onde essa conta será utilizada, cartão, portador, cheques emitidos…
- Caixa seleção “Controle auxiliares”: indica que essa conta possui várias outras contas que formam seu saldo, cada auxiliar será criado através do cadastro de pessoa, geralmente utilizada em clientes, fornecedores e adiantamentos. Quando a conta for utilizada irá busca a pessoa do lançamento e criará ou somára o saldo referente essa conta auxiliar. 
- Data início auxiliares: ao selecionar a caixa de seleção esse campo habilita para informar a partir de quando deve iniciar o controle de saldos das contas auxiliares que a compõe.
Botão “Configurações”, habilita de tipo de acerto financeiro for portador: caso selecionado o “Tipo de acerto financeiro” como “Portador” o botão é habilitado para cadastra a conta caixa ou banco, assim essa conta será criada também na rotina “Cadastros » Financeiro » Caixa/Bancos”, caso a conta for criada na rotina financeira irá gerar automaticamente no plano de contas. 
- Conta contábil exportação: Campo usado para informar o número da conta do sistema do contador, ela será utilizada para montar o SPED e para gerar a exportação de movimentação contábil.
- Código Aglutinação: o código de aglutinação é usado para geração da ECD, quando informado, todas as contas que possuem esse mesmo código irão somar seus saldos no arquivo gerado da ECD.
- Descrição Aglutinação: nome definido para o código de aglutinação informado acima, um exemplo de aglutinação é quando a empresa possui vários caixas, mas na ECD pode ser informado apenas um.
- Exemplo: 
- 001 Caixa 01: saldo 10,00; 
- 002 Caixa 02: saldo 15,00;
- 003 Caixa 03: saldo 15,00.
- Ccódigo de aglutinação para as 3 contas é o 5 com a descrição “Caixa geral” e saldo de 40,00.
- Esse formato deixa as informações da ECD mais simplificadas, facilitando a conferência.
- Conta Referencial ECF/ECD: campo usado para geração dos arquivos ECD e ECF, o plano de contas referencial é obrigatório informar para gerar os arquivos, definindo um código padrão da Receita Federal para essa conta, facilitando a conferência do fisco sobre as informações apresentadas.
Botão “Adicionar” utilizado para informar Subcontas correlatas: são contas analíticas vinculadas a uma conta principal, permitindo um detalhamento maior da informação contábil e facilitando a análise de saldos e transações. Elas são utilizadas para segmentar informações dentro de uma conta contábil, oferecendo uma visão mais granular do que apenas a conta principal, utilizadas na geração do arquivo ECD.
- Caixa seleção “Inativa”: se elecionado não irá permitir mais utilizar essa conta no lançamento contábil.
2.3 Definir Mascara
A janela modal de definição de máscara do Plano de Contas permite ao usuário estruturar a hierarquia dos códigos contábeis por meio de níveis organizados por quantidade de dígitos, facilitando a classificação e o agrupamento das contas de forma padronizada e consistente.
[conteúdo visual omitido — ver página/tarefa original]
- Número de dígitos por nível:Cada campo (Nível 1 ao Nível 9) representa um nível da hierarquia contábil. O número informado indica quantos dígitos a conta daquele nível deve ter.
Exemplo:
- Nível 1: 1 → Código de uma conta de primeiro nível (ex: "1" para Ativo)
- Nível 2: 2 → Subgrupo com dois dígitos (ex: "01" para Ativo Circulante)
- Nível 3: 2 → Detalhamento mais profundo (ex: "01" para Caixa Geral)
- Resultado: 1.01.01
- Exemplo a ser gerado: Mostra dinamicamente como ficará o código contábil com base nos níveis preenchidos.
Após realizado a inserção da Máscara, clicando em salvar ficará salvo no novo plano de contas. Feito isso, ao clicar com o botão direito do mouse na conta sintética, será mostrado o seguinte menu:
- Incluir Conta: Permite adicionar uma nova conta contábil subordinada ao grupo selecionado (por exemplo, adicionar uma conta ao grupo "1 ATIVO").
Ao selecionar essa opção, o sistema abre os campos laterais para preenchimento dos dados da nova conta.
- Incluir Sub-conta: adicionar uma nova contá contábil que ficará abaixo na classificação da sintética selecionada, essa opção não exibe quando clicado com o direito em uma conta analítica, pois já é o último nível permitido. 
- Excluir: Permite remover o grupo ou conta selecionado, desde que não haja vínculos impeditivos (como lançamentos contábeis ou contas-filhas).
Em geral, essa ação requer confirmação por parte do usuário para evitar exclusões acidentais.
Após inserir todas as informações, as contas sintéticas e analíticas, clique sobre o botão “SALVAR”.
Não é necessário fazer o cadastro de contas de clientes e fornecedores, essas contas auxiliares são geradas através do cadastro de pessoas. Basta marcar “Gerar auxiliares” na conta analítica que será utilizada por clientes e fornecedores.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
24/03/2023
Autor: Krupczak
2507
23/07/2025
Autor: Heloize Silveira
