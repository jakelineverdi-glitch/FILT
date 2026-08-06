---
confluence_page_id: 4987939841
confluence_versao: 2
titulo: "Implantação de Saldo » Contas Contábeis"
status: ativa
sincronizado_em: 2026-08-05T13:28:14
---

# Implantação de Saldo » Contas Contábeis

Objetivo
A implantação dos saldos contábeis é essencial para garantir a continuidade e a consistência das informações financeiras durante a transição entre sistemas. Esse processo consiste na transferência precisa dos saldos das contas contábeis, como ativos, passivos, receitas e despesas, assegurando que os dados estejam corretos e atualizados no novo ambiente, evitando inconsistências que possam comprometer a integridade contábil e a tomada de decisões.
Acesso
Processos » Implantação de Saldo » Contas Contábeis
Índice
1.0 Pré-requisitos
Antes de realizar a implantação dos saldos nas contas contábeis, é fundamental efetuar alguns cadastros e configurações iniciais no sistema.
Cadastros » Contábil » Plano de Contas: deve-se cadastrar um plano de contas específico para a empresa, diferente do ‘Plano de Contas Padrão’, garantindo que as contas sejam reconhecidas corretamente no momento da importação dos saldos.
Configurações » Contábil » Configuração: é necessário definir qual plano de contas será utilizado pela empresa, vinculando o plano cadastrado anteriormente como o plano contábil oficial da organização.
2.0 Contas Contábeis
Ao acessar a rotina, a tela de “Parâmetro” será aberta automaticamente na tela.
- Estabelecimento: define a unidade da empresa para a qual os saldos contábeis serão exibidos.
- Mês: corresponde ao mês de referência da consulta de saldos.
- Ano: corresponde ao ano de referência da consulta de saldos.
Após preencher os campos Estabelecimento, Mês e Ano, e acionar a opção "Buscar", o sistema apresentará o plano de contas com os saldos correspondentes ao último dia útil do mês anterior ao período selecionado. Por exemplo, se for selecionado o mês 07 e o ano 2025, os saldos exibidos corresponderão ao dia 30/06/2025. Essa lógica de busca foi adotada para garantir a integridade das informações contábeis, evitando inconsistências causadas por lançamentos realizados ao longo do período vigente.
[conteúdo visual omitido — ver página/tarefa original]
Após definir os parâmetros, o sistema trará o plano de contas com os saldos de 30/06/2025 (conforme descrito no exemplo acima).
A edição de saldos está restrita exclusivamente às contas analíticas. As contas sintéticas, por sua vez, são atualizadas automaticamente com base nos valores informados nas respectivas contas analíticas subordinadas, garantindo a consolidação correta dos saldos contábeis.
[conteúdo visual omitido — ver página/tarefa original]
No menu 3 pontos é possível selecionar a opção 'Zerar Saldos', ao selecionar essa opção, os saldos do período selecionado serão todos zerados, facilitando assim, o preenchimento dos saldos novos.
[conteúdo visual omitido — ver página/tarefa original]
Após inserir os dados e conferir que os saldos estão corretos, basta clicar em salvar.
3.0 Considerações sobre a Implantação dos Saldos Contábeis
Lembrando que essa rotina possibilita somente implantação de saldos das contas do Ativo e Passivo.
A implantação de saldos pode ser realizada em qualquer período contábil; no entanto, é fundamental considerar que, uma vez executada, essa ação recalcula os valores das contas envolvidas. Por esse motivo, recomenda-se cautela na execução da rotina, evitando múltiplas reimplantação de saldos no mesmo período, a fim de preservar a integridade e a consistência dos dados contábeis da empresa.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2308
27/07/2023
Autor: Marianne
2507
15/07/2025
Revisor: Raquel Trombeta
 
