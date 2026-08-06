---
confluence_page_id: 4987929303
confluence_versao: 4
titulo: "Integrações » Integração Corteva"
status: ativa
sincronizado_em: 2026-08-05T13:27:27
---

# Integrações » Integração Corteva

Objetivo
Permitir que revendas enviem, de forma automatizada e estruturada, informações sobre filiais, clientes, movimentações fiscais, estoque e faturamento à Corteva. Isso possibilita um acompanhamento detalhado da performance de vendas e controle de estoque pela fabricante, contribuindo diretamente no processo de bonificação das revendas.
Acesso
Configurações » Integrações » Integração Corteva
Índice
1.0 Pré-requisitos
Para configurar a integração Corteva no sistema, o usuário deve possuir permissão de acesso à rotina correspondente. Essa permissão garante que apenas perfis autorizados possam visualizar e alterar as configurações, assegurando a integridade e o controle sobre os dados compartilhados com plataformas externas. Para ser possível a Corteva ter acesso aos dados da empresa, é necessário:
- Possuir uma marca cadastrada na rotina Cadastros » Itens » Marca;
- Possuir itens vinculados com essa marca na rotina Cadastros » Itens » Item; 
- Emitir um token na rotina Configurações » Integrações » Token para Integração - esse token deverá ser fornecido à Corteva; 
2.0 Seção “Configuração”
A página de configuração da integração com a Corteva é responsável por definir quais empresas, filiais, naturezas de operação e marcas farão parte do processo de envio de informações. Todos os campos disponíveis são do tipo multi seleção, permitindo que sejam selecionadas múltiplas opções de acordo com a necessidade do negócio. Essa flexibilidade possibilita uma personalização completa do sistema, garantindo que apenas os dados relevantes sejam considerados na integração com a fabricante.
- “Empresas”: Campo responsável por definir quais empresas utilizarão a integração com a Corteva. Ao selecionar uma ou mais empresas, o campo de filial será automaticamente filtrado, exibindo apenas as filiais vinculadas às empresas selecionadas, o que proporciona maior precisão no preenchimento. O campo é opcional;
- “Filial”: Campo utilizado para indicar quais filiais participarão da integração com a Corteva. A seleção é obrigatória e determina de onde os dados serão extraídos para compor as informações enviadas à integração;
- “Natureza de operação”: Campo que especifica quais naturezas de operação serão consideradas na integração, como compra, venda, devolução, bonificação, entre outras. Essa seleção garante que apenas as movimentações relevantes sejam incluídas no processo;
- “Marca”: Campo destinado à seleção das marcas que devem ser levadas em conta na integração Corteva. A filtragem por marca permite maior controle sobre quais produtos farão parte do envio de dados à integração. Campo obrigatório.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Descrição do Processo
A integração com a Corteva é realizada por meio de uma API (webservice REST), enviando no formato JSON os dados solicitados, conforme as regras e prazos definidos.
3.1 Requisitos e Funcionalidades
A integração entre o sistema FILT (ERP) e o Cockpit da Corteva tem como objetivo principal a comunicação estruturada e automatizada dos dados comerciais, operacionais e fiscais entre as plataformas. Para isso, foi definida a criação de uma API REST que permitirá o envio periódico das informações essenciais para o acompanhamento e análise da fabricante.
3.1.1 Criação da API de Integração
A API tem como objetivo permitir a comunicação entre o sistema FILT (ERP) e o sistema Cockpit da Corteva. Os dados enviados incluem:
- Distribuidores
- Clientes
- Estoque
- Movimentações fiscais
- Faturamento
3.1.2 Características da API:
Para realizar a consulta dos dados retornados, é necessário criar um método GET, com a autenticação do tipo “Bearer Token”. 
- Protocolo: HTTP (REST)
- Formato: JSON
- Método: GET
- Autenticação: via token de integração
---
3.2 Criação do método sendDistributor_Corteva
Esse método tem como função consultar todos os dados da revenda matriz e suas filiais para envio à Corteva. Para consultar os dados referentes a esse método, é necessário utilizar a URL: https://app.filterp.com.br/api/integracao/corteva/sendDistributor.
3.2.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados das empresas cadastradas na rotina Cadastros » Empresas » Matriz/Filial;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Corteva;
- Os campos não obrigatórios devem são enviados como null.
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
[
    {
        "codi_rev": "1",
        "raza_rev": "FILT AGRÍCOLA",
        "fant_rev": "FILT AGRÍCOLA",
        "inse_rev": "9064998002",
        "cnpj_rev": "13284396000198",
        "muni_rev": "4118501",
        "fone_rev": "49999999999",
        "mail_rev": "teste@teste.com.br"
    }
]
```
Cada campo representa as seguintes informações:
- codi_rev: código da filial no sistema ERP Filt; 
- raz_rev: razão social da filial; 
- fant_rev: nome fantasia da filial;
- inse_rev: inscrição estadual da filial; 
- cnpj_rev: CNPJ da filial; 
- muni_rev: código do IBGE do município da filial; 
- fone_rev: telefone principal da filial;
- mail_rev: e-mail da filial. 
3.3 Criação do método sendCliAndProp_Corteva
Esse método tem como função consultar os dados de pessoas que estão vinculadas ao envio de notas fiscais Corteva. Ele retorna apenas os registros relacionados às revendas participantes, o que facilita a comunicação entre os sistemas e garante que as informações enviadas estejam corretas e atualizadas.
Para consultar os dados através desse método, utilize a seguinte URL:  app.filterp.com.br/api/integracao/corteva/sendCliAndProp/1
3.3.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados de clientes que possuem vinculo a notas configuradas na integração Corteva;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Corteva;
- Os campos não obrigatórios são enviados como null.
- Os dados podem ser protegidos através da anonimização do cadastro de pessoas;
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
{
        "codi_rev": "1",
        "codi_cli": "2146",
        "cnpj_cli": "11111111111",
        "insc_cli": "ISENTO",
        "nome_cli": "João Pedro",
        "enco_cli": "Rua Itabira",
        "nume_cli": null,
        "bair_cli": null,
        "comp_cli": null,
        "cepc_cli": null,
        "muni_cli": "4118501",
        "tele_cli": "46991234567",
        "tel2_cli": null,
        "celu_cli": "46991234567",
        "email_cli": "joaopedro@teste.com",
        "duma_cli": "2025-06-27 12:02:27",
        "dnac_cli": "1899-12-30"
    }
```
Cada campo representa as seguintes informações:
- codi_rev: Código da filial no sistema FILT. Obrigatório.
- codi_cli: Código (chave primária) que identifica o cliente no ERP da filial. Obrigatório.
- cnpj_cli: CPF ou CNPJ do cliente. Obrigatório.
- insc_cli: Inscrição estadual do cliente. Caso não possua, será preenchido como “Isento”. Obrigatório.
- nome_cli: Nome do cliente. Obrigatório.
- enco_cli: Endereço/Logradouro do cliente. Obrigatório.
- nume_cli: Número do endereço do cliente. Não obrigatório.
- bair_cli: Bairro/distrito do endereço do cliente. Não obrigatório.
- comp_cli: Complemento do endereço do cliente. Não obrigatório.
- cepc_cli: CEP do endereço do cliente. Não obrigatório.
- muni_cli: Código IBGE do município do cliente. Obrigatório.
- tele_cli: Telefone do cliente. Obrigatório.
- tel2_cli: Telefone 2 do cliente. Não obrigatório.
- celu_cli: Celular do cliente (somente números). Obrigatório.
- email_cli: E-mail do cliente. Obrigatório.
- duma_cli: Data da última alteração desse cadastro. Obrigatório.
- dnac_cli: Data de nascimento do cliente. Não obrigatório.
3.4 Criação do método sendStock_Corteva
Esse método tem como função consultar todos os dados da revenda matriz e suas filiais para envio à Corteva. Para consultar os dados referentes a esse método, é necessário utilizar a URL: https://app.filterp.com.br/api/integracao/corteva/sendStock
3.4.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados de estoque de produtos Corteva;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Corteva;
- Os campos não obrigatórios devem são enviados como null.
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
[
    {
        "codi_rev": "1",
        "codi_fab": "3",
        "codi_pro": "1070",
        "ncmp_pro": "38089329",
        "desc_pro": "PADRON - 1 LT",
        "unid_pro": "LT",
        "barr_pro": null,
        "cind_pro": null,
        "date_pro": "2025-06-12",
        "lote_pro": "24E2887L17",
        "qtde_pro": "0.0000",
        "qtdi_pro": "0.0000",
        "qttr_pro": "0",
        "qtbl_pro": "0",
        "trat_pro": null,
        "fsem_pro": "D"
    }
]
```
Cada campo representa as seguintes informações:
- codi_rev: código da filial no sistema ERP Filt; 
- codi_fab: código da marca; 
- codi_pro: código do item;
- ncm_pro: código NCM do item; 
- desc_pro: descrição do item; 
- unid_pro: unidade de medida do item; 
- barr_pro: código de barras do item;
- cind_pro: código oficial do item na Corteva; 
- date_pro: data;
- lote_pro: lote do item;
- qtde_pro: quantidade no estoque físico do item;
- qtdi_pro: quantidade no estoque disponível do item;
- qttr_pro: quantidade em transito do produto;
- qtbl_pro: quantidade bloqueada do item;
- trat_pro: tipo de tratamento aplicado nas sementes (quando o tipo de item for semente);
- fsem_pro: indica se o produto é semente (S) ou defensivo (D).
3.5 Criação do método sendInvoice_Corteva
Esse método tem como função realizar a exportação das movimentações fiscais (Notas Fiscais) das revendas para envio à Corteva. Essa exportação considera tanto os dados das notas fiscais emitidas quanto os itens de cada nota.
Para consultar os dados referentes a esse método, é necessário utilizar a seguinte URL: https://app.filterp.com.br/api/integracao/corteva/sendInvoice
3.5.1 Funcionalidades:
- Realiza consulta SQL diretamente na base de dados da empresa referente ao token informado na autenticação;
- Retorna os dados das notas fiscais e itens de notas, de acordo com os parâmetros de período informados na requisição;
- Os dados são baseados nos cadastros e movimentações fiscais gerados no ERP, considerando:
- Rotina Processos » Movimentações Fiscais » Nota Fiscal
- Cadastro de clientes na rotina Cadastros » Pessoas » Pessoa
- Inclui informações como: data de emissão da nota, dados do cliente (com validação de anonimização LGPD), itens faturados, valores, CFOP, entre outros;
- Considera também o parâmetro ‘Anonimizar dados’, configurado por cliente na rotina Cadastros » Pessoas » Pessoa:
- Quando o parâmetro estiver definido como ‘Sim’: Os dados pessoais (nome, CPF/CNPJ, endereço, etc.) são substituídos pela tag ‘LGPD’;
- Quando definido como ‘Não’: Os dados são exportados normalmente.
- A consulta respeita o período informado na requisição, permitindo exportações de datas retroativas, caso necessário.
- Os campos não obrigatórios são enviados como null quando não houver preenchimento.
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
[
    {
      "codi_ven": "336",
      "codi_ped": null,
      "codi_rev": "1",
      "codi_fab": "2",
      "modl_ven": "55",
      "emit_ven": "13284396000198",
      "nume_ven": "12357198",
      "serie_ven": "1",
      "chav_ven": "41250613284396000198550010123571981001110020",
      "fina_ven": "1",
      "data_ven": "2025-06-05",
      "datv_ven": "2025-06-05",
      "obsv_ven": null,
      "orig_ven": "5645654.1",
      "codi_con": "1",
      "desc_con": "DINHEIRO",
      "tipo_con": "R",
      "praz_con": "2025-06-05",
      "inde_ven": null,
      "dind_ven": null,
      "bund_ven": null,
      "cota_ven": null,
      "cfop_ven": "5102",
      "oper_ven": "5102",
      "stat_ven": "A",
      "dest_ven": "LGPD",
      "desc_opr": "Venda de mercadoria adquirida ou recebida de terceiros",
      "sina_opr": "S",
      "codi_cli": "3",
      "codi_pro": "11",
      "desc_pro": "BORAL 500 SC",
      "ncm_pro": "38089991",
      "unid_pro": "GL",
      "barr_pro": null,
      "cind_pro": null,
      "lote_ivn": "TESTE456",
      "fsem_pro": "D",
      "trat_pro": null,
      "trib_ivn": "13.8300",
      "codi_cul": null,
      "desc_cul": null,
      "crec_ivn": "200",
      "drec_ivn": "ABACAXI",
      "pbru_ivn": "64.0000",
      "pliq_ivn": "47.000",
      "qtde_ivn": "1.000",
      "codi_ved": "4",
      "nome_ved": "VENDEDOR 1",
      "cpfc_ved": "74457310085",
      "enco_ivn": "Rua Afonso Pena",
      "nume_ivn": "2560",
      "bair_ivn": "Anchieta",
      "comp_ivn": null,
      "cepc_ivn": "85501530",
      "muni_ivn": "4118501",
      "cnpj_cli": "20992102090",
      "insc_cli": "ISENTO",
      "nome_cli": "CLIENTE 1",
      "enco_cli": "Rua Afonso Pena",
      "nume_cli": "2560",
      "bair_cli": "Anchieta",
      "comp_cli": null,
      "cepc_cli": "85501530",
      "muni_cli": "4118501",
      "tele_cli": "49999999999",
      "tel2_cli": null,
      "celu_cli": "49999999999",
      "emai_cli": "a@gmail.com",
      "duma_cli": "2025-05-12 19:58:46",
      "dnac_cli": null
    }
]
```
Cada campo representa as seguintes informações:
- codi_ven: Código da movimentação fiscal no ERP FILT. Cada nota fiscal gerada tem um código único usado para rastreamento interno.
- codi_ped: Código do pedido de venda no ERP FILT que originou a nota fiscal. Nem toda nota tem pedido vinculado, por isso o campo é opcional.
- codi_rev: Código da filial no sistema FILT responsável pela emissão da nota fiscal.
- codi_fab: Código da marca ou fabricante do produto, usado para filtrar apenas os produtos Corteva na exportação.
- modl_ven: Modelo fiscal da nota, que indica o tipo do documento eletrônico emitido. Exemplos: 55 = NFe, 65 = NFCe.
- emit_ven: CNPJ do emitente da nota fiscal. Pode ser da própria revenda (emissão própria) ou de terceiros (emissão de fornecedor).
- nume_ven: Número sequencial da nota fiscal ou do cupom fiscal no ERP.
- serie_ven: Série fiscal da nota. Identifica o agrupamento numérico da nota fiscal dentro de um determinado modelo.
- chav_ven: Chave de acesso única da NF-e ou NFC-e, com 44 posições numéricas, utilizada para consulta da nota fiscal eletrônica na Receita Federal.
- fina_ven: Finalidade da nota fiscal. Valores possíveis:
1 = NF-e Normal
2 = NF-e Complementar
3 = NF-e de Ajuste
4 = Devolução de Mercadoria
Para cupons fiscais, deve-se sempre usar o valor 1 (padrão). Serve para identificar o tipo de operação fiscal realizada.
- data_ven: Data de emissão da nota fiscal ou cupom fiscal. Em notas de entrada, deve-se informar a data de emissão (não a data de entrada no sistema).
- datv_ven: Data de vencimento da nota fiscal. Caso a nota não tenha vencimento definido, deve-se informar a maior data de vencimento das parcelas financeiras vinculadas.
- obsv_ven: Observações gerais da nota fiscal. Caso não existam observações, o campo deve ser enviado como null.
- orig_ven: Número e série da nota fiscal de origem, concatenados por um ponto (exemplo: 12345.1). Campo obrigatório para casos de devolução de venda, devolução de remessa de venda futura ou devolução de remessa de compra.
- codi_con: Código da condição de pagamento no ERP da revenda. Obrigatório se qualquer um dos campos desc_con, tipo_con ou praz_con estiver preenchido. Representa a forma de pagamento (ex.: à vista, boleto, cartão).
- desc_con: Descrição da condição de pagamento no ERP da revenda. Só deve ser preenchida se o campo codi_con for preenchido.
- tipo_con: Tipo da condição de pagamento: (R)eceber ou (P)agar. Só é obrigatório se o campo codi_con for preenchido. Define se a operação financeira é a pagar ou a receber.
- praz_con: Prazo(s) da condição de pagamento, como por exemplo: 30,60,90,120. Só é obrigatório se o campo codi_con for preenchido.
- inde_ven: Código do indexador no ERP da revenda, usado quando a movimentação é realizada em moeda ou indexador diferente da moeda nacional (exemplo: dólar, soja). Deve ser nulo se a movimentação for em moeda nacional.
- dind_ven: Descrição do indexador (exemplo: US$, Soja, Milho). Deve ser nulo em vendas na moeda nacional.
- bund_ven: Unidade de medida do indexador usado na movimentação (exemplos: KG = quilo, SC = saca, TO = tonelada). Nulo em caso de venda na moeda nacional.
- cota_ven: Cotação usada para conversão do indexador para a moeda padrão do país da filial, quando houver. Deve ser nulo em vendas na moeda nacional.
- cfop_ven: Código da CFOP no ERP. Código fiscal que identifica a natureza da operação (exemplo: venda, devolução, transferência).
- oper_ven: Código fiscal da operação na SEFAZ. Contém apenas números, sem pontos ou caracteres especiais. Reflete a operação fiscal da NFe.
- stat_ven: Status da venda. Pode ser:
A = Ativa (notas autorizadas e cadastradas)
C = Cancelada (notas rejeitadas, excluídas, etc).
- dest_ven: CPF ou CNPJ do destinatário da nota fiscal. Pode ser nulo se não houver destinatário (ex.: algumas operações de entrada).
- desc_opr: Descrição da operação fiscal. Exemplo: "Venda de produtos", "Devolução de compra", etc.
- sina_opr: Sinal da operação. Pode ser:
E = Entrada
S = Saída
Define se a nota fiscal é de entrada ou de saída no ERP.
- codi_cli: Chave primária do cliente no ERP da revenda. Usado para fazer join com a tabela CORTEVA_CLIENT. Representa o ID da pessoa no cadastro.
- codi_pro: Código (chave primária) do produto Corteva (ou empresas associadas) no ERP da revenda.
Se for semente, deve concatenar o código com o tipo de tratamento, usando ponto como separador em caso de chave composta.
- desc_pro: Descrição completa do produto conforme cadastro no ERP da revenda. Obrigatório apenas para produtos da marca Corteva.
- ncm_pro: Código NCM do produto, conforme cadastro de tributação do item no ERP.
- unid_pro: Unidade de venda do produto (exemplos: CX, LT, KG, SC). Deve seguir o cadastro de unidade de medida do item.
- barr_pro: Código de barras (EAN/GTIN) da embalagem do produto. Pode ser nulo se o produto não tiver.
- cind_pro: Código oficial do produto na Corteva (ou empresas associadas). Pode ser nulo se o produto não tiver esse código.
- lote_ivn: Lote do produto. Obrigatório apenas se a filial tiver o controle de lote. Caso contrário, deve ficar nulo.
- fsem_pro: Flag que indica se o produto é semente (S) ou defensivo/outro produto (D).
- trat_pro: Tipo de tratamento aplicado ao produto quando for semente. Deve ser nulo caso o produto não seja semente ou o ERP não tenha essa informação.
- trib_ivn: Valor total dos tributos da movimentação. Obrigatório e deve ser maior ou igual a zero. Inclui todos os impostos aplicados: ICMS devido, PIS, COFINS, IPI, ICMS ST, ICMS desonerado.
- codi_cul: Código da cultura no ERP da revenda. Deve ser nulo se a nota fiscal não tiver cultura informada.
- desc_cul: Descrição da cultura. Deve ser nulo se a nota fiscal não tiver cultura informada.
- crec_ivn: Código da cultura do receituário agronômico cadastrado no ERP da revenda. Deve ser nulo se não houver cultura de receituário na nota.
- drec_ivn: Descrição da cultura do receituário agronômico. Deve ser nulo se não houver cultura de receituário na nota.
- pbru_ivn: Preço bruto inicial negociado por item da NF, já com o desconto de item aplicado. Não inclui descontos de rodapé, condição de pagamento ou bonificações. Obrigatório e maior que zero.
- pliq_ivn: Preço final por item após aplicar todos os descontos de rodapé e o frete proporcional. Obrigatório e maior que zero.
- qtde_ivn: Quantidade vendida do item. Deve seguir a mesma unidade usada no controle de estoque (CORTEVA_PRODUCTSTOCK). Obrigatório e maior ou igual a zero.
- codi_ved: Código do vendedor no ERP da revenda. Obrigatório se a filial tiver controle de vendedor. Caso contrário, deve ser nulo.
- nome_ved: Nome do vendedor. Obrigatório, mas nulo caso a filial não tenha controle de vendedor.
- cpfc_ved: CPF do vendedor. Obrigatório, mas nulo caso a filial não tenha controle de vendedor.
- enco_ivn: Endereço/Logradouro de entrega da venda.
- nume_ivn: Número do endereço de entrega da venda. Nulo se não houver.
- bair_ivn: Bairro/Distrito do endereço de entrega da venda. Nulo se não houver.
- comp_ivn: Complemento do endereço de entrega da venda. Nulo se não houver.
- cepc_ivn: CEP do endereço de entrega da venda (somente números). Nulo se não houver.
- muni_ivn: Código IBGE do município de entrega. Pode ser o endereço de entrega ou da propriedade. Obrigatório.
- cnpj_cli: CPF ou CNPJ do cliente (somente números). Obrigatório.
- insc_cli: Inscrição estadual do cliente. Preencher com "ISENTO" caso não possua. Obrigatório.
- nome_cli: Nome do cliente. Obrigatório.
- enco_cli: Endereço/Logradouro do cliente. Obrigatório.
- nume_cli: Número do endereço do cliente. Nulo se não houver.
- bair_cli: Bairro/Distrito do endereço do cliente. Nulo se não houver.
- comp_cli: Complemento do endereço do cliente. Nulo se não houver.
- cepc_cli: CEP do endereço do cliente (somente números, sem traços, pontos ou espaços). Obrigatório.
- muni_cli: Código IBGE do município do cliente. Obrigatório.
- tele_cli: Telefone principal do cliente. Obrigatório.
- tel2_cli: Segundo telefone do cliente. Nulo se não houver.
- celu_cli: Celular do cliente. Obrigatório.
- emai_cli: E-mail principal do cliente. Nulo se não houver.
- duma_cli: Data e hora da última manutenção desse registro no banco de dados do ERP. Obrigatório.
- dnac_cli: Data de nascimento do cliente. Nulo se não houver.
3.6 Criação do método sendBilling_Corteva
Esse método tem como função consultar todos os dados da revenda matriz e suas filiais para envio à Corteva. Para consultar os dados referentes a esse método, é necessário utilizar a URL: https://app.filterp.com.br/api/integracao/corteva/sendBilling
3.6.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados de faturamento de produtos Corteva e outras indústrias;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Corteva;
- Os campos não obrigatórios devem são enviados como null.
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
[
    {
        "codi_rev": "1",
        "ano_ven": "2025",
        "mes_ven": "6",
        "modl_ven": "55",
        "oper_ven": "305",
        "cfop_ven": "5102",
        "desc_opr": "Venda de mercadoria adquirida ou recebida de terceiros",
        "ncmp_pro": "31052000",
        "sina_opr": "S",
        "valf_ven": "0",
        "volf_ven": "0",
        "volu_ven": "452.0000",
        "volr_ven": "3.0000"
    }
]
```
Cada campo representa as seguintes informações:
- codi_rev: código da filial no sistema ERP Filt; 
- ano_ven: ano de referência; 
- mes_ven: mês de referência;
- modl_ven: modelo do documento. Ex: NF-e = 55; 
- oper_ven: código da operação; 
- cfop_ven: CFOP da operação fiscal na SEFAZ; 
- desc_opr: descrição da operação;
- ncmp_pro: código NCM do item; 
- sina_opr: sinal da operação. E = entrada, S = saída;
- valf_ven: faturamento bruto entre filiais das movimentações de entrada e saída de todos os produtos da marca Corteva e demais industrias;
- volf_ven: volume movimentado entre filiais;
- volu_ven: faturamento bruto de movimentações de entrada e saída, de produtos da marca Corteva e demais industrias;
- volr_ven: volume movimentado;
Conversão de volume por categoria de produto
No cálculo dos volumes enviados à Corteva (Faturamento apenas das transferências e Volume movimentado), o volume passou a ser convertido conforme a categoria do produto:
- Sementes: volume em sacas, usando o fator de conversão da embalagem informada no campo "Embalagem para conversão de Sementes" (seção Sementes do cadastro do item). Na saída, considera a quantidade comercial; na entrada, a quantidade tributável. Se não houver embalagem informada, usa a unidade de medida da nota fiscal.
- Defensivos/químicos: volume em KG/L (comportamento mantido, sem alteração).
- Demais produtos: a unidade de medida é indiferente.
A regra vale para saídas e entradas, incluindo as transferências entre filiais.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2501
21/05/2025
Autor: Igor José
2505
26/05/2025
Autor: João Ricardo dos Santos
2505
13/06/2025
Autora: Maria Carolina
2505
18/06/2025
Autor: Igor José
2505
09/07/2025
Autor: João Ricardo dos Santos
2506
31/07/2026
Autor: Toni Roger
 
