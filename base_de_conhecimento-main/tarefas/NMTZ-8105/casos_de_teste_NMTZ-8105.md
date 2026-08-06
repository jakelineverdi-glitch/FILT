---
chave: NMTZ-8105
---

# Casos de teste — NMTZ-8105

Caso de Teste 01 - Incluir no registro 0500 conta contábil utilizada em lançamento vinculado ao registro C100
```
Dado que existe um lançamento contábil vinculado a um registro C100 na matriz
E a conta contábil desse lançamento está corretamente configurada no plano de contas
Quando o usuário gerar o arquivo do SPED Contribuições pelo caminho Processos » Arquivos Digitais » Sped Contribuições
Então a conta contábil utilizada no lançamento vinculado ao C100 deve constar no registro 0500
```

Caso de Teste 02 - Incluir automaticamente no registro 0500 conta contábil da filial nunca utilizada na matriz
```
Dado que a matriz e a filial utilizam o mesmo plano de contas e a mesma configuração de contabilização
E existe uma nota fiscal emitida pela filial com lançamento contábil vinculado
E o usuário altera manualmente a conta contábil desse lançamento para uma conta nunca utilizada na matriz
Quando o usuário gerar o arquivo do SPED Contribuições
Então a conta contábil alterada na filial deve ser incluída automaticamente no registro 0500
```

Caso de Teste 03 - Preencher o registro 0500 a partir da varredura das contas contábeis identificadas no registro F550
```
Dado que existem lançamentos contábeis com contas distintas vinculadas a registros F550
Quando o usuário gerar o arquivo do SPED Contribuições
Então o sistema deve identificar todas as contas contábeis presentes nos registros F550 gerados
E incluir cada uma dessas contas no registro 0500, mantendo o vínculo com o plano de contas
```

Caso de Teste 04 - Incluir no registro 0500 conta contábil alterada manualmente em lançamento da matriz
```
Dado que existe uma nota fiscal emitida pela matriz com lançamento contábil vinculado
E o usuário altera manualmente a conta contábil desse lançamento para uma conta diferente da configuração padrão
Quando o usuário gerar o arquivo do SPED Contribuições
Então a conta contábil alterada no lançamento da matriz deve ser incluída no registro 0500
```

Caso de Teste 05 - Incluir no registro 0500 conta contábil alterada manualmente em lançamento da filial
```
Dado que existe uma nota fiscal emitida pela filial com lançamento contábil vinculado
E o usuário altera manualmente a conta contábil desse lançamento para uma conta diferente da configuração padrão
Quando o usuário gerar o arquivo do SPED Contribuições
Então a conta contábil alterada no lançamento da filial deve ser incluída no registro 0500
```

Caso de Teste 06 - Incluir no registro 0500 as contas contábeis utilizadas por empresa no regime tributário Lucro Real
```
Dado que existe uma empresa cadastrada no regime tributário Lucro Real
E existem lançamentos contábeis dessa empresa utilizando contas distintas
Quando o usuário gerar o arquivo do SPED Contribuições dessa empresa
Então todas as contas contábeis efetivamente utilizadas devem ser incluídas no registro 0500
```

Caso de Teste 07 - Incluir no registro 0500 as contas contábeis utilizadas por empresa no regime tributário Lucro Presumido
```
Dado que existe uma empresa cadastrada no regime tributário Lucro Presumido
E existem lançamentos contábeis dessa empresa utilizando contas distintas
Quando o usuário gerar o arquivo do SPED Contribuições dessa empresa
Então todas as contas contábeis efetivamente utilizadas devem ser incluídas no registro 0500
```
