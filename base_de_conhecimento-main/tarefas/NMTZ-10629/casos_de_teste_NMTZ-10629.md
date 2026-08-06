---
chave: NMTZ-10629
---

# Casos de teste — NMTZ-10629

Caso de Teste 01 - Listar cadastros de Base de Cálculo na tela principal com as colunas corretas
```
Dado que existem bases de cálculo cadastradas no sistema
Quando o analista fiscal acessa ERP » Configurações » Fiscal » Base de Cálculo
Então o sistema exibe uma tabela com todos os cadastros existentes
E a tabela apresenta as colunas Código, Descrição e % sobre a base corretamente preenchidas
```

Caso de Teste 02 - Abrir modal de cadastro ao clicar no botão "Novo"
```
Dado que o analista fiscal está na tela principal da rotina Base de Cálculo
Quando ele clica no botão "Novo"
Então o sistema abre o modal de cadastro com os campos Descrição, % sobre o cálculo e N° de meses a retroagir
E exibe os grupos "Parâmetros de Cálculo" e "Variáveis de Cálculo" disponíveis para configuração
```

Caso de Teste 03 - Salvar novo cadastro de Base de Cálculo com geração automática de código
```
Dado que o analista fiscal preenche o modal de cadastro com Descrição "Base ICMS" e % sobre o cálculo 18,00
E deixa o campo N° de meses a retroagir em branco
Quando ele clica no botão "Salvar"
Então o sistema persiste o cadastro e gera automaticamente um código sequencial
E a nova base aparece listada na tela principal com o código, descrição e percentual informados
```

Caso de Teste 04 - Pesquisar bases de cálculo pelo texto informado
```
Dado que existem múltiplos cadastros de Base de Cálculo com descrições variadas
Quando o analista fiscal informa "ICMS" no campo de pesquisa e aciona o filtro
Então o sistema exibe somente as bases cuja descrição contém o texto "ICMS"
```

Caso de Teste 05 - Validar que o cadastro de Base de Cálculo é geral entre estabelecimentos
```
Dado que o analista fiscal cadastrou uma Base de Cálculo estando na matriz da empresa
Quando um usuário acessa a rotina Base de Cálculo em uma filial da mesma empresa
Então o sistema exibe a base cadastrada na matriz disponível na listagem da filial
E a base pode ser utilizada normalmente a partir da filial
```

Caso de Teste 06 - Ignorar filtro de sub-aba quando "Configuração Ativa" está desmarcada
```
Dado que o analista fiscal configura registros na sub-aba Operações marcados como Ativo
E deixa o checkbox "Configuração Ativa" desmarcado
Quando o cálculo da base é executado
Então o sistema ignora completamente o filtro de Operações, independentemente dos registros marcados
```

Caso de Teste 07 - Considerar somente registros marcados como Ativo quando "Configuração Ativa" está habilitada
```
Dado que o analista fiscal marca o checkbox "Configuração Ativa" na sub-aba Modelo
E seleciona apenas o registro "NF-e" como Ativo na tabela
Quando o cálculo da base é executado
Então o sistema considera apenas documentos do modelo NF-e na apuração
```

Caso de Teste 08 - Filtrar por tipo de operação na sub-aba Operações
```
Dado que o analista fiscal acessa Parâmetros de Cálculo > Documentos > Operações
E marca a Configuração Ativa
Quando ele seleciona os checkboxes "Entrada" e "Saída"
Então o sistema considera apenas documentos fiscais de entrada e de saída no cálculo da base
```

Caso de Teste 09 - Exibir tabela de CFOP para seleção manual quando nenhum tipo de operação é selecionado
```
Dado que o analista fiscal habilita a Configuração Ativa na sub-aba Operações
E não seleciona nenhum dos checkboxes de tipo de operação (Entrada, Saída, Normal, Devolução, Transferência, Serviço)
Quando ele visualiza a sub-aba Operações
Então o sistema exibe a tabela de seleção manual com as colunas Ativo, Operação, Descrição, Movimentação e CFOP
E somente os CFOPs marcados como Ativo participam do cálculo
```

Caso de Teste 10 - Adicionar e remover séries manualmente na sub-aba Séries
```
Dado que o analista fiscal habilita a Configuração Ativa na sub-aba Séries
Quando ele informa o código "1" no campo "Nova série" e clica em "Adicionar"
Então a série "1" é incluída na tabela de séries configuradas
Quando ele aciona o botão de exclusão da série "1" na listagem
Então a série é removida da configuração e deixa de ser considerada no cálculo
```

