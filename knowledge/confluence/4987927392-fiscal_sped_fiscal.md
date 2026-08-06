---
confluence_page_id: 4987927392
confluence_versao: 2
titulo: "Fiscal » SPED Fiscal"
status: ativa
sincronizado_em: 2026-08-05T13:27:20
---

# Fiscal » SPED Fiscal

Objetivo
A rotina de “Configurações Sped Fiscal” tem como objetivo parametrizar informações como o perfil do arquivo,  o indicador de atividade e  os registros adicionais que serão gerados no arquivo. Também é possível cadastrar as inscrições estaduais auxiliares para os estados onde a empresa opera.
Acesso
Configurações» Fiscal » Sped Fiscal
Índice
1.0 Pré-requisitos
 Não existem pré-requisitos específicos para utilizar a rotina.
2.0 Seção ‘Sped Fiscal’
Nesta seção serão definidas algumas informações básicas para a geração do arquivo, através dos seguintes campos:
- Perfil do Arquivo SPED: selecione uma das opções 0 - Perfil A; 1 - Perfil B e 2 - Perfil C. A escolha deve seguir o perfil definido pela Receita Estadual do estado onde a empresa está localizada.  
- Indicador de Atividade: selecione entre as opções 0 - Industrial, 1 - Equiparado a Industrial e 2 - Outros de acordo com a atividade econômica da empresa.
2.1 Seção ‘Inscrição Estadual e Outras UF´s’
Nesta seção, é possível incluir as inscrições estaduais auxiliares da empresa em outros estados. Para isso, clique no botão “Adicionar”, que será apresentada uma tela com os campos:
- ‘UF’: selecione o estado correspondente a inscrição.
- ‘Inscrição Estadual Substituto’: insira o número da inscrição.
Ao concluir, clique em “Adicionar” para inserir e salvar o registro. Você pode cadastrar quantos registros forem precisos.
Quando necessário, é possível realizar as seguintes ações:
- Para excluir de forma permanente o registro clique no botão “Remover”.
- Para alterar o registro clique no botão “Editar”, onde serão exibidas as opções de “Inativar” para que o cadastro apenas seja inativado, sem uso. E a opção “Adicionar” onde salvará as alterações realizadas nos campos.
2.2 Seção ‘Registros Opcionais’
Nesta seção, é possível selecionar quais registros adicionais devem ser gerados no arquivo, em conformidade com a legislação do estado onde a empresa está localizada. Os campos disponíveis para configuração são:
- Registro 0221 - Correlação entre códigos de itens comercializados: este registro é necessário para informar a correlação entre os códigos de itens relacionados a uma mesma mercadoria.
- Registro 1100 - A empresa gerou movimentação de Exportação: registro deve ser informado quando houver conclusão de exportação no período.
- Registro 1200 - Gerar informações ref. crédito de ICMS: este registro deve ser gerado quando existirem informações sobre créditos de ICMS a serem controlados.
- Registro 1250 - Operação com Restituição / Ressarcimento e Complementação de ICMS: registro deve ser gerado quando a empresa possui informações consolidadas de saldos de restituição, ressarcimento e complementação do ICMS.
- Registro 1300 - Operação com Combustível: registro é gerado quando a empresa  realiza a comercialização de combustíveis com movimentação e/ou estoque no período.
- Registro 1400 - Informação sobre Valores Agregados: registro destinado a fornecer informações para o cálculo do valor adicionado por município.
- Registro 1500 - Operação com Distribuição de Energia: deve ser gerado quando a empresa é distribuidora de energia elétrica e realiza o fornecimento de energia elétrica para consumidores de outra UF.
- Registro 1601 - Operação Pagamento Eletrônico: neste registro devem ser informadas as vendas ou prestações de serviços cujos recebimentos foram realizados por meio de instrumentos eletrônicos, onde haja um terceiro intermediando a transferência de valores como instituições financeiras ou intermediários de pagamentos. Quando este campo for marcado, o sistema verificará se existe uma instituição financeira vinculada à conta bancária na rotina “Cadastros » Financeiro » Conta Bancária/Caixa”. Senão, a seguinte mensagem de alerta será exibida:
[conteúdo visual omitido — ver página/tarefa original]
- Registro 1700 - Operação com Documentos Fiscais Autorizados Sefaz: registro deve ser informado quando houver a emissão de documentos fiscais em papel no período, em unidade da federação que exija o controle de utilização de documentos fiscais.
- Registro 1800 - Operação com Serviço de Transporte Aéreo: registro destinado a empresas que prestam serviços de transporte aéreo de cargas e de passageiros.
- Registro 1960 - Operação com GIAF1: registro deve ser gerado quando o estabelecimento informante for domiciliado no estado de Pernambuco.
- Registro 1970 - Operação com GIAF3: registro deve ser gerado quando o estabelecimento informante for domiciliado no estado de Pernambuco.
- Registro 1980 - Operação com GIAF4: registro deve ser gerado quando o estabelecimento informante for domiciliado no estado de Pernambuco.
[conteúdo visual omitido — ver página/tarefa original]
Versão do sistema documentado
Versão
Data
Autor/Revisor
2501
23/12/2024
Autor: Karina dos Santos
2510
31/10/2025
Revisor: Raquel Trombeta
