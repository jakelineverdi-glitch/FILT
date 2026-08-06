---
confluence_page_id: 5414649858
confluence_versao: 6
titulo: "Cereais » Romaneios de Colheita"
status: ativa
sincronizado_em: 2026-08-05T13:28:45
---

# Cereais » Romaneios de Colheita

Objetivo
O relatório de Romaneio de Colheita tem como objetivo permitir a conferência dos romaneios de pesagem de entrada, oferecendo dois recortes de análise: o agrupamento por Fazenda, voltado à produtividade agrícola, e o agrupamento por Transportadora, voltado ao acerto financeiro de frete. A partir dos filtros aplicados pelo usuário, o sistema apresenta os romaneios em formato de relatório agrupado, com cabeçalhos, totalizadores e indicadores de média de produção calculados dinamicamente conforme o recorte filtrado. O relatório pode ser visualizado em tela e exportado nos formatos Excel e PDF.
Acesso
FILT » Relatórios » Cereais » Romaneio de Colheita
Índice
1.0 Pré-requisitos
Para utilizar o relatório, é necessário:
- Possuir usuário com acesso ao menu de Relatórios do módulo FILT;
- Cliente pertencente ao segmento Produtor Rural;
- Possuir pesagens do tipo Entrada cadastradas no sistema;
- Possuir Tipo de Pesagem cadastrado como Entrada, com Produto e Tabela de Desconto vinculados;
- Possuir Planejamento de Safra cadastrado, quando aplicável às pesagens (opcional para emissão do relatório).
2.0 Romaneio de Colheita
Ao acessar a rotina, o sistema apresenta a tela Romaneios de Colheita com a seção lateral de filtros aberta automaticamente à direita.
Enquanto nenhum filtro for aplicado, a área central da tela exibe a mensagem:
- Título: Nenhum registro
- Subtítulo: Preencha os campos do filtro para exibir as informações aqui.
- Botão central: Filtrar — atalho que dá foco na seção de filtros.
No canto superior direito da tela existem dois ícones:
- Ícone de funil: abre ou recolhe a seção lateral de filtros.
- Ícone de três pontos verticais: abre o menu de exportações, com as opções Download PDF e Download XLSX.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Seção 'Filtros'
A seção lateral de filtros apresenta os campos na seguinte ordem:
- Tipo de relatório (obrigatório)
- Tipo de pesagem (obrigatório)
- Safra (obrigatório)
- Fazenda (obrigatório)
- Cultura (obrigatório)
- Planejamento de safra
- Área/Talhão
- Cultivar
- Item
- Transportadora
- Placa
- Data inicial (obrigatório)
- Data final (obrigatório)
Os campos obrigatórios são identificados com asterisco vermelho ao lado do rótulo. Quando vazios, exibem o texto Obrigatório em vermelho abaixo do campo.
Ao clicar em Filtrar com campos obrigatórios não preenchidos, o sistema exibe uma janela vermelha Campos obrigatórios listando os campos pendentes com ícone de alerta.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.1.1 Campos do filtro
- Tipo de relatório (Obrigatório): Define a forma de agrupamento do relatório, alterando automaticamente a hierarquia, os cabeçalhos, os rodapés e os cálculos. Seleção única entre:
- Fazenda: voltado à análise de produtividade agrícola. Selecionado por padrão.
- Transportadora: voltado ao acerto financeiro de frete.
- Tipo de pesagem (Obrigatório): Define a estrutura das colunas da Tabela de Desconto que serão exibidas. Permite selecionar apenas um tipo por vez, garantindo consistência das colunas de desconto e evitando mistura de parâmetros (ex.: não é possível listar pesagens de soja e milho no mesmo relatório). São listados apenas os tipos cadastrados como Entrada.
- Safra (Obrigatório): Safra de referência para a consulta. Seleção única.
- Fazenda (Obrigatório): Fazenda que compõe o contexto da consulta.
- Cultura (Obrigatório): Cultura plantada vinculada à consulta (ex.: Soja, Milho).
- Planejamento de safra: Lista apenas os planejamentos compatíveis com a combinação de Tipo de pesagem + Safra + Fazenda + Cultura. Quando não há planejamento compatível, o campo permanece vazio. O relatório pode ser emitido normalmente sem este filtro selecionado.
- Área/Talhão: O comportamento varia conforme a presença do Planejamento de Safra.
- Com Planejamento informado: lista apenas as áreas/talhões pertencentes ao planejamento. Quando nenhuma for selecionada, o relatório considera todas as áreas do planejamento.
- Sem Planejamento informado: lista as áreas/talhões cadastrados na fazenda. Quando nenhuma for selecionada, o relatório considera todas as áreas válidas dentro do contexto filtrado.
- Cultivar: O comportamento varia conforme a presença do Planejamento de Safra.
- Com Planejamento informado: lista apenas os cultivares presentes no planejamento.
- Sem Planejamento informado: lista os cultivares da Cultura selecionada.
- Quando uma mesma área estiver dividida entre mais de um cultivar, o sistema respeita essa divisão conforme cadastrada no planejamento.
- Item: Lista apenas itens compatíveis com o contexto da consulta, principalmente Tipo de pesagem e Cultura.
- Transportadora: Filtra as pesagens da transportadora informada.
- Placa: Filtra as pesagens do veículo informado.
- Data inicial (Obrigatório): Limite inicial do período das pesagens.
- Data final (Obrigatório): Limite final do período das pesagens. Quando informada uma data anterior à Data inicial, o sistema exibe a mensagem Data inválida em vermelho abaixo do campo, e a janela Campos obrigatórios sinaliza Data final como pendente.
2.1.2 Comportamento dinâmico dos filtros
Sempre que o usuário alterar um filtro de nível superior (Tipo de pesagem, Safra, Fazenda ou Cultura), os filtros dependentes (Planejamento de safra, Área/Talhão e Cultivar) são recarregados automaticamente, e valores incompatíveis com o novo contexto são limpos.
2.1.3 Botões da seção de filtros
No rodapé da seção lateral há dois botões:
- Limpar: Zera todos os campos do filtro.
- Filtrar: Executa a consulta com os filtros aplicados. Após a execução, a seção lateral é recolhida automaticamente.
2.2 Resultado da consulta
Após o preenchimento dos campos obrigatórios e demais filtros desejados, o usuário aciona o botão Filtrar. O resultado é exibido em formato de tabela agrupada, com:
- Cabeçalhos das colunas fixos;
- Barras de rolagem horizontal e vertical, quando necessário;
- Agrupamentos e totalizadores conforme o Tipo de relatório selecionado.
Cada linha do relatório representa uma pesagem (romaneio) do tipo Entrada, respeitando os filtros informados.
2.2.1 Colunas exibidas
A ordem das colunas, da esquerda para a direita, é:
Coluna
Conteúdo
Romaneio
Número do romaneio
Data
Data da pesagem
Hora
Horário da pesagem (formato hh:mm:ss)
Placa
Placa do veículo
Cultura
Cultura vinculada ao Planejamento de Safra ou aos Dados Agrícolas
Item
Item informado na seção Dados do Item
Motorista
Motorista vinculado à seção Dados do Motorista/Transporte
Frete
Valor do frete (formato R$)
Peso total
Peso total da pesagem
Tara
Peso da tara
Peso bruto
Resultado do cálculo Peso Total − Tara
Total descontos
Soma de todos os descontos aplicados na pesagem. O detalhamento por parâmetro de desconto está disponível nas exportações (ver seção 2.2.3)
Peso líquido
Resultado do cálculo Peso bruto − Total descontos
2.2.2 Unidade de medida da área
A sigla da unidade de medida é definida dinamicamente conforme o campo Medida da área trabalhada do cadastro da Fazenda identificada no filtro (ou da fazenda vinculada ao Planejamento de Safra):
- Hectares → sigla exibida: (ha)
- Alqueires → sigla exibida: (alq)
A sigla aparece colada ao rótulo. Exemplos: Área(alq): 185,54 e Média de produção/alq: 4,76. A substituição é apenas de rótulo, sem converter o valor numérico, e ocorre em todos os cabeçalhos de grupo (Fazenda, Área/Talhão, Cultivar), nos indicadores de Média de produção e nas exportações.
Comportamentos de exceção:
- Quando o campo Tipo de medida padrão estiver em branco no cadastro da fazenda, o sistema utiliza (ha) como padrão.
- Quando não houver fazenda identificada no filtro ou via Planejamento de Safra, o sistema utiliza (ha) como padrão.
2.2.3 Colunas dinâmicas de desconto
As colunas de desconto exibidas no relatório não são fixas — elas são geradas dinamicamente conforme a Tabela de Desconto vinculada ao Tipo de Pesagem selecionado no filtro. Cada Tipo de Pesagem está associado a um Produto e a uma Tabela de Desconto específica, e cada tabela pode possuir parâmetros de desconto diferentes.
Esse comportamento garante que o relatório respeite os parâmetros reais aplicados na pesagem de cada produto, evitando que descontos incompatíveis sejam misturados em um mesmo resultado. Por isso o campo Tipo de pesagem permite apenas uma seleção por vez.
Exemplos de parâmetros por cultura:
- Soja: Impureza, Umidade, Esverdeado, Quebrado;
- Milho: parâmetros específicos da cultura conforme a tabela cadastrada;
- Algodão: normalmente apenas Lona.
Quando um desconto existe na Tabela de Desconto mas não foi aplicado em determinada pesagem, o valor correspondente é considerado como zero para fins de soma nos totalizadores.
Comportamento na exibição em tela:
No relatório exibido em tela, os descontos aparecem de forma agregada na coluna Total descontos (descrita na seção 2.2.1), que apresenta a soma de todos os descontos aplicados em cada pesagem.
Comportamento nas exportações:
Nas exportações para Excel e PDF, as colunas dinâmicas de desconto são apresentadas de forma detalhada por parâmetro:
- Excel (.xlsx): apresenta o conjunto completo de colunas por parâmetro de desconto, conforme a Tabela de Desconto;
- PDF: apresenta apenas Nome do Desconto e Peso descontado por parâmetro, sem a coluna de percentual, em função do espaço reduzido do formato paisagem.
Os totalizadores de rodapé (Cultivar, Área/Talhão, Fazenda, Placa e Transportadora) apresentam a soma de peso descontado por parâmetro, além do total geral de descontos.
3.0 Agrupamento por Fazenda
Quando o Tipo de relatório selecionado é Fazenda, o relatório é organizado para análise de produtividade agrícola.
3.1 Hierarquia do relatório
```
Fazenda
 └── Área / Talhão
      └── Cultivar
           └── Pesagens

```
[conteúdo visual omitido — ver página/tarefa original]
3.2 Cabeçalho do grupo Fazenda
Exibe em destaque:
- Nome da Fazenda, em letra maiúscula.
- Área(ha) ou Área(alq): área total considerada no recorte do relatório.
- Média de produção/ha ou /alq: média de produção da fazenda.
A área total da fazenda é calculada como a soma das áreas/talhões efetivamente listados no resultado do relatório, e não por uma área fixa da fazenda ou do planejamento. A área total é recalculada sempre que os filtros mudam. Só representa o total completo da fazenda quando o relatório lista todas as áreas cultivadas daquele contexto.
A média de produção da Fazenda é calculada pela fórmula:
```
Média Fazenda = (Σ Peso Líquido das Pesagens da Fazenda ÷ Área total dinâmica) ÷ Embalagem de Comercialização da Safra

```
O peso da embalagem de comercialização é definido na safra informada no filtro (exemplo: 60 kg para soja).
3.3 Cabeçalho do grupo Área/Talhão
Exibe em destaque:
- Nome do Talhão, em letra maiúscula. Exemplo: TALHÃO 1.
- Área(ha) ou Área(alq): área do talhão.
- Média de produção/ha ou /alq.
A média da Área/Talhão é calculada pela fórmula:
```
Média Talhão = (Σ Peso Líquido das Pesagens do Talhão ÷ Área do Talhão) ÷ Embalagem de Comercialização da Safra

```
3.4 Cabeçalho do grupo Cultivar
Exibe em destaque:
- Cultivar: NOME_DO_CULTIVAR. Exemplo: Cultivar: SOJA 2 CULTIVAR.
- Área(ha) ou Área(alq): área plantada do cultivar.
- Média de produção/ha ou /alq.
A média do Cultivar é calculada pela fórmula:
```
Média Cultivar = (Σ Peso Líquido das Pesagens do Cultivar ÷ Área do Cultivar) ÷ Embalagem de Comercialização da Safra

```
Quando houver filtro por Cultivar, os cálculos consideram apenas as áreas vinculadas ao cultivar selecionado.
3.5 Rodapés dos grupos
3.5.1 Rodapé do Cultivar
Exibido como uma linha do relatório logo após as pesagens do cultivar, com o rótulo Totalizadores cultivar e os valores nas mesmas colunas da tabela: Frete, Peso total, Tara, Peso bruto, Total descontos e Peso líquido.
3.5.2 Rodapé da Área/Talhão
Apresentado em bloco separado abaixo de todos os cultivares do talhão, com o título TOTALIZADORES DA ÁREA TALHÃO e os campos em linha:
- Frete;
- Peso total;
- Peso tara;
- Peso bruto;
- Descontos;
- Peso líquido.
3.5.3 Rodapé da Fazenda
Apresentado em bloco separado ao final do relatório, com o título TOTALIZADORES DA FAZENDA e os mesmos seis campos do rodapé da Área/Talhão.
Descontos não aplicados em uma pesagem são considerados como zero nos totalizadores.
---
4.0 Agrupamento por Transportadora
Quando o Tipo de relatório selecionado é Transportadora, o relatório é organizado para o acerto financeiro de frete.
[conteúdo visual omitido — ver página/tarefa original]
4.1 Hierarquia do relatório
```
Transportadora
 └── Placa
      └── Pesagens

```
4.2 Cabeçalho do grupo Transportadora
Exibe o Nome da Transportadora em destaque, em letra maiúscula. Exemplo: Astolfo Martins.
4.3 Cabeçalho do grupo Placa
Exibe o rótulo Veículo placa: seguido da placa do veículo. Exemplo: Veículo placa: ABC1234.
4.4 Rodapés dos grupos
4.4.1 Rodapé da Placa
Exibido como uma linha do relatório após as pesagens da placa, com o rótulo Totalizadores placa e os valores nas mesmas colunas da tabela: Frete, Peso total, Tara, Peso bruto, Total descontos e Peso líquido.
4.4.2 Rodapé da Transportadora
Apresentado em bloco separado ao final de cada transportadora, com o título TOTALIZADORES DA TRANSPORTADORA e os campos em linha:
- Frete;
- Peso total;
- Peso tara;
- Peso bruto;
- Descontos;
- Peso líquido.
---
5.0 Exportação do Relatório
A exportação é acessada pelo ícone de três pontos verticais no canto superior direito da tela, que abre um menu com duas opções:
- Download PDF;
- Download XLSX.
O arquivo gerado reflete a estrutura, os agrupamentos e os totalizadores definidos pelo Tipo de relatório selecionado. A sigla da unidade de medida (ha/alq) é refletida nas exportações conforme a configuração da fazenda.
[conteúdo visual omitido — ver página/tarefa original]
5.1 Exportação para Excel (.xlsx)
O arquivo gerado contém:
- As mesmas colunas do relatório exibido em tela;
- Os dados organizados conforme os agrupamentos aplicados;
- Os valores de totais e subtotais correspondentes a cada nível de agrupamento;
- Permite filtragem, ordenação e edição manual sem quebra de estrutura.
5.2 Exportação para PDF
Layout em paisagem, reduzido para caber no formato, contendo as seguintes colunas:
- Romaneio;
- Safra;
- Placa;
- Cultura;
- Motorista;
- Valor frete;
- Peso total;
- Tara;
- Peso bruto;
- Colunas de descontos dinâmicas (apenas Nome do Desconto e Peso descontado, sem percentual);
- Total descontos;
- Peso Líquido Final.
Os agrupamentos são mantidos no PDF. Os totalizadores por placa e por transportadora apresentam: Frete, Peso total, Tara, Peso bruto, Soma de descontos por parâmetro (apenas peso), Total de descontos e Peso líquido final.
---
6.0 Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
27/05/2026
Autor: Eduardo Krause
