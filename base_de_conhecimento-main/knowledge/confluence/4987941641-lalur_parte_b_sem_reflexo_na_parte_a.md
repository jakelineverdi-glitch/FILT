---
confluence_page_id: 4987941641
confluence_versao: 2
titulo: "LALUR » Parte B sem reflexo na Parte A"
status: ativa
sincronizado_em: 2026-08-05T13:28:17
---

# LALUR » Parte B sem reflexo na Parte A

Objetivo
Essa rotina permite registrar valores na Parte B que não impactam o cálculo do IRPJ e da CSLL no período atual. Esses saldos serão acumulados e utilizados em períodos futuros.
Acesso
Processos » LALUR » Parte B sem reflexo na Parte A
Índice
- 1.0 Pré-Requisitos
- 2.0 Funcionalidade dos campos e botões
- 3.0 Versão do sistema documentado
1.0 Pré-requisitos
Para o correto funcionamento dessa rotina, é necessário que toda movimentação financeira e contábil da empresa sejam realizadas dentro do sistema ERP Filt. Além disso, deve ser cadastrado uma vigência para o tipo de cálculo, por meio da rotina:
- Configurações » LALUR » IRPJ/CSLL.
E ainda, os tipos de contas de exclusão e adição devem ser cadastrados na seguinte rotina:
- Cadastros » LALUR » Adições e Exclusões.
[conteúdo visual omitido — ver página/tarefa original]
2.0 Funcionalidade dos campos e botões
Ao acessar a rotina, e clicar em “Novo” será apresentado a tela com os seguintes campos para preenchimento:
- Data Lançamento: informe a data do registro. Campo obrigatório.
- Parte B: Selecione uma das opções. Serão listados os registros cadastrados na rotina Cadastros » LALUR » Adições e Exclusões. Campo obrigatório.
- Valor lançamento: preencha o valor do lançamento. Campo obrigatório.
- Conta Padrão Receita Parte B: campo bloqueado para edição, será preenchido de forma automática pela Conta Parte B, do registro selecionado anteriormente no campo Parte B. 
- Imposto: campo bloqueado para edição, será preenchido de forma automática pelo Imposto do registro selecionado anteriormente no campo Parte B. 
- Indicador Lançamento: selecione uma das opções listadas: CR-Crédito, DB-Débito, PF-Prejuízo do exercício (para registrar prejuízo do imposto IRPJ) e BC-Base de cálculo negativa da CSLL (para registrar prejuízo do imposto CSLL). Campo obrigatório.
- Histórico: informe uma descrição para identificar o registro. Campo obrigatório.
- Realização de Valores: selecione Não ou Sim. Deverá ser preenchido somente quando há mudança de tributação para presumido e retorno para o real. 
 Para guardar as informações preenchidas, clique em Salvar.
[conteúdo visual omitido — ver página/tarefa original]
Clicando em Voltar, os dados salvos serão exibidos em grid para consulta.
[conteúdo visual omitido — ver página/tarefa original]
No grid, há também a opção "Filtrar", que permite pesquisas de registros utilizando os mesmos campos mencionados acima.
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2412
27/11/2024
Autor: Karina dos Santos
 
