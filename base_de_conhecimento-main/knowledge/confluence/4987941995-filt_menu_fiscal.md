---
confluence_page_id: 4987941995
confluence_versao: 2
titulo: "Filt » Menu Fiscal"
status: ativa
sincronizado_em: 2026-08-05T13:25:01
---

# Filt » Menu Fiscal

Objetivo
O PAF-NFC-e (Programa Aplicativo Fiscal da Nota Fiscal de Consumidor Eletrônica) é um programa desenvolvido para atender às exigências fiscais específicas do estado de Santa Catarina, onde a emissão da NFC-e requer homologação de um software junto ao fisco estadual. Ele serve como um intermediador para emissão de cupons fiscais eletrônicos em operações de venda no varejo, garantindo a integridade, segurança e rastreabilidade das transações comerciais.
Acesso
Filt » Menu Fiscal 
Índice
1.0 Pré-requisitos
O principal pré-requisito para acesso a esta rotina é que a empresa esteja estabelecida no estado de Santa Catarina, uma vez que a funcionalidade foi desenvolvida para atender às exigências fiscais específicas desse estado. Portanto, para demais empresas que não sejam do estado de SC, esse menu não será exibido.
Configurações » Documentos Fiscais » DF-e: na aba NFC-e, será exibida a seção ‘PAF NFC-e (SC)’, onde devem ser selecionadas as opções ‘Arquitetura do Sistema’ e ‘Arquitetura do Banco de Dados’. Essas informações, por padrão, já vêm preenchidas com as configurações adotadas pelo sistema.
2.0 Seção 'Identificação do PAF NFC-e'
Ao acessar o caminho Filt » Menu Fiscal, será apresentado um card contendo os dados cadastrais da desenvolvedora do sistema. Este componente tem caráter exclusivamente informativo e suas informações são utilizadas na composição do arquivo PAF-NFC-e exigido pelo estado de Santa Catarina. Alguns dados como ‘Arquitetura sistema' e 'Arquitetura Banco de Dados’ podem ser alterados através da rotina Configurações » Documentos Fiscais » DF-e, na aba NFC-e.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção 'Registro PAF NFC-e'
- Data Inicial: Define o início do período de apuração para o qual será gerado o registro PAF NFC-e. Essa data representa o marco inicial das operações consideradas no arquivo.
- Data Final: Corresponde ao término do período de apuração do registro PAF NFC-e. Todas as movimentações entre a data inicial e final serão consideradas na geração do arquivo.
- Estoque Total: Refere-se à totalização dos saldos de estoque de todos os itens cadastrados e ativos no sistema até a data final selecionada. Esse valor representa o estoque global da empresa no período informado.
- Estoque Parcial: Exibe a quantidade de estoque referente apenas aos itens que foram movimentados (vendidos, transferidos, etc.) durante o período selecionado. Serve para restringir a análise a produtos efetivamente utilizados.
- Item: Quando selecionada a opção 'Estoque Parcial', a o campo Item será habilitado, possibilitando selecionar apenas os itens desejados para montar o arquivo. Identifica os produtos ou mercadorias registrados no sistema, que compõem as informações do estoque. Inclui dados como código, descrição, unidade de medida e quantidade disponível no período filtrado.
Após o preenchimento de um intervalo de datas válido e a seleção de uma das opções de estoque ('Estoque Parcial' ou 'Estoque Total'), o sistema habilita o botão 'Gerar'. Ao acionar esta função, é criado automaticamente um pacote compactado no formato .zip, contendo dois arquivos: um arquivo de texto (.txt), estruturado conforme o leiaute exigido pela legislação catarinense para o PAF NFC-e, e um arquivo no formato XML com as mesmas informações, porém criptografadas, assegurando a integridade e confidencialidade dos dados transmitidos ao fisco.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
4.0 Seção 'Requisições Externas Registradas'
[conteúdo visual omitido — ver página/tarefa original]
- Data Inicial: Define o início do período de apuração para o qual será gerado o registro PAF NFC-e. 
- Data Final: Corresponde ao término do período de apuração do registro PAF NFC-e. 
Após o preenchimento dos campos de data inicial e final, o botão 'Gerar' será habilitado. No entanto, por se tratar de um registro exigido exclusivamente para o PAF-NFC-e do estado de Santa Catarina, e considerando que o sistema Filt não contempla este tipo de atividade comercial, ao acionar a geração, será exibida a mensagem: 'Não há dados disponíveis para a geração do arquivo.'
5.0 Seção 'Mesas Abertas'
[conteúdo visual omitido — ver página/tarefa original]
- Data Inicial: Define o início do período de apuração para o qual será gerado o registro PAF NFC-e. 
- Data Final: Corresponde ao término do período de apuração do registro PAF NFC-e. 
Após o preenchimento dos campos de data inicial e final, o botão 'Gerar' será habilitado. No entanto, por se tratar de um registro exigido exclusivamente para o PAF-NFC-e do estado de Santa Catarina, e considerando que o sistema Filt não contempla este tipo de atividade comercial, ao acionar a geração, será exibida a mensagem: 'Não há dados disponíveis para a geração do arquivo.'
6.0 Seção 'Controle DAV'
[conteúdo visual omitido — ver página/tarefa original]
- Data Inicial: Define o início do período de apuração para o qual será gerado o registro PAF NFC-e. 
- Data Final: Corresponde ao término do período de apuração do registro PAF NFC-e. 
Após o preenchimento dos campos de data inicial e final, o botão 'Gerar' será habilitado. No entanto, por se tratar de um registro exigido exclusivamente para o PAF-NFC-e do estado de Santa Catarina, e considerando que o sistema Filt não contempla este tipo de atividade comercial, ao acionar a geração, será exibida a mensagem: 'Não há dados disponíveis para a geração do arquivo.'
7.0 Seção 'Controle de Encerrantes'
[conteúdo visual omitido — ver página/tarefa original]
- Data Inicial: Define o início do período de apuração para o qual será gerado o registro PAF NFC-e. 
- Data Final: Corresponde ao término do período de apuração do registro PAF NFC-e. 
Após o preenchimento dos campos de data inicial e final, o botão 'Gerar' será habilitado. No entanto, por se tratar de um registro exigido exclusivamente para o PAF-NFC-e do estado de Santa Catarina, e considerando que o sistema Filt não contempla este tipo de atividade comercial, ao acionar a geração, será exibida a mensagem: 'Não há dados disponíveis para a geração do arquivo.'
8.0 Seção 'Abastecimentos Pendentes'
[conteúdo visual omitido — ver página/tarefa original]
- Data Inicial: Define o início do período de apuração para o qual será gerado o registro PAF NFC-e. 
- Data Final: Corresponde ao término do período de apuração do registro PAF NFC-e. 
Após o preenchimento dos campos de data inicial e final, o botão 'Gerar' será habilitado. No entanto, por se tratar de um registro exigido exclusivamente para o PAF-NFC-e do estado de Santa Catarina, e considerando que o sistema Filt não contempla este tipo de atividade comercial, ao acionar a geração, será exibida a mensagem: 'Não há dados disponíveis para a geração do arquivo.'
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2507
04/07/2025
Autora: Raquel Trombeta
2508
28/08/2025
Revisor: Raquel Trombeta
