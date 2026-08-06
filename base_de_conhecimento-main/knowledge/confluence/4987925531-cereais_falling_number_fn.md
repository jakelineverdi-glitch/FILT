---
confluence_page_id: 4987925531
confluence_versao: 2
titulo: "Cereais » Falling Number (FN)"
status: ativa
sincronizado_em: 2026-08-05T13:27:15
---

# Cereais » Falling Number (FN)

Objetivo
A rotina de Falling Number tem como finalidade registrar e controlar de forma padronizada os resultados de análises laboratoriais que medem a atividade enzimática (alfa-amilase) em grãos, especialmente trigo. O recurso garante rastreabilidade da qualidade do lote, associando cada resultado às operações de entrada, contratos e romaneios no ERP. Além disso, assegura precisão na classificação comercial, aplicando automaticamente regras de preço, descontos ou restrições de uso, promovendo conformidade com padrões de mercado e maior eficiência no processo de recebimento e comercialização de grãos.
Acesso
Cerais » Cadastros » Falling Number (FN)
Índice
1.0 Pré-requisito
Para usar a rotina de Falling Number (FN), primeiro é preciso habilitar a opção Exibe campos Falling Number no card Falling Number, dentro da rotina Cadastros » Cereais » Tipo de Pesagem. Com essa opção ativada, os campos de FN passam a ficar disponíveis na pesagem. Depois, no campo Regra de Falling Number, deve ser selecionada a regra que será aplicada, definindo os limites e critérios aceitos. Caso a empresa queira que essa regra seja obrigatória em todas as pesagens, basta marcar o checkbox Falling Number no card Obrigatoriedade. Nesse cenário, o sistema passa a exigir o preenchimento do FN e valida os valores de acordo com a regra configurada.
2.0 Falling Number (FN)
A tela de Falling Number é utilizada para gerenciar as regras relacionadas a esse parâmetro de qualidade dos grãos. Nela, o usuário pode visualizar todas as regras já cadastradas em formato de lista, identificadas por um código sequencial e uma descrição que indica a composição da regra, como por exemplo FN + PH.
[conteúdo visual omitido — ver página/tarefa original]
- Coluna Código: Número identificador único de cada regra cadastrada. sequencial e facilita a referência rápida ao registro.
- Coluna Descrição: Texto utilizado para identificar a regra de Falling Number. Definido no cadastro da regra.
- Coluna Ações
- Ícone de Copiar: permite duplicar um cadastro existente para criar novas linhas de regras. Esse recurso é necessário porque, após uma regra ser utilizada, não é possível incluir novas linhas diretamente nela. Assim, ao copiar, o usuário gera uma nova versão da regra que pode receber ajustes ou complementações.
- Ícone de três pontos: Abre um menu com ações rápidas que permitem inativar a regra quando ela estiver ativa ou reativá-la caso esteja inativa.
2.1 Cadastro Falling Number (FN)
Essa tela é a de cadastro e manutenção de regras de Falling Number (FN), onde o usuário define os parâmetros e intervalos que serão aplicados na classificação e avaliação da qualidade dos grãos.
[conteúdo visual omitido — ver página/tarefa original]
- Descrição: Texto utilizado para identificar a regra de Falling Number. Pode ser nomeado apenas como FN ou receber qualquer descrição definida pelo usuário, como por exemplo FN + PH (Peso Hectolítrico), indicando que a regra combina diferentes parâmetros.
- Observação: Campo opcional para anotações adicionais, pode ser usado para explicar o objetivo da regra, citar a safra ou registrar particularidades.
- Exemplo: “Regra válida para trigo safra 2025”.
Para adicionar uma nova regra, clique no botão “Adicionar” dentro da seção Regras por intervalo de parâmetro. Assim que a nova linha for criada, o sistema exibirá uma mensagem de confirmação informando que “Uma nova linha editável foi adicionada”, orientando o usuário a clicar na faixa para editar os dados. Ao fazer isso, uma nova linha será aberta na tabela, permitindo preencher os campos necessários (FN inicial, FN final, PH inicial, PH final e Finalidade) para configurar o intervalo desejado.
[conteúdo visual omitido — ver página/tarefa original]
- Botão Novo: Abre uma tela em branco para cadastrar uma nova regra de Falling Number, deve ser usado sempre que for necessário criar um novo conjunto de parâmetros (FN e PH).
- Exemplo: ao clicar em Novo, o usuário pode iniciar um novo cadastro.
- Botão Salvar: Grava as informações inseridas ou alteradas na regra, se houver mais de uma linha de parâmetros na tabela, todas serão salvas juntas, o sistema só permite salvar se não houver sobreposição de faixas entre FN e PH, ao salvar com sucesso, o sistema exibe uma mensagem de confirmação (toast verde).
2.2 Regras por intervalo de parâmetro
- Coluna #: Mostra a ordem da linha dentro da regra.
- Exemplo: linhas 1, 2 e 3 representam diferentes faixas de valores cadastrados.
- FN inicial e FN final: Definem o intervalo do Falling Number. O valor inicial deve sempre ser menor que o final.
- Exemplo: FN de 0 a 200 → classificado como Baixa qualidade.
- Exemplo: FN de 301 a 400 → classificado como Excelente.
- PH inicial e PH final: Definem o intervalo do Peso Hectolítrico (PH) para aquela faixa de FN. O valor inicial também deve ser menor que o final.
- Exemplo: PH entre 77 e 78.
- A regra só é válida se tanto o FN quanto o PH estiverem dentro do intervalo definido.
- Finalidade: Mostra a classificação qualitativa atribuída ao intervalo. É a tradução prática do resultado técnico.
- Exemplos: “Baixa qualidade”, “Muito bom”, “Excelente”.
- Ações (ícone de lixeira): Permite excluir a linha da regra. Só pode ser usado se essa linha ainda não tiver sido aplicada em nenhum processo.
- Botão “Adicionar regra”: Inclui novas faixas de parâmetros (FN e PH) dentro da mesma regra.
- Exemplo: cadastrar um intervalo de FN 401 a 500 com PH 79 a 80, atribuindo a finalidade “Premium”.
- Campo com 3 traços (≡): Permite mover as linhas para reordenar a prioridade das regras. Assim, o usuário pode organizar a ordem de aplicação conforme a necessidade.
2.3 Sobreposição de faixas (regras)
O sistema não permite cadastrar faixas em que os intervalos de FN e PH se sobreponham ao mesmo tempo, pois isso geraria conflito na classificação. Os intervalos cadastrados devem ser exclusivos, sem que duas faixas diferentes compartilhem valores iguais ou se cruzem. Quando ocorre sobreposição, as linhas ficam destacadas em vermelho e o sistema exibe uma mensagem de alerta, impedindo o salvamento. Essa regra garante que cada lote de grãos seja enquadrado em apenas uma faixa, sem risco de duplicidade na classificação.
[conteúdo visual omitido — ver página/tarefa original]
O sistema possui flexibilidade: é permitido repetir o mesmo intervalo de FN desde que os valores de PH sejam diferentes, ou repetir o mesmo intervalo de PH desde que os valores de FN sejam diferentes. Nessas situações, o sistema salva normalmente, exibindo a mensagem de confirmação. Essa regra garante que não haja conflito, pois cada lote sempre será classificado em apenas uma faixa.
Isso garante que não haja ambiguidade: sempre que um lote cair dentro de uma combinação de FN e PH, será classificado em apenas uma faixa.
[conteúdo visual omitido — ver página/tarefa original]
“Após cadastrar e salvar a regra, o próximo passo é vinculá-la ao tipo de pesagem. Para isso, basta selecionar a regra desejada no campo correspondente dentro do cadastro de tipo de pesagem. Dessa forma, sempre que esse tipo de pesagem for utilizado, o sistema aplicará automaticamente os parâmetros configurados na regra de Falling Number.”
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2509
29/09/2025
Autor: Heloize
