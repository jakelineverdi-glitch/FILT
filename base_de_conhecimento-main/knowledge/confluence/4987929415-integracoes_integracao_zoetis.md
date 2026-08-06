---
confluence_page_id: 4987929415
confluence_versao: 2
titulo: "Integrações » Integração Zoetis"
status: ativa
sincronizado_em: 2026-08-05T13:27:28
---

# Integrações » Integração Zoetis

Objetivo
Permitir que revendas enviem, de forma automatizada, segura e estruturada, informações sobre filiais, clientes, movimentações fiscais, estoque, faturamento e vendedores à Zoetis. Essa integração possibilita à fabricante um acompanhamento preciso da performance de vendas e controle de estoque, além de contribuir diretamente para o processo de bonificação das revendas, com base em critérios de movimentação e volume.
Acesso
Configurações » Integrações » Integrações Zoetis
Índice
1.0 Pré-requisitos
Para configurar a integração Zoetis no sistema, o usuário deve possuir permissão de acesso à rotina correspondente. Essa permissão garante que apenas perfis autorizados possam visualizar e alterar as configurações, assegurando a integridade e o controle sobre os dados compartilhados com plataformas externas. Para ser possível a Zoetis ter acesso aos dados da empresa, é necessário:
- Possuir uma marca cadastrada na rotina Cadastros » Itens » Marca;
- Possuir itens vinculados à marca Zoetis na rotina Cadastros » Itens » Item;
- Emitir um token na rotina Configurações » Integrações » Token para Integração
Esse token deve ser gerado e enviado à Zoetis para autenticação das requisições via API.
2.0 Seção “Configuração”
A tela de configuração permite definir os filtros que determinam quais dados serão enviados à Zoetis. Todos os campos possuem a opção de multi-seleção, o que proporciona flexibilidade para personalizar a integração de acordo com a realidade da revenda.
- “Empresas”: Define as empresas que farão parte da integração. Ao selecionar uma ou mais empresas, o campo Filial será automaticamente filtrado, exibindo apenas as filiais pertencentes às empresas selecionadas.
- “Filial”: Indica de quais filiais os dados serão extraídos. É essencial para identificar a origem das informações a serem enviadas.
- “Natureza de operação”: Define quais naturezas fiscais serão consideradas na integração (ex: Venda, Compra, Bonificação, Devolução). Isso garante que apenas as movimentações relevantes sejam incluídas no processo.
- “Marca”: Determina quais marcas de produtos serão levadas em conta na integração com a Zoetis. Apenas os itens vinculados às marcas selecionadas serão considerados
[conteúdo visual omitido — ver página/tarefa original]
A correta configuração desses campos é fundamental para garantir que os dados enviados à Zoetis reflitam fielmente as operações da revenda.
3.0 Descrição do Processo
A integração é realizada por meio de uma API REST, utilizando o protocolo HTTP e o formato JSON para envio dos dados. O processo é estruturado de forma a garantir consistência, segurança e integridade na comunicação entre o ERP FILT e o sistema Cockpit da Zoetis.
3.1 Requisitos e Funcionalidades
A integração visa estabelecer uma conexão estruturada e periódica entre o sistema de gestão da revenda e o cockpit da Zoetis, permitindo:
- Acompanhamento centralizado das informações comerciais e fiscais;
- Análise de performance por parte da fabricante;
- Viabilização de políticas comerciais e bonificações;
3.1.1 Criação da API de Integração
A API foi desenvolvida para expor os dados necessários à Zoetis, abrangendo:
- Distribuidores (empresas e filiais)
- Clientes
- Estoque
- Movimentações Fiscais
- Faturamento
- Vendedores
Os dados são filtrados conforme a configuração definida pelo usuário, garantindo que apenas informações relevantes e autorizadas sejam transmitidas.
3.1.2 Características da API:
Parâmetro
Valor
Protocolo
HTTP (REST)
Formato
JSON
Método
GET
Autenticação
Bearer Token (token da rotina: Configurações » Integrações » Token para Integração)
O token de autenticação deve ser fornecido à Zoetis para que a fabricante possa consumir os dados via GET na API REST.
3.2 Criação do método sendDistributor
Esse método tem como função consultar todos os dados da revenda matriz e suas filiais para envio à Zoetis. Para consultar os dados referentes a esse método, é necessário utilizar a URL: https://app.filterp.com.br/api/integracao/zoetis/sendDistributor.
3.2.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados das empresas cadastradas na rotina Cadastros » Empresas » Matriz/Filial;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Zoetis;
- Os campos não obrigatórios devem são enviados como null.
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
[
    {
        "codi_rev": "1",
        "raza_rev": "100049 - FILT (Revenda de Insumos)",
        "fant_rev": "100049 - FILT (Revenda de Insumos)",
        "ende_rev": "Rua Afonso Pena",
        "comp_rev": null,
        "nume_rev": "1710",
        "bair_rev": "Sambugaro",
        "cnpj_rev": "13284396000198",
        "muni_rev": "4118501",
        "fone_rev": "49999999999",
        "mail_rev": "filt@viasoft.com.br",
        "lati_rev": null,
        "long_rev": null,
        "codi_ibf": null
    }
]
```
Cada campo representa as seguintes informações:
- codi_rev: código da filial no sistema ERP Filt;
- raz_rev: razão social da filial;
- fant_rev: nome fantasia da filial;
- end_rev: endereço da filial;
- comp_rev: complemento da filial;
- nume_rev: número da filial;
- bair_rev: bairro da filial;
- cnpj_rev: CNPJ da filial;
- muni_rev: código do IBGE do município da filial;
- fone_rev: telefone principal da filial;
- mail_rev: e-mail da filial;
- lati_rev: latitude da filial;
- long_rev: longitude da filial;
- codi_ibf: código do indexador do país do Distribuidor, segundo o Banco Central.
3.3 Criação do método sendCliAndProp
Esse método tem como função consultar os dados de pessoas que estão vinculadas ao envio de notas fiscais Zoetis. Ele retorna apenas os registros relacionados às revendas participantes, o que facilita a comunicação entre os sistemas e garante que as informações enviadas estejam corretas e atualizadas.
Para consultar os dados através desse método, utilize a seguinte URL:  app.filterp.com.br/api/integracao/zoetis/sendCliAndProp/1
3.3.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados de clientes que possuem vinculo a notas configuradas na integração Zoetis;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Zoetis;
- Os campos não obrigatórios são enviados como null.
- Os dados podem ser protegidos através da anonimização do cadastro de pessoas;
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
[

     {
        "codi_cli": "2",
        "cnpj_cli": "10132065924",
        "insc_cli": null,
        "nome_cli": "JOÃO RICARDO DOS SANTOS ",
        "cseg_cli": "4",
        "dseg_cli": "Consumidor Final",
        "cepc_cli": "85501058",
        "muni_cli": "4118501",
        "duma_cli": "2025-09-15 12:51:24",
        "theoreticalBound": 1000.0000,
        "grantedBound": 1000.0000,
        "validUntil": "2025-11-15 00:00:00"
    }
    
]
```
Cada campo representa as seguintes informações:
- codi_cli: Código (chave primária) que identifica o cliente no ERP da filial. Obrigatório.
- cnpj_cli: CPF ou CNPJ do cliente. Obrigatório.
- insc_cli: Inscrição estadual do cliente. Caso não possua, será preenchido como “Isento”. Obrigatório.
- nome_cli: Nome do cliente. Obrigatório.
- cseg_cli: Código do segmento do cliente. Não obrigatório.
- dseg_cli: Descrição do segmento do cliente. Não obrigatório.
- cepc_cli: CEP do endereço do cliente. Não obrigatório.
- muni_cli: Código IBGE do município do cliente. Obrigatório.
- duma_cli: Data da última alteração desse cadastro. Obrigatório.
- TheoreticalBound: Limite de crédito do cliente. Obrigatório.
- GrantedBound: Limite de crédito concedido ao cliente. Obrigatório.
- ValidUntil: Validade do limite de crédito do cliente. Obrigatório.
3.4 Criação do método sendSalesteam
Esse método tem como função consultar os dados do time de vendedores. Ele retorna apenas os registros relacionados às revendas participantes, o que facilita a comunicação entre os sistemas e garante que as informações enviadas estejam corretas e atualizadas.
Para consultar os dados através desse método, utilize a seguinte URL:  app.filterp.com.br/api/integracao/zoetis/sendSalesteam/1
3.4.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados de clientes que possuem vinculo a notas configuradas na integração Zoetis;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Zoetis;
- Os campos não obrigatórios são enviados como null.
- Os dados podem ser protegidos através da anonimização do cadastro de pessoas;
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
[
    {
        "codi_ved": "4",
        "nome_ved": "DAVID GILMOUR",
        "cpfc_ved": "61542058058",
        "rgvd_ved": "123456",
        "nasc_ved": "1970-01-01",
        "genv_ved": null,
        "dadm_ved": null,
        "ddem_ved": null,
        "carg_ved": null,
        "salf_ved": null,
        "salv_ved": null,
        "muni_ved": "4202404",
        "telc_ved": "12312321321",
        "mail_ved": "teste@teste.com",
        "area_ved": null
    }
]    
```
- codi_ved: Código do vendedor. Obrigatório.
- nome_dev: Nome do vendedor. Obrigatório.
- cpfc_ved: CPF do vendedor. Obrigatório.
- rgvd_ved: RG do vendedor. Obrigatório.
- nasc_ved:  Data de nascimento do vendedor. Não obrigatório.
- genv_ved: Gênero do vendedor. Não obrigatório.
- dadm_ved: Data de admissão do vendedor. Não obrigatório.
- ddem_ved: Data de demissão do vendedor. Não obrigatório.
- carg_ved: Descrição do cargo do vendedor. Não obrigatório.
- salf_ved: Salário fixo do vendedor. Não obrigatório.
- salv_ved: Salário variável do vendedor. Não obrigatório.
- muni_ved: Código IBGE do município do trabalho do vendedor. Não obrigatório.
- telc_ved: Telefone de contato do vendedor. Não obrigatório.
- mail_ved: E-mail do vendedor. Não obrigatório.
- area_ved: Área de venda do vendedor. Não obrigatório.
3.5 Criação do método sendStock
Esse método tem como função consultar todos os dados da revenda matriz e suas filiais para envio à Zoetis. Para consultar os dados referentes a esse método, é necessário utilizar a URL: https://app.filterp.com.br/api/integracao/zoetis/sendStock
3.5.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados de estoque de produtos Zoetis;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Zoetis;
- Os campos não obrigatórios devem são enviados como null.
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
[    {
        "codi_fab": "1",
        "codi_pro": "34",
        "desc_pro": "TESTE MEDICAMENTO CONTROLE ESPECIAL",
        "unid_pro": "FR",
        "barr_pro": null,
        "cind_pro": null,
        "ncmv_pro": "30043927",
        "data_pro": "2025-08-20",
        "lote_pro": "1",
        "qtde_pro": 1454.0000,
        "qtdi_pro": 1454.0000,
        "qttr_pro": 0.0000,
        "qtbl_pro": null,
        "cmed_pro": 150.0000,
        "cuen_pro": 150.0000
    }
]
```
Cada campo representa as seguintes informações:
- codi_fab: Código da marca. Obrigatório.
- codi_pro: Código do item. Obrigatório.
- desc_pro: Descrição do item. Obrigatório.
- unid_pro: Unidade de medida do item. Obrigatório.
- barr_pro: Código de barras do item. Não obrigatório.
- cind_pro: Código oficial do item na Zoetis. Não obrigatório.
- ncmv_pro: NCM do item. Obrigatório.
- date_pro: Data da consulta. Obrigatório.
- lote_pro: Lote do item. Não obrigatório.
- qtde_pro: Quantidade no estoque físico do item. Obrigatório.
- qtdi_pro: Quantidade no estoque disponível do item. Obrigatório.
- qttr_pro: Quantidade em transito do produto. Obrigatório.
- qtbl_pro: Quantidade bloqueada do item. Obrigatório.
- cmed_pro: Custo médio contábil do item. Obrigatório.
- cuen_pro: Custo de reposição do item. Obrigatório.
3.6 Criação do método sendInvoice
Esse método tem como função realizar a exportação das movimentações fiscais (Notas Fiscais) das revendas para envio à Zoetis. Essa exportação considera tanto os dados das notas fiscais emitidas quanto os itens de cada nota.
Para consultar os dados referentes a esse método, é necessário utilizar a seguinte URL: https://app.filterp.com.br/api/integracao/zoetis/sendInvoice
3.6.1 Funcionalidades:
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
        "codi_ven": "281",
        "codi_rev": "1",
        "codi_fab": "1",
        "nume_ven": "123456543",
        "seri_ven": "1",
        "chav_ven": "41250920161902000117550011234565431078757076",
        "fina_ven": "1",
        "data_ven": "2025-09-09",
        "modl_ven": "55",
        "emit_ven": "0",
        "obsv_ven": null,
        "orig_ven": null,
        "ncmp_pro": "84833021",
        "codi_con": "1",
        "desc_con": "DINHEIRO",
        "tipo_con": "R",
        "datv_ven": "2025-09-09",
        "praz_con": "2025-09-09",
        "inde_ven": null,
        "dind_ven": null,
        "bund_ven": null,
        "cota_ven": null,
        "oper_ven": "305",
        "desc_opr": "Venda de mercadoria adquirida ou recebida de terceiros",
        "sina_opr": "S",
        "cfop_ven": "5102",
        "stat_ven": "A",
        "dest_ven": "LGPD",
        "codi_pro": "1",
        "desc_pro": "FLUMIOXAZIN 5 L SC",
        "unid_pro": "LT",
        "barr_pro": null,
        "cind_pro": null,
        "ncmv_pro": "84833021",
        "lote_ivn": null,
        "icms_ivn": 39.00,
        "iipi_ivn": 0.00,
        "ipis_ivn": 1.04,
        "icof_ivn": 4.82,
        "pbru_ivn": 150.0000,
        "pliq_ivn": 150.0000,
        "qtde_ivn": 1.000,
        "codi_ved": "3",
        "nome_ved": "LGPD",
        "cpfc_ved": "LGPD",
        "codi_cli": "7",
        "cnpj_cli": "LGPD",
        "insc_cli": "LGPD",
        "nome_cli": "LGPD",
        "cseg_cli": "4",
        "dseg_cli": "Consumidor Final",
        "cepc_cli": "LGPD",
        "muni_cli": "LGPD",
        "duma_cli": "2025-09-11T18:18:46.000+00:00",
        "muni_ivn": "LGPD"
    }
]
```
Cada campo representa as seguintes informações:
- codi_ven: Código da movimentação fiscal no ERP FILT. Cada nota fiscal gerada tem um código único usado para rastreamento interno.
- codi_rev: Código da filial no sistema FILT responsável pela emissão da nota fiscal.
- codi_fab: Código da marca ou fabricante do produto, usado para filtrar apenas os produtos Zoetis na exportação.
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
- modl_ven: Modelo fiscal da nota, que indica o tipo do documento eletrônico emitido. Exemplos: 55 = NFe, 65 = NFCe.
- emit_ven: CNPJ do emitente da nota fiscal. Pode ser da própria revenda (emissão própria) ou de terceiros (emissão de fornecedor).
- obsv_ven: Observações gerais da nota fiscal. Caso não existam observações, o campo deve ser enviado como null.
- orig_ven: Número e série da nota fiscal de origem, concatenados por um ponto (exemplo: 12345.1). Campo obrigatório para casos de devolução de venda, devolução de remessa de venda futura ou devolução de remessa de compra.
- ncmp_pr: Código NCM do produto.
- codi_con: Código da condição de pagamento no ERP da revenda. Obrigatório se qualquer um dos campos desc_con, tipo_con ou praz_con estiver preenchido. Representa a forma de pagamento (ex.: à vista, boleto, cartão).
- desc_con: Descrição da condição de pagamento no ERP da revenda. Só deve ser preenchida se o campo codi_con for preenchido.
- tipo_con: Tipo da condição de pagamento: (R)eceber ou (P)agar. Só é obrigatório se o campo codi_con for preenchido. Define se a operação financeira é a pagar ou a receber.
- datv_ven: Data de vencimento da nota fiscal. Caso a nota não tenha vencimento definido, deve-se informar a maior data de vencimento das parcelas financeiras vinculadas.
- praz_con: Prazo(s) da condição de pagamento, como por exemplo: 30,60,90,120. Só é obrigatório se o campo codi_con for preenchido.
- inde_ven: Código do indexador no ERP da revenda, usado quando a movimentação é realizada em moeda ou indexador diferente da moeda nacional (exemplo: dólar, soja). Deve ser nulo se a movimentação for em moeda nacional.
- dind_ven: Descrição do indexador (exemplo: US$, Soja, Milho). Deve ser nulo em vendas na moeda nacional.
- bund_ven: Unidade de medida do indexador usado na movimentação (exemplos: KG = quilo, SC = saca, TO = tonelada). Nulo em caso de venda na moeda nacional.
- cota_ven: Cotação usada para conversão do indexador para a moeda padrão do país da filial, quando houver. Deve ser nulo em vendas na moeda nacional.
- oper_ven: Código fiscal da operação na SEFAZ. Contém apenas números, sem pontos ou caracteres especiais. Reflete a operação fiscal da NFe.
- desc_opr: Descrição da operação fiscal. Exemplo: "Venda de produtos", "Devolução de compra", etc.
- sina_opr: Sinal da operação. Pode ser:
E = Entrada
S = Saída
Define se a nota fiscal é de entrada ou de saída no ERP.
- cfop_ven: Código da CFOP no ERP. Código fiscal que identifica a natureza da operação (exemplo: venda, devolução, transferência).
- stat_ven: Status da venda. Pode ser:
A = Ativa (notas autorizadas e cadastradas)
C = Cancelada (notas rejeitadas, excluídas, etc).
- dest_ven: CPF ou CNPJ do destinatário da nota fiscal. Pode ser nulo se não houver destinatário (ex.: algumas operações de entrada).
- codi_pro: Código (chave primária) do produto Zoetis (ou empresas associadas) no ERP da revenda.
Se for semente, deve concatenar o código com o tipo de tratamento, usando ponto como separador em caso de chave composta.
- desc_pro: Descrição completa do produto conforme cadastro no ERP da revenda. Obrigatório apenas para produtos da marca Zoetis.
- unid_pro: Unidade de venda do produto (exemplos: CX, LT, KG, SC). Deve seguir o cadastro de unidade de medida do item.
- barr_pro: Código de barras (EAN/GTIN) da embalagem do produto. Pode ser nulo se o produto não tiver.
- cind_pro: Código oficial do produto na Zoetis (ou empresas associadas). Pode ser nulo se o produto não tiver esse código.
- ncmv_pro: Código NCM do item. 
- lote_ivn: Lote do produto. Obrigatório apenas se a filial tiver o controle de lote. Caso contrário, deve ficar nulo.
- icms_ivn: Valor do ICMS.
- iipi_ivn: Valor do IPI.
- ipis_ivn: Valor do PIS.
- icof_ivn: Valor do COFINS.
- pbru_ivn: Preço bruto inicial negociado por item da NF, já com o desconto de item aplicado. Não inclui descontos de rodapé, condição de pagamento ou bonificações. Obrigatório e maior que zero.
- pliq_ivn: Preço final por item após aplicar todos os descontos de rodapé e o frete proporcional. Obrigatório e maior que zero.
- qtde_ivn: Quantidade vendida do item. Deve seguir a mesma unidade usada no controle de estoque. Obrigatório e maior ou igual a zero.
- codi_ved: Código do vendedor no ERP da revenda. Obrigatório se a filial tiver controle de vendedor. Caso contrário, deve ser nulo.
- nome_ved: Nome do vendedor. Obrigatório, mas nulo caso a filial não tenha controle de vendedor.
- cpfc_ved: CPF do vendedor. Obrigatório, mas nulo caso a filial não tenha controle de vendedor.
- codi_cli: Chave primária do cliente no ERP da revenda. Usado para fazer join com a tabela Zoetis_CLIENT. Representa o ID da pessoa no cadastro.
- cnpj_cli: CPF ou CNPJ do cliente (somente números). Obrigatório.
- insc_cli: Inscrição estadual do cliente. Preencher com "ISENTO" caso não possua. Obrigatório.
- nome_cli: Nome do cliente. Obrigatório.
- cseg_cli: Código do segmento do cliente.
- dseg_cli: Descrição do segmento do cliente.
- cepc_cli: CEP do endereço do cliente (somente números, sem traços, pontos ou espaços). Obrigatório.
- muni_cli: Código IBGE do município do cliente. Obrigatório.
- duma_cli: Data e hora da última manutenção desse registro no banco de dados do ERP. Obrigatório.
- muni_ivn: Código IBGE do município de entrega. Pode ser o endereço de entrega ou da propriedade. Obrigatório.
3.7 Criação do método sendBilling
Esse método tem como função consultar todos os dados da revenda matriz e suas filiais para envio à Zoetis. Para consultar os dados referentes a esse método, é necessário utilizar a URL: https://app.filterp.com.br/api/integracao/zoetis/sendBilling
3.7.1 Funcionalidades:
- Realiza consulta SQL diretamente na base da empresa referente ao token informado na autenticação;
- Retorna os dados de faturamento de produtos Zoetis e outras indústrias;
- Considera as informações preenchidas na rotina Configurações » Integrações » Integração Zoetis;
- Os campos não obrigatórios devem são enviados como null.
Ao realizar a busca das informação, será retornado um JSON com as seguintes informações:
```
 [
    {
        "data_fat": "2025-08-06",
        "oper_ven": "305",
        "cfop_ven": "5102",
        "desc_ven": "Venda de mercadoria adquirida ou recebida de terceiros",
        "ncmv_pro": "38249977",
        "sina_ven": "S",
        "volu_ven": 500.00,
        "muni_ven": "4118501",
        "volf_ven": 347.74,
        "vvet_ven": 500.00,
        "vetf_ven": 347.74,
        "vind_ven": 0.00,
        "indf_ven": 0.00
    }
]    
```
Cada campo representa as seguintes informações:
- data_fat: Data de referência do faturamento;
- oper_ven: Código da operação fiscal no ERP;
- cfop_ven: Código fiscal da operação na SEFAZ;
- desc_ven: Nome da operação fiscal;
- ncmv_pro: Código NCM do item;
- sina_ven: Sinal da operação. E = entrada, S = saída;
- volu_ven: Faturamento bruto de todos os itens, independente da marca;
- muni_ven: Código IBGE do município da localização da filial;
- volf_ven: Valor dos impostos incidentes sob o faturamento de todos os itens, independente da marca;
- vvet_ven: Faturamento bruto de itens de outras marcas;
- vetf_ven: Valor dos impostos incidentes sob o faturamento de itens de outras marcas;
- vind_ven:  Faturamento bruto de itens da marca Zoetis;
- indf_ven: Valor dos impostos incidentes sob o faturamento de itens da marca Zoetis.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2509
25/09/2025
Autor: Maria Carolina
