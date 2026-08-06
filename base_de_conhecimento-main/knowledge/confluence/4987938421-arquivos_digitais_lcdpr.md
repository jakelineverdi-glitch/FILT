---
confluence_page_id: 4987938421
confluence_versao: 2
titulo: "Arquivos Digitais » LCDPR"
status: ativa
sincronizado_em: 2026-08-05T13:27:56
---

# Arquivos Digitais » LCDPR

Objetivo
Proporcionar uma solução prática e eficiente que permita ao contador de um produtor rural cumprir com a obrigação acessória anual de forma simplificada, através da geração automatizada do arquivo LCDPR (Livro Caixa Digital do Produtor Rural) diretamente no Filt.
Acesso
Produtor Rural » Processos » Arquivos Digitais » LCDPR
Índice
- 1.0 Pré-Requisitos
- 2.0 Funcionalidade dos campos e botões
- 2.1 Seção 'Geral'
- 3.0 Versão do sistema documentado
1.0 Pré-requisitos
Para garantir a geração correta dos registros no arquivo TXT, é fundamental realizar previamente alguns cadastros básicos, que visam a geração correta do arquivo. Esses cadastros incluem:
- Cadastro de ‘Fazendas’;
- Ter acesso a uma base com o segmento “Produtor Rural“ habilitado;
- Cadastro de ‘Pessoas’ com “Perfil tributário“ produtor rural preenchido;
- Cadastro de ‘Pessoa” com “Atribuição“ contador e um responsável do tipo contador cadastrado em “Matriz/Filial“ ;
- Cadastro de ‘Contas bancária/Caixa’;
2.0 Funcionalidade dos campos e botões
Ao acessar inicialmente a rotina, será apresentado um grid com informações básicas para a geração do arquivo. Na tela será exibido o seguinte botão:
2.1 ‘LCDPR’
- ‘Produtor Rural': Campo para selecionar uma pessoa com “Perfil Tributário” igual a Produtor Rural. Campo obrigatório.
- 'Indicador do início do período': Caixa de seleção com as seguintes opções:
- 0 – Regular (Início no primeiro dia do ano);
- 1 – Abertura (Início de atividades no ano calendário);
- 2 – Início de obrigatoriedade da escrituração no curso do ano calendário.
Campo obrigatório.
- 'Forma de apuração': Caixa de seleção com as seguintes opções:
- 1 – Livro Caixa;
- 2 – Apuração do lucro pelo disposto no art. 5º da Lei nº 8.023, de 1990.
Campo obrigatório.
- 'Data inicial': Campo para informar a data inicial do período da escrituração. Campo obrigatório. Deve seguir o formato DD/MM/AAAA.
- 'Data final': Campo para informar a data final do período da escrituração. Campo obrigatório. Deve seguir o formato DD/MM/AAAA e não pode ser inferior à data inicial.
- 'Situação especial': Caixa de seleção com as seguintes opções:
- 0 – Normal;
- 1 – Falecimento;
- 2 – Espólio;
- 3 – Saída definitiva do país.
Campo obrigatório.
- 'Data da situação especial': Campo habilitado somente se o campo “Situação especial” estiver preenchido com a opção “1 – Falecimento”.
Botão
- 'Gerar': Ao clicar, o sistema gera um arquivo TXT com o nome LCDPR-Ano Inicial, contendo as informações preenchidas. O arquivo é salvo localmente.
[conteúdo visual omitido — ver página/tarefa original]
3.0 Versão do sistema documentado
Versão
Data
Autor/Revisor
2501
19/12/2024
Autor: Ana Lucia
