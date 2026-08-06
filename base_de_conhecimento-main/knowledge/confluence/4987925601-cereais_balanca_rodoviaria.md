---
confluence_page_id: 4987925601
confluence_versao: 2
titulo: "Cereais » Balança Rodoviária"
status: ativa
sincronizado_em: 2026-08-05T13:27:15
---

# Cereais » Balança Rodoviária

Objetivo
A rotina de Balança Rodoviária tem como finalidade registrar e controlar de forma segura e automatizada as pesagens de veículos, vinculando os dados diretamente às operações de entrada e saída no ERP. O recurso garante rastreabilidade das pesagens, precisão nas informações de peso bruto, tara e líquido, além de integrar essas informações aos romaneios e notas fiscais, assegurando conformidade fiscal e eficiência no processo logístico.
Acesso
Cereais » Balança Rodoviária
Índice
1.0 Pré-requisito
Para utilizar a rotina de Balança Rodoviária integrada, é obrigatório que o Integrador do Filt esteja instalado e em execução em segundo plano no computador conectado à balança. Esse serviço é responsável por capturar e transmitir os dados de pesagem em tempo real para o ERP. 
2.0 Instalação do aplicativo Integrador Filt ERP
Ao acessar a rotina Cadastros» Cereais » Balança Rodoviária poderá verificar que foi adicionado um botão chamado Baixar integrador, que se você acessar a tela e clicar no mesmo ou não possuir nenhum registro de balança rodoviária cadastrada, irá abrir automaticamente um modal e irá lhe instruir a realizar o download do instalador do aplicativo:
[conteúdo visual omitido — ver página/tarefa original]
Ao clicar no botão Baixar irá realizar o download do instalador IntegradorFiltERP
[conteúdo visual omitido — ver página/tarefa original]
Basta executar o instalador que irá iniciar o processo de instalação do mesmo, siga as instruções necessárias:
- Selecione um local de diretório onde o Integrador Filt ERP será instalado e clique em Avançar.
[conteúdo visual omitido — ver página/tarefa original]
- Clique em Sim para realizar a criação da pasta.
[conteúdo visual omitido — ver página/tarefa original]
- Clique em Avançar para selecionar a pasta onde ficarão os atalhos.
[conteúdo visual omitido — ver página/tarefa original]
- Selecione as checkboxes que deseja e clique Avançar.
[conteúdo visual omitido — ver página/tarefa original]
- Clique em Instalar.
[conteúdo visual omitido — ver página/tarefa original]
- Aguarde a instalação.
[conteúdo visual omitido — ver página/tarefa original]
- Basta clicar em Concluir e pronto, o aplicativo já está instalado.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Configuração e vínculo do aplicativo desktop com Balança Rodoviária
É necessário executar o aplicativo desktop para que fique rodando na bandeja do sistema em segundo plano.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Caso o aplicativo não esteja rodando em segundo plano no seu computador, irá apresentar uma mensagem de aviso impedindo realizar o cadastro de uma nova balança rodoviária:
[conteúdo visual omitido — ver página/tarefa original]
Ao realizar o cadastro da balança será informado se o cadastro da mesma está ativo ou inativo e com qual dispositivo está vinculado:
4.0 Cadastro de Balança Rodoviária – Configuração e Integração
Ao realizar o cadastro da balança será informado se o cadastro da mesma está ativo ou inativo e com qual dispositivo está vinculado:
Esta tela permite cadastrar e configurar uma balança rodoviária para integração direta com o sistema ERP, garantindo que o peso aferido seja transmitido automaticamente.
[conteúdo visual omitido — ver página/tarefa original]
4.1 Principais elementos e funcionalidades
- Mensagem de status e dispositivo vinculado
- Exibe o status do cadastro da balança.
- Quando ativa, a mensagem indica:
- "Cadastro ativo!": significa que a balança está configurada e funcional.
- "Vinculado com o dispositivo: [código]": identifica o dispositivo integrador conectado à balança.
- Botão "Alterar Dispositivo": permite trocar o dispositivo físico vinculado caso seja necessário.
- Campos obrigatórios para configuração
- Descrição: Nome de identificação da balança (ex.: “Balança principal”).
- Frequência (ms): Intervalo, em milissegundos, para leitura dos dados da balança.
- Número peso estável: Define quantas leituras consecutivas devem apresentar o mesmo valor para considerar o peso como “estável” e válido.
- Tipo de integração: Método de comunicação utilizado com a balança, como TCP/IP ou outro protocolo compatível.
- Seção TCP/IP
- IP da balança: Endereço de rede atribuído à balança para comunicação.
- Porta: Porta de rede utilizada para transmissão de dados entre a balança e o integrador.
- Botões de ação
- Testar: Executa uma verificação para confirmar se a comunicação com a balança está funcionando corretamente.
- Salvar: Registra as configurações no sistema, ativando a integração.
Note que existe um botão Alterar Dispositivo que é utilizado para realizar a alteração do dispositivo atual para o dispositivo do usuário logado que está acessando o cadastro da balança rodoviária específica.
Se clicar no botão e o dispositivo estabelecido no cadastro da Balança Rodoviária for o mesmo do usuário que já está acessando, irá apresentar a seguinte mensagem:
[conteúdo visual omitido — ver página/tarefa original]
4.2 Cadastro de Balança Rodoviária
Ao entrar na rotina “Balança Rodoviária”, o usuário terá acesso à tela de cadastro onde será possível adicionar um novo registro clicando no botão [Novo] ou editar/visualizar um registro existente clicando sobre a linha correspondente. Esta tela permite configurar uma balança rodoviária para comunicação com o sistema ERP utilizando protocolo de integração Serial, definindo os parâmetros obrigatórios para que a leitura de peso seja realizada corretamente.
A tela de Balança Rodoviária se apresenta da seguinte forma:
[conteúdo visual omitido — ver página/tarefa original]
Notem que a tela está dividida em 3 campos: Dados obrigatórios, Serial ou TCP/IP e Processamento do texto para leitura de peso.
4.2.1 Funcionalidade
Esta seção define os parâmetros básicos obrigatórios para que o ERP consiga se comunicar corretamente com a balança rodoviária e interpretar as leituras.
[conteúdo visual omitido — ver página/tarefa original]
- Descrição: Permite informar uma descrição para a balança que está sendo cadastrada.
- Frequência (ms): Número de milissegundos para aguardar e repetir a tentativa de captura de peso. Opções: 10, 50, 100, 200, 500, 1000 e 3000
- Número peso estável: Padrão 0. Quantidade de vezes que precisa receber o mesmo peso para considerá-lo estável e então importá-lo. Opções: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10.
- Tipo de integração: Seleciona entre Serial ou TCP/IP. Dependendo do que marcado, deve habilitar um card específico para configuração via Serial ou outro via TCP/IP no segundo card.
4.2.2 Serial
Essa seção Serial configura a comunicação direta entre o ERP e a balança via porta serial, definindo como os dados serão transmitidos e recebidos.
[conteúdo visual omitido — ver página/tarefa original]
- Porta (*): Porta de comunicação (COM1, COM2, etc.) utilizada pelo cabo conectado à balança.
- Velocidade de baud (bps) (*): Taxa de transmissão de dados em bits por segundo (ex.: 9600 bps).
- Bits de dados (*): Quantidade de bits utilizados para transmitir cada caractere (ex.: 8 bits).
- Bits de parada (*): Quantidade de bits para indicar o final de cada transmissão (ex.: 1).
- Paridade (*): Método de verificação de erros na transmissão de dados (None, Even, Odd).
- Controle de fluxo (*): Define se o controle de envio e recepção será manual ou automático (ex.: Desativado).’).

