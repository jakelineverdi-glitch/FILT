---
confluence_page_id: 4987927237
confluence_versao: 2
titulo: "Documentos Fiscais » Modelo/Série"
status: ativa
sincronizado_em: 2026-08-05T13:27:19
---

# Documentos Fiscais » Modelo/Série

Objetivo
Definir os modelos e séries de documentos fiscais a serem utilizados pelo sistema, assegurando que a emissão de notas fiscais ocorra conforme os parâmetros estabelecidos. Essa configuração permite à empresa emitir documentos fiscais de forma automatizada, precisa e em conformidade com a legislação tributária vigente, minimizando riscos de inconsistências, penalidades ou autuações por parte dos órgãos fiscalizadores.
Acesso
Configurações » Documentos Fiscais » Modelo Documento x Série
Índice
1.0 Pré-requisitos
A configuração dos modelos de documentos a serem emitidos pelo Filt não requer dependência de outros cadastros do sistema. No entanto, é fundamental que os campos sejam preenchidos corretamente, conforme os padrões exigidos pela legislação fiscal, a fim de evitar rejeições durante o processo de emissão de notas fiscais.
Basta acessar a rotina no caminho Configurações » Documentos Fiscais » Modelo Documento x Série e clicar em 'Novo'.
2.0 Seção 'Modelo Documento x Série'
- Definir a série informada como padrão?: Ao habilitar esta opção, o sistema atribui prioridade a essa série, utilizando-a como configuração padrão durante o processo de emissão do documento fiscal.
- Modelo Documento: Código numérico que identifica o tipo de documento fiscal eletrônico a ser emitido, conforme definido pela legislação tributária. Exemplos mais comuns (e que o sistema possibilita emissão) incluem:
- 55 – Nota Fiscal Eletrônica (NF-e)
- 65 – Nota Fiscal de Consumidor Eletrônica (NFC-e)
- 57 – Conhecimento de Transporte Eletrônico (CT-e)
Este campo é essencial para que o sistema determine o layout, regras de validação e web-services a serem utilizados na emissão.
- Série: Número que compõe, juntamente com o número do documento, a identificação única da nota fiscal. É utilizado para organizar a emissão de documentos fiscais em diferentes agrupamentos lógicos (por exemplo, por filial, tipo de operação ou ambiente). A série deve ser previamente autorizada pela SEFAZ e respeitar os critérios estabelecidos pela legislação.
- Último Documento Emitido: Número sequencial do último documento fiscal autorizado para o modelo e série informados. Esse valor é utilizado pelo sistema para determinar o próximo número a ser emitido, garantindo a continuidade e integridade da numeração fiscal, conforme exigido pela legislação eletrônica da SEFAZ.
[conteúdo visual omitido — ver página/tarefa original]
Por fim, após finalizar o preenchimento da configuração do Modelo de Documento X Série clique no botão 'SALVAR'.
Ao acessar a rotina, será exibido um grid com todas as configurações cadastradas no sistema. Mas vale lembrar que somente as com a caixa de seleção ‘Definir a série informada como padrão?' marcadas que serão utilizadas para emissão dos DF-e’s. Somente uma opção por modelo de documento fiscal poderá ser marcada como padrão.
[conteúdo visual omitido — ver página/tarefa original]
Versão do Sistema Documentado
Versão
Data
Autor/Revisor
2304
17/04/2023
Autor: Ana Lucia
2501
26/05/2025
Autor: Raquel Trombeta