Caso de Teste 11 - Filtrar documentos pela sub-aba Tributação ICMS
```
Dado que o analista fiscal habilita a Configuração Ativa na sub-aba Tributação ICMS
E marca como Ativo o CST "060"
Quando o cálculo da base é executado
Então o sistema considera apenas itens de documentos com CST de ICMS "060"
```

Caso de Teste 12 - Localizar registros na sub-aba Tributação ICMS pelo campo Filtrar
```
Dado que o analista fiscal está na sub-aba Tributação ICMS com múltiplos CSTs cadastrados
Quando ele informa "060" no campo "Filtrar"
Então a listagem exibe apenas os registros cujo código CST ou descrição correspondem ao texto informado
```

Caso de Teste 13 - Filtrar documentos pela sub-aba Tributação PIS/COFINS
```
Dado que o analista fiscal habilita a Configuração Ativa na sub-aba Tributação PIS/COFINS
E marca como Ativo o CST "50"
Quando o cálculo da base é executado
Então o sistema considera apenas itens de documentos com CST de PIS/COFINS "50"
```

Caso de Teste 14 - Exigir campos obrigatórios ao acionar "Testar Base"
```
Dado que o analista fiscal está no modal de cadastro da Base de Cálculo
Quando ele clica no botão "Testar Base" e tenta calcular sem informar Estabelecimento
Então o sistema impede a execução e exibe mensagem informando que o campo é obrigatório
Quando ele tenta calcular sem informar Data Início
Então o sistema impede a execução e exibe mensagem informando que o campo é obrigatório
Quando ele tenta calcular sem informar Data Fim
Então o sistema impede a execução e exibe mensagem informando que o campo é obrigatório
```

Caso de Teste 15 - Exibir a seção "Filtros aplicados" antes de executar o cálculo
```
Dado que o analista fiscal aciona o botão "Testar Base" em uma Base de Cálculo com filtros configurados
Quando o card de teste é aberto, antes de qualquer cálculo ser executado
Então a seção "Filtros aplicados" é exibida imediatamente com o resumo das configurações (Geral, Operações, Modelo, Variáveis de Cálculo, entre outras ativas)
```

Caso de Teste 16 - Calcular e exibir o resultado somente leitura no "Testar Base"
```
Dado que o analista fiscal informa Estabelecimento, Data Início e Data Fim no card de "Testar Base"
Quando ele clica no botão "Calcular"
Então o sistema executa o cálculo conforme as configurações da base e o período informado
E exibe o valor apurado no campo "Resultado do cálculo", que não permite edição manual
E o botão "Detalhar" é habilitado
```

Caso de Teste 17 - Detalhar os documentos que compuseram o cálculo
```
Dado que o analista fiscal executou o cálculo da base e o botão "Detalhar" está habilitado
Quando ele clica em "Detalhar"
Então o card se expande para tela cheia exibindo uma tabela paginada de documentos
E a tabela contém as colunas Estabelecimento, Nº Nota, Série, Emissão, Movimentação, Modelo, CFOP, CST, Pessoa, Item e Valor Contábil
E o campo Nº Nota é exibido como link, permitindo navegar ao documento fiscal correspondente
```

Caso de Teste 18 - Fechar o card de "Testar Base" sem alterar o cadastro
```
Dado que o card de "Testar Base" está aberto no modal de cadastro
Quando o analista fiscal clica no botão "Fechar"
Então o sistema fecha o card e retorna ao modal de cadastro sem realizar nenhuma alteração na configuração
```

Caso de Teste 19 - Considerar apenas o mês de execução quando "N° de meses a retroagir" não é informado
```
Dado que o analista fiscal configura uma base de cálculo sem preencher o campo "N° de meses a retroagir"
Quando o cálculo é executado para o mês de execução Janeiro/2025
Então o sistema considera somente o saldo do mês de execução Janeiro/2025
```

Caso de Teste 20 - Somar saldos dos meses anteriores quando "N° de meses a retroagir" é informado
```
Dado que o analista fiscal configura "N° de meses a retroagir" com o valor 2
Quando o cálculo é executado para o mês de execução Janeiro/2025
Então o sistema soma o saldo de Janeiro/2025 com os saldos de Dezembro/2024 e Novembro/2024
E o resultado final corresponde ao somatório dos três meses
```

Caso de Teste 21 - Respeitar a virada de ano no cálculo retroativo
```
Dado que o analista fiscal configura "N° de meses a retroagir" com valor maior que os meses restantes do ano corrente
Quando o cálculo é executado para um mês de execução no início do ano
Então o sistema considera corretamente os meses do ano anterior na composição do resultado
```

