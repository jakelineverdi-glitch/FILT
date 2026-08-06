---
confluence_page_id: 5513773097
confluence_versao: 5
titulo: "Integrações » Integrações Basf"
status: ativa
sincronizado_em: 2026-08-05T13:27:28
---

# Integrações » Integrações Basf

Objetivo
A Integração Basf envia automaticamente as informações da sua revenda para a Basf, sem precisar fazer isso manualmente. São enviados os dados das lojas (matriz e filiais), dos clientes, das notas fiscais, do estoque e das vendas. Dessa forma, a Basf fica sempre com as informações atualizadas e a revenda em dia com o que foi combinado em contrato.
Acesso
Configurações » Integrações » Integração Basf
Índice
1.0 Pré-Requisitos
Para utilizar a Integração Basf é necessário:
O módulo Revenda de insumos precisa estar ativo e a opção Integração Basf marcada no cadastro da empresa (ERP » Painel Filt » Cadastros » Empresas » Módulos » Revenda de insumos). A opção vem desmarcada por padrão e deve ser ativada apenas quando a revenda solicitar a integração. Enquanto não estiver ativa, o menu e a tela da integração não aparecem.
As marcas e os produtos da Basf precisam estar cadastrados (ERP » Cadastros » Itens » Marca e ERP » Cadastros » Itens » Item).
É preciso ter uma chave de acesso gerada na tela ERP » Configurações » Integrações » Token para Integração. Essa chave é o que permite que as informações sejam enviadas com segurança.
Os dados das lojas (matriz e filiais) precisam estar atualizados no cadastro de empresas (ERP » Cadastros » Empresas » Matriz/Filial).
2.0 Configuração
Depois de ativada, a integração disponibiliza o menu Integração Basf em ERP » Configurações » Integrações. Nessa tela você escolhe quais informações serão enviadas para a Basf. Os campos são:
[conteúdo visual omitido — ver página/tarefa original]
Campo
Obrigatório
O que fazer
Empresa
Não
Escolha uma ou mais empresas. Você pode digitar o código da empresa para encontrá-la mais rápido. Ao escolher, as lojas correspondentes já ficam disponíveis no campo Filial.
Filial
Sim
Escolha as lojas que participam da integração. Logo abaixo há a opção Adicionar todos, que inclui todas as lojas da empresa de uma vez.
Natureza da operação
Sim
Escolha os tipos de movimentação que entram na integração (por exemplo: venda, compra, devolução).
Marca
Sim
Escolha as marcas dos produtos que serão considerados na integração.
Salvar
—
Guarda as configurações. Elas ficam salvas para os próximos envios.
3.0 Criação da API de Integração
- A integração disponibiliza para a Basf os dados das lojas, dos clientes, do estoque, das notas fiscais e do faturamento, sempre de acordo com o que foi escolhido na tela de configuração. As informações são enviadas automaticamente, todos os dias (até as 19h), e consideram os dados a partir de 01/04/2024.
Cada tipo de informação é enviado por um método próprio, descritos a seguir.
Características da API
Parâmetro
Valor
Protocolo
HTTP (REST)
Formato
JSON
Método
GET
Autenticação
Bearer Token (token da rotina ERP » Configurações » Integrações » Token para Integração)
3. 1 Regras gerais para o envio dos dados
- Não enviar zeros à esquerda em campos numéricos.
- Não enviar espaços no início ou no fim dos campos.
- Não enviar caracteres de formatação (pontos, barras, traços) nos números.
- Registros inativos também devem ser enviados.
- Campos sem informação devem ser enviados como null.
4.0 Criação do método sendDistributor
Esse método envia os dados da revenda (matriz e filiais) para a Basf.
Funcionalidades:
- Retorna os dados de todas as lojas cadastradas, mesmo as que não vendem produtos da Basf.
- Permite filtrar pelo código da loja na URL (o número final indica a loja).
Método: GET https://app.filterp.com.br/api/integracao/basf/sendDistributor/1
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_rev": "1",
    "raza_rev": "AGROPECUÁRIA EXEMPLO LTDA",
    "fant_rev": "AGRO EXEMPLO",
    "insc_rev": "255911874",
    "cnpj_rev": "11025042000101",
    "muni_rev": "4217303"
  }
]
```
Campos principais:
- codi_rev: código da loja no sistema
- raza_rev: razão social
- fant_rev: nome fantasia
- insc_rev: inscrição estadual
- cnpj_rev: CNPJ (somente números)
- muni_rev: código do município (IBGE)
5.0 Criação do método sendInvoice
Esse método envia as notas fiscais (de entrada e de saída) dos produtos das marcas configuradas, incluindo os itens.
Parâmetros: código da loja e período (data inicial e data final). https://app.filterp.com.br/api/integracao/basf/sendInvoice/1/2025-01-01/2025-12-31
Regras:
- Inclui notas fiscais, cupons fiscais e notas complementares.
- Quando a nota tem produtos de marcas diferentes, a nota é enviada, mas apenas os itens das marcas configuradas.
- Quando um item tem mais de um lote, todos os lotes são enviados, com as quantidades correspondentes.
- Considera movimentações de entrada e de saída.
- Se a pessoa tiver a opção "Anonimizar dados" marcada, os dados pessoais são enviados como "LGPD".
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_ven": "7096",
    "codi_rev": "1",
    "codi_fab": "38",
    "nume_ven": "66392",
    "seri_ven": "1",
    "chav_ven": "42260411025042000101550010000663921049916910",
    "fina_ven": "1",
    "data_ven": "2026-04-30",
    "datv_ven": "2026-04-30",
    "codi_con": "1",
    "desc_con": "DINHEIRO",
    "tipo_con": "R",
    "praz_con": "2026-04-30",
    "oper_ven": "389",
    "desc_opr": "Venda de mercadoria adquirida ou recebida de terceiros",
    "sina_opr": "S",
    "cfop_ven": "6102",
    "stat_ven": "A",
    "dest_ven": "00093180000101",
    "codi_cli": "363",
    "cnpj_cli": "00093180000101",
    "insc_cli": "254532187",
    "nome_cli": "JOAO ALBERTO IDALGO",
    "muni_cli": "4204202",
    "muni_ivn": "4118501",
    "codi_pro": "6788",
    "desc_pro": "Produto Exemplo",
    "unid_pro": "UN",
    "ncmp_pro": "38085929",
    "lote_ivn": "Lote 01",
    "trib_ivn": "5.6800",
    "pbru_ivn": "100.0000",
    "pliq_ivn": "100.0000",
    "qtde_ivn": "1.000"
  }
]
```
Campos principais:
- codi_ven: código da nota
- codi_rev: loja
- chav_ven: chave da nota fiscal
- data_ven: data de emissão
- cfop_ven: código fiscal da operação (CFOP)
- sina_opr: entrada ou saída
- codi_cli / cnpj_cli: cliente
- codi_pro / desc_pro: produto
- qtde_ivn: quantidade
- pbru_ivn: valor bruto
- pliq_ivn: valor líquido (com descontos e acréscimos)
6.0 Criação do método sendStock
Esse método envia o estoque dos produtos das marcas configuradas, por loja, incluindo produtos guardados em locais de terceiros (como armazéns).
Parâmetros: código da loja e período (data inicial e data final). https://app.filterp.com.br/api/integracao/basf/sendStock/1/2025-01-01/2025-12-31
Funcionalidades:
- Envia o estoque físico, disponível, em trânsito e bloqueado.
- Considera estoques próprios e de terceiros.
- Itens sem saldo na data não são enviados.
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_rev": "1",
    "codi_fab": "38",
    "codi_pro": "6580",
    "desc_pro": "Produto Exemplo 250 ML",
    "ncmp_pro": "30049069",
    "unid_pro": "FR",
    "barr_pro": null,
    "date_pro": "2026-04-29",
    "lote_pro": null,
    "dven_pro": null,
    "qtde_pro": "1.0000",
    "qtdi_pro": "1.0000",
    "qttr_pro": "0.0000",
    "qtbl_pro": null,
    "cmed_pro": "0.0000"
  }
]
```
Campos principais:
- codi_rev: loja
- codi_pro: produto
- ncmp_pro: NCM
- qtde_pro: estoque físico
- qtdi_pro: disponível
- qttr_pro: em trânsito
- qtbl_pro: bloqueado
- cmed_pro: custo médio
7.0 Criação do método sendBilling
Esse método envia o total de vendas e movimentações (faturamento), resumido por período, loja, operação e produto.
Parâmetros: código da loja e período (data inicial e data final). https://app.filterp.com.br/api/integracao/basf/sendBilling/1/2025-01-01/2025-12-31
Funcionalidades:
- Agrupa os dados por loja, mês, ano, operação fiscal, CFOP e NCM.
- Não detalha por item (são valores totais).
- Separa as movimentações entre lojas do mesmo grupo (transferências) das demais.
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_rev": "1",
    "mes_ven": "4",
    "ano_ven": "2026",
    "oper_ven": "389",
    "cfop_ven": "6102",
    "desc_opr": "Venda de mercadoria adquirida ou recebida de terceiros",
    "ncmp_pro": "38085929",
    "sina_ven": "S",
    "valf_ven": "0.0000",
    "volf_ven": "0.0000",
    "volu_ven": "300.0000",
    "volr_ven": "15.0000"
  }
]
```
Campos principais:
- mes_ven / ano_ven: período (mês e ano)
- oper_ven: operação fiscal
- cfop_ven: CFOP
- ncmp_pro: NCM
- sina_ven: entrada ou saída
- volu_ven: faturamento (sem as transferências entre lojas)
- volr_ven: volume movimentado (sem as transferências entre lojas)
- valf_ven: faturamento apenas das transferências entre lojas
- volf_ven: volume apenas das transferências entre lojas
8.0 Criação do método sendSalesOrder
Esse método envia os pedidos de venda da revenda, com os itens das marcas configuradas na integração. Os dados são enviados por período (data inicial e data final) e por loja.
Parâmetros: código da loja e período (data inicial e data final). https://app.filterp.com.br/api/integracao/basf/sendSalesOrder/1/2025-01-01/2025-12-31
Quais pedidos são enviados
- São enviados apenas os pedidos com situação ativa ou cancelada:
- Ativos (A): Faturado, Parcialmente entregue, Parcialmente entregue/cancelado, Negado, Aprovado, Aguardando entrega, Totalmente entregue e Concluído.
- Cancelados (C): Cancelado.
- Pedidos em Em análise, Pendente ou Reprovado não são enviados.
- De cada pedido, são enviados apenas os itens das marcas configuradas na integração.
- O lote do item só é enviado quando o pedido já tem uma ordem de entrega e o produto controla lote. Nos demais casos, vai como vazio.
- Para itens defensivos com receituário, são enviados também a cultura (código e descrição).
Como os valores são calculados
- Valor bruto do item (pbru_ped): valor unitário × quantidade, sem descontos nem acréscimos.
- Valor líquido do item (pliq_ped): valor bruto do item, com o desconto e o frete do pedido divididos (rateados) proporcionalmente entre os itens.
Exemplo de rateio do desconto: um pedido com Item 1 de R$ 100,00 e Item 2 de R$ 10,00 (total R$ 110,00) e desconto de R$ 10,00:
Item
Participação
Desconto rateado
Valor líquido
Item 1
100 ÷ 110 = 90,91%
90,91% × 10 = 9,0909
100 − 9,0909 = 90,9091
Item 2
10 ÷ 110 = 9,09%
9,09% × 10 = 0,9091
10 − 0,9091 = 9,0909
Exemplo de retorno e campos
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_ped": "123",
    "codi_rev": "1",
    "codi_fab": "38",
    "nume_ped": "4567",
    "seri_ped": null,
    "data_ped": "2026-05-20",
    "datv_ped": "2026-06-20",
    "datp_ped": "2026-05-25",
    "stat_ped": "A",
    "codi_cli": "363",
    "muni_ped": "4204202",
    "codi_pro": "6788",
    "desc_pro": "Produto Exemplo",
    "ncmp_pro": "38085929",
    "unid_pro": "UN",
    "barr_pro": null,
    "cind_pro": null,
    "lote_ivn": null,
    "trib_ivn": null,
    "codi_cul": null,
    "desc_cul": null,
    "pliq_ped": "90.9091",
    "pbru_ped": "100.0000",
    "qtde_ped": "1.000"
  }
]
```
Campos principais:
- codi_ped / nume_ped: código e número do pedido
- codi_rev: loja
- data_ped: data de criação · datv_ped: validade · datp_ped: previsão de entrega/faturamento
- stat_ped: situação do pedido (A = ativo, C = cancelado)
- codi_cli: cliente · muni_ped: município de entrega (código IBGE)
- codi_pro / desc_pro / ncmp_pro / unid_pro: produto, descrição, NCM e unidade
- lote_ivn: lote (apenas quando há ordem de entrega e o produto controla lote)
- codi_cul / desc_cul: cultura (apenas para itens com receituário)
- pbru_ped: valor bruto · pliq_ped: valor líquido · qtde_ped: quantidade
Campos sempre enviados como vazio: seri_ped, cind_pro e trib_ivn (o pedido não gera essas informações).
Versão
Versão 
Data 
Autor
2606
30/06/2026
Toni Roger
