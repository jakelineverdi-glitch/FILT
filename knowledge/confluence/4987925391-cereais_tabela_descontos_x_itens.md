---
confluence_page_id: 4987925391
confluence_versao: 2
titulo: "Cereais » Tabela Descontos X Itens"
status: ativa
sincronizado_em: 2026-08-05T13:27:15
---

# Cereais » Tabela Descontos X Itens

Objetivo
A tela Tabela Desconto x Itens tem como objetivo permitir o cadastro e a parametrização de regras específicas de desconto aplicadas a cada item (como soja, milho, trigo etc.) com base em análises de qualidade, como umidade, impureza e ardidos. Essa rotina garante que o sistema aplique automaticamente os percentuais de desconto durante o lançamento do romaneio, ajustando o peso líquido da carga de forma precisa, conforme as particularidades de cada produto negociado.
Acesso
Caminho: ERP » Cadastros » Cereais » Tabela Descontos x Itens
Índice:
1.0 Pré-requisito
Para utilizar esta rotina, é necessário:
- Itens de cereais previamente cadastrados (ex.: Milho, Soja, Trigo).
Caminho:  
- Tipos de desconto já definidos (ex.: Umidade, Impureza, PH, etc.).
Caminho:  
2.0 Descrição do Processo
Ao entrar na rotina, o usuário terá acesso à tela de Tabela Descontos x Itens. Nessa tela, é possível adicionar um novo registro clicando no botão Novo, editar/visualizar um registro existente clicando sobre a linha correspondente na listagem, apagar um registro já existente por meio da ação de exclusão (ícone de lixeira) e filtrar a listagem para localizar um registro específico conforme os critérios informados no painel de filtros.
2.1 Listagem de registros — Tabela Descontos x Itens
Descrição
A tela inicial apresenta uma listagem das tabelas de desconto cadastradas pelo usuário, organizada em formato de grade. Nessa tela, o usuário consegue identificar cada tabela pelos seus dados principais, filtrar para localizar um registro específico e reorganizar a exibição utilizando os ordenadores no cabeçalho (quando disponíveis), facilitando a localização de tabelas em cenários com muitos cadastros.
Funcionalidades
Ordenação dos registros
A listagem possui ordenação nos cabeçalhos das colunas. Ao clicar no cabeçalho de uma coluna, o sistema reorganiza a sequência dos registros conforme o campo selecionado, facilitando a análise e localização das tabelas.
Filtro de registros
A listagem permite filtrar os registros para localizar uma tabela específica conforme os critérios informados no painel de filtros. Ao aplicar o filtro, o sistema deve atualizar a grade exibindo apenas os registros que atendem aos critérios selecionados. A opção Limpar remove os filtros e retorna a exibição completa dos registros.
Acesso à edição ao selecionar um registro
Ao clicar em qualquer linha da listagem, o sistema deve abrir automaticamente a tela de edição do cadastro selecionado, permitindo ajustar os parâmetros da tabela, gerar novamente a tabela de graus (quando aplicável) e salvar as alterações.
Ação de exclusão / inativação do registro
Em cada linha existe uma ação (ícone de lixeira) para manutenção do registro, com a seguinte regra:
- Se NÃO existir vínculo do cadastro com processos/registros do sistema, a ação deve permitir excluir a tabela. Após a exclusão, o registro deve deixar de aparecer na listagem.
- Se EXISTIR vínculo, a tabela não pode ser excluída. Nesse caso, o sistema deve permitir apenas inativar o cadastro, mantendo o histórico e evitando impacto em processos já realizados.
Paginação e linhas por página
A tela disponibiliza paginação para navegação e a opção de Linhas por página, permitindo controlar quantos registros serão exibidos simultaneamente.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Cadastro/Edição — Tabela Descontos x Itens
A tela de Cadastro/Edição da rotina Tabela Descontos x Itens permite configurar a tabela de descontos definindo as informações principais (tipo de desconto, itens e estabelecimento), os parâmetros de geração por grau e a regra de cálculo do desconto.
O processo de uso segue um fluxo simples e objetivo: preencher os parâmetros → gerar a tabela de graus → ajustar (se necessário) → salvar.
---
2.2.1 Seção “Informações da tabela”
Descrição:
Esta seção concentra as informações base do cadastro, definindo qual tipo de desconto será parametrizado, para quais itens e em qual estabelecimento a regra será aplicada. Essas informações são indispensáveis para garantir que a tabela criada tenha o comportamento esperado durante a classificação de qualidade (pesagem/romaneio/nota fiscal). Esta seção é obrigatória para gerar a tabela.
Funcionalidades:
O usuário deve preencher:
- Tipos de desconto: define se a tabela será de Umidade, Impureza, PH, etc.
- Itens: permite selecionar um ou mais itens de cereais que serão afetados pela tabela.
- Estabelecimentos: define em qual estabelecimento/filial a tabela terá validade.
[conteúdo visual omitido — ver página/tarefa original]
---
2.2.2 Seção “Grau”
Descrição:
Esta seção é define a faixa de graus que o sistema irá utilizar para montar automaticamente a grade de graus. O usuário informa onde inicia, onde termina e de quanto em quanto o sistema deve evoluir os graus. Esta seção é obrigatória para gerar a tabela.
Funcionalidades:
O usuário deve informar:
- Grau inicial: ponto inicial da geração (ex.: 0,50).
- Grau final: ponto final da geração (ex.: 4,50).
- Variância: intervalo entre os graus gerados (ex.: 0,05 em 0,05).
- Desconto: define o tipo/formato do desconto aplicado conforme o cadastro do sistema (ex: Vazio/Igual ao grau).
[conteúdo visual omitido — ver página/tarefa original]
---
2.2.3 Seção “Descontos”
Descrição:
Esta seção define a lógica de cálculo do desconto de forma objetiva: primeiro determina a partir de qual grau o desconto começa, depois define até qual grau o percentual é fixo e, por fim, como o desconto evolui acima desse limite (incremental). Essa estrutura garante uma regra padronizada e mais simples de manter. Esta seção é opcional para gerar a tabela.
Funcionalidades:
O usuário parametriza:
- Grau desconto zero: grau inicial que deseja começar o percentual fixo.
- Grau desconto final: até este grau o sistema aplica o percentual fixo.
- Percentual fixo: percentual único aplicado no intervalo definido.
- Percentual incremental: percentual adicional aplicado acima do grau desconto final, desconsiderando a variância.
- Tabela melhoramento: permite vincular uma tabela de melhoramento, quando aplicável ao tipo de desconto.
[conteúdo visual omitido — ver página/tarefa original]
---
2.2.4 Seção “Tabela de graus”
Descrição:
Após o preenchimento ao menos dos campos obrigatórios, o usuário pode utiliza a funcionalidade de Gerar tabela para que o sistema monte automaticamente as linhas da tabela de graus. A grade exibida representa a regra final que será usada na aplicação do desconto, permitindo também ajustes manuais por linha quando necessário.
Funcionalidades:
- Gerar tabela: monta a grade com base em Grau Inicial, Grau Final, Variância e regra definida em “Descontos”.
- Após a geração, o usuário pode ajustar manualmente os campos por linha (ex.: % desconto e tabela melhoramento).
- A grade permite editar e excluir linhas, garantindo manutenção completa do conteúdo gerado.
- Salvar: finaliza o cadastro da tabela com todas as configurações.
[conteúdo visual omitido — ver página/tarefa original]
---
2.2.5 Validação de campos obrigatórios e orientação de uso
Descrição:
Para evitar geração incorreta da tabela e cadastros incompletos, a tela passa a validar os campos obrigatórios antes de permitir Gerar tabela ou Salvar. Além disso, quando a tabela ainda não foi gerada e a grade está vazia, o sistema exibe uma orientação para guiar o usuário no fluxo correto.
Funcionalidades:
Validação obrigatória ao Gerar/Salvar:
Ao tentar gerar a tabela ou salvar o cadastro sem preencher os campos obrigatórios, o sistema deve:
- Exibir um alerta no topo da tela com destaque em vermelho:
“Campos obrigatórios: Você precisa preencher todos os campos obrigatórios para gerar a tabela.”
- Destacar com contorno vermelho os campos obrigatórios que estiverem sem preenchimento.
Campos obrigatórios considerados:
- Tipos de desconto
- Itens
- Estabelecimentos
- Grau inicial
- Grau final
- Variância
- Desconto
Orientação quando a Tabela de graus estiver vazia:
Quando a grade estiver vazia (sem nenhuma linha gerada), o sistema deve exibir uma orientação com imagem/ícone e o texto:
“Preencha os campos e clique em ‘Gerar tabela’.”
Essa orientação deve:
- desaparecer automaticamente após gerar ao menos uma linha válida;
- reaparecer se a tela for limpa/recarregada e a tabela voltar a ficar vazia.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
---
2.2.6 Painel lateral de filtro
Descrição:
A tela passa a disponibilizar um painel lateral de filtros para que o usuário consiga refinar a visualização dos registros, selecionando itens e restringindo a consulta por faixa de grau e por tabela de melhoramento quando necessário. Isso ajuda principalmente na conferência e manutenção em cenários com muitos registros.
Funcionalidades:
O painel permite:
- Filtrar por Itens (seleção múltipla e obrigatório no filtro);
- Filtrar por Grau inicial e Grau final;
- Filtrar por Tabela melhoramento.
Ações do painel:
- Filtrar: aplica os filtros selecionados e atualiza a listagem;
- Limpar: remove os filtros e exibe todos os registros novamente.
Comportamento esperado:
- Ao selecionar múltiplos itens, os registros devem ser exibidos agrupados por item.
- Se o usuário clicar em Filtrar sem preencher filtros, a tela deve exibir todos os registros.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
  2303
23/03/2023
Autor: Krupczak
  2410
22/10/2024
Autor: Igor José
26/12/2025
Autor: Eduardo Krause
 
