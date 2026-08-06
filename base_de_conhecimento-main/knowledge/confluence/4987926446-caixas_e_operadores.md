---
confluence_page_id: 4987926446
confluence_versao: 2
titulo: "Caixas e Operadores"
status: ativa
sincronizado_em: 2026-08-05T13:27:17
---

# Caixas e Operadores


Objetivo:
O PDV (Ponto de Venda) é o ambiente do ERP destinado ao registro de vendas rápidas, voltado para operações presenciais. Após a escolha dos produtos pelo cliente na loja, o processo de finalização ocorre no caixa, onde os itens são registrados por meio da leitura do código de barras ou inserção manual.
Em seguida, o operador de caixa realiza o recebimento do pagamento e conclui a venda com a emissão da NFC-e (Nota Fiscal de Consumidor Eletrônica).
Acesso:
Cadastros  » PDV » Caixas e operadores
Índice:
1.0 Pré-requisitos:
Para realizar o cadastro de um novo caixa, é necessário que os seguintes cadastros estejam previamente configurados:
- ERP » Configurações » Documentos Fiscais » Modelo/Série: É obrigatório ter cadastrado o modelo 65 - Nota Fiscal Eletrônica ao Consumidor Final (NFC-e), para que seja possível vinculá-lo na seção Documento Fiscal do caixa.
- ERP » Cadastros » Precificação » Parâmetro de Preço: Opcionalmente, é possível cadastrar um parâmetro de preço, caso deseje que os produtos vendidos por meio deste caixa sigam uma regra específica de precificação.
- ERP » Cadastros » Financeiro » Conta Bancária/Caixa: É necessário possuir uma conta do tipo "Caixa" cadastrada para realizar o vínculo financeiro.
- ERP » Cadastros » Contábil » Plano de Contas: É obrigatório ter uma conta contábil com o tipo "Utiliza financeiro" cadastrada, para fins de integração contábil.
2.0 - Seção “Geral”
Nesta seção, é necessário informar uma descrição para o caixa, utilizando os seguintes campos:
- Código: Identificador único do caixa no banco de dados, gerado automaticamente pelo sistema. Campo não editável.
- Descrição: Campo destinado à inserção de uma descrição breve e identificadora do caixa, que será utilizada nos momentos de abertura e operação. Exemplo: Caixa Balcão. Campo de preenchimento obrigatório.
2.1 - Seção “Documento Fiscal”
Nesta seção, devem ser informados o modelo e a série fiscal para a geração das NFC-e, utilizando os seguintes campos:
- Modelo: Selecionar o modelo 65 - Nota Fiscal Eletrônica ao Consumidor Final – NFC-e, previamente configurado na tela “Modelo/Série”. Campo obrigatório.
- Série: Informar a série fiscal a ser utilizada, conforme configuração realizada na tela “Modelo/Série”. Campo obrigatório.
2.2 - Seção “Preços”
Nesta seção, é possível definir um parâmetro de preço, com os seguintes campos disponíveis: 
- Parâmetro de Preço: Permite selecionar um parâmetro de preço previamente configurado. Campo de seleção opcional.
2.3 - Seção “Financeiro”
Nesta seção, será necessário realizar as configurações para o financeiro do caixa. Com os seguintes campos disponíveis 
- Conta Caixa: Selecionar uma conta do tipo ‘Caixa’, previamente cadastrada na rotina “Contas Bancárias”. Campo obrigatório.
- Conta Analítica - Sobra de Caixa: Informar a conta contábil analítica que será utilizada para registrar sobras de caixa. Campo obrigatório.
- Conta Analítica - Falta de Caixa: Informar a conta contábil analítica que será utilizada para registrar faltas de caixa. Campo obrigatório.
2.4 - Seção “Vendedor”
Nesta seção, é possível definir a configuração padrão para seleção do vendedor no PDV. Com os seguintes campos disponíveis:
- Vendedor PDV: Selecionar o vendedor vinculado ao ponto de venda. Campo opcional.
- Vendedor Padrão PDV: Definir um vendedor padrão para o caixa, que será sugerido automaticamente nas operações. Campo opcional.
2.5 - Seção “Integração SiTef”
Nesta seção, é possível configurar as informações para integração com o SitTef.  Com os seguintes campos disponíveis.
- Utiliza Integração: Checkbox de seleção opcional. Deve ser marcado caso a integração com o SiTef seja utilizada.
- Código Terminal: Informar o código único do terminal, correspondente ao nome do computador onde a integração será realizada.
- Empresa: Informar o código da empresa conforme cadastro no SiTef.
- SiTef IP: Informar o IP do terminal onde o PIN PAD será utilizado.
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2504_NMTZ
22/05/2025
Autor:  Rodrigo Rosa de Oliveira
2507_NMTZ
07/08/2025
Mariane Pissáia
