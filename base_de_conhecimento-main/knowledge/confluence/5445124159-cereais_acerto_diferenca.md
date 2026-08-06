---
confluence_page_id: 5445124159
confluence_versao: 4
titulo: "Cereais » Acerto Diferença"
status: ativa
sincronizado_em: 2026-08-05T13:28:12
---

# Cereais » Acerto Diferença

Objetivo
A rotina de Acerto de Diferença tem como objetivo corrigir divergências de peso entre o que está registrado na nota fiscal de entrada (emitida pelo fornecedor ou produtor) e o peso real aferido na balança da empresa no momento do recebimento da carga. Essas divergências podem ocorrer por perda no transporte, variação de umidade, erro de carregamento, entre outros motivos. A rotina permite identificar automaticamente essas diferenças e gerar nota fiscal de devolução ou complemento, garantindo conformidade fiscal e acuracidade de estoque.
Acesso
ERP » Processos » Cereais » Acerto de Diferença
O menu está disponível apenas para usuários com a devida permissão de acesso configurada no sistema.
Índice
1.0 Pré-requisitos
Para utilizar a rotina de Acerto de Diferença, é necessário que os seguintes cadastros e configurações estejam realizados previamente:
- Nota fiscal de entrada autorizada e vinculada à mesma pessoa (cliente/fornecedor) utilizada no romaneio de entrada;
- Romaneio de entrada salvo com tipo de pesagem de entrada e pessoa informada;
- Itens cadastrados no sistema;
- Tipo de pesagem cadastrado;
- Permissão de acesso à rotina de Acerto de Diferença e à rotina de Pesagem;
- A nota de entrada deve estar na mesma filial da sessão do usuário logado.
2.0 Como funciona o processo
O processo de acerto de diferença ocorre em etapas encadeadas, iniciando na pesagem e culminando na emissão de nota fiscal de devolução ou complemento:
2.1 Romaneio de entrada e vínculo com nota fiscal
Ao realizar a pesagem de entrada de uma carga, o operador registra o romaneio com os pesos bruto e tara, obtendo o peso líquido real. Após salvar o romaneio, é habilitado o botão [Vincular uma NF], posicionado ao lado do botão "Salvar" na tela de pesagem.
O botão "Vincular uma NF" só fica ativo após o romaneio ser salvo. Não está disponível para romaneios de devolução. Após o vínculo ser concluído, o botão é automaticamente desabilitado, impedindo múltiplas associações para o mesmo romaneio.
Ao clicar em [Vincular uma NF], o sistema abre uma modal de seleção com as notas fiscais da pessoa vinculada ao romaneio. A modal exibe o seguinte texto explicativo:
"Selecione a nota fiscal correspondente à carga recebida. A nota será vinculada ao romaneio de entrada, garantindo rastreabilidade da operação e validação do peso com base nas informações fiscais do documento de origem."
Os campos disponíveis para filtrar as notas na modal são:
- Data Inicial / Data Final: define o intervalo de emissão das notas;
- Série/Número: permite buscar uma nota específica.
A tabela de resultados exibe apenas notas fiscais que atendam simultaneamente aos seguintes critérios:
- Tipo entrada;
- Status Autorizada;
- Não vinculadas a outro romaneio;
- Mesma pessoa do romaneio;
- Mesmo estabelecimento da sessão do usuário.
Os campos exibidos na tabela da modal são: Emissão, Série/Número, Estabelecimento, Item (código + descrição) e Quantidade (KG).
Apenas uma nota pode ser selecionada por vez. Caso o usuário tente marcar mais de uma, o sistema exibe a mensagem: "Não é possível selecionar mais de uma nota."
Ao clicar em "Concluir", o sistema vincula a nota ao romaneio e exibe: "Romaneio vinculado com sucesso a nota fiscal selecionada."
Se nenhuma nota compatível for encontrada, a tabela fica vazia e o sistema exibe: "Nenhuma nota fiscal compatível foi localizada com os critérios informados."
2.2 Geração automática do registro de acerto
Ao concluir o vínculo, o sistema compara automaticamente o Peso de Origem (peso líquido informado na nota fiscal) com o Peso Líquido aferido na balança:
- Se houver diferença, o sistema cria automaticamente um registro na rotina de Acerto de Diferença com os campos:
Campo
Origem
Emissão
Data da operação registrada no romaneio
Pessoa
Nome ou razão social do fornecedor (vinculado à nota fiscal)
Peso Origem
Peso líquido informado na nota fiscal vinculada
Peso Líquido
Peso aferido na balança
Diferença
Cálculo automático: Peso Origem − Peso Líquido
Série/Nº NF Produtor
Dados extraídos da nota vinculada (formato: série/número)
A coluna Diferença exibe o valor com:
-  — quando o peso da nota é maior que o peso aferido (faltou carga → gera nota de devolução);
-  — quando o peso da nota é menor que o peso aferido (sobrou carga → solicitar nota de complemento).
- Se os pesos forem idênticos, nenhum registro de acerto é gerado e os saldos permanecem inalterados.
Segregação por estabelecimento: A rotina exibe exclusivamente os registros do estabelecimento da sessão do usuário logado. Não há campo de filtro por estabelecimento na interface — para acessar dados de outra filial, é necessário alterar o estabelecimento ativo da sessão (troca de filial ou novo login).
3.0 Tela de Acerto de Diferença
A tela principal da rotina exibe todos os registros de divergência gerados automaticamente, permitindo ao operador visualizar, filtrar e selecionar os registros para geração de nota fiscal.
3.1 Filtros disponíveis
A tela permite filtrar os registros pelos seguintes campos:
- Pessoa (dropdown com autocomplete): nome ou razão social do produtor/fornecedor. Usado como primeiro nível de agrupamento;
- Item (dropdown com autocomplete): produto vinculado à nota e ao romaneio. Segundo nível de agrupamento;
- Endereço (dropdown com autocomplete): local de armazenagem ou logradouro vinculado à NF. Disponível apenas quando um único cliente estiver filtrado;
- Data Inicial / Data Final: período de emissão das notas fiscais de entrada.
Quando não houver registros para a operação, o sistema exibe a mensagem: "SEM REGISTRO PARA ESTA OPERAÇÃO".
3.2 Colunas da tabela
Os registros são exibidos com as seguintes informações:
Campo
Descrição
Nota
Número da nota fiscal de entrada (com link)
Romaneio
Número do romaneio vinculado à pesagem (com link)
Item
Produto informado no romaneio e vinculado na NF
Peso Romaneio
Peso líquido aferido na pesagem (em KG)
Peso Origem
Peso líquido informado na nota fiscal (em KG)
Diferença
Peso Origem − Peso Romaneio (cálculo automático)
3.3 Totalizadores
A tela exibe dois blocos de totalizadores:
Totalizador dos Romaneios Selecionados — considera apenas os registros com checkbox marcado:
- Positivo: soma das diferenças positivas selecionadas (peso da NF maior que o aferido → faltou carga);
- Negativo: soma das diferenças negativas selecionadas (peso da NF menor que o aferido → sobrou carga);
- Saldo: resultado do cálculo Positivo − Negativo dos registros selecionados.
Totalizador Geral — considera todos os registros listados, independentemente de estarem selecionados:
- Positivo: soma de todas as diferenças positivas da lista;
- Negativo: soma de todas as diferenças negativas da lista;
- Saldo: resultado geral (Positivo − Negativo). Apenas informativo; não é base para emissão.
4.0 Gerar Nota Fiscal
Para emitir nota(s) fiscal(is) de devolução ou complemento a partir dos registros de acerto, selecione os registros desejados e clique no botão [Gerar Nota(s)].
O botão [Gerar Nota(s)] permanece desabilitado enquanto nenhum registro estiver selecionado.
4.1 Modal de confirmação
Ao clicar em [Gerar Nota(s)], o sistema exibe uma modal de confirmação com:
- Título: Aviso;
- Mensagem: "Tem certeza que deseja faturar essas Notas?"
- [Confirmar] — prossegue com a geração/faturamento das notas selecionadas;
- [Cancelar] — fecha a modal sem realizar nenhuma ação.
A modal é exibida sempre, mesmo que apenas uma nota esteja selecionada.
4.2 Seleção da Natureza de Operação
Após confirmar, o sistema abre a tela de seleção de Natureza de Operação, onde os registros são exibidos agrupados por Pessoa › Item › Endereço (nessa ordem de importância), com base nos dados da nota fiscal de entrada vinculada.
Exemplo de agrupamento:
- 20 notas "ENTRADA EM DEPÓSITO" — Cliente 1, Endereço 1, Soja (agrupadas);
- 5 notas "ENTRADA EM DEPÓSITO" — Cliente 1, Endereço 1, Milho (agrupadas);
- 10 notas "A FIXAR" — Cliente 1, Endereço 2, Soja (agrupadas).
Nesta tela, o usuário pode:
- Selecionar registros individualmente ou todos de uma vez (checkbox geral);
- Definir ou alterar a Natureza de Operação de cada grupo, individualmente ou em lote para todos os selecionados;
- Verificar os totalizadores (Positivo, Negativo e Saldo) dos romaneios selecionados.
O botão [Gerar Nota Fiscal] permanece desabilitado até que exista pelo menos um registro selecionado com Natureza de Operação definida.
O saldo dos romaneios selecionados indica a ação necessária:
-  → emitir nota de devolução;
-  → solicitar nota de complemento (checkbox desabilitado para seleção).
4.3 Emissão da nota fiscal
Ao acionar [Gerar Nota Fiscal], o sistema:
- Processa as emissões de forma assíncrona via mensageria MQ, garantindo que cada nota seja gerada e concluída antes do envio da próxima;
- Gera nota fiscal de devolução ou complemento, de forma individual por item ou agrupada quando pessoa, endereço e estabelecimento forem iguais;
- Aplica as regras fiscais vigentes e referencia corretamente a nota fiscal de entrada na nota gerada;
- Atualiza automaticamente o estoque físico (redução ou acréscimo proporcional à quantidade devolvida/complementada) e o saldo do produtor;
- Registra o movimento na ficha de estoque do item e na ficha de movimento do produtor, com a natureza "Devolução – Acerto de Diferença".
O romaneio permanece inalterado após a emissão da nota de devolução/complemento, mantendo o peso original registrado. A ficha do produtor considera a quantidade informada na nota fiscal vinculada, refletindo os ajustes realizados.
4.4 Natureza de Operação "Complemento Quantidade Entrada"
Para casos em que o peso aferido na balança for maior que o declarado na nota fiscal (saldo negativo), o sistema utiliza a natureza de operação Complemento Quantidade Entrada, com os seguintes parâmetros:
Parâmetro
Valor
Descrição
Complemento Quantidade Entrada
Tipo de Operação
CQE
Operação
Entrada
Estoque Físico
Soma
Estoque Disponível
Soma
Saldo Produtor
Não altera
5.0 Abas "Saída" e "Chegada" na pesagem de saída
Para romaneios do tipo Saída, o card de descontos da rotina de pesagem exibe duas abas adicionais:
5.1 Aba 'Saída'
Preenchida durante a pesagem na origem. Os valores são carregados automaticamente conforme os parâmetros do tipo de pesagem. Campos fixos: Nome do desconto (ex.: Umidade, Impureza), Grau Tabela, % Desconto e Quantidade Descontada.
A aba Saída está sempre visível.
5.2 Aba 'Chegada'
Habilitada somente após o romaneio estar salvo e faturado. Permite o preenchimento manual dos dados informados pelo destino (ex.: porto ou trading), possibilitando comparação com os descontos e pesos registrados na origem.
Campos: Peso Total, Tara, Peso Bruto, Peso Líquido (iniciam em branco) e Quantidade Descontada (editável). O sistema recalcula automaticamente o Peso Líquido da chegada considerando peso bruto, tara e descontos informados.
A aba Chegada também exibe a coluna Diferença de Pesagem, calculada como:
Diferença = Quantidade Descontada (Chegada) − Quantidade Descontada (Saída)
Exemplo: Umidade na Saída = 20 kg / Umidade na Chegada = 60 kg → Diferença = +40 kg.
O preenchimento da aba Chegada não altera estoque, saldo do produtor ou nota fiscal. Serve exclusivamente para fins de comparação e controle, como verificação de divergências de qualidade/quantidade e auditoria de frete.
6.0 Relatório de Acerto de Diferença
O relatório de Acerto de Diferença permite consultar e controlar as diferenças identificadas entre o peso da nota fiscal de entrada e o peso aferido em balança.
Acesso: ERP » Relatórios » Cereais » Acerto de Diferença
6.1 Filtros do relatório
Campo
Descrição
Observações
Empresa
Seleção da empresa vinculada à operação
Não obrigatório
Estabelecimento
Seleção do armazém/cerealista
Obrigatório; permite múltipla seleção
Pessoa
Seleção da pessoa vinculada ao contrato
Dropdown com autocomplete
Itens
Produtos vinculados
Permite múltipla seleção
Data Emissão Inicial
Data inicial do filtro de emissão
Obrigatório; formato dd/MM/yyyy
Data Emissão Final
Data final do filtro de emissão
Obrigatório; deve ser ≥ Data Inicial
Status
Situação atual do registro
Não Gerada, Autorizada, Cancelada
6.2 Estrutura do relatório
O relatório agrupa as informações em três níveis: Pessoa › Item › Endereço. Dentro de cada agrupamento, são listadas todas as notas fiscais de entrada vinculadas com seus respectivos romaneios e diferenças.
Campos do cabeçalho do agrupamento:
Campo
Descrição
Positivo
Diferenças positivas (NF > Romaneio) — representa faltas de carga
Negativo
Diferenças negativas (NF < Romaneio) — representa sobras de carga
Saldo Diferença
Positivo − Negativo (resultado líquido)
Diferença Desconto
Diferença desconsiderada por política (ex.: quebra técnica, umidade)
Quantidade Total
Saldo Diferença − Desconto (base para emissão de NF)
Campos da tabela de linhas:
Campo
Descrição
Filial
Filial responsável pela operação
Data Emissão
Data da NF de entrada
Nota Entrada
Número da NF (com link)
Peso Original
Peso líquido da NF (em kg)
Romaneio
Número do romaneio (com link)
Peso Romaneio
Peso aferido na balança (em kg)
Diferença
Peso NF − Peso Romaneio (pode ser + ou −)
Diferença Desconto (linha)
Desconto aplicado por NF
Diferença Total (linha)
Diferença após desconto (usado nos totais)
6.3 Legendas de status
O relatório exibe uma legenda fixa no rodapé, indicando a situação de cada registro:
-  — ainda não houve emissão de nota fiscal para o acerto;
-  — a nota fiscal do acerto foi emitida e autorizada pela SEFAZ;
-  — a nota fiscal de acerto foi cancelada.
6.4 Exportação
O relatório pode ser exportado via menu de três pontos (⋯) nas seguintes opções:
- Relatório Analítico (PDF) — lista todos os registros detalhados por agrupamento;
- Relatório Analítico (CSV);
- Relatório Sintético (PDF) — consolida dados por agrupamento, exibindo apenas totais;
- Relatório Sintético (CSV).
O PDF segue o layout padronizado do ERP (cabeçalho, rodapé e paginação). O CSV utiliza separação por ";" com cabeçalhos de coluna. Ambos refletem os filtros aplicados pelo usuário.
7.0 Exemplo prático
Situação: Nota fiscal recebida com 40.000 kg de Soja. Pesagem real: bruto 55.000 kg / tara 15.000 kg / líquido aferido 39.780 kg.
Diferença identificada: 220 kg (sinal positivo → faltou carga).
Resultado: O sistema gera automaticamente um registro de acerto de diferença de 220 kg. O operador seleciona o registro, define a Natureza de Operação e gera a nota fiscal de devolução de 220 kg para o produtor original, regularizando o estoque e atendendo às exigências fiscais.
Versão do sistema documentado
Versão
Data
Autor/Revisor
2606
Autor: Claude (NMTZ-8428, NMTZ-8561, NMTZ-8382, NMTZ-8406, NMTZ-8427, NMTZ-9905)
