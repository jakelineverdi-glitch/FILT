---
confluence_page_id: 4987929359
confluence_versao: 2
titulo: "Integrações » CRM Viasoft"
status: ativa
sincronizado_em: 2026-08-05T13:27:28
---

# Integrações » CRM Viasoft

Objetivo
Essa rotina tem como objetivo integrar automaticamente os dados das pessoas cadastradas no ERP Filt com o CRM da Viasoft. Com isso, os usuários poderão utilizar de forma eficiente o módulo de visitas a clientes disponível no CRM, garantindo que as informações estejam sempre atualizadas e centralizadas entre os sistemas.
Acesso
Configurações » Integrações » CRM Viasoft
Índice
1.0 Pré-requisitos
Para acessar a rotina correspondente, é necessário:
- Possuir liberação do módulo “CRM Viasoft” na empresa;
- Possuir usuário e senha ativos no CRM;
- Possuir pessoas cadastradas na rotina Cadastros » Pessoas » Pessoa.
2.0 Seção “Autenticação”
Nessa seção deve ser informado os dados de login do CRM para realizar a comunicação dos dados enviados corretamente. Para isso, é necessário preencher os seguintes campos:
- “Usuário”: campo para informar o usuário do login no CRM. Campo obrigatório;
- “Senha”: campo para informar a senha do login no CRM. Campo obrigatório; 
Após informar os dados correspondentes, ao acionar o botão “Salvar” localizado no canto superior direito, se as credenciais estiverem corretas será retornada uma mensagem de sucesso, caso contrário, será apresentada uma mensagem informando que o login e senha estão incorretos. 
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção “Carga Inicial”
Nessa seção será possível realizar o envio dos dados ao CRM e/ou visualizar os logs de retorno, ou seja, caso o envio de alguma pessoa apresente sucesso ou erro, será apresentado nesse local. Na seção em questão, existem duas abas:
- “Envio de dados”: nessa aba é possível acionar o botão “Enviar dados” que realizará o envio de todas as pessoas cadastradas e ativas na rotina Cadastros » Pessoas » Pessoa ao CRM; 
- “Log de retorno”: nessa aba é possível visualizar as pessoas que foram enviadas corretamente e também os erros que porventura ocorreram ao realizar o envio dos dados; 
São enviadas ao CRM todas as pessoas que estejam cadastradas e ativas na empresa. Caso alguma pessoa esteja inativa, ela não será enviada ao CRM. Ao ser reativada, será enviada assim que o botão 'Enviar dados' for acionado novamente. Além disso, todos os endereços vinculados à pessoa integrada ao CRM também são enviados, incluindo tanto os endereços ativos quanto os inativos.
Abaixo um modelo de JSON enviado:
```
{
        "ativo": "S",
        "codigo": 492,
        "talhoes": [
            {
                "id": 315,
                "area": 0.0,
                "ativo": "S",
                "latitude": 0.0,
                "descricao": "CLIENTE 1",
                "longitude": 0.0,
                "id_endereco": 663,
                "codigo_externo": "2",
                "nivel_tecnologico": "M"
            }
        ],
        "cpf_cnpj": "80527355054",
        "associado": "N",
        "enderecos": [
            {
                "id": 663,
                "cep": "89801331",
                "ativo": "S",
                "bairro": "Centro",
                "numero": "123",
                "cpf_cnpj": "80527355054",
                "latitude": 0.0,
                "produtor": "N",
                "id_cidade": 1256,
                "longitude": 0.0,
                "logradouro": "Rua das Margaridas",
                "tipo_endereco": "P",
                "codigo_externo": "2",
                "consumidor_final": "S",
                "contribuinte_icms": "N"
            }
        ],
        "razao_social": "CLIENTE 1",
        "codigo_externo": "2",
        "fisica_juridica": "F",
        "categoria_pessoa": "C",
        "shelf_life_ativo": "N",
        "data_nascimento_fundacao": "22/07/1992",
        "desconto_diferenciado_tabela_preco": 0.0
    },
```
Onde cada campo representa a seguinte informação:
- “ativo”: Indica se o cadastro da pessoa está ativo (S) ou inativo (N) no ERP Filt;
- “código”: Código único identificador da pessoa no sistema CRM; 
- “talhões”: Apresenta todos os complementos vinculados a pessoa no ERP Filt:
- “id”: Código atribuído pelo CRM ao complemento enviado na integração;
- “area”: Tamanho da área informada no campo “Área propriedade” no complemento da pessoa no ERP Filt;
- “ativo”: Indica se aquele complemento - talhão - está ativo (S) ou inativo (N) no ERP Filt; 
- “latitude”: Latitude do complemento informada no campo “Latitude” no complemento da pessoa no ERP Filt; 
- “descrição”: Retorna o nome fantasia informado no complemento da pessoa ou, caso o campo não esteja preenchido, retorna o nome da pessoa no ERP Filt; 
- “longitude”: Longitude do complemento informada no campo “Longitude” no complemento da pessoa no ERP Filt; 
- “id_endereço”: Código único identificador do endereço vinculado ao complemento no sistema CRM; 
- “codigo_externo”: Código único identificador daquele complemento no ERP Filt; 
- “nivel_tecnologico”: indica o nível tecnológico daquele complemento, onde pode ser atribuído os valores “A - Alto”, “M - Médio” ou “B - Baixo”. Informação preenchida no campo “Nível tecnológico” na seção “Complemento financeiro” no cadastro da pessoa no ERP Filt; 
- “cpf_cnpj”: CPF ou CNPJ da pessoa conforme cadastro no ERP Filt; 
- “associado”: Indica se a pessoa é sócia (S) ou não sócia (N). Atualmente o ERP Filt não atende cooperativas, dessa forma, todas as pessoas serão enviadas com a informação “N”;
- “enderecos”: Lista todos os endereços vinculados a pessoa no ERP Filt;
- “id”: Código atribuído pelo CRM ao endereço enviado na integração;
- “cep”: CEP do endereço informado no cadastro da pessoa no ERP Filt; 
- “ativo”: Indica se o endereço está ativo (S) ou inativo (N) no ERP Filt; 
- “bairro”: Apresenta o bairro cadastrado no endereço da pessoa no ERP Filt; 
- “numero”: Apresenta o número cadastrado no endereço da pessoa no ERP Filt; 
- “cpf_cnpj”: Apresenta o CPF ou CNPJ da pessoa vinculada ao endereço no ERP Filt; 
- “latitude”: Apresenta a latitude informada no complemento vinculado aquele endereço no ERP Filt; 
- “produtor”: Apresenta o indicador da inscrição estadual vinculado ao endereço da pessoa. Caso o campo esteja preenchido com a opção “Produtor” então esse campo será enviado com “S”, caso o campo esteja preenchido com as opções “Contribuinte”, “Isento” ou “Não contribuinte” então será enviado como “N”; 
- “id_cidade”: Código único identificador da cidade vinculada ao endereço da pessoa cadastrada no ERP Filt; 
- “longitude”: Apresenta a longitude informada no complemento vinculado aquele endereço no ERP Filt; 
- “logradouro”: Apresenta o logradouro informado no endereço da pessoa no ERP Filt; 
- “tipo_endereco”: Apresenta o tipo do enderenço enviado, podendo ser principal (P), cobrança (C) ou alternativo (A), conforme cadastrado no ERP Filt; 
- “codigo_externo”: Código único identificador daquele endereço no ERP Filt; 
- “consumidor_final”: Conforme a informação preenchida no campo “Perfil tributário” no complemento da pessoa. Caso esteja marcado com a opção “Consumidor final” então esse campo será enviado com sim (S), caso esteja marcado com as demais opções (“Revendas”, “Atacado”, “Varejo”. “Indústria”, “Prestador Serviço”, “Produtor Rural”, “Produtor Rural - Liminar”, “Cooperativas”, “Instituição Financeira” ou “Intermediador de pagamento”) será enviado como não (N);
- “contribuinte_icms”: Conforme a informação preenchida no campo “Indicador inscrição estadual”. Caso esteja marcado com a opção “Contribuinte” então esse campo será enviado com sim (S), caso esteja marcado com as demais opções (“Isento”, “Produtor Rural” ou “Não contribuinte), então será enviado como não (N);
- “razao_social”: Apresenta o nome da pessoa física ou a razão social da empresa jurídica cadastrada no ERP Filt; 
- “código_externo”: Código único identificador daquela pessoa no ERP Filt; 
- “fisica_juridica”: Apresenta se a pessoa enviada é física (F) ou jurídica (J);
- “categoria_pessoa”: Conforme a categoria que a pessoa enviada se enquadra. No CRM existem as opções “Cliente”, “Lead” e “Prospect”, entretanto, no Filt não há um campo específico para selecionar essa opção, dessa forma os cadastros integrados serão sempre enviados como “C - Cliente”; 
- “shelf_life_ativo”: Esse parâmetro não é controlado no ERP Filt, dessa forma, sempre será enviado como não (N); 
- “data_nascimento_fundacao”: Apresenta a data de nascimento cadastrada na pessoa no ERP Filt. Essa informação é enviada somente quando a pessoa integrada é pessoa física; 
- “desconto_diferenciado_tabela_preco”: Esse parâmetro não é controlado no ERP Filt, dessa forma, sempre será enviado zero (0,0);
4.0 Log de retornos
Após realizar o envio das pessoas, na aba “Log de retorno” será apresentado se a pessoa foi enviada corretamente ao CRM Viasoft ou se ocorreu algum erro. Na coluna “Descrição” ao clicar sobre a pessoa, o usuário será direcionado ao cadastro da mesma, para fazer os ajustes necessários caso a mesma apresente erros de envio. 
[conteúdo visual omitido — ver página/tarefa original]
5.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2506
18/06/2025
Autora: Marina Cristina Pissáia
2507
30/06/2025
Revisora: Marina Cristina Pissáia
2507
02/09/2025
Revisor: Igor José 
 
