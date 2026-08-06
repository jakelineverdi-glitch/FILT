---
confluence_page_id: 4987925015
confluence_versao: 2
titulo: "Cereais » Cotação"
status: ativa
sincronizado_em: 2026-08-05T13:27:12
---

# Cereais » Cotação

Objetivo
A rotina Cotação tem como objetivo permitir o cadastro de nomes que identificam diferentes negociações ou tipos de produto, como por exemplo “Soja” ou “Milho Verão”. Esses cadastros funcionam como etiquetas que ajudam a organizar e separar operações no sistema.
Ela é usada principalmente para facilitar a gestão de regras específicas como preços, contratos e condições de venda que variam conforme a negociação. Assim, ao vincular uma cotação a um item, o sistema sabe exatamente qual regra aplicar.
Acesso
Cadastros » Cereais » Cotação
Índice
1.0 Pré-requisitos
Não existem pré-requisitos específicos para utilizar a rotina.
2.0 Cadastros de Cotação
Ao acessar a rotina é possível realizar o cadastro de uma nova cotação. Para isso, utilize o botão “Novo” para incluir um novo registro. Caso deseje editar ou visualizar um cadastro já existente, basta clicar sobre a linha correspondente ao registro desejado.
As cotações cadastradas podem, posteriormente, ser vinculadas a itens e utilizadas como base para aplicação de regras comerciais em outras rotinas do sistema.
A tela de “Cotação” se apresenta da seguinte forma: 
[conteúdo visual omitido — ver página/tarefa original]
- Botão novo: Para adicionar uma nova cotação.
- Botão de filtros: Permite filtrar as cotações por código, descrição e tipo de regra.
- Código: Código da cotação.
- Descrição: Deve conter o nome da cotação.
- Tipo de regra: Define o tipo de regra aplicada á cotação.
- Botão ‘Lixeira’: Botão de ação para excluir a cotação.
3.0 Seção “Cotação”
Ao selecionar o botão ‘Novo’ será exibida uma nova tela para realizar o cadastro de uma nova cotação.
[conteúdo visual omitido — ver página/tarefa original]
- Descrição: Campo utilizado para identificar e nomear a cotação. Esse nome serve para facilitar a busca, o controle e o entendimento de qual cotação está sendo utilizada ou cadastrada, podendo incluir informações como data, safra ou finalidade.
- Tipo Regra: Campo que define qual regra será aplicada para a cotação cadastrada. Essa regra orienta como o valor será utilizado no sistema. Por exemplo, pode ser uma cotação comum (valor padrão) ou específica, como uma cotação baseada no PH (Peso Hectolítrico) do produto, se a empresa adotar esse critério para formação de preço.
- Botão de 3 (três) pontos: Este botão oferece ações rápidas relacionadas ao cadastro da cotação. Ao clicar nele, estará disponível a opção de “Excluir”, permitindo que o usuário remova o cadastro selecionado de forma simples e prática, desde que tenha permissão para isso.
3.1 Tipo de Regra
Neste campo pode ser marcado o Tipo Regra que define qual será a lógica de aplicação utilizada na cotação cadastrada.
[conteúdo visual omitido — ver página/tarefa original]
- Nenhuma: opção padrão quando não há regra vinculada. A cotação é apenas descritiva.
- PH: quando a cotação depende do Peso Hectolítrico do produto (por exemplo, PH do grão de Trigo). Nesse caso, uma tabela com faixas de PH será exibida abaixo com os respectivos coeficientes aplicáveis.
- Botão Adicionar: permite incluir novas faixas, e a tabela gerada
4.0 Aplicação da Regra PH
A cotação por PH é uma regra utilizada na formação do preço de cereais, principalmente no mercado de trigo, que leva em consideração o Peso Hectolítrico (PH) do grão. O PH é um indicador da qualidade física do produto, relacionado à densidade dos grãos, e impacta diretamente no valor comercial.
- PH Inicial: É o valor mínimo da faixa de PH que será considerada. Ou seja, o menor valor de PH que entra na regra para aplicação daquele preço ou coeficiente.
- PH Final: É o valor máximo da faixa de PH que será considerada. Ou seja, o maior valor de PH que define até onde essa faixa é válida.
O intervalo de PH Inicial a PH Final forma uma faixa de qualidade dos grãos.
- % Coeficiente: É um fator percentual de ajuste sobre o preço base da cotação. Esse percentual será aplicado para aumentar ou reduzir o preço do item, conforme o PH do grão entregue.
Depois de todos os campos da regra informado basta adicionar.
[conteúdo visual omitido — ver página/tarefa original]
- O sistema permite cadastrar uma cotação vinculada ao tipo de regra “PH”, indicando que o preço pago ao produtor será definido de acordo com a faixa de PH do lote entregue.
- O PH é informado no momento da pesagem ou classificação dos grãos.
- O sistema compara o PH informado com as faixas configuradas na tabela de cotação e, conforme a faixa em que o PH se enquadra, aplica o preço correspondente.
Após inserir todas as informações necessárias, clique em ‘Salvar’. Ou clique em 'Salvar e Incluir Novo' para cadastrar outra cotação.
Depois deve ser acessado o cadastro de itens e vincular esta cotação cadastrada:
entrar na rotina Cadastros » Itens » Itens, devera estar cadastrado o item que será vinculado a cotação criada.
[conteúdo visual omitido — ver página/tarefa original]
Posteriormente na rotina Processos » Cereais » Lançamento de Cotação será lançado o valor da cotação e aplicado a todos os itens vinculados a ela.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2303
23/04/2023
Autor: Krupczak
2409
27/09/2024
Tiago Cenci
2506
13/06/2025
Heloize Silveira
