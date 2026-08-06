---
confluence_page_id: 4987927015
confluence_versao: 2
titulo: "Documentos Fiscais » DF-e"
status: ativa
sincronizado_em: 2026-08-05T13:27:18
---

# Documentos Fiscais » DF-e

Objetivo
Esta documentação tem como objetivo orientar os usuários na configuração e uso do módulo de Documentos Fiscais Eletrônicos (DF-e), permitindo a inserção do certificado digital e a integração com os serviços da Receita Federal para emissão de NF-e, NFC-e e outros documentos fiscais. O módulo automatiza e integra todo o processo — da geração à transmissão à SEFAZ — garantindo conformidade legal, redução de erros e monitoramento em tempo real do status dos documentos.
Acesso
Configurações » Documentos Fiscais » DF-e
Índice
1.0 Pré-requisitos
Antes de conseguir configurar corretamente essa rotina, é necessário que o usuário possua certificado do tipo A1 (arquivo digital de extensão .pfx instalado ou armazenado diretamente no computador) salvo na máquina onde está sendo feita a configuração.
2.0 Seção 'Autenticação'
Ao acessar o caminho Configurações » Documentos Fiscais » DF-e, será exibida a interface de parametrização para emissão de documentos fiscais eletrônicos.
Na seção de certificado digital, ao acionar o botão "Selecionar Certificado", será aberta uma modal para importação do certificado. Clique em "+Selecionar" para iniciar a busca pelo arquivo do certificado digital (.pfx) armazenado localmente na estação de trabalho. Após a seleção, insira a senha de acesso correspondente e conclua o processo clicando em "Salvar" para efetivar o vínculo do certificado ao ambiente fiscal do sistema.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
Caso seja necessário substituir ou remover o certificado digital vinculado, clique no ícone "X" localizado acima do campo ‘Certificado Digital’. Antes da exclusão, o sistema exibirá uma mensagem de confirmação. Ao confirmar a ação, o certificado será desvinculado e removido do repositório do sistema, tornando necessária uma nova configuração para emissão de documentos fiscais.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Seção 'Serviços da Receita'
3.1 Nota Fiscal (NF-E)
- Ambiente: Selecione o ambiente de emissão da nota fiscal por meio do campo correspondente. As opções disponíveis são:
- Homologação: ambiente de testes disponibilizado pela SEFAZ. As NF-e emitidas nesse ambiente simulam o processo real de emissão, porém não possuem validade fiscal ou valor monetário, sendo utilizadas exclusivamente para validação de integrações e conferência de layouts e dados.
- Não emite: selecionado quando a empresa não utilizará o sistema Filt para emissão de NF-e, desativando a funcionalidade de geração e transmissão de notas fiscais eletrônicas.
- Produção: ambiente oficial de emissão fiscal. Após a conclusão do processo de ativação do sistema, esta opção será habilitada, permitindo a emissão de NF-e válidas e autorizadas pela SEFAZ, com valor fiscal e jurídico.
- Tipo de Emissão: selecione uma das duas opções:
- Normal: modalidade padrão de emissão, utilizada quando há comunicação regular com os serviços da SEFAZ, permitindo o envio em tempo real para validação e autorização do documento fiscal.
- Contingência: deve ser selecionada em situações em que, por falhas de comunicação ou indisponibilidade dos servidores da SEFAZ, não é possível realizar a transmissão da NF-e em tempo real. Nessa modalidade, o sistema gera o documento fiscal localmente e armazena-o para posterior envio e validação, conforme os critérios e prazos estabelecidos na legislação vigente (como o uso de Formulário de Segurança ou DPEC, dependendo do tipo de contingência).
- Último Número do Lote NF-e: este campo deve ser preenchido com o número sequencial do último lote de NF-e transmitido pelo contribuinte. O lote representa um agrupamento de uma ou mais notas fiscais eletrônicas enviadas simultaneamente à SEFAZ em um único envio. Esse número é utilizado para manter a sequência lógica das transmissões e garantir a integridade do controle fiscal. O preenchimento correto é essencial para evitar rejeições por duplicidade ou inconsistência na numeração dos lotes.
- Consultar Notas: Ao habilitar esta opção, o sistema realizará automaticamente a consulta e importação das notas fiscais eletrônicas emitidas contra o CNPJ da empresa. Essas notas ficarão disponíveis na rotina Processos » Movimentações Fiscais » Manifestação de NF-e, permitindo que o usuário execute as manifestações de destinatário conforme previsto na legislação.
[conteúdo visual omitido — ver página/tarefa original]
3.1.0 Logo para Documentos Eletrônicos
Atualmente, o sistema exige a seleção individual de um arquivo de logotipo para cada tipo de documento fiscal configurado para emissão. Ao acionar o botão “+Alterar Logo NF-e”, será exibida uma janela para busca e seleção de arquivos locais. O usuário deve escolher uma imagem que respeite o limite máximo de 300 pixels de largura, conforme os padrões suportados pelo sistema. Após a seleção, clique em Salvar no canto superior direito da tela. A partir desse momento, todas as NF-e emitidas utilizarão o logotipo definido na sua representação gráfica.
[conteúdo visual omitido — ver página/tarefa original]
[conteúdo visual omitido — ver página/tarefa original]
3.2 Nota Fiscal de Consumidor (NFC-E)
- Ambiente: Selecione o ambiente de emissão da nota fiscal por meio do campo correspondente. As opções disponíveis são:
- Homologação: ambiente de testes disponibilizado pela SEFAZ. As NFC-e emitidas nesse ambiente simulam o processo real de emissão, porém não possuem validade fiscal ou valor monetário, sendo utilizadas exclusivamente para validação de integrações e conferência de layouts e dados.
- Não emite: selecionado quando a empresa não utilizará o sistema Filt para emissão de NFC-e, desativando a funcionalidade de geração e transmissão de notas fiscais eletrônicas.
- Produção: ambiente oficial de emissão fiscal. Após a conclusão do processo de ativação do sistema, esta opção será habilitada, permitindo a emissão de NFC-e válidas e autorizadas pela SEFAZ, com valor fiscal e jurídico.
- Tipo de Emissão: selecione uma das duas opções:
- Normal: modalidade padrão de emissão, utilizada quando há comunicação regular com os serviços da SEFAZ, permitindo o envio em tempo real para validação e autorização do documento fiscal.
- Contingência: deve ser selecionada em situações em que, por falhas de comunicação ou indisponibilidade dos servidores da SEFAZ, não é possível realizar a transmissão da NFC-e em tempo real. Nessa modalidade, o sistema gera o documento fiscal localmente e armazena-o para posterior envio e validação, conforme os critérios e prazos estabelecidos na legislação vigente (como o uso de Formulário de Segurança ou DPEC, dependendo do tipo de contingência).
- ID do Token: Este código é de conhecimento exclusivo do contribuinte e da SEFAZ, usado para garantir a autoria e a autenticidade da NFC-e. O CSC possibilita que o consumidor verifique a validade da NFC-e por meio da leitura do QR Code impresso no documento da NFC-e. Para a empresa, representa a garantia de que sua cupom fiscal não será falsificada por terceiros.
- Código do Token: O Código do Token (ou CSC – Código de Segurança do Contribuinte) é uma chave alfanumérica secreta fornecida pela SEFAZ no momento do cadastro do token de segurança. Ele é utilizado pelo sistema emissor para gerar o QR Code da NFC-e, assegurando a autenticidade, integridade e validade jurídica da nota fiscal perante a SEFAZ. Esse código é confidencial e deve ser armazenado com segurança no sistema. Ele, em conjunto com o ID do Token, permite a geração correta do QR Code, que será impresso no DANFE NFC-e (Documento Auxiliar da Nota Fiscal de Consumidor Eletrônica) para consulta pública da nota.
3.2.0 Logo para Documentos Eletrônicos
Exatamente como na NF-e, aqui é necessário selecionar o arquivo para impressão da logomarca na NFC-e.
[conteúdo visual omitido — ver página/tarefa original]
3.3 Conhecimento de Transporte (CT-E)
Atualmente, a emissão de CT-e através do Filt não está inteiramente funcional. Mas a configuração já pode ser ajustada conforme abaixo.
- Ambiente: Selecione o ambiente de emissão da nota fiscal por meio do campo correspondente. As opções disponíveis são:
- Homologação: ambiente de testes disponibilizado pela SEFAZ. Os CT-e emitidos nesse ambiente simulam o processo real de emissão, porém não possuem validade fiscal ou valor monetário, sendo utilizados exclusivamente para validação de integrações e conferência de layouts e dados.
- Não emite: selecionado quando a empresa não utilizará o sistema Filt para emissão de CT-e, desativando a funcionalidade de geração e transmissão de conhecimentos de transporte.
- Produção: ambiente oficial de emissão fiscal. Após a conclusão do processo de ativação do sistema, esta opção será habilitada, permitindo a emissão de CT-e válidos e autorizados pela SEFAZ, com valor fiscal e jurídico.
- Tipo de Emissão: selecione uma das duas opções:
- Normal: modalidade padrão de emissão, utilizada quando há comunicação regular com os serviços da SEFAZ, permitindo o envio em tempo real para validação e autorização do documento fiscal.
- Contingência: deve ser selecionada em situações em que, por falhas de comunicação ou indisponibilidade dos servidores da SEFAZ, não é possível realizar a transmissão da CT-e em tempo real. Nessa modalidade, o sistema gera o documento fiscal localmente e armazena-o para posterior envio e validação, conforme os critérios e prazos estabelecidos na legislação vigente (como o uso de Formulário de Segurança ou DPEC, dependendo do tipo de contingência).
3.3.0 Logo para Documentos Eletrônicos
Exatamente como na NF-e, aqui é necessário selecionar o arquivo para impressão da logomarca no CT-e.
3.4 Manifesto Documento Fiscal Eletrônico (MDF-E)
- Ambiente: Selecione o ambiente de emissão da nota fiscal por meio do campo correspondente. As opções disponíveis são:
- Homologação: ambiente de testes disponibilizado pela SEFAZ. Os CT-e emitidos nesse ambiente simulam o processo real de emissão, porém não possuem validade fiscal ou valor monetário, sendo utilizados exclusivamente para validação de integrações e conferência de layouts e dados.
- Não emite: selecionado quando a empresa não utilizará o sistema Filt para emissão de CT-e, desativando a funcionalidade de geração e transmissão de conhecimentos de transporte.
- Produção: ambiente oficial de emissão fiscal. Após a conclusão do processo de ativação do sistema, esta opção será habilitada, permitindo a emissão de CT-e válidos e autorizados pela SEFAZ, com valor fiscal e jurídico.
- Tipo de Emissão: selecione uma das duas opções:
- Normal: modalidade padrão de emissão, utilizada quando há comunicação regular com os serviços da SEFAZ, permitindo o envio em tempo real para validação e autorização do documento fiscal.
- Contingência: deve ser selecionada em situações em que, por falhas de comunicação ou indisponibilidade dos servidores da SEFAZ, não é possível realizar a transmissão da CT-e em tempo real. Nessa modalidade, o sistema gera o documento fiscal localmente e armazena-o para posterior envio e validação, conforme os critérios e prazos estabelecidos na legislação vigente (como o uso de Formulário de Segurança ou DPEC, dependendo do tipo de contingência).
3.3.0 Logo para Documentos Eletrônicos
Exatamente como na NF-e, aqui é necessário selecionar o arquivo para impressão da logomarca no MDF-e.
Por fim clique no botão “SALVAR”.
3.5 Testar Status do Serviço
Ao acionar o botão "Testar Status do Serviço", o sistema realiza uma requisição de verificação aos webservices da SEFAZ correspondentes ao ambiente selecionado (Homologação ou Produção). Essa operação tem como objetivo validar a disponibilidade e a comunicação ativa dos serviços autorizadores da SEFAZ, assegurando que o ambiente está operacional para o envio, validação e autorização de documentos fiscais eletrônicos (NF-e, NFC-e, entre outros).
O retorno da SEFAZ indicará se o serviço está "Operacional" ou "Indisponível", permitindo ao usuário identificar eventuais instabilidades antes de iniciar o processo de emissão fiscal.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
17/04/2023
Autor: Ana Lucia
2310
28/09/2023
Revisor: Afonso
2501
29/04/2025
Autora: Raquel Trombeta
