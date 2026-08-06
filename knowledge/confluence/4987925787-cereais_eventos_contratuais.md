---
confluence_page_id: 4987925787
confluence_versao: 2
titulo: "Cereais » Eventos Contratuais"
status: ativa
sincronizado_em: 2026-08-05T13:27:16
---

# Cereais » Eventos Contratuais

Objetivo
A rotina Eventos Contratuais permite que produtores, contadores e gestores cadastrem, configurem e gerenciem todos os encargos e taxas vinculados aos contratos de compra e venda de grãos, como impostos, comissões e outras taxas.
Com esta rotina, é possível:
- Registrar eventos contratuais com regras de cálculo e contabilização claras;
- Configurar lançamentos financeiros automáticos vinculados às notas fiscais;
- Garantir que todas as operações estejam corretas e dentro da legislação, evitando erros manuais;
- Visualizar, ativar, desativar e editar eventos de forma centralizada;
- Facilitar o controle de encargos aplicados em contratos, notas fiscais e lançamentos contábeis.
Painel de informações: A rotina auxilia o usuário a manter o controle padronizado e automatizado dos encargos, garantindo rastreabilidade e segurança no processo de gestão contratual.
Acesso
O acesso à rotina é realizado pelo seguinte caminho:
Cadastros » Cereais » Eventos Contratuais
Índice
1.0 Pré-requisitos
Para usar a rotina Eventos Contratuais, é necessário:
- Ter usuário com acesso ao menu Cadastros » Cereais » Contratos;
- Ter contratos já cadastrados para vincular eventos;
- Ter permissão de edição no módulo de contratos;
- Ter configurados:
- Plano de contas (para registro contábil);
- Unidades de medida (para eventos calculados por peso);
- Índices ou moedas (como UPF, para cálculos baseados em índice);
- Natureza financeira (para integração com lançamentos financeiros).
Caso algum desses itens não esteja configurado, o sistema não permitirá registrar os eventos corretamente.
2.0 Estrutura da rotina
A rotina é composta por listas, telas de cadastro e filtros que permitem gerenciar de forma prática todos os eventos contratuais.
2.1 Lista de Eventos Contratuais
Nesta lista, o usuário vê todos os eventos cadastrados.
Funcionalidades:
- Colunas: Nome do evento, Tipo de cálculo, Tipo de faturamento e ações;
[conteúdo visual omitido — ver página/tarefa original]
- Ordenação: por nome do evento, do mais antigo para o mais recente;
- Edição: clicar no evento abre a tela de edição (se permitido pelo perfil);
- Ativação/Desativação:
- Botão disponível em cada linha no canto direito, para ativar ou desativar;
- Eventos inativos aparecem com a descrição “inativo” e com fundo cinza;
- Eventos ativos aparecem sem descrição;
- Botão “Novo”: permite cadastrar novos eventos.
- Linhas por página: Permite visualizar mais contratos em uma pagina. 
2.2 Tela de Cadastro de Eventos Contratuais
A tela é dividida em seções, onde o usuário pode preencher todos os detalhes do evento.
2.2.1 Seção Geral
- Descrição: informe o nome do evento contratual (obrigatório).,
[conteúdo visual omitido — ver página/tarefa original]
2.2.2 Seção Configuração
2.2.2.1 Sub-seção Cálculo
- Tipo de Faturamento: Contrato ou Notas Fiscais (obrigatório), define sobre o que o evento contratual será aplicado
- Contrato: o valor do evento será calculado e aplicado diretamente sobre o contrato de compra ou venda, independente de nota fiscal emitida.
- Notas Fiscais: o valor do evento será calculado e aplicado somente quando houver nota fiscal vinculada à operação.
- Tipo de Cálculo: Percentual da Operação, Percentual Total, Percentual Valor Pauta, Peso, Valor Fixo ou Valor por Quantidade (obrigatório);
- Percentual da Operação: calcula o valor do evento como uma porcentagem sobre o valor total da operação.
- Percentual Total: calcula o valor do evento como uma porcentagem sobre o total de todos os itens ou contratos envolvidos.
- Percentual Valor Pauta: calcula o valor do evento como uma porcentagem sobre um valor de referência definido oficialmente (valor pauta).
- Peso: calcula o valor do evento com base no peso do produto.
- Valor Fixo: o evento possui um valor fixo, independente do valor do contrato, peso ou quantidade.
- Valor por Quantidade: calcula o valor do evento com base na quantidade de unidades vendidas ou contratadas.
OBS: apenas quando selecionado Tipo de Calculo (Peso) que as opção de (Unidade e Índice UPF ira abrir para selecionar alguma opção).
- Unidade: apenas se calcular por peso (Kg, Tonelada, Arroba);
- Índice UPF: apenas se calcular por peso, selecionando índices ou moedas cadastradas; caso não tenha nenhuma moeda cadastrada deve ir na rotina a seguir e cadastrar. 
- Rotina: Cadastro>Moeda Indexadora>Moeda Diária. 
- Valor: valor numérico usado para cálculo;
- Tipo de Impacto: Somar ou Diminuir no valor do contrato (obrigatório), define como o valor do evento contratual vai afetar o contrato ou nota fiscal.
- Somar: o valor do evento aumenta o total do contrato ou da nota fiscal.
- Diminuir: o valor do evento reduz o total do contrato ou da nota fiscal.
2.2.2.2 Sub-seção Contabilização
Essas contas são usadas para registrar na contabilidade como o valor do evento contratual entra e sai, mas só precisam ser preenchidas se houver integração contábil configurada.
- Conta contábil (débito): seleciona a conta para débito (opcional), previamente cadastradas no sistema pelo usuário;
- Conta contábil (crédito): seleciona a conta para crédito (opcional), previamente cadastradas no sistema pelo usuário.
[conteúdo visual omitido — ver página/tarefa original]
2.2.3 Seção Lançamento Financeiro
Permite configurar os lançamentos automáticos vinculados às notas fiscais.
- Natureza da Operação: define o tipo de lançamento financeiro (obrigatório), previamente cadastradas no sistema pelo usuário.
- Pessoa: define a pessoa vinculada ao lançamento (obrigatório), previamente cadastradas no sistema pelo usuário;
- Complemento: detalhe adicional da pessoa (obrigatório), previamente cadastradas no sistema pelo usuário;
- Observação: histórico padrão do sistema; número do contrato ou NF (opcional).
2.2.3.1 Sub-seção Acerto Financeiro
- Conta Contábil: conta da duplicata (obrigatório), previamente cadastradas no sistema pelo usuário;
- Conta Bancária: conta para baixa do lançamento (obrigatório), previamente cadastradas no sistema pelo usuário;
- Situação: tipo de lançamento (Carteira, Boleto etc.), define o tipo de lançamento financeiro que será gerado para o evento contratual.
- Carteira: lançamento registrado em carteira interna da empresa;
- Boleto: lançamento gerado como boleto a pagar ou receber;
- Cheque: lançamento vinculado a pagamento ou recebimento via cheque;
- Vencimento: “Conforme lançamento” ou “Personalizado”; define como será a data de vencimento do lançamento financeiro.
- Conforme lançamento: a data de vencimento será a mesma do lançamento que está sendo gerado automaticamente.
- Personalizado: você pode informar manualmente a data de vencimento, escolhendo quando cada parcela deve vencer.
OBS: ao selecionar o campo Conforme Lançamento as opções de (Forma de parcelamento será habilitado para escolha) e as opções (Dias de carência, Números de parcelas, Dias entre parcelas, será desabilitado para escolha.
- Forma de Parcelamento: define como o valor será dividido em parcelas.
- Número de parcelas: quantas vezes o valor será dividido.
- Dias de carência: tempo de espera antes da primeira parcela vencer.
- Dias entre parcelas: intervalo de dias entre cada parcela subsequente.
- Histórico Fixo: padrão do sistema (não editável);
- Histórico Complementar: texto adicional (opcional).
2.2.4 Botões disponíveis na tela no canto superior direito
- Novo: permite cadastrar um novo evento contratual;
- Salvar: grava as alterações feitas no evento;
- Excluir: remove o evento selecionado;
[conteúdo visual omitido — ver página/tarefa original]
2.3 Filtros da rotina
Permite localizar eventos com base em critérios específicos, o filtro fica na tela inicial da rotina:
As nomenclaturas podem ser verificadas no índice 2.2.2 Seção Configuração.
  
- Campos: Nome do Evento, Tipo de Cálculo, Tipo de Faturamento, Status;
- Descrição: informar o nome do evento contratual que deseja buscar;
- Tipo de Cálculo: selecionar o tipo de cálculo utilizado no evento;
- Tipo de Faturamento: indicar se o evento será aplicado em contratos ou em notas fiscais;
- Status: filtrar os eventos por Ativo ou Inativo.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
- Botões: Filtrar, Limpar e Fechar.
- Filtrar: executa a busca de acordo com os campos preenchidos;
- Limpar: apaga todos os campos preenchidos para iniciar uma nova busca;
- Fechar: fecha a janela de filtro sem aplicar alterações.
2.4 Desativação de Evento Contratual
- Feita pelo botão de ação na lista;
- Mensagem de confirmação: “Tem certeza que deseja desativar este evento contratual? Eventos inativos não serão aplicados em novos faturamentos.”;
- Eventos inativos continuam visíveis apenas se filtrados;
- Bloqueia uso em novos faturamentos.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Verificação e boas práticas
- Sempre confira na lista se os eventos que você cadastrou estão visíveis e ativos;
- Utilize os filtros para localizar rapidamente eventos específicos;
- Ao cadastrar ou editar um evento, preencha todos os campos obrigatórios corretamente;
- Verifique se as contas contábeis e os lançamentos financeiros estão corretos antes de finalizar;
- Ative ou desative os eventos conforme a necessidade do seu contrato ou operação;
- Fique atento às mensagens de confirmação do sistema ao ativar ou desativar eventos para garantir que as alterações foram aplicadas;
- Mantenha a rotina organizada revisando periodicamente os eventos cadastrados, evitando duplicidades ou informações desatualizadas.
4.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2508
18/08/2025
Mayara Xavier Simões