4.2.3 TCP/IP
Esta seção da configuração de Balança Rodoviária é utilizada quando o tipo de integração selecionado é TCP/IP.
[conteúdo visual omitido — ver página/tarefa original]
- IP da balança: Endereço IP atribuído ao equipamento de pesagem na rede local, permitindo que o ERP localize e se comunique diretamente com a balança.
- Porta: Número da porta de comunicação utilizada pelo protocolo TCP/IP para troca de dados entre a balança e o ERP. Deve ser configurada conforme especificado pelo fabricante da balança ou pela infraestrutura de rede da empresa.
4.2.4 Processamento do texto para leitura do peso
Essa seção Processamento do texto para leitura do peso define como o ERP deve identificar e extrair o valor do peso a partir dos dados enviados pela balança, filtrando o conteúdo recebido para capturar apenas a informação relevante.
[conteúdo visual omitido — ver página/tarefa original]
- Essa configuração é útil quando a balança envia dados adicionais (mensagens, códigos, símbolos) junto com o peso. Com esses parâmetros, o ERP consegue isolar o valor do peso e ignorar informações desnecessárias, garantindo que o dado registrado seja limpo e preciso.
- Texto inicial de identificação: Sequência de caracteres que indica o início da informação de peso.
- Texto final de identificação: Sequência que marca o fim da informação de peso.
- Posição inicial do peso: Posição (em caracteres) dentro da mensagem onde começa o valor do peso.
- Posição final do peso: Posição onde o valor do peso termina.
Após isso basta clicar no botão Salvar que o cadastro da balança rodoviária já vai estar registrado no sistema.
[conteúdo visual omitido — ver página/tarefa original]
É possível também excluir, inativar e ativar o cadastro da balança rodoviária clicando nos três pontinhos do canto superior direito da tela.
[conteúdo visual omitido — ver página/tarefa original]
Pronto! O vínculo da balança rodoviária e do aplicativo foi realizado com sucesso.
5.0 Teste de comunicação com a balança rodoviária
Para verificar se o sistema está conseguindo se comunicar corretamente com a balança rodoviária através do integrador, o usuário deve clicar no botão "Testar". Ao fazer isso, um modal será exibido, indicando se a comunicação foi bem-sucedida ou se ocorreu alguma falha. Caso tudo esteja configurado corretamente, o modal apresentará o peso registrado pela balança:
[conteúdo visual omitido — ver página/tarefa original]
Caso ocorra alguma falha de comunicação com balança em todas as tentativas: o ícone da balança aparecer em vermelho, significa que não foi possível estabelecer comunicação com ela.
[conteúdo visual omitido — ver página/tarefa original]
- Botões disponíveis:
- Tentar novamente: Permite repetir o teste de comunicação após ajustar configurações ou verificar a conexão física.
- Fechar: Fecha a tela sem realizar nova tentativa.
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2410
27/11/2024
Autor: Igor José
2412
26/12/2024
Autor: Igor José
2412
09/01/2025
Autor: Igor José
2501
06/02/2025
Autor: Igor José
2508
15/08/2025
Autor: Heloize
 
