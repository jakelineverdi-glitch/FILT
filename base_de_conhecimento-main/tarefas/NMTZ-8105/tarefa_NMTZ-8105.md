---
chave: NMTZ-8105
tipo: Bug
area: fiscal
status: CONCLUIDA
extraido_em: 2026-08-05
---

# NMTZ-8105 — Snapshot do Jira

> Gerado por `scripts/criar_pasta_tarefa.py` a partir do `jira_adapter`.
> Isto é um retrato do momento da extração — para o estado atual da
> tarefa, consulte o Jira diretamente. Rode com `--atualizar-jira` para
> regravar este arquivo com um snapshot mais recente.

## summary

Não está sendo criada conta contábil no registro 0500 do sped contribuições quando alterada a conta contábil de um registro na filial

## description

1 - Rotina(s)
1.1 - SPED Contribuições
- Caminho: Processos » Arquivos Digitais» Sped Contribuições;
- Regra de negócio: Esta rotina existe para que o responsável fiscal/contábil gere o arquivo do SPED Contribuições de forma consistente com a escrituração e o plano de contas vigente, assegurando a conformidade legal e a integridade das informações enviadas ao Fisco.
- Pré-requisitos: Para utilizar esta rotina, é necessário:
- Possuir a configuração do SPED Contribuições parametrizada;
- Possuir matriz e filial cadastradas;
- Possuir lançamentos contábeis;
- Possuir notas fiscais emitidas e recebidas.
- Como usar:  
2 - História de usuário
2.1 - Registro 0500 não apresenta todas as contas contábeis que possuem movimentação
- Descrição: Quando acesso um lançamento contábil de uma filial e alterar o lançamento originado de uma nota fiscal, ao gerar o arquivo do SPED Contribuições as contas contábeis alteradas não são incluídas no registro 0500 (Plano de Contas).
- Simulação:
- Empresa emite NF-e tanto pela matriz quanto pela filial;
- Matriz e filial utilizam o mesmo plano de contas e a mesma configuração de contabilização;
- É feito um ajuste manual no lançamento contábil de uma NF emitida pela filial;
- A conta contábil vinculada à receita na escrituração da NF é alterada para uma conta diferente da configuração padrão (ou diferente das já utilizadas);
- Ao gerar o SPED Contribuições, o sistema não inclui a conta no registro 0500;
- Esse comportamento compromete a integridade do arquivo, pois o registro 0500 é obrigatório para referenciar todas as contas utilizadas nos demais registros;
- Evidências:
3 - Requisitos
3.1 - Gerar registro 0500 conforme utilização das contas contábeis na matriz/filial
- Descrição: Neste requisito deve ser corrigido as informações do registro 0500 – Plano de Contas, garantindo a inclusão de todas as contas efetivamente utilizadas.
- Funcionalidades:
- Ao utilizar uma conta contábil na filial, que nunca foi utilizada na matriz e vincular essa conta em uma nota fiscal, ao gerar o arquivo SPED Contribuições o sistema deve realizar uma varredura no Registro F550 e identificar as contas contábeis e preencher o registro 0500 com todas as contas utilizadas nos registros do F550, afim de sempre manter o vinculo de contas com o plano de contas.
- Protótipo:
- Dependência: Não se aplica;
4 - Critérios de aceite
4.1 - Gerar registro 0500 conforme utilização das contas contábeis na matriz/filial
- Garantir que, ao gerar o arquivo SPED Contribuições, todas as contas contábeis utilizadas nos lançamentos vinculados aos registros C100 sejam incluídas no registro 0500.
- Garantir que, ao utilizar uma conta contábil na filial que nunca foi utilizada na matriz, o sistema identifique e inclua essa conta automaticamente no registro 0500.
- Garantir que a varredura realizada pelo sistema capture todas as contas contábeis efetivamente utilizadas, mantendo a integridade e o vínculo correto com o plano de contas no arquivo SPED Contribuições.
- Realizar alterações em lançamentos contábeis tanto na matriz e filial.
- Realizar testes em diferentes regimes tributários.




## comment

Ao criar uma nova contabilização para uma determinada operação na filial essa conta contábil não é registrada no 0500
---
 Se puder revisar por gentileza.
---
 revisado.