Caso de Teste 22 - Aplicar a retroatividade tanto para documentos fiscais quanto para contas contábeis
```
Dado que o analista fiscal configura "N° de meses a retroagir" com o valor 1
E habilita "Considerar valores por contas" com contas configuradas
Quando o cálculo da base é executado para um período de referência
Então o sistema soma o saldo do mês de execução com o saldo do mês anterior tanto para os valores de documentos fiscais quanto para os valores das contas contábeis
```

Caso de Teste 23 - Disponibilizar variáveis de valores fiscais da aba Gerais para a fórmula
```
Dado que o analista fiscal acessa Documentos > Valores > aba Gerais
Quando ele seleciona variáveis como Valor Frete, Valor Contábil e Base de Cálculo de PIS/COFINS
Então as variáveis selecionadas ficam disponíveis para uso na fórmula do grupo Variáveis de Cálculo
```

Caso de Teste 24 - Disponibilizar variáveis de valores da aba IVA (CBS/IBS) para a fórmula
```
Dado que o analista fiscal acessa Documentos > Valores > aba IVA
Quando ele seleciona as variáveis Base de Cálculo CBS e Valor do Imposto IBS
Então os valores são obtidos corretamente da aba IBS/CBS dos itens da nota
E as variáveis selecionadas ficam disponíveis para uso na fórmula do grupo Variáveis de Cálculo
```

Caso de Teste 25 - Ignorar dados contábeis quando "Considerar valores por contas" está desmarcado
```
Dado que o checkbox "Considerar valores por contas" está desmarcado no cadastro da Base de Cálculo
Quando o cálculo da base é executado
Então o sistema não considera nenhum dado contábil na apuração do valor
E a tabela de Contas Contábeis não é exibida em tela
```

Caso de Teste 26 - Configurar contas contábeis com diferentes tipos de saldo e percentuais
```
Dado que o analista fiscal marca "Considerar valores por contas" e configura duas contas:
  | Conta         | Tipo de Saldo | Saldo Ant. Transf. | %    |
  | 2 — PASSIVO   | Crédito       | NÃO                | 100% |
  | 3 — RESULTADO | Inicial       | SIM                | 50%  |
Quando o cálculo da base é executado para o período informado
Então o sistema recupera o saldo de cada conta conforme o tipo de saldo, o percentual e a configuração de Saldo Ant. Transf.
E o resultado exibido corresponde à soma ponderada dos saldos das duas contas
```

Caso de Teste 27 - Filtrar saldo de conta contábil por Centro de Resultado
```
Dado que uma conta contábil está configurada com "Tipo de Saldo" igual a "Centro de Resultado"
E um Centro de Resultado específico está vinculado à conta
Quando o cálculo da base é executado
Então o saldo considerado é filtrado exclusivamente pelo Centro de Resultado vinculado à conta
```

Caso de Teste 28 - Montar fórmula combinando bases de cálculo e operadores matemáticos
```
Dado que o analista fiscal acessa o grupo Variáveis de Cálculo de uma Base de Cálculo
Quando ele arrasta a base "BC SAÍDA", aplica o operador de subtração e arrasta a base "BC ENTRADAS", seguido do operador de divisão e o valor fixo "2"
Então a fórmula "BC SAÍDA - (BC ENTRADAS / 2)" é montada corretamente na área de fórmula
E o botão "Testar Base" calcula o resultado com base na fórmula montada, exibindo o valor apurado antes de salvar
```

Caso de Teste 29 - Tratar variável sem valor no período como zero na fórmula
```
Dado que uma fórmula referencia uma base de cálculo sem movimentação no período de execução
Quando o cálculo da base é executado
Então o sistema considera essa variável como zero
E o cálculo é concluído normalmente, sem interrupção
```

Caso de Teste 30 - Respeitar a precedência matemática e o uso de parênteses na fórmula
```
Dado que o analista fiscal monta a fórmula "BC SAÍDA * 3 + BC ENTRADAS * 2" no grupo Variáveis de Cálculo
Quando o cálculo é executado
Então o sistema calcula primeiro as multiplicações e depois a soma, na ordem: (BC SAÍDA * 3) + (BC ENTRADAS * 2)
E o resultado exibido corresponde à aplicação correta da precedência matemática
```

Caso de Teste 31 - Excluir notas com status inválido do cálculo da base
```
Dado que existem, no período de apuração, notas fiscais com status Autorizada, Cancelada, Inutilizada e Rejeitada
E uma base configurada para considerar Valor Contábil das notas de saída
Quando o cálculo da base é executado
Então o sistema considera apenas as notas com status Autorizada
E, ao Detalhar, nenhuma nota Cancelada, Inutilizada ou Rejeitada aparece na listagem de documentos
```
