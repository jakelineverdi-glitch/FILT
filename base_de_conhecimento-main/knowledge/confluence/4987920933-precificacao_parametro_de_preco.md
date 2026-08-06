---
confluence_page_id: 4987920933
confluence_versao: 3
titulo: "Precificação » Parâmetro de Preço"
status: ativa
sincronizado_em: 2026-08-05T13:27:00
---

# Precificação » Parâmetro de Preço

Objetivo
A rotina Parâmetro de Preço tem como objetivo permitir o cadastro de regras comerciais específicas para aplicação de preços diferenciados no sistema, com base em condições como filiais, clientes, marcas, grupos de itens, regiões e outros critérios. Essa funcionalidade contribui para a gestão estratégica de precificação, possibilitando a criação de regras flexíveis e automáticas de acréscimos ou descontos, com vigência controlada. Os parâmetros definidos permitem que as condições comerciais sejam aplicadas automaticamente nos pedidos de venda e demais processos, evitando alterações manuais, garantindo consistência na política de preços e otimizando o tempo da equipe comercial.
Acesso
Cadastros » Precificação  » Parâmetro de Preço
Índice
1.0 Pré-requisitos
É necessário possuir acesso à rotina e já ter cadastradas previamente as tabelas de preço e demais entidades utilizadas nas regras, como marcas, grupos de itens, pessoas e filiais.
2.0 Parâmetro de Preço
Ao acessar a rotina, clique no botão “Novo” para iniciar o cadastro de um novo parâmetro de preço. O cadastro é composto por três áreas principais: Vigência, Condições e Regras, cada uma com seus respectivos campos.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Vigência
Nesta seção são definidos os dados básicos e o período de validade da regra:
- Descrição: Nome que identifique claramente o objetivo da regra de preço.
- Início da Vigência e Fim da Vigência: Datas que delimitam o período em que o parâmetro será aplicado no sistema.
- Limite Financeiro: Data opcional que pode ser usada para controlar a validade financeira da condição, especialmente em casos de promoções com prazo determinado.
- Tabela(s) de Preço: Seleção de uma ou mais tabelas de preço previamente cadastradas, nas quais a regra será aplicada.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Condições
Esta seção define os filtros que determinam quando e para quem a regra será aplicada. Os campos são opcionais e podem ser combinados para cenários específicos:
- Filial
- Tipo de Pessoa (Física/Jurídica)
- Pessoa
- Marca
- Nível de Grupo
- Vendedor
- Cidade
- UF (Estado)
Exemplo: É possível aplicar uma condição apenas para clientes do tipo pessoa jurídica, localizados em uma cidade específica, comprando produtos de uma determinada marca.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Regras
A seção de Regras permite configurar a aplicação de acréscimos ou descontos, e é dividida em:
[conteúdo visual omitido — ver página/tarefa original]
2.3.1 Base para Variação
Define qual fator será utilizado como referência para o cálculo da variação. Pode ser baseado na Data Base, Número de Dias ou Forma de Parcelamento.
- Data Base: Data de referência para aplicação da regra.
- Acréscimo: Percentual a ser somado sobre a base de cálculo.
- Desconto: Percentual a ser subtraído da base de cálculo.
É possível configurar simultaneamente acréscimos e descontos.
[conteúdo visual omitido — ver página/tarefa original]
2.3.2 Tipo de Variação
- Comercial: É a forma mais usual, onde a aplicação do percentual cadastrado (acréscimo/desconto) sobre o preço base é sempre direta. 
- Exemplo prático:
- O valor de venda do item é de R$ 100,00 na tabela de preço e a correção informada no campo “Acréscimo” pela data base está com índice de 10,00%. Supondo que a data base informada no parâmetro é 30/05/2026.
- Data prazo do pedido: 30/06/2026
- Subtração: (30/06/2026 - 30/05/2026) = 30 dias 
- Agora será necessário encontrar a variação dentro do mês (30 dias):
- (10,00% (índice de acréscimo do parâmetro) / 30 (dias do mês)) x 30 (subtração das datas) = 10,00% de acréscimo
- Por fim, encontra-se o valor para a venda com data de pagamento 30/06/2026: 
- R$ 100,00 (preço base para 30/05/2026) + 10,00% (acréscimo a ser aplicado) = R$ 110,00
- Racional: O índice percentual não é aplicado diretamente sobre o preço base. É subtraído o desconto sobre o total de 100,00% e multiplicado esse resultado sobre o valor total, sendo desconto ou acréscimo (exemplo: (100,00% - 10,00% = 90,00%) → (90,00% / 100 = 0,90).
- Exemplo prático:
- O valor de venda do item é de R$ 100,00 na tabela de preço e a correção informada no campo “Acréscimo” pela data base está com índice de 10,00%. Supondo que a data base informada no parâmetro é 30/05/2026.
- Data prazo do pedido: 30/06/2026
- Subtração: (30/06/2026 - 30/05/2026) = 30 dias 
- Agora será necessário encontrar a variação dentro do mês (30 dias):
- (10,00% (índice de acréscimo do parâmetro) / 30 (dias do mês)) x 30 (subtração das datas) = 10,00% de acréscimo
- Em seguida encontra-se o fator para realizar o cálculo:
- (100,00% - 10,00%) = 90,00% → 90,00% / 100 = 0,90
- Por fim, encontra-se o valor para a venda com data de pagamento 30/06/2026: 
- R$ 100,00 (preço base para 30/05/2026) / 0,90 (índice de acréscimo a ser aplicado) = R$ 111,11
[conteúdo visual omitido — ver página/tarefa original]
2.3.3 Variação Por
Permite configurar regras específicas por diferentes critérios:
- Marca
- Nível de Grupo
- Tipo de Pessoa
É possível incluir múltiplas variações específicas por critério, clicando no botão de adição após preencher as opções.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.4 Regras Fixas
Essa seção permite definir condições em que a aplicação da regra será fixa, isto é, sem possibilidade de variação. Podem ser aplicadas sobre os seguintes elementos:
- Marca
- Nível de Grupo
- Tipo de Pessoa
- Cidade
- UF
- Forma de Parcelamento
- Quantidade
Essas regras fixas garantem que, independentemente de outras variações, a condição será sempre aplicada quando os critérios forem atendidos.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2303
24/03/2023
Autor: Krupczak
2508
01/08/2025
Revisor: Maria Carolina
