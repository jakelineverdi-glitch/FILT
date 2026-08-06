---
confluence_page_id: 4988044295
confluence_versao: 3
titulo: "Rejeições de Notas Fiscais"
status: ativa
sincronizado_em: 2026-08-05T13:26:06
---

# Rejeições de Notas Fiscais

Título: Rejeição 388: Código de situação Tributária do IPI incompatível com o código de enquadramento legal do IPI:
Síntese: Ao tentar fazer uma nota fiscal ele dá a rejeição 388 da situação tributária do IPI.essa Documentação tem intuito de alinhar e ajudar a resolver a situação.
Explicação: Acesse a nota fiscal , clique em editar o item e vá ao campo IPI
Lá você irá verificar qual CST que você estará usando Isso acontece quando está usando algum tipo de item onde está levando um CST de IPI que não condiz com a Operação. Exemplo: Estou fazendo uma nota fiscal cujo item está usando o IPI com o CST 51, mas o item não tributado IPI, nesse caso deve ser colocado cst 50 ou ir na rotina de tributação e tirar a configuração
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 388
Título: Rejeição 930: Código do benefício fiscal não informado:
Síntese: Ao tentar transmitir uma nota fiscal ela está retornando a rejeição 930 Código do benefício fiscal não informado
Explicação: Nessa situação deverá seguir dois caminhos para correção dessa situação , primeiro para liberar sua nota fiscal , basta ir ao campo item e clicar para editar, ir ao campo ICMS onde ao rolar da tela terá o campo Beneficio fiscal. Nele você irá vincular o código pertinente a operação que irá realizar. O próximo método será ir à rotina de cadastro do item no campo detalhamento onde irá clicar em adicionar ou editar a condição que estará lá, note que terá o campo de Cód. Benefício fiscal, nele você poderá vincular o código pertinente para o item.
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 930
Título: Rejeição 204: Duplicidade de NFe
Síntese:  Ao tentar transmitir uma nota fiscal e a mesma estiver retornando a rejeição 204 duplicidade de NFe.
Explicação: Essa situação ocorre devido a uma serie de tentativas eminente de enviar a nota fiscal a sefaz, E com isso resultando em vários eventos registrados. Quando ocorre essa situação deverá pegar a chave da nota fiscal que esta dando duplicidade e consultar no site da sefaz do seu estado. Se ela estiver autorizada deverá constatar o suporte Filt solicitando a correção da nota fiscal. Caso ela não esteja autorizada na sefaz deverá tentar cancelar ou fazer a inutilização da nota fiscal.
 Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 204
Titulo: Rejeição 539: Duplicidade de NF-e, com diferença na Chave de Acesso
Síntese : Ao tentar transmitir uma nota fiscal e a mesma estiver retornando a rejeição 539 Duplicidade de NF-e , com diferença na chave de acesso. 
Explicação: Essa situação ocorre devido a uma falha na configuração de numerações da nfe onde é cadastrado na aba Configurações » DF-E onde tem um campo da numeração da ultima NF-e. quando ocorrer essa rejeição , consta que já foi utilizada a numeração da NF-e e esta dando divergência nas chaves de acesso. Para solucionar deverá verificar as ultimas numerações usadas e ir ate a rotina Configurações » DF-E  e informar a numeração correta, logo após inutilizar a nota rejeitada ou cancelar  e refazer com a  numeração correta.
 Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 539
