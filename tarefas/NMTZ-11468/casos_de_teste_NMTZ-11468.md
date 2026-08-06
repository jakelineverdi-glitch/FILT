---
chave: NMTZ-11468
---

# Casos de teste — NMTZ-11468

Caso de Teste 01 - Configurar Chave de Acesso SMEPA-MS em Arquivos Digitais para qualquer filial
```
Dado que o usuário acessa o menu "Arquivos Digitais" em Configurações > Fiscal
E clica em "Novo" e seleciona uma filial de qualquer UF
Quando seleciona a obrigação "SMEPA/MS" no campo de seleção de obrigações disponíveis
Então o campo "Chave de Acesso SMEPA-MS" é exibido para preenchimento
E ao salvar, a configuração é vinculada à filial selecionada e pode ser editada posteriormente sem duplicar registros
```

Caso de Teste 02 - Exibir SMEPA/MS como obrigação disponível para filiais de qualquer UF
```
Dado que o usuário acessa o menu "Arquivos Digitais" em Configurações > Fiscal
E clica em "Novo" e seleciona uma filial cuja UF não seja MS
Quando visualiza o campo de seleção de obrigações disponíveis
Então a obrigação "SMEPA/MS" aparece normalmente como opção para seleção
```

Caso de Teste 03 - Vincular e remover Código Produto SMEPA/MS em mercadoria
```
Dado que o usuário acessa o cadastro de um item em Cadastros > Mercadorias > Item > Dados Adicionais
E visualiza a aba "SMEPA/MS" disponível
Quando pesquisa e seleciona um código do catálogo oficial SMEPA/MS no campo "Código Produto SMEPA/MS"
Então ao salvar, o vínculo é persistido e permanece ao reabrir o item
E ao limpar o campo e salvar novamente, o vínculo é removido sem erro
```

Caso de Teste 04 - Gerar prévia da declaração separando estoque próprio e sementes
```
Dado que a filial possui Chave de Acesso SMEPA-MS configurada
E existem itens com saldo de estoque físico próprio no período, sendo um marcado como semente e outro não, ambos com código SMEPA/MS vinculado
Quando o usuário acessa o menu SMEPA/MS, seleciona a filial, referência e tipo de declaração "Original" e clica em "Gerar"
Então na aba Detalhamento, o item não semente aparece na coluna "Próprio (Kg)" e o item semente na coluna "Sementes (Kg)"
E a coluna "Total (Kg)" corresponde à soma das demais colunas
```

Caso de Teste 05 - Gerar prévia com estoque de terceiros do MS e de outra UF
```
Dado que existem itens com saldo de estoque "DE TERCEIROS" no período, um com nota fiscal de proprietário do MS e outro de outra UF
Quando o usuário gera a declaração para a filial e período preparados
Então na aba Detalhamento, o item com proprietário de MS aparece na coluna "Depósito (Kg)" e o de outra UF na coluna "Outra UF (Kg)"
```

Caso de Teste 06 - Gerar prévia com estoque próprio em terceiros
```
Dado que existe saldo de estoque "EM TERCEIROS" no período, com nota fiscal de remessa para depósito identificando o terceiro
Quando o usuário gera a declaração para a filial e período preparados
Então o valor é somado ao total do produto correspondente na declaração gerada
```

Caso de Teste 07 - Bloquear geração da declaração sem Chave de Acesso configurada
```
Dado que a filial não possui Chave de Acesso SMEPA-MS cadastrada em Arquivos Digitais
Quando o usuário tenta gerar a declaração SMEPA/MS para essa filial
Então o sistema bloqueia a geração e exibe mensagem informando que a Chave de Acesso não está configurada
```

Caso de Teste 08 - Bloquear geração da declaração para período futuro
```
Dado que a filial possui Chave de Acesso SMEPA-MS configurada
Quando o usuário seleciona um mês/ano posterior ao mês atual como referência e clica em "Gerar"
Então o sistema bloqueia a geração e exibe mensagem de período inválido/futuro
```

Caso de Teste 09 - Itens sem Código Produto SMEPA/MS: confirmação de pendências
```
Dado que existe item com saldo de estoque no período e sem "Código Produto SMEPA/MS" vinculado
Quando o usuário clica em "Gerar" para a filial e período com esse item
Então é exibido um diálogo listando o item pendente e solicitando confirmação
E ao cancelar, a declaração gerada é descartada
E ao confirmar, a aba Detalhamento fica disponível sem o item pendente
```

Caso de Teste 10 - Bloquear envio por terceiro não localizado
```
Dado que existe saldo de estoque "EM TERCEIROS" ou "DE TERCEIROS" para um item sem nota fiscal de remessa/retorno de depósito cadastrada
Quando o usuário tenta gerar a declaração para a filial e período com esse item
Então é exibida mensagem de impedimento citando o item
E o botão Enviar não fica disponível enquanto houver impedimento
```

Caso de Teste 11 (depende de API real da SMEPA-MS — pode não ser executável em QA sem Chave de Acesso e IE válidas junto à IAGRO-MS/SEGI-MS) - Enviar declaração e conferir retorno da API SMEPA-MS
```
Dado que a filial possui Chave de Acesso e IE válidas para o ambiente de homologação da SMEPA-MS
E a declaração já foi gerada sem impedimentos
Quando o usuário clica em "Enviar"
Então a aba Retorno exibe status "Enviado", protocolo e mensagem da API
E os botões de download dos JSONs de envio e retorno funcionam corretamente
```

Caso de Teste 12 (depende de chamada real à API/servidor de token da SMEPA-MS — pode exigir chave inválida de propósito para reproduzir a falha) - Tratar erro no envio (falha de autenticação ou API)
```
Dado que a filial possui Chave de Acesso inválida ou indisponível configurada
E a declaração foi gerada sem impedimentos
Quando o usuário clica em "Enviar"
Então a aba Retorno exibe status "Erro" com mensagem descritiva
E o JSON de Retorno pode ser baixado contendo o erro retornado
```

Caso de Teste 13 - Histórico de transmissões: reenvio para o mesmo período
```
Dado que já existe ao menos uma transmissão registrada para a filial e período
Quando o usuário gera e envia novamente a declaração para a mesma filial e período
Então um novo registro é criado no histórico, sem sobrescrever ou remover o anterior
E ao filtrar por um período sem transmissões, as abas Retorno e Detalhamento aparecem vazias
```

Caso de Teste 14 - Listagem do histórico de transmissões SMEPA/MS
```
Dado que existem ao menos duas transmissões registradas para a filial logada, com tipos de declaração e/ou status diferentes
Quando o usuário acessa SMEPA/MS e visualiza a grid de listagem
Então a grid exibe as colunas Referência, Tipo de declaração e Status, uma linha por transmissão
E ao clicar em uma linha, abre o formulário em modo leitura com as abas Retorno e Detalhamento preenchidas
E ao clicar em Novo, o formulário abre limpo para nova declaração
E a grid não permite alterar ou excluir registros diretamente
E ao trocar para filial sem transmissões, a grid aparece vazia
```
