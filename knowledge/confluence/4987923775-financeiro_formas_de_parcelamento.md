---
confluence_page_id: 4987923775
confluence_versao: 2
titulo: "Financeiro » Formas de Parcelamento"
status: ativa
sincronizado_em: 2026-08-05T13:27:09
---

# Financeiro » Formas de Parcelamento

Objetivo
A rotina de Forma de Parcelamento tem como objetivo permitir o cadastro e gerenciamento das regras de parcelamento utilizadas nos processos de contas a pagar e a receber. Por meio dessa funcionalidade, é possível definir condições específicas de pagamento — como número de parcelas, carência, periodicidade, datas fixas, entre outras — garantindo maior controle sobre o fluxo financeiro da empresa, previsibilidade de receitas e obrigações, e automação na geração de parcelas durante lançamentos financeiros.
Acesso
Cadastros » Financeiro » Forma de Parcelamento
Índice
1.0 Pré-requisitos
- Acesso a rotina;
- Ter os parâmetros financeiros da empresa previamente configurados;
- Compreender o uso da forma de parcelamento em rotinas de compras, vendas e contratos.
2.0 Cadastro de forma de parcelamento
Para cadastrar uma nova forma de parcelamento, acesse a rotina e clique no botão “Novo” localizado no canto superior direito.
Preencha os seguintes campos básicos:
- Tipo de Parcelamento: selecione o tipo desejado (Normal, Fixo, Semanal, Data de Pagamento ou Data Fixa);
- Descrição: informe uma descrição clara e objetiva sobre a finalidade da forma de parcelamento;
- À Vista: marque esta opção caso se trate de uma forma à vista (campo disponível apenas para o tipo Normal);
- Utilizada para Compras: marque este campo se essa forma de parcelamento também poderá ser utilizada em pedidos de compra.
O restante dos campos varia de acordo com o tipo selecionado.
[conteúdo visual omitido — ver página/tarefa original]
2.1 Parcelamento Normal:
Utilizado para parcelas com intervalos regulares a partir de uma carência inicial.
Após preencher os dados iniciais, clique em “Gerar”. Será exibido o modal Gerar Parcelamento Normal, onde será necessário informar:
- Número de Parcelas: quantidade total de parcelas;
- Carência da Primeira Parcela: número de dias até o vencimento da primeira parcela;
- Dias entre Parcelas: intervalo fixo de dias entre as parcelas subsequentes.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
2.2 Parcelamento Fixo:
Utilizado para vencimentos que ocorrem em dias fixos do mês.
Campos específicos:
- Dias Fixos: selecione os dias do mês em que as parcelas deverão vencer (ex: dia 5, 10, 25 etc.);
- Vencimento em Data Inválida: define o comportamento para casos em que o dia selecionado não existe no mês. Opções:
 - 1º Dia do Mês Seguinte
 - Último Dia do Mês de Vencimento
- Iniciar no Mês Seguinte: habilite para que o vencimento da primeira parcela seja deslocado para o mês seguinte à emissão.
[conteúdo visual omitido — ver página/tarefa original]
2.3 Parcelamento Semanal:
Utilizado para pagamentos com vencimentos em determinados dias da semana.
Campos específicos:
- Dia da Semana: selecione o dia da semana desejado (ex: segunda-feira);
- Ordem no Mês: defina a recorrência no mês (ex: primeira segunda-feira, segunda terça-feira etc.);
- Iniciar no Mês Seguinte: determina se a primeira parcela deve ser lançada apenas a partir do mês seguinte.
[conteúdo visual omitido — ver página/tarefa original]
2.4 Parcelamento por Data de Pagamento:
Esse tipo de parcelamento é exclusivo para pedidos de venda, e vincula as parcelas à data de pagamento definida pelo cliente no momento da venda.
Utilizado principalmente em negociações personalizadas, onde as datas de vencimento são informadas manualmente.
[conteúdo visual omitido — ver página/tarefa original]
2.5 Parcelamento por Data Fixa:
Utilizado quando todas as parcelas devem vencer em uma data exata definida previamente.
Campo específico:
- Data Fixa: informe o dia e mês exato em que cada parcela deverá vencer. Ideal para situações com vencimento programado anual ou em datas específicas.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
11/04/2023
Autor: Ana Lucia
2507
08/07/2025
Revisor: Maria Carolina
