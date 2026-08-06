---
confluence_page_id: 4987939093
confluence_versao: 3
titulo: "Cereais  »  Faturamento de eventos contratuais"
status: ativa
sincronizado_em: 2026-08-05T13:28:11
---

# Cereais  »  Faturamento de eventos contratuais

Objetivo
Esta rotina existe para gerar contas a pagar (duplicatas) automaticamente a partir de eventos definidos no contrato ou ligados a notas fiscais. Otimizando tempo, evitando erros de cálculo e mantendo os pagamentos corretos e no prazo.
Acesso
ERP » Filt » Processos » Cereais » Faturamento de Eventos Contratuais
Índice
1.0 Pré-requisitos
- Possuir acesso à rotina Processos » Cereais » Faturamento de Eventos Contratuais.
- Possuir eventos contratuais cadastrados na rotina Cadastros » Cereais » Eventos Contratuais. 
- Possuir contratos cadastrados na rotina Processos » Cereais » Contratos com eventos contratuais vinculados. 
- Caso seja faturado por nota fiscal, a mesma precisa possuir contrato com eventos contratuais vinculado. 
2.0 Faturamento de Eventos Contratuais
2.1 O que é e quando usar
- Para que serve: gerar, de forma automática, as contas a pagar que estão previstas nos eventos do contrato ou nos eventos da nota fiscal ligada ao contrato.
- Quando usar: no fechamento do mês, nas datas combinadas no contrato, ou sempre que houver uma nota fiscal que precise gerar um evento a pagar.
2.1.1 Lista de faturamentos
Ao abrir a rotina, você verá uma lista de faturamentos já feitos. Ela mostra, para cada linha:
- Código do faturamento (um número único para identificar);
- Data do faturamento (é possível mudar a ordem da lista usando as setas de ordenação);
- Contrato (com link para abrir o contrato);
- Número do contrato do cliente (se o cliente tiver um número próprio);
- Nome do cliente;
- Valor total.
[conteúdo visual omitido — ver página/tarefa original]
No topo da tela no canto direito estão dispostos os seguintes botões:
- Novo: para inclusão de novo evento contratual; 
- Filtrar: abre uma janela lateral buscar por faturamentos específicos.
2.2 Como filtrar faturamentos existentes
Ao acionar o botão “Filtrar” será apresentada uma tela lateral com os seguintes campos: 
- Natureza da Operação: é possível selecionar uma natureza de operação específica para filtrar os faturamentos correspondentes.  
- Controle de Safra: é possível selecionar uma safra específica para filtrar. 
- Nº Contrato (Empresa): campo para digitar o número interno do contrato (o número do sistema).
- Nº Contrato (Terceiros): campo para digitar o número do contrato dado pelo cliente.
- Contratado/Contratante: campo para buscar clientes ou fornecedores específicos para filtrar os faturamentos, 
Ao final da tela são apresentados os seguintes botões: 
- Filtrar: aplica a busca localizando faturamentos específicos conforme os campos preenchidos; 
- Limpar: apaga todas as informações preenchidas nos campos;
- Fechar: fecha a tela de filtro sem aplicar as informações preenchidas. 
No canto direito dos campos “Natureza da Operação”, “Controle de Safra” e “Contrato/existe um link de acesso rápido, permitindo acessar de forma ágil a rotina de cadastro do campo correspondente. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Como fazer um novo faturamento 
Na tela da lista, clique em “Novo”.
[conteúdo visual omitido — ver página/tarefa original]
Será aberta a tela principal do faturamento, apresentando os seguintes campos: 
- Data: campo para selecionar a data referente ao faturamento do evento; 
- Número do Contrato: campo para selecionar o número do contrato ao qual deseja realizar o faturamento; 
- Safra: campo para informar a safra desejada, caso possua safra informada no contrato selecionado, o campo virá preenchido automaticamente; 
- Tipo de Faturamento: 
- Eventos do Contrato: quando a busca for pelos eventos do contrato; 
- Eventos da Nota Fiscal: quando a busca dos eventos for feita pela nota fiscal vinculada ao contrato.
4.0 Gerando um novo faturamento 
4.1 Gerar a fatura
Para gerar a fatura referente ao faturamento de contrato, é necessário acionar o botão “Gerar Faturas”, que só é habilitado após os campos obrigatórios estarem preenchidos e o registro estiver salvo. Após acionar o botão, é apresentada uma janela para selecionar quais eventos serão faturados: 
[conteúdo visual omitido — ver página/tarefa original]
Nessa tela são apresentados todos os eventos contratuais vinculados no contrato. São apresentadas as seguintes informações: 
- Contrato: indica o número do contrato ao qual será faturado; 
- Evento contratual: indica o evento contratual que está vinculado no contrato;
- Valor: indica o valor calculado pelo evento contratual;
- Vencimento: indica a data de vencimento da duplicata que será gerada referente ao evento; 
É apresentado uma caixa de seleção ao lado de cada evento contratual, permitindo selecionar apenas os eventos aos quais será gerada a duplicata: 
[conteúdo visual omitido — ver página/tarefa original]
Após marcar qual(is) evento(s) será gerado a fatura, basta clicar em “Salvar”, botão localizado na parte inferior da tela. Em seguida as duplicatas geradas vão ser listadas na tela:
[conteúdo visual omitido — ver página/tarefa original]
4.2 Seção “Duplicatas do faturamento“
Este card serve para facilitar a visualização das duplicadas que foram geradas pelo evento contratual. Nele serão apresentadas as seguintes colunas: 
- Contrato: apresenta o número do contrato vinculado ao evento faturado; 
- Evento contratual: apresenta a descrição do evento faturado; 
- Documento financeiro: apresenta o número do documento financeiro gerado com um link para acesso rápido; 
- Valor: apresenta o valor do evento gerado; 
- Vencimento: apresenta a data de vencimento do documento gerado. 
[conteúdo visual omitido — ver página/tarefa original]
Na tela ainda é apresentado um ícone de lixeira, que permite a exclusão do documento gerado. 
[conteúdo visual omitido — ver página/tarefa original]
4.3 Regras para exclusão de fatura 
Caso um evento contratual tenha mais de uma parcela para o mesmo contrato, as duplicatas devem ser excluídas em conjunto.
[conteúdo visual omitido — ver página/tarefa original]
Clicando no botão “Confirmar“ o sistema valida se existem baixas vinculadas a alguma das parcelas. Caso existam baixas vinculadas, as duplicadas NÃO são excluídas e o sistema apresenta um alerta. 
[conteúdo visual omitido — ver página/tarefa original]
Caso o faturamento selecionado não tenha baixas vinculadas, a duplicata é excluída normalmente.
[conteúdo visual omitido — ver página/tarefa original]
4.4 Filtrar e exibir eventos do tipo contrato na tela  
- A busca só deve ocorrer quando o Tipo de Faturamento for Eventos do Contrato.
- Se o evento for calculado por nota fiscal, apenas irá trazer os eventos que faturam por nota fiscal.
- Se o evento for calculado por contrato, apenas irá trazer os eventos que faturam por contrato.
- A caixa de seleção no cabeçalho deve marcar/desmarcar todos os itens.
- Eventos já faturados não devem aparecer na listagem.
4.5 Como é realizado o cálculo do faturamento 
O  sistema vai gerar uma linha para cada um dos eventos contratuais vinculados.
As regras para o cálculo se aplicam tanto para eventos do tipo faturamento para Nota Fiscal quanto para Contrato, sendo divididas nos tipos de cálculo:
---
4.5.1 Tipos de cálculo
- Por valor fixo
O valor considerado é o que está definido no campo Valor do evento contratual.
Exemplo: Evento com valor fixo de R$ 1.500,00 → o faturamento será exatamente esse valor.
- Percentual da Operação
O cálculo é feito aplicando um percentual sobre o valor do contrato.
Fórmula:
```
(valor do contrato × valor do evento) ÷ 100
```
Exemplo: Contrato R$ 100.000, evento 5% → R$ 5.000.
- Valor por quantidade
Multiplica a quantidade do produto do contrato pelo valor definido no evento.
Fórmula:
```
quantidade do produto × valor do evento
```
Exemplo: 200 sacas × R$ 10,00 → R$ 2.000.
- Por Peso
Esse tipo de cálculo é utilizado quando o contrato trabalha com quantidade em peso (ex.: quilos ou toneladas).
Fórmula:
```
(Quantidade convertida em KG) × (Cotação UPF ÷ fator de conversão da UPF) × (Percentual ÷ 100)
```
Onde:
- Quantidade em KG → quantidade informada no contrato.
- Cotação da UPF → valor da moeda diária definido no evento contratual.
- Fator de conversão da UPF → converte a unidade da cotação em quilos.
- Exemplo: 1 tonelada = 1.000 kg, logo fator de conversão = 1.000.
- Percentual → valor definido no campo Valor do evento contratual.
5.0 Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
2508
18/08/2025
Mayara Xavier Simões
2507
11/09/2025
Maria Eduarda Battisti
Sem versão na tarefa
18/11/2025
Maria Eduarda Battisti
