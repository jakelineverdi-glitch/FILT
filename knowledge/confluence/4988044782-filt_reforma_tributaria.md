---
confluence_page_id: 4988044782
confluence_versao: 2
titulo: "Filt - Reforma Tributária"
status: ativa
sincronizado_em: 2026-08-05T13:25:04
---

# Filt - Reforma Tributária

1. Introdução
1.1. Contexto da Reforma Tributária
A Reforma Tributária, com vigência a partir de 2026, representa uma das mais importantes modernizações do sistema fiscal brasileiro.Ela unifica uma série de tributos sobre o consumo (como PIS, COFINS, IPI, ICMS e ISS) em duas novas contribuições:
- IBS (Imposto sobre Bens e Serviços): Unifica ICMS (estadual) e ISS (municipal).
- CBS (Contribuição sobre Bens e Serviços): Unifica PIS, COFINS e IPI (federais).
Essa mudança exige que as empresas ajustem seus sistemas de gestão (ERP) para garantir a correta apuração e o recolhimento dos novos impostos, evitando inconsistências fiscais.
1.2. Objetivo
Este guia tem como objetivo fornecer um passo a passo claro e detalhado para a correta parametrização tributária dos itens no sistema Filt ERP. Seguindo estas instruções, você garantirá que suas operações comerciais e documentos fiscais estejam em total conformidade com a nova legislação.
2. Conceitos Fundamentais
Antes de iniciar a parametrização, é crucial compreender alguns termos técnicos que serão utilizados no sistema.
Termo
Definição
Importância
CST IBS/CBS
Código de Situação Tributária para IBS e CBS. É um código numérico que define a modalidade de tributação do item em uma operação específica (ex: tributação integral, isenção, alíquota reduzida).
Essencial para que o sistema calcule o imposto corretamente em cada nota fiscal.
Classtrib IBS/CBS
Classificação Tributária para IBS e CBS. Funciona como um agrupador ou um perfil tributário que pode ser associado a um conjunto de itens com as mesmas características fiscais.
Facilita a gestão em massa, permitindo aplicar uma mesma regra a múltiplos produtos sem a necessidade de configuração individual.
Regra Geral
Refere-se à tributação integral pela alíquota padrão do IBS e da CBS. Itens que não forem explicitamente configurados em uma regra de exceção cairão automaticamente nesta modalidade.
O desconhecimento desta regra pode levar ao pagamento de impostos a mais ou a menos, gerando riscos fiscais.
Regras de Exceção
São tratamentos tributários específicos aplicáveis a determinados produtos ou setores, como isenções, alíquotas reduzidas ou regimes especiais.
A correta identificação e aplicação destas regras são fundamentais para a competitividade e conformidade da empresa.
3. Pré-requisitos
Antes de iniciar o procedimento, certifique-se de que você possui:
- Permissões de Acesso: Seu usuário no Filt ERP deve ter permissão para editar o cadastro de itens e suas classificações tributárias.
- Orientação Contábil: Tenha em mãos a lista de itens e suas respectivas regras tributárias (geral ou exceções), validada pelo contador ou responsável fiscal da sua empresa. O sistema é uma ferramenta; a responsabilidade pela correta classificação fiscal é da empresa.
4. Procedimento de Parametrização em Massa
Siga os passos abaixo para aplicar uma regra tributária a múltiplos itens de forma rápida e segura.
Passo 1: Acessar a Tela de Itens
Navegue pelo menu principal do sistema até a tela de cadastro de itens.
Caminho: ERP » Cadastros » Itens » Item
Passo 2: Abrir a Ferramenta de Classificação Tributária
Na tela de itens, no ícone de três pontos verticais (⋮),posicionado ao lado dos botões de filtro.
- Clique no ícone ⋮ para abrir o menu de ações avançadas.
- No menu suspenso, selecione a opção “Classificação tributária”.
[conteúdo visual omitido — ver página/tarefa original]
Passo 3: Aplicar a Situação Tributária
Ao selecionar "Classificação tributária", uma nova janela será exibida. Esta janela é a central de parametrização em massa.
- Dentro desta janela, você encontrará o botão “Aplicar situação”.
- 2.Clique neste botão para que o sistema aplique as configurações de CST IBS/CBS e Classtrib IBS/CBS a todos os itens.
[conteúdo visual omitido — ver página/tarefa original]
Passo 4: Confirmar e Salvar as Alterações
Após clicar em “Aplicar situação”, o sistema processará as informações. Para finalizar e salvar as mudanças em todos os itens selecionados, clique no botão “Aceitar”.
[conteúdo visual omitido — ver página/tarefa original]
Atenção: As alterações só serão salvas permanentemente no cadastro dos itens após clicar em “Aceitar”. Se fechar a janela sem confirmar, nenhuma alteração será gravada.
5. Casos Especiais: Parametrização Manual
Para itens que possuem mais de uma regra de exceção ou que exigem uma análise individual, a parametrização deve ser feita manualmente.
[conteúdo visual omitido — ver página/tarefa original]
Obs.: Aos itens que não forem parametrizados, irão cair na regra geral de tributação integral do IBS/CBS.
IMPORTANTE: O cenário da Reforma Tributária ainda está em evolução. Novas notas técnicas e ajustes na legislação podem ser publicados pelo Fisco. Em decorrência disso, o sistema Filt ERP poderá sofrer atualizações para manter a conformidade. Fique atento aos comunicados oficiais e mantenha seu sistema sempre atualizado.
