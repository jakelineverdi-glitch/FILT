---
confluence_page_id: 4987928583
confluence_versao: 2
titulo: "Estoque » Inventário"
status: ativa
sincronizado_em: 2026-08-05T13:27:24
---

# Estoque » Inventário

Objetivo
A rotina de Configuração de Inventário tem como finalidade definir os parâmetros obrigatórios para que os ajustes de estoque realizados através da contagem de inventário sejam corretamente lançados, tanto nos controles de estoque quanto nos registros contábeis. Essa configuração assegura que os movimentos de entrada e saída decorrentes das diferenças encontradas no inventário sejam classificados com as naturezas de operação e contas contábeis corretas, além de registrar o motivo da contagem, conforme exigências fiscais e de auditoria.
Acesso
Configurações »  Estoque » Inventário 
Índice
1.0 Pré-requisitos
Para utilizar essa rotina é necessário:
- Acesso à rotina;
- Estar com as naturezas de operação de ajuste de estoque previamente cadastradas e classificadas corretamente;
- Ter o plano de contas contábil ativo e vinculado ao estabelecimento.
2.0 Campos da Configuração de Inventário
2.1 Seção: Configuração Inventário
- Ajuste de Entrada:
 Natureza de operação que será utilizada automaticamente quando forem registrados itens a mais durante a contagem física (ex: quando o estoque físico for superior ao registrado no sistema).
 
- Ajuste de Saída:
 Natureza de operação utilizada quando forem identificados itens a menos no estoque físico em relação ao estoque disponível. 
Essas naturezas determinam como os documentos de ajuste serão gerados e também impactam diretamente nos relatórios fiscais e de movimentação.
[conteúdo visual omitido — ver página/tarefa original]
2.2 Seção: Configuração Contábil
- Conta Contábil para Inventário:
 Conta contábil que será utilizada nos lançamentos gerados a partir dos ajustes de inventário. 
- Motivo Inventário:
 Campo obrigatório que define a justificativa da realização do inventário. Este campo pode ser utilizado para indicar o contexto da contagem:
- No final do período
- Na mudança de forma de tributação da mercadoria (ICMS)
- Na solicitação da baixa cadastral, paralização temporária e outras situações
- Na alteração de regime de pagamento - condição do contribuinte
- Por determinação dos fiscos
- Para controle das mercadorias sujeitas ao regime de substituição tributária - restituição/ressarcimento/complementação
Este campo é utilizado para informar o formato da contagem de inventário no SPED Fiscal.
[conteúdo visual omitido — ver página/tarefa original]
Após preencher todos os campos obrigatórios, clique no botão “Salvar”, localizado no canto superior direito da tela, para que as configurações sejam aplicadas.
[conteúdo visual omitido — ver página/tarefa original]
As configurações salvas serão automaticamente consideradas em todas as contagens de inventário realizadas posteriormente, até que sejam modificadas.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
26/04/2023
Autor: Krupczak
