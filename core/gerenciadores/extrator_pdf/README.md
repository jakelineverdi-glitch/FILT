# Extrator de PDF

Motor reaproveitável para extrair documentos estruturados (manuais, guias)
de um PDF para arquivos Markdown em `knowledge/`. Usado hoje pelos
extratores SPED (`scripts/extrair_ecd.py`, `scripts/extrair_efd_icms_ipi.py`),
mas não é específico de SPED — serve para qualquer PDF que tenha "unidades"
nomeadas e numeradas (registros, artigos, cláusulas, seções...) dentro do
texto.

## Arquivos

| Arquivo | O que é | Quando mexer |
|---|---|---|
| `engine.py` | Motor genérico: extrai texto do PDF, identifica unidades/grupos, reconstrói parágrafos, gera Markdown + índice | Só se for mudar o **comportamento do motor em si** (ex: nova regra de limpeza de texto). Não deve ter nada específico de um documento. |
| `valores_padrao_sped.py` | Padrões prontos (regex) para a família de manuais SPED/RFB — "Bloco X:", "Registro XXXX:", cabeçalho/rodapé da Receita Federal | Se for extrair **outro manual SPED**, importe daqui em vez de reescrever os regex. Se o manual tiver alguma peculiaridade nova, ajuste aqui (beneficia todos os extratores SPED). |
| `__init__.py` | Reexporta `ConfiguracaoExtracao` e `executar` | Normalmente não precisa mexer. |

## Como criar um novo extrator

1. Copie um script existente como ponto de partida:
   - Extraindo **outro manual SPED**? Copie `scripts/extrair_ecd.py` ou `scripts/extrair_efd_icms_ipi.py` — reaproveite `valores_padrao_sped` (`PADRAO_BLOCO`, `PADRAO_REGISTRO`, `MARCADORES_INICIO_REAL`, `PADROES_CABECALHO_RODAPE_RFB`).
   - Extraindo um PDF **que não segue o padrão "Bloco/Registro"**? Não importe `valores_padrao_sped` — monte seus próprios `padrao_unidade`/`padrao_grupo` (regex com 2 grupos de captura: código e descrição) direto na `ConfiguracaoExtracao`.
2. Ajuste os campos da `ConfiguracaoExtracao` (ver tabela abaixo).
3. Rode primeiro **sem** `--todos`, com um `unidades_piloto` pequeno (1 unidade conhecida), pra validar a qualidade da extração antes de processar o documento inteiro — mesmo princípio usado na ECD (ver `CONTEXTO_PROJETO.md`).
4. Só depois de validar, rode com `--todos`.

## Campos principais da `ConfiguracaoExtracao`

| Campo | Obrigatório? | Exemplo (ECD) |
|---|---|---|
| `pdf_padrao`, `knowledge_dir` | Sim | caminho do PDF e pasta de destino |
| `padrao_unidade` | Sim | `PADRAO_REGISTRO` — regex com 2 grupos: código, descrição |
| `padrao_grupo` | Não | `PADRAO_BLOCO` — `None` se o documento não tiver agrupamento |
| `marcadores_inicio_real` | Não | `MARCADORES_INICIO_REAL` — lista vazia = não filtra (assume todo match como conteúdo real) |
| `padroes_cabecalho_rodape` | Não | `PADROES_CABECALHO_RODAPE_RFB` — lista vazia = não descarta nada |
| `rotulo_unidade`, `rotulo_grupo` | Não (defaults genéricos) | `"Registro"`, `"Bloco"` |
| `pasta_unidades` | Não (default `"unidades"`) | `"04_registros"` — convenção usada pela ECD |
| `nota_regras_validacao` | Não | `"da ECD"` → gera "A preencher a partir das regras de validação da ECD." |
| `unidades_piloto` | Não | `{"I157"}` — filtro piloto, desativado com `--todos` |

## O que NÃO fica aqui

Bugs específicos de um manual (ex: um cabeçalho estranho só naquele PDF) não devem virar padrão em `engine.py` nem em `valores_padrao_sped.py` — resolva na `ConfiguracaoExtracao` do próprio script (`padroes_cabecalho_rodape` aceita qualquer lista de regex extra).
