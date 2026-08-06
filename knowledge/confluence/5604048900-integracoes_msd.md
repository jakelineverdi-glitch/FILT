---
confluence_page_id: 5604048900
confluence_versao: 2
titulo: "Integrações » MSD"
status: ativa
sincronizado_em: 2026-08-06T14:06:41
---

# Integrações » MSD

Objetivo
A Integração MSD permite que a revenda envie, de forma automática e segura, as informações da operação para a MSD dados das lojas (matriz e filiais), movimentações fiscais (notas), estoque e faturamento. Com isso, a MSD acompanha a performance de vendas e o estoque da revenda e viabiliza as políticas comerciais e de bonificação, sempre respeitando os filtros definidos pela revenda na tela de configuração.
Acesso
ERP » Configurações » Integrações » Integração MSD
Índice
1.0 Pré-Requisitos
- Para utilizar a Integração MSD é necessário:
- Permissão de acesso à rotina ERP » Configurações » Integrações » Integração MSD.
- Marca cadastrada em ERP » Cadastros » Itens » Marca e itens vinculados à marca da MSD em ERP » Cadastros » Itens » Item.
- Um token de acesso gerado em ERP » Configurações » Integrações » Token para Integração. Esse token é enviado à MSD para autenticar as consultas.
2.0 Seção "Configuração"
Com o módulo ativado, aparece o menu Integração MSD em ERP » Configurações » Integrações. A tela possui a seção Configuração, onde são definidos os filtros que determinam quais dados serão disponibilizados à MSD. Todos os campos permitem seleção múltipla.
[conteúdo visual omitido — ver página/tarefa original]
Campo
Obrigatório
O que fazer
Empresa
Não
Escolha uma ou mais empresas. Ao selecionar, as filiais correspondentes ficam disponíveis no campo Filial. Atalho para ERP » Cadastros » Empresas » Grupo Empresarial.
Filial
Sim
Escolha as lojas que participam da integração. Abaixo há a opção Adicionar todos, que inclui todas as filiais da empresa selecionada (ou todas as filiais, se nenhuma empresa for escolhida). Atalho para ERP » Cadastros » Empresas » Matriz/Filial.
Natureza da operação
Sim
Escolha as naturezas fiscais consideradas na integração (ex.: Venda, Compra, Bonificação, Devolução). Dica: "Selecionar todas as naturezas de operação a serem consideradas na integração." Atalho para ERP » Cadastros » Operações » Natureza de Operação.
Marca
Sim
Escolha as marcas dos produtos considerados na integração — apenas os itens dessas marcas são extraídos. Dica: "Marcas de itens a serem considerados na integração." Atalho para ERP » Cadastros » Itens » Marca.
Salvar
—
Grava as configurações informadas, que permanecem salvas para os próximos envios.
3.0 Descrição do Processo
A integração disponibiliza os dados à MSD por meio de uma API, abrangendo distribuidores (matriz e filiais), movimentações fiscais, estoque e faturamento. Os dados são disponibilizados conforme a configuração da tela de Integração MSD, considerando registros a partir de 01/01/2016 (inclusive a posição de estoque retroativa). Cada tipo de informação é exposto por um método próprio, descritos a seguir.
3.1 Criação da API de integração
Características da API:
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
Endpoint
Único endereço que reúne todos os métodos, no padrão https://app.filterp.com.br/api/integracao/msd/{método}
Regras gerais de formatação dos dados:
- Não enviar zeros à esquerda em campos numéricos.
- Não enviar espaços no início ou no fim dos campos.
- Não enviar caracteres de formatação (pontos, barras, traços) nos números.
- Registros inativos também devem ser enviados.
- Campos sem informação são enviados como null.
3.2 Método sendDistributor
Consulta os dados da revenda (matriz e filiais) para envio à MSD.
Funcionalidades:
- Retorna os dados de todas as filiais cadastradas em ERP » Cadastros » Empresas » Matriz/Filial, mesmo as que não distribuem produtos MSD.
- O número final da URL indica o código (ID) da filial.
Método: GET · https://app.filterp.com.br/api/integracao/msd/sendDistributor/1
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_rev": "1",
    "raza_rev": "Filial 1",
    "cnpj_rev": "12326456000122",
    "muni_rev": "52080707"
  }
]
```
Campos:
- codi_rev: código (ID) da filial
- raza_rev: razão social da filial
- cnpj_rev: CNPJ da filial (somente números)
- muni_rev: código IBGE do município da filial
3.3 Método sendInvoice
Exporta as movimentações fiscais (notas fiscais, cupons fiscais e notas complementares) dos produtos das marcas configuradas, incluindo os itens.
Parâmetros: código da filial e período (data inicial e data final, no formato AAAA-MM-DD). https://app.filterp.com.br/api/integracao/msd/sendInvoice/1/2025-01-01/2025-12-31
Regras:
- Considera notas de entrada e de saída, conforme o tipo de operação da natureza.
- Quando a nota tem itens de marcas diferentes, a nota é enviada, mas apenas os itens das marcas configuradas.
- Quando um item tem mais de um lote, cada lote é retornado em uma linha própria.
- stat_ven: A para notas Autorizadas/Cadastradas e C para Canceladas; notas inutilizadas, rejeitadas ou não geradas não são enviadas.
- Se a pessoa tiver a opção "Anonimizar dados" marcada, os campos pessoais (nome, CNPJ/CPF, CEP, destinatário, vendedor) são enviados como "LGPD".
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_ven": "281",
    "codi_rev": "1",
    "codi_fab": "1",
    "modl_ven": "55",
    "nume_ven": "123456543",
    "orig_ven": null,
    "seri_ven": "1",
    "fina_ven": "1",
    "data_ven": "2025-09-09",
    "oper_ven": "305",
    "cfop_ven": "5102",
    "desc_opr": "Venda de mercadoria adquirida ou recebida de terceiros",
    "stat_ven": "A",
    "sina_opr": "S",
    "codi_cli": "7",
    "cnpj_cli": "LGPD",
    "nome_cli": "LGPD",
    "cepc_cli": "LGPD",
    "muni_cli": "LGPD",
    "dest_ven": "LGPD",
    "muni_ivn": "LGPD",
    "codi_pro": "1",
    "desc_pro": "FLUMIOXAZIN 5 L SC",
    "ncmp_pro": "84833021",
    "unid_pro": "LT",
    "barr_pro": null,
    "cind_prod": null,
    "lote_ivn": null,
    "pbru_ivn": "150.0000",
    "pliq_ivn": "150.0000",
    "trib_ivn": "74.0000",
    "qtde_ivn": "1.000",
    "codi_ved": "3",
    "nome_ved": "LGPD"
  }
]
```
Campos principais:
- codi_ven: código da nota · codi_rev: filial · codi_fab: marca configurada
- modl_ven: modelo (55 NF-e / 65 NFC-e) · nume_ven/seri_ven: número e série · orig_ven: nota de origem (só em devolução/remessa futura)
- fina_ven: finalidade (1 normal, 2 complementar, 3 ajuste, 4 devolução) · data_ven: emissão
- oper_ven/cfop_ven/desc_opr: operação e CFOP · stat_ven: A/C · sina_opr: E/S
- codi_cli/cnpj_cli/nome_cli/cepc_cli/muni_cli: cliente · dest_ven: destinatário · muni_ivn: município de entrega
- codi_pro/desc_pro/ncmp_pro/unid_pro/barr_pro: produto · lote_ivn: lote
- pbru_ivn: valor bruto unitário · pliq_ivn: valor líquido unitário (com rateio de frete/seguro/despesas, sem impostos) · trib_ivn: total de tributos (ICMS+IPI+PIS+COFINS) · qtde_ivn: quantidade
- codi_ved/nome_ved: vendedor · cind_prod: sempre nulo
3.4 Método sendStock
Consulta o estoque dos produtos das marcas configuradas, por filial e por dia, incluindo estoques em locais de terceiros (armazéns).
Parâmetros: código da filial e período (data inicial e data final). https://app.filterp.com.br/api/integracao/msd/sendStock/1/2025-01-01/2025-12-31
Funcionalidades:
- Considera apenas produtos vinculados às marcas configuradas.
- Soma os saldos de todos os locais da filial, inclusive terceirizados/armazéns.
- Itens sem saldo na data (físico, disponível ou trânsito) não são enviados.
- Itens com controle de lote retornam uma linha por lote (com lote e validade); itens sem lote retornam esses campos como nulos.
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_rev": "1",
    "codi_fab": "2",
    "codi_pro": "62",
    "desc_pro": "MSD",
    "ncmp_pro": "31049090",
    "unid_pro": "UN",
    "barr_pro": null,
    "cind_pro": null,
    "date_pro": "2026-07-09",
    "lote_pro": "Lote 1",
    "dven_pro": "2026-07-31",
    "qtde_pro": "98.000",
    "qtdi_pro": "95.000",
    "qtdt_pro": "2.000"
  }
]
```
Campos:
- codi_rev: filial · codi_fab: marca · codi_pro/desc_pro/ncmp_pro/unid_pro/barr_pro: produto
- cind_pro: sempre nulo · date_pro: data do saldo
- lote_pro/dven_pro: lote e validade (nulos se o item não controla lote)
- qtde_pro: estoque físico · qtdi_pro: disponível · qtdt_pro: em trânsito (a receber + a entregar)
3.5 Método sendBilling
Retorna os totais de movimentação (faturamento) da filial, sem restrição de marca ou fornecedor — considera todos os produtos movimentados. Por isso, este método não usa os filtros de Marca e Natureza da tela; apenas o filtro de Filial é aplicado.
Parâmetros: código da filial e período (data inicial e data final). https://app.filterp.com.br/api/integracao/msd/sendBilling/1/2025-01-01/2025-12-31
Funcionalidades:
- Agrupa os dados por filial, ano, mês, operação (CFOP), NCM e sinal (entrada/saída). Não detalha por item.
- Separa as transferências entre filiais do mesmo grupo (TE/TS) das demais movimentações.
- Converte o volume de defensivos (KG/L) e sementes (sacas) conforme a embalagem/multiplicador de conversão do item; sem conversão cadastrada, usa a unidade da nota.
- Considera apenas notas válidas (canceladas, denegadas ou inutilizadas não entram).
Exemplo de retorno (JSON):
json
```
[
  {
    "codi_rev": "1",
    "ano_ven": "2026",
    "mes_ven": "7",
    "oper_ven": "305",
    "cfop_ven": "5102",
    "desc_opr": "Venda de mercadoria adquirida ou recebida de terceiros",
    "ncmp_pro": "38249977",
    "sina_opr": "S",
    "valf_ven": "0.0000",
    "volf_ven": "0.0000",
    "volu_ven": "500.0000",
    "volr_ven": "15.0000"
  }
]
```
Campos:
- codi_rev: filial · ano_ven/mes_ven: período
- oper_ven/cfop_ven/desc_opr: operação e CFOP · ncmp_pro: NCM · sina_opr: E/S
- valf_ven: faturamento das transferências entre filiais · volf_ven: volume das transferências
- volu_ven: faturamento das demais movimentações · volr_ven: volume das demais movimentações
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2608
31/07/2026
Toni Roger