Titulo: Rejeição 203: Emitente não habilitado para Emissão de NF-e
Síntese: Ao tentar transmitir uma nota fiscal e a mesma estiver retornando a rejeição 203 Emitente não habilitado para Emissão de NF-e
Explicação: Essa situação ocorre devido o Emitente não estiver habilitado na Sefaz para emissão deste tipo de Documento Fiscal, a NFe será rejeitada pelo motivo “203 – Emitente não habilitado para emissão de NFe”.
Essa rejeição pode ocorrer em algumas situações:
- Normalmente, empresas recente criadas e que ainda estão em processo de cadastramento na Sefaz;
- Empresas que já são emissoras, porém estão com algum tipo de pendência na Sefaz ou Receita Federal;
- Por falha na Sefaz.
- Nessa situação, o ideal é que você primeiro consulte a sua Inscrição Estadual ou CNPJ no SINTEGRA ou Cadastro Centralizado de Contribuintes (CCC). Ao fazer essa consulta, é possível verificar a situação cadastral da sua empresa e se encontra-se habilitada.
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 203
Titulo: Rejeição 656: Consumo Indevido
Síntese: Ao tentar transmitir uma nota ou fazer uma consulta na rotina de manifestação ou ate mesmo fazer a entrada importando um XML e o sistema ira retornar a rejeição 656 Consumo indevido.
Explicação: Este Situação ocorre quando há um grande volume de consultas no servidor da Sefaz em um período de tempo muito curto. O limite é de 600 consultas a cada 5 minutos para um mesmo certificado. Quando isso ocorre a Sefaz bloqueia as consultas, retornando a Rejeição 656.
Isso pode ocorrer por diversos motivos, dentre eles:
- Quando o Software Emissor não tem tem sucesso na consulta e por algum motivo e faz novas consultas num intervalo de tempo muito curto (looping) na tentativa de obter o retorno correto da Sefaz. Esse mau comportamento do software emissor pode acontecer por alguma falha do próprio software, problema no certificado transmissor ou até mesmo por alguma falha no Webservice de Consulta da Sefaz.
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 656
Titulo: Rejeição 610: Existe MDF-e não encerrado para esta placa, UF carregamento e UF descarregamento em data de emissão diferente
Explicação: Este Situação ocorre quando for realizar a emissão de um MDF-e, caso exista um outro ainda não encerrado que referencia a placa principal do veículo de transporte (mesmo CNPJ base do emitente do MDF-e, mesma placa, mesma UF carregamento, mesma UF descarregamento e Data de emissão diferente) a Sefaz rejeitará o MDF-e pelo motivo “610 – Existe MDF-e não encerrado para esta placa, UF carregamento e UF descarregamento em data de emissão diferente”. Ao rejeitar a emissão do MDF-e nessa situação, a Sefaz informa a Chave de Acesso e Protocolo de Autorização do MDF-e ainda ativo, que causa o bloqueio. Para que o MDF-e rejeitado possa ser autorizado, deve-se encerrar o MDF-e que está causando o bloqueio e somente depois disso tente emitir o MDF-e novamente.
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 610
Titulo: Rejeição 207: CNPJ do emitente Invalido 
Explicação: Quando for emitida uma NF-e com CNPJ do Emitente inválido, será retornado a rejeição “207 – CNPJ do emitente inválido”.Os erros podem estar associados ao tamanho do CNPJ, que sempre possuirá 14 caracteres numéricos, posicionamento errado de alguns números ou o dígito verificador. Deve-se verificar o CNPJ informado pelo Emitente;  Se o CNPJ iniciar com o número 0 (zero) e for observado que este foi suprimido, deve-se entrar em contato com o suporte do ERP para verificar o problema. Outra opção é consultar o CNPJ no site da Receita Federal para confirmar se está correto. Para saber como consultar, acesse o artigo.
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 207
Titulo: Rejeição 563: Já Existe Pedido de inutilização com a mesma faixa de Inutilização
Explicação: Quando for realizado um novo registro de Inutilização para uma mesmo  CNPJ Emitente, Modelo, Série, Números Inicial e Final que já tenha sido registrado, mas ainda está em processamento pela Sefaz, será retornado a rejeição “563 – Já existe pedido de Inutilização com a mesma faixa de inutilização”.Exemplo:Foi realizado a emissão de uma Inutilização pelo emitente de CNPJ 99.999.999/9999-99 , Modelo 55, Série 1, Número Inicial e Final, 5 e 10, respectivamente. No exato momento do envio desse registro, a Sefaz estava apresentando lentidão em seus serviços e não retornou a homologação ou rejeição. O emitente realizou o novo envio do mesmo registro de Inutilização, quando o primeiro ainda estava em processamento. Nessa situação, o segundo envio da Inutilização será rejeitado pelo motivo 563. Deve-se aguardar que a Sefaz retorne a situação do processamento do primeiro envio da Inutilização. Se passado muito tempo e a Sefaz não retornar a situação do registro, é necessário acionar a mesma para verificação.
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 563
Titulo: Rejeição 999: Erro não catalogado
Síntese: Esse problema, na maioria das vezes, ocorre por alguma falha, indisponibilidade ou intermitência na Sefaz. O motivo “999” é um retorno genérico para uma falha que não possui uma mensagem padrão mapeada, ou para exceções e falhas na Aplicação da Sefaz. Normalmente esse retorno acaba por indicar que a Sefaz está indisponível ou se ficará indisponível em breve em breve, mas não há uma situação específica para a ocorrência dessa rejeição. Nessa situação, deve-se acionar a Sefaz para verificar o motivo do problema. Outra alternativa é aguardar a normalização pois, em quase todos os casos, a mesma NFe que foi rejeitada pelo motivo “999 – Erro não catalogado”, é autorizada ao ser reenviada a Sefaz 
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 999
Titulo: Rejeição 694: Não informado o grupo de ICMS para a UF de destino
Síntese: Quando for emitida uma NFe para acobertar uma Operação Interestadual (tag: idDest = 2) com Consumidor Final (tag: indFinal = 1) e Não Contrib uinte (tag: indIEDest = 9), sendo que a Operação não é de prestação de serviços, ou seja, não possui o Grupo de Tributação ISSQN (Imposto Sobre Serviço de Qualquer Na tureza) e não for informado o Grupo d o ICMS para a UF de Destino (tag: ICMSUFDest), será retornado a rejeição 694 – Não informado o grupo de ICMS para a UF de destino.Como existem muitas exceções e campos associados a essa regra de validação é importante ficar atento. Intuitivamente, a atitude mais comum é adicionar o Grupo de ICMS para a UF de Destino (tag: ICMSUFDest), grupo que é esperado pela Sefaz devido a forma como foi preenchida a NFe.
Se já tiver analisado a sua NFe e confirmado que o Grupo deva ser informado, então será necessário preencher o Grupo ICMSUFDest e dentro dele há os campos:
- vBCUFDest: Valor da Base de Cálculo da UF de Destino
- vBCFCPUFDest: Valor da Base de Cálculo do Fundo de Combate à Pobreza na UF de Destino
- pFCPUFDest: Alíquota do Fundo de Combate à Pobreza na UF de Destino
- pICMSUFDest: Alíquota do ICMS da UF de Destino
- pICMSInter: Alíquota do ICMS Interestadual
- pICMSInterPart: Alíquota do ICMS Interestadual de Partilha
- vFCPUFDest: Valor do Fundo de Combate à Pobreza na UF de Destino
- vICMSUFDest: Valor do ICMS na UF de Destino
- vICMSUFRemet: Valor do ICMS da UF do Remetente
Além dos campos acima, ainda há os campos que devem serem preenchidos no Grupo de Totais do ICMS. Os campos de Totais são:
- vFCPUFDest: Valor do Fundo de Combate à Pobreza na UF de Destino
- vICMSUFDest: Valor do ICMS da UF de Destino
- vICMSUFRemet: Valor do ICMS da UF do Remetente
Conclusão: Ao seguir esses passos você irá resolver a situação da rejeição 694
