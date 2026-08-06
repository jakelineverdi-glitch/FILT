---
confluence_page_id: 4987925320
confluence_versao: 2
titulo: "Cereais » Tipo de Pesagem"
status: ativa
sincronizado_em: 2026-08-05T13:27:14
---

# Cereais » Tipo de Pesagem

Objetivo
O objetivo da tela Tipo de Pesagem é permitir o cadastro, consulta e gerenciamento dos diferentes tipos de pesagens utilizadas nas operações do ERP, como pesagem de entrada, saída, transbordo, entre outras. Cada tipo cadastrado serve como parâmetro para identificar e classificar corretamente os romaneios, controlar regras específicas do processo e garantir a rastreabilidade e consistência das informações durante a movimentação de produtos no sistema.
Acesso
Cadastros » Cereais » Tipo de Pesagem
Índice
1.0 Pré-requisito
Esta rotina somente terá pré-requisitos obrigatórios (como natureza de operação) se a opção “Gerar Nota” estiver habilitada durante a configuração do tipo de pesagem. Caso contrário, não é necessário preencher esses dados para o funcionamento da rotina.
2.0 Tipo de Pesagem
Ao entrar na rotina terá acesso ao cadastro da “Tipo de Pesagem”. A tela permite a visualização e gestão dos diferentes tipos de pesagem cadastrados no sistema. Abaixo, a explicação de cada campo exibido na grid:
A tela se apresenta da seguinte forma:
[conteúdo visual omitido — ver página/tarefa original]
- Código: número identificador único de cada tipo de pesagem no sistema.
- Tipo: define se a pesagem é de Entrada, Saída, Transbordo, entre outras categorias, conforme a operação que será executada.
- Descrição: campo de texto onde é informado o nome ou uma breve descrição do tipo de pesagem, como “Pesagem Milho” ou “Soja em grãos”. Serve para identificação prática e personalizada.
- Ações: coluna com ícones para excluir registros existentes ou executar outras ações como edição (caso esteja disponível).
Essa tela permite também ordenar colunas, paginar os registros, e editar clicando em cima do cadastro e clicando no botão “Novo” para incluir novos tipos de pesagem.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Tipo de Pesagem
Define as configurações básicas da pesagem.
- Tipo: Seleciona se a pesagem será de Entrada ou Saída.
- Descrição: Nome descritivo do tipo de pesagem (ex: Pesagem Milho).
- Safra Padrão (opcional): Define a safra que será sugerida automaticamente durante a pesagem.
- Item: Produto padrão da pesagem (ex: Soja, Milho, Trigo).
2.2 Desmembramento
- Quando a opção “Realizar Desmembramento” estiver marcada, o sistema permitirá dividir uma carga em múltiplos romaneios, de acordo com o critério de desmembramento selecionado. Essa funcionalidade é utilizada em situações em que o volume total precisa ser distribuído entre diferentes destinatários, produtores ou contratos.
O desmembramento pode ser realizado de duas formas:
- Peso liquido: A divisão é feita pelo peso real do produto, já descontando tara, impurezas e umidade.
- Serve quando a divisão deve considerar somente o produto aproveitável.
- Peso bruto: A divisão é feita com base no peso total carregado, sem aplicar descontos no momento do desmembramento.
- Esse tipo de desmembramento é usado quando se deseja repartir a carga conforme o peso bruto total (Ou seja, o desmembramento é feito pelo peso bruto, mas o resultado final de cada romaneio será ajustado conforme seus próprios descontos, gerando pesos líquidos menores).
2.3 Obrigatoriedades
Se marcado os checkbox define quais informações serão obrigatórias no momento da pesagem.
-  Nota do Produtor: Exige o preenchimento do número da nota fiscal do produtor.
-  Safra: Obriga o usuário a informar a safra do produto.
-  Captura de Imagem: Requer que o sistema capture uma imagem via câmera integrada.
-  PH: Torna obrigatória a medição e lançamento do PH na pesagem.
- Falling Number: Torna obrigatória o preenchimento do FN na pesagem.
2.4 Falling Number
- Exibe campo Falling Number: Habilita ou desabilita o uso do Falling Number na rotina de pesagem. 
- Quando marcado → libera o preenchimento do FN durante a pesagem.
- Quando desmarcado → a rotina funciona normalmente sem exigir o FN.
- Regra Falling Number : Permite selecionar qual regra de validação será aplicada ao FN,  as opções vêm do cadastro de regras de Falling Number no ERP, cada regra contém limites mínimos e máximos aceitos, só fica disponível se o checkbox Exibe campo Falling Number estiver marcado.
2.5 Comportamentos
Configura ações automáticas ou padrões no processo.
-  Imprimir Peso Desmembrado: Se ativado, imprime o peso detalhado de cada parte da carga desmembrada.
-  Imprimir Dois Romaneios por Página: Otimiza a impressão, colocando dois romaneios por folha.
- Gerar nota fiscal automaticamente?: Define se o sistema gerará a nota fiscal ao final da pesagem.
- Opções comuns: Não Gerar, Gerar após pesagem, Gerar manualmente, etc.
- Natureza Operação NF-e: Escolha da CFOP que será usada na nota fiscal.
Este campo só deve ser obrigatório se a opção anterior estiver marcada para gerar nota.
- Transferência de Entrada: Ao selecionar o checkbox, o sistema habilita o campo Natureza de Operação da NF-e, restringindo a seleção exclusivamente à opção Transferência entre Filiais – Entrada. Esse mesmo checkbox também habilita a modal de seleção das notas fiscais de transferência, permitindo a escolha e o vínculo correto da nota de origem.
2.6 Descontos Padrões
- Área para adicionar regras de desconto automático, como desconto por umidade, impureza, etc., que serão aplicadas nesse tipo de pesagem, esse desconto é cadastrado na rotina ERP » Cadastros » Cereais » Tipo de Desconto .
2.7 Classificações
- Permite cadastrar regras de classificação específicas que deverão ser avaliadas e registradas durante a pesagem (ex: Soja RR e Soja Intacta RR2 PRO).
2.9 Produtor Rural 
- Romaneio Produtor Rural: Quando marcado, indica que a operação envolve romaneio específico para produtores rurais, habilitando os campos contábeis e a natureza fiscal apropriada.
- Natureza de Operação: Define o tipo de movimentação da produção do produtor rural; utilizada para gerar saldo de estoque na entrada de produção (ex.: soja colhida).
- Conta de Débito Contábil: Representa o destino do valor na contabilidade; geralmente associada a contas como "Estoque de Produtos Agrícolas", indicando aumento de ativo.
- Conta de Crédito Contábil: Indica a origem do valor contabilizado; pode estar vinculada a contas como "Produção em Andamento" ou "Receita de Produção Agrícola", conforme o plano de contas.
Após o preenchimento destes dados, clicando em “Salvar” será finalizado o cadastro.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
 2303
23/03/2023
Autor: Krupczak
2409
27/09/2024
Tiago Cenci
2507
03/07/2025
Heloize Silveira
 
