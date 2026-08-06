---
confluence_page_id: 4987929474
confluence_versao: 2
titulo: "Integrações » PTAX Banco Central"
status: ativa
sincronizado_em: 2026-08-05T13:27:28
---

# Integrações » PTAX Banco Central

Objetivo
Automatizar a captura e o cadastro diário da cotação PTAX do Dólar diretamente da API pública do Banco Central, de forma que o sistema registre automaticamente a moeda diária (data + valor) para uso em transações e cálculos que dependam de cotação. Isso reduz esforço manual, evita erros de digitação e garante consistência nas operações financeiras.
Acesso
Configurações » Integrações » PTAX Banco Central 
Índice
1.0 Pré-requisitos
Para acessar a tela em questão, é necessário possuir cadastro na seguinte rotina:
- Configurações » Integrações » PTAX Banco Central: 
- Existência do cadastro de Moedas no sistema (campo onde o Dólar possui código — por padrão código = 1).
- Ambiente de execução para agendadores (scheduler) capaz de executar tarefas nos horários definidos (13:15 e 13:30 — Horário de Brasília).
- Acesso de saída para a URL da API do Banco Central.
- Mecanismo de logs para registrar execuções e erros da integração.
2.0 Seção “Integração PTAX Dólar”
A página de configuração da integração PTAX deve permitir que o usuário defina os parâmetros necessários para o cadastro automático da cotação diária:
Campos (todas as alterações devem ser persistidas ao salvar a configuração):
- “Moeda”: Campo responsável por definir a moeda da página que no caso em questão é o dólar, onde seria possível trocar a moeda exibida se não integrada e ativada na base usada.
- “Ativar integração Banco Central”: Campo utilizado para indicar se a integração esta ativa na base ou não.
[conteúdo visual omitido — ver página/tarefa original]
Posicionamento: submenu PTAX Banco Central em Configurações » Integrações, posicionado abaixo do item “Inteligência Artificial”.
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2509
31/10/2025
Autor: Cauan Roza Kozerski
