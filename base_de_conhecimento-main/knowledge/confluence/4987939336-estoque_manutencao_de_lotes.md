---
confluence_page_id: 4987939336
confluence_versao: 2
titulo: "Estoque » Manutenção de Lotes"
status: ativa
sincronizado_em: 2026-08-05T13:28:12
---

# Estoque » Manutenção de Lotes

Objetivo
A rotina "Manutenção de Lotes" permite ao usuário realizar a alteração entre lotes do mesmo item, garantindo o correto ajuste das quantidades em diferentes lotes. A rotina facilita a gestão e a correção da distribuição dos itens entre os lotes.
Acesso
Processos » Estoque » Manutenção de Lotes
Índice
1.0 Pré-requisitos
Para utilizar a rotina de forma eficaz, é necessário:
- Cadastro de item: Possuir itens cadastrados com controle de lote (Geral ou Semente) na rotina Cadastros » Itens » Item. E possuir saldo em pelo menos um lote do item para realizar a transferência. 
2.0 Registros existentes
Ao acessar a rotina será apresentada uma tabela contendo os dados das manutenções de lotes já realizadas anteriormente. Nessa tabela será possível visualizar:
- “Data”: Apresenta a data em que a manutenção em questão foi feita;
- “Item”: Apresenta a descrição do item que teve a manutenção de lote realizada;
- “Lote de Origem”: Apresenta a descrição do lote de origem, ou seja, o lote que teve seu saldo baixado (total ou parcialmente) e transferido para outro saldo; 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção “Manutenção de Lotes”
Ao incluir uma nova manutenção de lotes, será apresentado alguns campos para preenchimento, sendo eles:
- “Item”: Campo para selecionar qual item - que possui controle de lote - terá alteração nos saldos dos mesmos. Campo obrigatório; 
- “Lote”: Campo para selecionar qual lote terá sua quantidade baixada para ser transferida para outro lote do mesmo item. Campo obrigatório; 
- “Justificativa”: Campo para informar o motivo da alteração entre os lotes em questão naquele item. Campo obrigatório; 
[conteúdo visual omitido — ver página/tarefa original]
4.0 Seção “Lotes de Destino”
Após preencher os dados na seção “Manutenções de Lote”, deverá ser selecionado qual será o novo lote que será incluído o saldo retirado do lote anterior. Ao acionar o botão “Adicionar” na seção, será aberta uma nova tela:
[conteúdo visual omitido — ver página/tarefa original]
Nessa modal, serão listados todos os lotes vinculado aquele item, além de apresentar o lote de origem e a quantidade total do mesmo. Para cada lote existente para aquele item, será apresentado:
- “Vencimento”: Apresenta a data de vencimento do lote em questão;
- “Lote”: Apresenta a descrição do lote para ser transferido o saldo; 
- “Origem”: Apresenta se a origem do lote apresentado é própria ou terceiro;
- “Qtd Atual”: Apresenta a quantidade atual de saldo que aquele lote possui; 
- “Qtd a Transferir”: Campo para informar a quantidade que será transferida do lote de origem para o lote de destino;
[conteúdo visual omitido — ver página/tarefa original]
Após acionar o botão “Adicionar” será apresentado na seção “Lotes de Destino” o lote de destino e a quantidade que será transferida. 
[conteúdo visual omitido — ver página/tarefa original]
Para finalizar a transferência dos lotes, basta acionar o botão “Salvar” localizado no canto superior direito da tela, garantindo a manutenção daquele lote. 
Versão do sistema documentado
Versão
Data
Autor/Revisor
202305
31/05/2023
Autor: Afonso Krupczak
202506
26/06/2025
Autora: Marina Cristina Pissáia
