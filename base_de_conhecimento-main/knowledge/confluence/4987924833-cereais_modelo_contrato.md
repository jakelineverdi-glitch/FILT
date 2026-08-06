---
confluence_page_id: 4987924833
confluence_versao: 2
titulo: "Cereais » Modelo Contrato"
status: ativa
sincronizado_em: 2026-08-05T13:27:11
---

# Cereais » Modelo Contrato

Objetivo
O Modelo de Contrato tem como objetivo permitir que a empresa padronize e categorize os diferentes tipos de contratos de compra e venda de cereais, além de permitir a configuração de um layout de impressão personalizado para cada tipo de contrato.
Esta rotina é essencial para garantir que os contratos emitidos estejam de acordo com os procedimentos internos da empresa e com as exigências comerciais e legais, tanto na estrutura de dados quanto na forma como serão impressos.
Acesso
Cadastros » Cereais » Modelo Contrato
Índice
1.0 Pré-requisitos
Não existem pré-requisitos específicos para utilizar a rotina.
2.0 Modelo de contrato
Ao clicar no Modelo de contrato no menu, será direcionado para tela de cadastro de modelos de contrato, nela terá os seguintes campos:
- Código: Que é numérico gerado automaticamente ou manualmente, que identifica de forma única cada modelo de contrato cadastrado.
- Descrição: Nome ou título descritivo do modelo de contrato, por exemplo: "Contrato Grãos", "Contrato Soja", etc. Serve para facilitar a identificação do modelo pelos usuários.
[conteúdo visual omitido — ver página/tarefa original]
Botões e Ações:
- Botão Novo: Permite criar um novo modelo de contrato. Ao clicar, o sistema abre a tela de inclusão de um novo registro, onde o usuário pode informar a descrição.
- Ícone Lixeira (coluna Ações): Permite excluir o modelo de contrato. Só estará habilitado se o modelo não estiver vinculado a contratos já existentes no sistema.
- Filtro: (ícone de funil, ao lado do botão Novo): Permite aplicar filtros de pesquisa, por exemplo: buscar por descrição e código de modelo de contrato.
2.1 Criação do modelo de contrato
Ao clicar no botão novo:
[conteúdo visual omitido — ver página/tarefa original]
- Descrição (Campo obrigatório): Campo de texto onde o usuário informa o nome ou o título do modelo de contrato.
Exemplo: "Contrato de Compra Soja a Fixar", "Contrato de Venda de Trigo".
- Texto do Contrato (Campo obrigatório): Editor de texto avançado (com formatação estilo Word) onde o usuário escreve o conteúdo do contrato padrão que será utilizado na impressão. Aqui podem ser adicionadas cláusulas, textos fixos e também as variáveis do sistema (listadas ao lado). O conteúdo digitado é o que será impresso quando o modelo for utilizado.
Dentro com campo variáveis tem os seguintes campos:
- Contrato: Dados gerais do contrato, como número, data e condições.
- Item do Contrato: Informações específicas dos itens vinculados ao contrato.
- Filial: Nome e informações da filial emissora do contrato.
- Pessoa: Dados da pessoa envolvida (cliente, fornecedor, etc).
3.0 Variáveis do contrato
Os campos nas variáveis são expandíeis com partes chaves do contrato.
Para incluir uma variável no quadro Texto do Contrato, basta digitar “@“ e então selecionar a variável.
As variável estão vinculada a rotina Processos » Cereais » Contrato, depois preenchido o modelo de contrato com as variáveis, basta preencher os campos na tela de “Contrato”
[conteúdo visual omitido — ver página/tarefa original]
﻿3.1 Variáveis de Contrato
@Contrato - Identificador﻿: é o numero do contrato.
﻿@Contrato - Número na Empresa﻿: Número sequencial de identificação do contrato na empresa (geralmente visível para o cliente).
﻿@Contrato - Número de Terceiros﻿: Número de identificação usado por empresas terceiras ou parceiros externos, se houver.
﻿@Contrato - Data Emissão﻿: Data oficial de emissão do contrato (formato: DD/MM/AAAA).
﻿@Contrato - Data Emissão por Extenso﻿: Data de emissão escrita por extenso (exemplo: "25 de Junho de 2025").
﻿@Contrato - Data Vencimento﻿: Data de vencimento ou expiração do contrato.
﻿@Contrato - Data Limite de Entrega﻿: Prazo limite definido para a entrega do produto/serviço contratado.
﻿@Contrato - Data Limite de Entrega por Extenso﻿: Data limite de entrega escrita por extenso.
﻿@Contrato - Data Início Movimentação﻿: Data a partir da qual as movimentações (como pesagens ou entregas) podem começar a ocorrer para esse contrato.
﻿@Contrato - Data Início Movimentação por Extenso: A mesma data acima, porém por extenso.﻿
﻿@Contrato - Mensagem﻿: Campo de texto livre para inserção de mensagens adicionais, cláusulas específicas ou observações gerais do contrato.
﻿@Contrato - Tipo do Frete﻿: Tipo de frete negociado (Ex.: CIF, FOB, etc.).
3.2 Variáveis de Item do Contrato
﻿@Item - Descrição﻿: Nome ou descrição do produto contratado (Ex.: Soja RR, Trigo, etc.)
﻿@Item - Quantidade﻿: Quantidade total negociada (geralmente em KG ou unidade de medida padrão do item).
﻿@Item - Quantidade Por Extenso﻿: Quantidade total escrita por extenso (exemplo: "Cinco mil quilogramas").
﻿@Item - Quantidade em Sacas﻿: Quantidade convertida para sacas (se houver conversão no sistema).
﻿@Item - Quantidade em Sacas por Extenso﻿: Quantidade em sacas escrita por extenso.
﻿@Item - Valor Unitário﻿: Preço unitário negociado para o item (R$/KG, por exemplo).
﻿@Item - Valor Unitário por Extenso﻿: Valor unitário escrito por extenso (exemplo: "Nove reais e sessenta centavos").
﻿@Item - Valor Total﻿: Valor total do item no contrato (quantidade x valor unitário).
﻿@Item - Valor Total por Extenso﻿: Valor total do item escrito por extenso.
﻿@Item - Unidade Medida﻿: Unidade de medida utilizada (Ex.: KG, SC, TON).
﻿3.3 Variáveis de Filial (Empresa)
@Filial - Razão Social﻿: Nome completo da empresa (conforme cadastro jurídico - CNPJ).
﻿@Filial - Fantasia﻿: Nome fantasia da empresa.
﻿@Filial - CNPJ﻿: Cadastro Nacional de Pessoa Jurídica da empresa.
﻿@Filial - Inscrição Estadual﻿: Número da inscrição estadual da empresa.
﻿@Filial - Inscrição Municipal﻿: Número da inscrição municipal da empresa (se houver).
﻿@Filial - Suframa﻿: Código Suframa da filial (se aplicável para zonas incentivadas).
﻿@Filial - CEP﻿: CEP do endereço da filial.
﻿@Filial - Logradouro﻿: Nome da rua, avenida, etc.
﻿@Filial - Número do Endereço﻿: Número do prédio da filial.
﻿@Filial - Bairro﻿: Bairro da filial.
﻿@Filial - Complemento﻿: Informações adicionais do endereço (Ex.: Bloco, Sala, etc.).
﻿@Filial - Cidade﻿: Nome da cidade onde a filial está localizada.
﻿@Filial - UF﻿: Unidade da Federação (estado) da filial (Ex.: PR, SP, etc.).
﻿@Filial - Telefone﻿: Telefone de contato da filial.
﻿@Filial - E-mail﻿: E-mail de contato da filial. 
3.4 Variáveis de Pessoa (Cliente)
﻿@Pessoa - Nome﻿: Nome completo do cliente ou produtor.
﻿@Pessoa - Primeiro Nome﻿: Apenas o primeiro nome da pessoa (Ex.: "José", "Maria").
﻿@Pessoa - Fantasia﻿ ﻿@Filial - Fantasia﻿: Nome fantasia do cliente (se houver).
﻿@Pessoa - CPF/CNPJ﻿: Documento fiscal (pode ser CPF ou CNPJ dependendo do tipo de cliente).
﻿@Pessoa - Data de Nascimento﻿: Data de nascimento da pessoa (se for uma pessoa física).
﻿@Pessoa - Inscrição Estadual﻿: Inscrição estadual do cliente (se aplicável).
﻿@Pessoa - Inscrição Municipal﻿: Inscrição municipal do cliente (se aplicável).
﻿@Pessoa - Inscrição Produtor﻿: Número de inscrição como produtor rural (se aplicável).
﻿@Pessoa - Inscrição Suframa﻿: Inscrição Suframa do cliente (se aplicável).
﻿@Pessoa - E-mail﻿: E-mail de contato do cliente.
﻿@Pessoa - CEP﻿: CEP do endereço do cliente.
﻿@Pessoa - Logradouro﻿: Nome da rua, avenida ou estrada do endereço do cliente.
﻿@Pessoa - Número do Endereço﻿: Número do prédio ou casa do cliente.
﻿@Pessoa - Bairro﻿: Bairro do endereço do cliente.
﻿@Pessoa - Complemento﻿: Complemento do endereço (Ex.: Apto, Bloco, etc.).
﻿@Pessoa - Cidade﻿: Cidade de localização do cliente.
﻿@Pessoa - UF﻿: Unidade Federativa (estado) do cliente.
﻿@Pessoa - CNH﻿: Número da CNH (Carteira Nacional de Habilitação) do cliente (se for um campo cadastrado, aplicável em algumas operações específicas).
﻿@Pessoa - Validade CNH﻿: Data de validade da CNH do cliente.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
21/04/2023
Autor: Ana Lucia
2409
27/09/2024
Tiago Cenci
2506
26/06/2025
Heloize Silveira
 
