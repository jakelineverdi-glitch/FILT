---
confluence_page_id: 4987935440
confluence_versao: 2
titulo: "Financeiro » Remessa Bancária"
status: ativa
sincronizado_em: 2026-08-05T13:27:44
---

# Financeiro » Remessa Bancária

Objetivo
A rotina de Remessa Bancária tem como objetivo gerar e organizar arquivos que serão enviados às instituições financeiras contendo instruções de cobrança, como boletos a serem registrados. Esses arquivos reúnem dados essenciais para o banco identificar, processar e registrar os títulos junto ao sistema bancário. A remessa garante que os boletos emitidos estejam oficialmente válidos para cobrança, assegurando integridade nas informações, automatização do processo e maior controle sobre a gestão de recebíveis.
Acesso
Financeiro » Processos » Remessa Bancária
Índice
1.0 Pré-requisitos
Para utilizar esta rotina e necessário ter pelo menos um boleto emitido no sistema, com os dados corretamente preenchidos (cliente, valor, vencimento, portador etc.);
2.0 Filtros Remessa Bancária
Esta é a tela inicial da rotina de Remessa Bancária, onde o usuário aplica filtros para localizar os boletos que serão incluídos no arquivo de remessa. A partir dessa tela, é possível selecionar os títulos e dar continuidade ao processo de geração e envio da remessa ao banco.
[conteúdo visual omitido — ver página/tarefa original]
Esses filtros são essenciais para definir quais boletos serão incluídos na geração da remessa.
▪️ Estabelecimento (obrigatório): Permite selecionar a filial ou unidade responsável pela emissão dos boletos.
▪️ Data de Emissão (obrigatório): Intervalo de datas que define quais boletos, com base na data de emissão, serão considerados.
▪️ Portador (obrigatório): Refere-se à carteira de cobrança ou banco responsável pela emissão dos boletos. Deve ser selecionado conforme configuração contratada com o banco.
▪️ Tipo de Ocorrência a Gerar (obrigatório): Define o tipo de instrução bancária que será aplicada aos boletos selecionados no arquivo de remessa. Pode incluir:
- Inclusão de Títulos: Para novos boletos ainda não enviados.
- Alteração de Vencimento: Para boletos já registrados que tiveram a data alterada.
- Pedido de Baixa: Para solicitar ao banco o cancelamento de um boleto.
É possível marcar múltiplos tipos simultaneamente.
▪️ Situação no Banco (obrigatório)
Permite filtrar os boletos com base no status bancário:
- Boletos não enviados (padrão): exibe somente boletos que ainda não foram enviados ao banco.
- Boletos enviados, exceto rejeitados: inclui apenas os boletos já enviados com sucesso.
- Somente boletos rejeitados: mostra os boletos que foram recusados pela instituição bancária.
- Todos os boletos: exibe todos, independentemente do status.
3.0 Remessa Bancária
Após aplicar os filtros e visualizar os boletos listados, o usuário poderá selecionar os desejados e seguir para geração do arquivo de remessa.
[conteúdo visual omitido — ver página/tarefa original]
- Tabela de Boletos
Lista os boletos que atendem aos filtros aplicados, com as seguintes colunas:
- Estabelecimento: unidade responsável pela emissão do boleto.
- Pessoa: cliente ou sacado do boleto.
- Duplicata: número identificador da duplicata ou título.
- Valor: valor nominal do boleto.
- Emissão / Vencimento: datas respectivas da emissão e vencimento do título.
- Quitado: informa se o título já foi pago.
- Enviado ao Banco: indica se o boleto já foi transmitido para o banco.
- Tipo de Ocorrência: qual ação será gerada no arquivo (ex: Registro do Boleto, Alteração de Vencimento, Pedido de Baixa).
- Nosso Número: identificador bancário do título.
3.1 Ações Disponíveis
- Selecionar boletos: para incluir na geração do arquivo.
- Botão "Transmitir": ativa quando há boletos selecionados. Gera o arquivo de remessa com os títulos listados.
- Botões superiores:
- Recarregar: atualiza os dados da tela.
- Filtros: abre o painel lateral para refinar a pesquisa.
Após clicar no botão "Transmitir", a rotina de Remessa Bancária gera automaticamente o arquivo .REM, que contém as instruções necessárias para o banco realizar o registro da cobrança (como boletos).
[conteúdo visual omitido — ver página/tarefa original]
O envio do arquivo para o banco é realizado fora do ERP. Após a geração do arquivo .REM, é necessário transmiti-lo manualmente por meio da plataforma da instituição bancária.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2308
22/08/2023
Autor: Ana Lucia
2507
17/07/2025
Aitor: Heloize