---
Teste realizado com o cenário descrito na issue: cadastro de uma nova conta contábil na filial (nunca utilizada na matriz) vinculada a uma nota fiscal. Ao gerar o arquivo do SPED Contribuições, o registro 0500 foi criado corretamente, incluindo a conta nova.
Não foi possível reproduzir o problema relatado — o comportamento já está funcionando como esperado. Tarefa sem necessidade de ação de código.


---
.
---
⚠️ Alteração não permitida no campo "Estimativa Desenvolvimento".
A tarefa está CONCLUÍDA e o valor foi restaurado automaticamente.
Usuário: 

## customfield_10068

1 - Menu
Processos » Arquivos Digitais » Sped Contribuições
2 - Objetivo
Adequado o SPED Contribuições para incluir todas as contas contábeis com movimentação no registro 0500 (Plano de Contas).
3 - Alteração
Adequada a geração do arquivo SPED Contribuições, passando a incluir no registro 0500 (Plano de Contas) todas as contas contábeis efetivamente utilizadas no período, mesmo aquelas decorrentes de ajustes manuais em lançamentos de notas fiscais de filiais ou que sejam exclusivas de filiais.

## customfield_10059

.

## customfield_10049

.

## customfield_10050

Cenário 1 – Inclusão de conta contábil alterada em lançamento da filial no registro 0500 do SPED Contribuições
- Dado que o usuário possui matriz e filial cadastradas com o mesmo plano de contas e configuração de contabilização
- E existe uma nota fiscal emitida pela filial com lançamento contábil vinculado
- E o usuário altera manualmente a conta contábil do lançamento para uma conta nunca utilizada na matriz
- Quando o usuário gera o arquivo do SPED Contribuições pelo caminho Processos » Arquivos Digitais » Sped Contribuições
- Então a conta contábil alterada utilizada na filial é incluída automaticamente no registro 0500 do arquivo gerado
Resultado Esperado:
A conta contábil utilizada no lançamento da filial, mesmo nunca tendo sido utilizada na matriz, é apresentada no registro 0500 do SPED Contribuições.
Cenário 2 – Inclusão de todas as contas contábeis utilizadas nos lançamentos vinculados aos registros C100 no registro 0500
- Dado que o usuário possui lançamentos contábeis vinculados a registros C100 tanto na matriz quanto na filial
- E cada lançamento utiliza contas contábeis distintas
- Quando o usuário gera o arquivo do SPED Contribuições
- Então todas as contas contábeis utilizadas nos lançamentos vinculados aos registros C100 são incluídas no registro 0500
Resultado Esperado:
O registro 0500 do SPED Contribuições contém todas as contas contábeis utilizadas nos lançamentos vinculados aos registros C100, independentemente de serem da matriz ou filial.
Cenário 3 – Inclusão de contas contábeis utilizadas em diferentes regimes tributários no registro 0500
- Dado que o usuário possui empresas cadastradas em diferentes regimes tributários
- E existem lançamentos contábeis utilizando contas distintas em cada regime
- Quando o usuário gera o arquivo do SPED Contribuições para cada empresa
- Então todas as contas contábeis efetivamente utilizadas em cada regime tributário são incluídas no registro 0500 correspondente
Resultado Esperado:
O registro 0500 do SPED Contribuições de cada empresa apresenta todas as contas contábeis utilizadas nos lançamentos, respeitando o regime tributário de cada uma.
Cenário 4 – Inclusão de contas contábeis alteradas em lançamentos tanto na matriz quanto na filial
- Dado que o usuário realiza alterações manuais em lançamentos contábeis de notas fiscais tanto na matriz quanto na filial, utilizando contas diferentes das configuradas originalmente
- Quando o usuário gera o arquivo do SPED Contribuições
- Então todas as contas contábeis alteradas e utilizadas nos lançamentos da matriz e da filial são incluídas no registro 0500
Resultado Esperado:
O registro 0500 do SPED Contribuições inclui todas as contas contábeis utilizadas após alterações manuais em lançamentos, tanto na matriz quanto na filial.

## customfield_10051

Microsserviços relacionados
- SPED Contribuições — não foi necessária alteração de código.
Origem da inconsistência
Não confirmada. Foi reproduzido o cenário descrito na issue — cadastro de uma nova conta contábil na filial, nunca utilizada na matriz, vinculada a uma nota fiscal — e o registro 0500 do SPED Contribuições foi gerado corretamente, incluindo a conta nova.
Solução técnica
Nenhuma ação de código foi realizada. O comportamento já está funcionando como esperado no ambiente de testes; a tarefa foi encerrada sem necessidade de correção.
