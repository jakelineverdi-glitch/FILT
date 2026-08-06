---
confluence_page_id: 4987936718
confluence_versao: 3
titulo: "Precificação » Formação de Preço"
status: ativa
sincronizado_em: 2026-08-05T13:27:48
---

# Precificação » Formação de Preço

Objetivo
A formação de preço é uma etapa crucial para o sucesso de qualquer negócio, otimizando a eficiência e garantindo uma maior precisão nos cálculos de preços.
Acesso
Processos » Precificação » Formação de Preço
Glossário de Ícones
Glossário de Ícones
Descrição do Processo
 Ao acessar a rotina mencionada, o usuário será redirecionado para uma tela específica:
[conteúdo visual omitido — ver página/tarefa original]
Por Período de Compra: Intervalo de tempo de uma compra. 
Por Produto: Classificação de informações por item ou mercadoria.
Filial: Unidade operacional fora da matriz. 
Fornecedor: Pessoa ou empresa que fornece produtos ou serviços.
Nota Fiscal: Documento que registra transações comerciais. 
Nível do Grupo: Classificação hierárquica de elementos semelhantes. 
Grupo: Conjunto de elementos com características comuns. 
Período de Compra Inicial: Data de início do período de compras. 
Período de Compra Final: Data de término do período de compras. 
Produto: Item ou mercadoria.
Após preencher os campos do filtro basta clicando em ‘Filtrar’, o sistema retornará os itens encontrados. 
[conteúdo visual omitido — ver página/tarefa original]
Assim que for selecionado o item que precisa, basta clicar em “Próximo“ que será redirecionado para a seguinte tela:

[conteúdo visual omitido — ver página/tarefa original]
Nesta tela é possível ser adicionado um novo preço direto no campo “Preço vigente”, porém se for necessário, poderá ser usado campos das variáveis.
Final Fixo: Valor ou número que não sofre alterações ou variações. 
Arredondar Múltiplo de: Arredondar um valor para o múltiplo mais próximo de um número especificado. Adicional %: Porcentagem adicional a ser aplicada a um valor ou preço. 
Adicional R$ Fixo: Valor adicional fixo a ser adicionado a um valor ou preço. 
Utilizar Fórmula do Item: Utilizar a fórmula específica de um item para cálculos ou determinações.
Escolher Fórmula: Opção de selecionar uma fórmula específica para realizar cálculos ou determinações.

Após clicar em próximo será mostrado a seguinte tela informando o novo preço, e a % alterada.

[conteúdo visual omitido — ver página/tarefa original]
Após basta clicar em “Confirmar”.
Configurações Necessárias
 
 
Aplicar e replicar o preço de venda
Depois de terminar a formação de preço, ao clicar em "Confirmar", o sistema abre a janela "Aplicar novo preço de venda", onde você escolhe onde o novo preço será gravado.
- Onde deseja gravar o preço de venda calculado? (obrigatório) — lista suspensa com três opções: Tabela de Preço, Item ou Ambos.
- Se escolher Tabela de Preço ou Ambos, aparece o campo "Selecione a(s) tabela(s) de preço que receberá(ão) a atualização" (obrigatório, seleção múltipla), que mostra todas as tabelas que contêm os itens da formação de preço. Por padrão já vêm marcadas as tabelas vigentes. Há um atalho para ERP » Cadastros » Precificação » Tabela de Preço.
- Botões: Cancelar (fecha sem alterar) e Confirmar (só fica disponível depois de preencher os campos obrigatórios).
Replicação para outras filiais
- Se a tabela estiver vinculada a outras filiais e o item for compartilhado, ao confirmar aparece o aviso "Deseja replicar esse preço para as demais filiais vinculadas à tabela de preços?", com os botões Replicar e Não replicar. Ao replicar, o preço é aplicado nas demais filiais da mesma tabela; ao não replicar, a alteração fica só na filial atual.
- Se escolher Ambos e o item for compartilhado, aparece a janela "Replicar Preço de Venda" para escolher as filiais de destino:
- Filial origem: já vem com a filial atual (não pode ser alterada).
- Filial destino (obrigatório): mostra as filiais ativas no compartilhamento do item; tem o botão "Adicionar todos"; por padrão todas vêm selecionadas.
- Botões: Confirmar (replica os preços) e Cancelar (volta sem alterar).
- Se escolher Item e o item for compartilhado, ao confirmar aparece o aviso "Deseja replicar esse preço para as demais filiais?" (Replicar / Não replicar). Ao replicar, abre a mesma janela "Replicar Preço de Venda".
Janela para incluir o item em tabela de preço
Ao salvar um novo item em Cadastros » Itens » Item, se a empresa tiver tabelas de preço cadastradas, aparece a janela "Adicionar item à tabela de preço".
- Selecione a(s) tabela(s) de preço onde o item será adicionado (não obrigatório, seleção múltipla) — mostra as tabelas vigentes da empresa. Se houver só uma, já vem selecionada.
- Caixa de seleção "Replicar para as demais filiais": já vem marcada.
- Botões: Confirmar (só fica disponível após escolher ao menos uma tabela) e Cancelar.
- Ao confirmar: o sistema verifica se as tabelas escolhidas não têm o mesmo parâmetro de preço. Se tiverem, mostra o aviso "Não é possível incluir o item em tabelas vinculadas ao mesmo parâmetro de preço. Exclua uma das tabelas para prosseguir." e o item não é incluído. Se não houver esse conflito, o item é adicionado às tabelas escolhidas.
- Replicação: se a caixa "Replicar para as demais filiais" estiver marcada e as tabelas/itens forem compartilhados, a inclusão é feita automaticamente também nas demais filiais. Se não estiver marcada, o item é adicionado só na filial atual.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
Maio 2023
31/05/2023
Autor: Afonso Krupczak
0725
16/07/2025
Revisor: João V Noal
0726
28/07/2026
Toni ROger
