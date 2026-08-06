---
confluence_page_id: 4987929247
confluence_versao: 2
titulo: "Integrações » Token para Integração"
status: ativa
sincronizado_em: 2026-08-05T13:27:27
---

# Integrações » Token para Integração

Objetivo
O objetivo da rotina é estabelecer um mecanismo seguro, padronizado e centralizado para a geração, distribuição e revogação de tokens de autenticação, com o intuito de viabilizar integrações com empresas parceiras que utilizam sistemas conectados. Esta rotina tem como finalidade garantir o controle de acesso aos dados da empresa por meio de tokens exclusivos, promovendo a segurança da informação, a rastreabilidade das integrações e a flexibilidade na gestão de credenciais utilizadas por parceiros tecnológicos.
Acesso
Configurações » Integrações » Token para Integração
Índice
1.0 Pré-requisitos
Não possui. 
2.0 Seção “Token de autenticação”
Nesta seção, é possível gerar e gerenciar tokens de autenticação utilizados em integrações com empresas parceiras que operam com sistemas integrados, como Corteva, Zoetis, entre outras. O objetivo do token é garantir uma comunicação segura entre a plataforma e os sistemas externos, permitindo o intercâmbio de dados de forma padronizada e controlada.
- Token único por empresa logada: Ao gerar um token, ele será válido para todas as empresas vinculadas à empresa atualmente logada no sistema, facilitando a gestão centralizada de integrações.
- Finalidade: O token é utilizado para autenticar requisições de integração via API, garantindo que apenas sistemas autorizados acessem os dados da empresa.
- Segurança: O token deve ser tratado como uma credencial sensível. Recomenda-se que ele seja armazenado de forma segura e nunca compartilhado por canais inseguros.
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar no botão “Novo token”, o sistema irá:
- Gerar um novo token único, pronto para ser utilizado nas integrações.
Esse novo token deverá ser compartilhado com as empresas parceiras responsáveis pelas integrações, que deverão atualizá-lo nos seus sistemas para estabelecer o acesso.
[conteúdo visual omitido — ver página/tarefa original]
A revogação de um token pode ser realizada manualmente a qualquer momento. Essa ação é recomendada nos seguintes casos:
- Troca de parceiro de integração;
- Suspeita de uso indevido do token;
- Encerramento de contrato com empresa parceira;
- Rotina de segurança periódica.
[conteúdo visual omitido — ver página/tarefa original]
Importante: Após a revogação, todas as integrações que utilizavam o token perderão o acesso imediato aos dados. Para restabelecer a conexão, será necessário gerar e fornecer um novo token aos parceiros.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
25/04/2023
Autor: Krupczak
2501
21/05/2025
Autor: Igor José
2506
18/06/2025
Autora: Marina Cristina Pissáia
 
