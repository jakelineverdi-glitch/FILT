---
confluence_page_id: 4987941057
confluence_versao: 2
titulo: "Condições de venda"
status: ativa
sincronizado_em: 2026-08-05T13:28:54
---

# Condições de venda

Objetivo
A tela Condições de Venda é utilizada para definir ou alterar as informações do cliente e do vendedor responsáveis por uma transação.
Pode ser acessada a qualquer momento durante o processo de venda no PDV, permitindo ajustes rápidos e precisos nos dados da operação.
Acesso
ERP » Processos » PDV » Abir PDV
Índice
1.0 Pré - requisitos
- Ter permissão para acessar a rotina Condições de Venda no Grupo de Usuários.
- PDV configurado e caixa habilitado.
- Cadastro de clientes e vendedores atualizado.
2.0 Condições de venda
Durante uma venda é possível atribuir condições para aquela venda, como informar o CPF/CNPJ, a pessoa que já está previamente cadastrada, ou o vendedor que também deve estar previamente cadastrado. 
- CPF/CNPJ
- Descrição: Campo para digitar o documento do cliente (CPF para pessoa física ou CNPJ para pessoa jurídica).
- Regra de preenchimento:
- Se informado, o sistema tentará localizar automaticamente o cadastro do cliente.
- Se não existir cadastro, o usuário deverá fazer o cadastro no sistema ERP no caminho ERP » Cadastros » Pessoas.
- Impacto: Permite personalizar a venda para um cliente específico, influenciando relatórios, histórico de compras e emissão fiscal com dados personalizados.
- Cliente
- Descrição: Lista suspensa para seleção do cliente.
- Impacto: Define para quem a venda será faturada e quais informações constarão no documento fiscal.
- Vendedor
- Descrição: Lista suspensa para seleção do vendedor responsável pela venda.
- Regra de preenchimento:
- Pode ser selecionado manualmente pelo usuário.
- Pode vir preenchido automaticamente caso esteja vinculado ao usuário logado.
- Impacto: Atribui a venda a um vendedor específico, sendo utilizado para comissionamento, métricas de desempenho e relatórios internos.
[conteúdo visual omitido — ver página/tarefa original]
-  Botões
- Confirmar (Enter) – Salva as alterações e aplica as condições à venda em andamento.
- Cancelar (Esc) – Fecha a tela sem salvar alterações.
3.0 Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
2508
14/08/2025
Lucas Keoma Pasquali
