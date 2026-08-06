---
confluence_page_id: 4987924919
confluence_versao: 2
titulo: "Cereais » Tipos de Desconto"
status: ativa
sincronizado_em: 2026-08-05T13:27:12
---

# Cereais » Tipos de Desconto

Objetivo
Esta rotina existe para que os usuários possam cadastrar, gerenciar e manter os tipos de descontos aplicáveis nas operações de pesagem de grãos. O objetivo dos tipos de descontos de cereais é identificar e quantificar as imperfeições ou defeitos nos grãos, como umidade, impureza, PH, entre outros, que impactam diretamente na qualidade e no valor do produto final. Esses descontos são aplicados quando os grãos não atendem aos padrões de qualidade estabelecidos pela indústria, afetando o preço pago ao produtor. A correta parametrização garante que o sistema realize os cálculos de forma automática, padronizada, transparente e rastreável, assegurando precisão no processo de pesagem e faturamento.
Acesso
Cadastros » Cereais » Tipo de Desconto
Índice
1.0 Pré-requisitos
Não existem pré-requisitos para essa rotina.
2.0 Tipo de desconto
Ao entrar na rotina terá acesso ao cadastro do “Tipo de Desconto”. Neste cadastro será possível adicionar um novo registro clicando no botão “Novo” ou editar/visualizar um registro clicando sobre a linha do registro. 
A tela de consulta de “Tipo de Desconto” se apresenta da seguinte forma: 
- Botão de lixeira: permite excluir um registro cadastrado na tela, como, por exemplo, um tipo de desconto ou uma cotação. Ao clicar, o sistema solicita uma confirmação para evitar exclusões acidentais. Uma vez confirmado, o registro é removido da base de dados e deixa de ser considerado nos processos relacionados.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Botão dos filtros 
- Código: Campo para digitar o número identificador do cadastro. Permite localizar rapidamente um registro específico utilizando seu código.
- Descrição: Campo para digitar parte ou o nome completo da descrição do registro. Serve para buscar itens com base no nome cadastrado, facilitando encontrar registros mesmo sem saber o código.
- Decimais: Campo para filtrar registros com base na quantidade de casas decimais configuradas. Útil para localizar cadastros que possuem uma configuração específica de precisão numérica.
[conteúdo visual omitido — ver página/tarefa original]
Ao adicionar/editar um registro será redirecionado para a seguinte tela:
[conteúdo visual omitido — ver página/tarefa original]
- Decimais: Campo onde o usuário define a quantidade de casas decimais que serão utilizadas no cálculo do desconto. Por exemplo, se colocar “2”, os valores de desconto serão apresentados com duas casas decimais (ex.: 1,25%).
- Descrição: Campo obrigatório onde o usuário informa o nome do tipo de desconto, representando qual desconto está sendo cadastrado (ex.: Umidade, Impureza, PH, Quebra Técnica, etc.). Esse nome será utilizado na identificação do desconto nas rotinas que o utilizam.
- Voltar: volta para a tela anterior.
- Salvar e incluir novo: Salva o cadastro feito, e abre a mesma em branco para cadastro de um novo desconto.
- Salvar: Salva o desconto feito.
- Botão de 3 (três pontos): contém o campo para excluir o tipo de item.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar em salvar aparecerá um aviso de “Salvo com sucesso”.
O tipo de desconto será usado na tela de “Tabela Descontos X Itens”, na rotina ERP » Cadastros » Cereais »Tabela Desconto X Itens.
2.2 Tabela Descontos x Itens 
A tela Tabela Descontos x Itens tem como objetivo realizar o vínculo entre os tipos de descontos e os itens cadastrados no sistema, informando quais descontos serão aplicados a cada produto (ex.: soja, milho, trigo) no momento da pesagem ou faturamento.
Nessa tela, o usuário poderá definir para cada item quais tabelas de desconto serão utilizadas, além de configurar os parâmetros específicos como limites de faixas (ex.: umidade mínima e máxima, impureza mínima e máxima) e os coeficientes que serão aplicados no cálculo dos descontos de qualidade.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2303
23/03/2023
Krupczak
2409
27/09/2024
Tiago Cenci
2506
18/06/2025
Heloize Silveira
 
