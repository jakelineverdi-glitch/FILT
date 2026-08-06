---
confluence_page_id: 4987933655
confluence_versao: 2
titulo: "Receituário Agronômico » CREA (SP)"
status: ativa
sincronizado_em: 2026-08-05T13:27:38
---

# Receituário Agronômico » CREA (SP)

Objetivo
Esta rotina foi desenvolvida para possibilitar a geração do arquivo digital contendo os receituários agronômicos emitidos no sistema FILT, de acordo com o padrão exigido pelo Conselho Regional de Engenharia e Agronomia do Estado de São Paulo (CREA-SP).
O CREA-SP é o órgão responsável pela fiscalização do exercício profissional da engenharia, agronomia e áreas correlatas, além de ser o responsável pelo controle e registro dos receituários agronômicos emitidos no Estado de São Paulo.
A legislação vigente determina que os receituários que autorizam a comercialização e aplicação de agrotóxicos devem ser registrados junto ao CREA-SP, garantindo a rastreabilidade e a fiscalização do uso desses produtos.
Acesso
Processos » Receituário Agronômico » CREA (SP)
Índice
1.0 Pré-requisitos
Para gerar o arquivo CREA (SP) corretamente, é necessário que o usuário tenha acesso à rotina.
É necessário possui ao menos uma pessoa cadastrada como responsável técnico e uma responsabilidade técnica com controle de contratos cadastrada.
Para isso, na rotina Cadastros » Receituário Agronômico » Responsabilidade Técnica clique em ’Novo':
[conteúdo visual omitido — ver página/tarefa original]
Atenção ao preencher os campos ‘Receita inicial’ e 'Receita Final' 
Estes campos definem o intervalo de receitas que será considerado para consumo dos contratos adquiridos. É importante preencher com atenção, pois a quantidade de contratos adquiridos (por exemplo, 300) não corresponde necessariamente à mesma quantidade de receitas. Isso ocorre porque para cada consulente é consumido um contrato, ou seja, um único contrato pode consumir múltiplas receitas.
Preencha com as informações necessárias para o cadastro da responsabilidade técnica. No campo ‘Controle de Contratos' defina como ‘Sim’. 
Serão exibidos os seguintes campos:
- Quantidade de Contratos: Campo para informar a quantidade de contratos referente à responsabilidade técnica.
- Valor Unitário por Contrato: Campo para informar qual o valor de cada contrato.
- Avisar Faltando X Contratos: Campo destinado a informar a quantidade mínima de contratos restantes para que o sistema emita um aviso, alertando que a responsabilidade técnica está próxima de atingir o limite.
- Contratos Utilizados: Irá informar quantos contratos já foram utilizados na responsabilidade técnica.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Em seguida, clique no botão ‘Salvar’.
Quando algum contrato for utilizado, automaticamente será exibido na tela de responsabilidade técnica, possibilitando um maior controle.
[conteúdo visual omitido — ver página/tarefa original]
- Contratos: Número do contrato utilizado.
- Consulente: Nome do consulente para o qual o contrato foi utilizado.
- Endereço: Endereço do consulente.
- Id do receituário: Código de identificação do receituário no Filt.
- Número Receituário: Número do receituário emitido.
- Emissão: Data de emissão do receituário.
2.0 Seção Filtros
Para gerar o arquivo e realizar o envio ao CREA (SP) é necessário acessar a rotina Processos » Receituário Agronômico » CREA (SP), no momento do acesso será apresentado uma aba lateral de filtro que permitirá informar os dados que deseja para gerar o arquivo. No filtro são apresentados os seguintes campos:
- Empresa: Campo para filtrar um grupo empresarial cadastrado. 
- Estabelecimento: Campo para selecionar um estabelecimento que deseja filtrar as notas fiscais. Caso seja filtrada uma ‘Empresa’ serão apenas apresentados os estabelecimentos vinculados a essa.
- Data inicial: Campo para informar a data inicial que deseja buscar as notas fiscais emitidas.
- Data final: Campo para informar a data final que deseja buscar as notas fiscais emitidas.
- Responsável Técnico: Campo para informar o responsável técnico dos receituários.
- Registro de Responsabilidade Técnica: Campo para informar a responsabilidade técnica. Só será exibido quando o responsável técnico for informado.
[conteúdo visual omitido — ver página/tarefa original]
Após filtrar os dados obrigatórios, será apresentado em tela uma tabela contendo todos os receituários agronômicos emitidos separados por número da ART e contratos. 
- Contrato Número: Número do contrato.
- Consulente: Nome do consulente para o qual foi emitido o contrato.
- Endereço: Endereço do consulente.
- Receituários: Quantidade de receituários emitidos para um determinado consulente utilizando um determinado contrato.
[conteúdo visual omitido — ver página/tarefa original]
Quando expandido cada contrato, é exibido as seguintes informações:
- Id do receituário: Código do(s) receituário(s) emitido(s).
- Número receituário: Número do(s) receituário(s) emitido(s).
- Emissão: Data de emissão do(s) receituário(s).
- Nota Fiscal: Número das notas fiscais referentes aos receituários emitidos.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Gerar arquivo .txt
Após filtrar e realizar a conferência de todas as informações geradas, será possível realizar o download do arquivo .txt para envio ao CREA (SP). Para isso, é necessário acionar o botão ‘Download Arquivos’ localizado no canto superior direito da tela. Ao acionar esse botão, todas os contratos listados na tela irão compor o arquivo.
[conteúdo visual omitido — ver página/tarefa original]
O arquivo .txt contém os seguintes dados:
- Numero de Ordem: Sequência dos contratos emitidos.
- Contratante: Nome do consulente.
- Telefone: Telefone do consulente.
- CPF/CNPJ: CPF/CNPJ do consulente.
- Logradouro: Endereço do consulente.
- Número: Número do endereço do consulente.
- CEP: CEP do endereço do consulente.
- Valor do Contrato: Valor do contrato.
- Início: Data inicial, informada no filtro.
- Término: Data final, informada no filtro.
O nome do arquivo baixado será arquivoCreaSP-numerodaart.txt
[conteúdo visual omitido — ver página/tarefa original]
4.0 Obrigatoriedade do envio
As empresas que comercializam agrotóxicos para consulentes com endereço no estado de São Paulo e que possuam um Engenheiro Agrônomo como responsável técnico devem realizar o envios dos arquivos de receituário mensalmente. Mesmo que a empresa esteja fora do estado de SP, se o receituário for prescrito para aplicação em uma propriedade localizada em SP, o envio é obrigatório.
O envio é uma exigência legal do CREA (SP), que utiliza as informações para fiscalizar e acompanhar a aplicação de produtos agrotóxicos no estado. 
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2505
30/04/2025
Autor: Maria Carolina
