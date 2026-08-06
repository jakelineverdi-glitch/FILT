---
confluence_page_id: 5518196759
confluence_versao: 3
titulo: "Receituário Agronômico »  ADAPEC - TO"
status: ativa
sincronizado_em: 2026-08-05T13:27:39
---

# Receituário Agronômico »  ADAPEC - TO

Objetivo
A rotina ADAPEC (TO) permite que você gere relatórios de fiscalização de defensivos agrícolas conforme exigido pela legislação do estado do Tocantins. É uma ferramenta para registrar e controlar todos os defensivos que foram aplicados, permitindo atender às exigências legais de rastreamento.
Acesso
ERP » Processos » Receituário Agronômico » ADAPEC (TO)
Índice
1.0 Pré-requisitos
Para gerar o relatório ADAPEC (TO) corretamente, é necessário realizar alguns cadastros prévios, garantindo que o relatório seja gerado sem erros.
- Cadastros » Itens » Item: É necessário informar o código da embalagem na aba 'ADAPEC (TO)' ao cadastrar um item que esteja com a caixa de seleção 'Defensivo' marcada, isso irá garantir que o relatório seja gerado corretamente.
[conteúdo visual omitido — ver página/tarefa original]
- Cadastros » Pessoas » Pessoa: É opcional preencher o campo 'Fantasia' no complemento da pessoa, garantindo que esse nome seja enviado como o 'Nome da propriedade' no relatório. Caso não seja preenchido, será utilizado o nome da pessoa.
2.0 Filtrar dados referente aos receituários
Para gerar o relatório e realizar a consulta à ADAPEC (TO) é necessário acessar a rotina Processos » Receituário Agronômico » ADAPEC (TO). No momento do acesso será apresentado um filtro que permitirá informar os dados que deseja gerar o relatório.
[conteúdo visual omitido — ver página/tarefa original]
- Empresa: Campo para filtrar um grupo empresarial cadastrado. Campo não obrigatório.
- Estabelecimento: Campo para selecionar um estabelecimento que deseja filtrar os receituários. Caso seja filtrada uma 'Empresa' serão apenas apresentados os estabelecimentos vinculados a essa. Campo obrigatório.
- Data inicial: Campo para informar a data inicial que deseja buscar os receituários emitidos. Campo obrigatório.
- Data final: Campo para informar a data final que deseja buscar os receituários emitidos. Campo obrigatório.
- Cliente: Campo para filtrar uma ou mais pessoas (produtores/consulentes) de quem deseja visualizar os receituários. Campo não obrigatório.
- Resp. técnico: Campo para filtrar o responsável técnico que emitiu os receituários. Campo obrigatório.
Após filtrar os dados obrigatórios, será apresentado em tela uma tabela contendo todos os receituários que correspondem aos filtros aplicados.
Visualização dos dados filtrados
A tabela apresentará os dados organizados por Estabelecimento e dentro de cada estabelecimento, agrupados por Cliente. Será possível expandir cada cliente para visualizar os detalhes dos receituários.
2.1 Informações resumidas por cliente
- Nota fiscal: Série e número da nota fiscal vinculada aos receituários.
- Data emissão: Data de emissão da nota fiscal.
- Resp. técnico: Nome do responsável técnico responsável pelos receituários.
- A.R.T/T.R.T: Número da ART/TRT vinculada aos receituários.
2.2 Informações detalhadas ao expandir (por receituário)
- Receituário: Número do receituário emitido. Se houver múltiplos itens e culturas, cada combinação aparece em linha separada.
- Item: Código e descrição do defensivo vinculado ao receituário.
- Cultura: Nome da cultura/plantação onde o defensivo foi aplicado.
- Tipo embalagem: Tipo de embalagem conforme cadastro em Cadastros » Itens » Item » ADAPEC (TO) (ex: Plástica, Metálica, Vidro, Flexível).
- Vol. embalagem: Quantidade de embalagens convertida do item.
- Se a unidade for litro, quilo, grama, etc., traz a quantidade multiplicada pelo 'Multiplicador para conversão'.
- Se a unidade for pacote, galão, envelope, unidade, balde, traz o fator de conversão do cadastro de embalagem.
- Quantidade: Quantidade do item no receituário.
- Unid. item:
- Para unidades como litro, quilo, grama, etc., exibe a unidade de medida do item.
- Para unidades como pacote, galão, envelope, unidade, balde, exibe a unidade da embalagem.
- Fabricante: Nome do fabricante informado no lote do item.
- Responsável técnico: Nome do profissional responsável pela emissão do receituário.
- Nome da propriedade: Nome 'Fantasia' informado no cadastro. Se não estiver preenchido, será exibido o nome da pessoa.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Gerar relatório em PDF
Após filtrar e realizar a conferência de todas as informações geradas, será possível realizar o download do relatório em formato PDF para consulta ou apresentação à ADAPEC. Para isso, é necessário clicar no botão 'Download' localizado no menu de três pontos (canto superior direito da tela).
Ao acionar esse botão, um arquivo PDF será gerado com o nome 'Relatório Fiscalização Defensivos ADAPEC.pdf' contendo todas as informações dos receituários filtrados.
[conteúdo visual omitido — ver página/tarefa original]
3.1 Conteúdo do Relatório PDF
Cabeçalho
- Dados da empresa logada
- Período conforme filtro aplicado
- Título: Relatório de fiscalização de defensivos - ADAPEC (TO)
- Logo da empresa, se cadastrada em Configurações » Documentos Fiscais » DF-e
Corpo do relatório
- Responsável técnico
- ART/TRT
- Cliente
- CPF do cliente
- Endereço do cliente (logradouro, número, bairro, município e UF)
- Inscrição estadual do cliente
- Data da nota fiscal
- Série e número da nota fiscal
- Número do receituário
- Cultura
- Produto (defensivo)
- Quantidade
- Volume da embalagem
- Unidade da embalagem
- Tipo de embalagem
- Fabricante
Rodapé
- Paginação
- Data de emissão do relatório
- Usuário que emitiu o relatório
4.0 Obrigatoriedade do envio
Para empresas localizadas no estado do Tocantins, todos os receituários agronômicos de defensivos realizados deverão estar registrados e disponíveis para consulta via relatório ADAPEC, independente do estado de destino do consulente.
Para empresas que não estão localizadas no estado do Tocantins, mas que realizarem a comercialização de defensivos agrícolas para um consulente do estado em questão, deverão manter registro dos receituários emitidos para esse estado e estar preparadas para apresentar o relatório caso seja solicitado pela ADAPEC.
Versão
Data 
Autor
2607
01/07/2026
Toni Roger
