---
confluence_page_id: 4987931978
confluence_versao: 4
titulo: "Movimentações Fiscais » Nota Fiscal » Moeda Indexadora"
status: ativa
sincronizado_em: 2026-08-05T13:28:53
---

# Movimentações Fiscais » Nota Fiscal » Moeda Indexadora

Objetivo
Permitir a emissão e o registro de notas fiscais utilizando uma moeda estrangeira como referência comercial, aplicando automaticamente a cotação oficial para conversão dos valores em reais, garantindo conformidade fiscal, precisão nos cálculos e rastreabilidade da operação.
---
Acesso:
Cadastros » Operações » Natureza de Operação.
Índice
---
Pré-requisitos
- Permissão de acesso à rotina Nota Fiscal
Caminho: Configurações » Usuários » Permissões
O usuário deve possuir permissão para acessar e operar a rotina de Nota Fiscal.
- Cadastro de Moeda Indexadora
Caminho: Cadastros » Moeda Indexadora » Moeda
Utilizado para definir as moedas que poderão ser usadas como indexadoras.
- Cadastro de Moeda Diária (Cotação)
Caminho: Cadastros » Moeda Indexadora » Moeda Diária
Necessário para informar a cotação da moeda por data.
- Natureza de Operação configurada para Moeda Indexadora
Caminho: Cadastros » Fiscal » Natureza de Operação
---
Nota Fiscal — Moeda Indexadora
Configuração na Natureza de Operação
Seção Moeda Indexadora
Na Natureza de Operação do tipo Documento Fiscal, é exibida a seção Moeda Indexadora, localizada abaixo da seção Geral.
[conteúdo visual omitido — ver página/tarefa original]
Funcionalidade:
- Permite definir se a natureza de operação utilizará moeda indexadora;
- A configuração impacta diretamente a exibição e o comportamento da Nota Fiscal.
- Essa seção já existe para Pedido e Contrato e foi estendida para Documento Fiscal.
Campos disponíveis
- Moeda
Campo para informar a moeda indexadora. Possui link direto para o cadastro de moedas.
- Data da Cotação
Campo para informar a data da cotação da moeda. Possui link para o cadastro de moeda diária.
- Valor da Cotação
Campo bloqueado, preenchido automaticamente pelo sistema com base na moeda e data informadas.
- [conteúdo visual omitido — ver página/tarefa original]
Regras de validação
- Caso a moeda ou a data de cotação sejam informadas sem existir valor de cotação cadastrado, o sistema bloqueará a confirmação da nota e exibirá a mensagem:
- "Moeda e/ou data de cotação informada sem valor de cotação, cadastre uma moeda diária."
Valores Indexados no card Item
No card Item da Nota Fiscal, quando utilizada moeda indexadora, são exibidos os seguintes campos adicionais:
- Valor Unitário Indexado
- Total Bruto Indexado
- Total Líquido Indexado
[conteúdo visual omitido — ver página/tarefa original]
- O desconto unitário e o total de desconto do item passam a ser exibidos na moeda indexada;
- Os valores em reais continuam sendo calculados automaticamente pelo sistema.
Inclusão de Itens com Moeda Indexadora
Durante a inclusão de itens na Nota Fiscal:
[conteúdo visual omitido — ver página/tarefa original]
- O campo Valor Unitário Indexado é exibido ao lado do campo Quantidade Unitária;
- O campo Valor Unitário (R$) fica desabilitado;
- O desconto é calculado com base no valor indexado;
- O Valor Total Indexado (Líquido) é exibido abaixo do valor total em reais;
- Ao incluir um novo item, os valores indexados são zerados automaticamente.
Edição de Itens com Moeda Indexadora
Na edição de itens, além dos campos já apresentados, são exibidos:
- Valor Unitário Indexado (destacado em azul);
- Valor Total Indexado (destacado em azul);
- Valor Total Tributável Indexado;
- Valor Produto Indexado;
- Valor Contábil Indexado.
Observações
- Os valores de frete não são negociados em moeda indexadora, sempre permanecem em reais;
- Contudo, o sistema realiza a conversão para somar corretamente nos totalizadores indexados
[conteúdo visual omitido — ver página/tarefa original]
Validações Gerais
- Notas de devolução herdam automaticamente os dados de moeda indexadora da nota de origem;
- Notas sem moeda indexadora continuam funcionando normalmente;
- No cancelamento da nota, os campos de moeda indexadora ficam bloqueados;
- Caso a natureza permita moeda indexadora, mas os dados não sejam informados, a nota poderá ser emitida normalmente em reais;
- Os dados de moeda indexadora só são exibidos quando Moeda, Data da Cotação e Valor da Cotação estiverem preenchidos.
Vídeo Demonstrativo da Rotina
[conteúdo visual omitido — ver página/tarefa original]
Versão
Data da Documentação
Autor/Revisor
18/12/2025
Autor: Toni Roger
