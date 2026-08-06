---
confluence_page_id: 4987927566
confluence_versao: 2
titulo: "Fiscal » Configurador CIAP"
status: ativa
sincronizado_em: 2026-08-05T13:27:21
---

# Fiscal » Configurador CIAP

Objetivo
O CIAP é uma obrigação acessória prevista na legislação do ICMS e tem como objetivo controlar os créditos de ICMS relativos a bens do ativo imobilizado (como máquinas, equipamentos, veículos, móveis, etc.) adquiridos pela empresa. Quando a empresa compra um bem para o ativo imobilizado, não pode aproveitar todo o crédito de ICMS de uma só vez. Esse crédito deve ser apropriado de forma parcelada em 48 meses (4 anos). O CIAP é justamente o registro que permite acompanhar essa apropriação mensal do crédito, garantindo que ela seja feita corretamente.
O Configurador permite ajustar a fórmula e inserir as operações fiscais para calcular corretamente o CIAP dos bens, sendo que só é possível aproveitar a parcela do CIAP conforme as receitas tributadas.
Acesso
Configurações » Fiscal » Configurador CIAP
Índice
1.0 Pré-requisitos
Não possui.
2.0 Seção 'Operações'
O coeficiente serve para proporcionalizar o crédito mensal do ICMS, garantindo que ele seja apropriado somente na proporção das operações tributadas que a empresa realiza.
- Ele evita que a empresa se credite integralmente se parte das vendas for isenta, não tributada ou com alíquota zero.
- É obrigatório nas regras da Cláusula Segunda do Ajuste SINIEF 08/97.
Acesse o menu principal e selecione a opção “Configurações”.
Atualmente, o sistema possui uma configuração pré-definida que permite a realização automática do cálculo. No entanto, essa configuração pode ser ajustada conforme a necessidade.
Ao acessar a seção operações, quando expandido, é possível verificar e editar as operações que estão sendo incluídas no cálculo através do CFOP que foi escriturado na nota fiscal.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção 'Cálculo para Coeficiente do CIAP'
O coeficiente é calculado mensalmente, com base nas saídas da empresa no mês anterior (ou mesmo mês, conforme prática adotada pelo sistema), pela fórmula:
[conteúdo visual omitido — ver página/tarefa original]
3.1 Passo a passo:
- Identificar o período de cálculo (normalmente mês de apuração).
- Somar as saídas com débito de ICMS:
- CFOPs tributados integralmente (dentro ou fora do estado).
- Somar o total de saídas:
- Inclui tributadas, isentas, não tributadas, exportações, etc.
- Dividir os valores:
- Ex.: (R$ 300.000,00 de saídas tributadas) ÷ (R$ 500.000,00 total de saídas) = 0,6.
- Aplicar o coeficiente no crédito mensal do bem:
- Se o crédito mensal calculado for R$ 1.000,00 → 1.000 × 0,6 = R$ 600,00 apropriável no mês.
3.2 Exemplo prático aplicado no FILT
- Bem imobilizado: Trator agrícola – crédito total de ICMS = R$ 12.000,00.
- Prazo de apropriação: 48 meses.
- Crédito mensal sem proporcionalização: R$ 250,00.
- Coeficiente de vendas do mês: 0,75 (75% das saídas foram tributadas).
- Apropriação permitida:
250,00×0,75=R$187,50250,00 \times 0,75 = R\$ 187,50250,00×0,75=R$187,50
No FILT, esse cálculo pode ser automatizado a partir do módulo fiscal, puxando as saídas dos lançamentos de NF. Com esse intuito, o sistema apresenta uma fórmula já cadastrada que agiliza a rotina, no entanto, é possível ajustar conforme necessidade movendo as variáveis.
- Simular Fórmula: uma vez que as variáveis estão definidas, é possível simular o cálculo da fórmula para ter certeza que o cálculo do coeficiente será feito propriamente. Utilizando o exemplo anterior:
[conteúdo visual omitido — ver página/tarefa original]
- Simular Fórmula: Ao clicar nesse botão o sistema irá informar se a fórmula aplicada está correta ou não (caso falte um parênteses ou sinal de operação). 
[conteúdo visual omitido — ver página/tarefa original]
4.0 Pontos de atenção no agro
- Exportações: não geram débito de ICMS, mas são operações que podem impactar o cálculo do coeficiente (dependendo da UF, podem ser consideradas ou não na base).
- Saídas isentas por benefício estadual (ex.: insumos agrícolas, diferimento): reduzem o coeficiente e, portanto, o crédito mensal.
- Operações com produtores rurais: se não houver destaque de ICMS na venda, elas também reduzem o coeficiente.
5.0 Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
14/04/2023
Autor: Ana Lucia
2508
15/08/2025
Revisor: Raquel Trombeta
 
