---
confluence_page_id: 4987927846
confluence_versao: 2
titulo: "Cereais » Regra de Cobrança de Serviços"
status: ativa
sincronizado_em: 2026-08-05T13:27:22
---

# Cereais » Regra de Cobrança de Serviços

Objetivo
A rotina Regra de Cobrança de Serviços foi criada para permitir que cerealistas cadastrem e configurem regras para cobrança de serviços oferecidos aos produtores, como armazenamento, secagem e outras taxas associadas à manutenção de grãos em silos. O principal objetivo dessa rotina é oferecer flexibilidade na definição das condições e valores aplicáveis, otimizando o processo de emissão de notas fiscais e melhorando o controle financeiro da cerealista.
Benefícios da rotina:
- Configuração de cobranças em valor ou quantidade, com opções detalhadas de cálculo.
- Controle por safra, item cereal e vigência das regras.
- Cadastro flexível para intervalos de dias com valores ou percentuais específicos.
- Auditoria das ações realizadas na rotina.
- Prevenção contra duplicidade de regras, garantindo integridade nos registros.
---
Acesso
ERP » Configurações » Cereais » Regra de Cobrança de Serviços
---
Índice
---
1.0 Pré-requisitos
- Cadastro de itens:
- Cereais, tipo não serviço;
- Serviços, tipo serviço;
- Cadastro de naturezas de operação:
- De entrada para cobrar;
- De saída tipo NFe para cobrar em quantidade.
- De saída tipo NFCe para comprar em valor.
- Cadastro de safras;
- Cadastro de tipos de desconto;
---
2.0 Cadastro de Regras de Cobrança de Serviços
[conteúdo visual omitido — ver página/tarefa original]
2.1 Campos do Cadastro
Campo
Descrição
Obrigatório
Funcionalidade
ID
Identificador numérico autoincremento
Sim
Gravar o ID geral do cadastro.
Descrição
Nome da regra
Sim
Facilita o reconhecimento da regra.
Cobrança
Tipo de cobrança (quantidade ou valor)
Sim
Permite selecionar como o serviço será cobrado.
Item Serviço
Item referente ao serviço
Sim
Selecionar um item do tipo serviço para cobrança.
Cálculo
Base de cálculo (peso bruto/líquido)
Sim
Define como o valor/quantidade será calculado.
Cobrar Secagem
Cobrança com base na secagem
Não
Define se o serviço considera o valor de secagem.
Natureza de Cobrança
Natureza para emissão de notas
Sim
Natureza associada à cobrança, dependendo do tipo (valor ou quantidade).
Vigência
Período de validade da regra
Sim
Define a validade da regra; fora dela, a regra será automaticamente fechada.
2.2 Regras por Intervalos de Dias
Dentro de uma regra, é possível cadastrar intervalos de dias com valores ou percentuais diferenciados. Exemplos:
Dias Inicial
Dias Final
Valor (R$/Kg/dia)
Quantidade (%/Kg/dia)
0
15
-
0,1548
16
30
-
0,16
31
9999
-
0,205
2.3 Status da Regra
As regras podem ter os seguintes status:
- Aberta: Pode ser aplicada e visualizada.
- Fechada: Não pode ser aplicada; apenas para referência.
A opção de abrir ou fechar uma regra está disponível no menu de ações, garantindo controle total pelo usuário. Se uma regra não esitver mais vigente e estiver ativa, uma vez ao dia de madrugada, o sistema fechará automaticamente a regra.
2.4 Validação de Regras Duplicadas
O sistema impede o cadastro de regras duplicadas que coincidem em filial, item serviço, item cereal, safra ou vigência. Caso uma duplicidade seja detectada, uma mensagem será exibida:
"Já existe uma regra para este serviço, cereais, safra e/ou vigência! Código: [ID da Regra]"
2.5 Auditoria
A rotina registra todas as ações realizadas, como inclusão, abertura ou fechamento de regras. As informações ficam disponíveis em um modal acessado pelo menu de ações.
---
3.0 Versão do sistema documentado
Versão do sistema
Data
Autor/Revisor
2501
 
 
---
Informações adicionais
[conteúdo visual omitido — ver página/tarefa original]
