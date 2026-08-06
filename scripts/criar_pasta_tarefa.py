"""Cria a pasta de registro de uma tarefa (tarefas/<CHAVE>/), com os
arquivos-modelo padrão (todos sufixados com a chave, para ficarem
identificáveis mesmo fora do caminho da pasta):

- tarefa_<CHAVE>.md            snapshot dos campos já extraídos do Jira
- casos_de_teste_<CHAVE>.md    casos de teste BDD gerados
- execucao_<CHAVE>.md          status de execução por estágio (Homologação AT/Master, Produção)
- bugs_<CHAVE>.md              bugs/achados encontrados durante a validação
- rotinas_<CHAVE>.md           rotinas do ERP navegadas durante o teste
- consultas_bd_<CHAVE>.md      índice das consultas usadas (ver knowledge/investigacao/banco_dados/consultas_sql/)
- conhecimento_extraido_<CHAVE>.md  candidatos de conhecimento reutilizável
- evidencias_<CHAVE>/          anexos/prints trazidos pelo analista
- arquivos_<CHAVE>/            arquivos gerados durante o trabalho na tarefa

Não sobrescreve arquivos já existentes (são editados manualmente ao longo
do trabalho na tarefa) — rodar de novo só preenche o que ainda falta. Use
--atualizar-jira para regravar só o tarefa_<CHAVE>.md com um snapshot mais
recente.

Uso:
    python scripts/criar_pasta_tarefa.py NMTZ-8105
    python scripts/criar_pasta_tarefa.py NMTZ-8105 --atualizar-jira
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.orquestradores.context_manager import ContextoTarefa, montar_contexto  # noqa: E402
from core.gerenciadores.logger import registrar_log  # noqa: E402

PROJETO_ROOT = Path(__file__).resolve().parent.parent
TAREFAS_DIR = PROJETO_ROOT / "tarefas"

_PROCESSO = "criar_pasta_tarefa"


def _gerar_tarefa_md(contexto: ContextoTarefa) -> str:
    issue = contexto.issue
    hoje = date.today().isoformat()

    campos_md = "\n\n".join(
        f"## {campo}\n\n{valor}" for campo, valor in issue.campos.items()
    )

    return f"""---
chave: {issue.chave}
tipo: {issue.tipo or "não identificado"}
area: {contexto.area or "não identificada"}
status: EM_ANDAMENTO
extraido_em: {hoje}
---

# {issue.chave} — Snapshot do Jira

> Gerado por `scripts/criar_pasta_tarefa.py` a partir do `jira_adapter`.
> Isto é um retrato do momento da extração — para o estado atual da
> tarefa, consulte o Jira diretamente. Rode com `--atualizar-jira` para
> regravar este arquivo com um snapshot mais recente.

{campos_md}
"""


def _gerar_bugs_md(chave: str) -> str:
    return f"""---
chave: {chave}
---

# Bugs encontrados — {chave}

> Registre aqui, em ordem cronológica, os bugs/achados encontrados durante
> a validação desta tarefa. Um `## Bug NN - título` por achado (o índice em
> TAREFAS.md conta esses cabeçalhos), no formato:
>
> ```
> ## Bug 01 - título do bug
>
> **Data encontrada:** AAAA-MM-DD
> **Estágio:** Homologação AT / Homologação Master / Produção
> **O que vai ser feito:** ação/decisão tomada
>
> Descrição do que foi encontrado, passos para reproduzir, e se está
> dentro ou fora do escopo desta tarefa.
>
> ### Observações
> - AAAA-MM-DD (Estágio: ...): reincidência ou atualização — o que mudou.
> ```
>
> Se o mesmo bug voltar a ocorrer (em outro estágio, ou depois de já ter
> sido tratado), não crie um `## Bug` novo — adicione uma linha em
> "Observações" do bug original, com data e estágio.
"""


def _gerar_rotinas_md(chave: str, contexto: ContextoTarefa) -> str:
    if contexto.rotinas_sugeridas:
        rotinas_md = "\n".join(
            f"- Caminho: {caminho} (área sugerida: {area or 'não identificada'})"
            for caminho, area in contexto.rotinas_sugeridas
        )
    else:
        rotinas_md = "*(nenhuma rotina identificada automaticamente na descrição da tarefa)*"

    return f"""---
chave: {chave}
---

# Rotinas do ERP — {chave}

> Caminhos de menu/rotina do ERP navegados durante o teste desta tarefa.

## Identificadas automaticamente na descrição

{rotinas_md}

## Outras rotinas navegadas

> Adicione aqui outros caminhos percorridos durante o teste que não vieram
> da descrição da tarefa.
"""


def _gerar_consultas_bd_md(chave: str) -> str:
    return f"""---
chave: {chave}
---

# Consultas usadas — {chave}

> Não copie a query aqui. Referencie a consulta reaproveitável em
> `knowledge/investigacao/banco_dados/consultas_sql/` (ver
> `consultas_sql/README.md`) e anote os parâmetros específicos usados nesta
> tarefa. Se a consulta ainda não existe no catálogo, crie ela lá primeiro.
>
> ```
> - [Nome da consulta](../../knowledge/investigacao/banco_dados/consultas_sql/nome-da-consulta.md) — parâmetros usados: ...
> ```
"""


def _gerar_casos_teste_md(chave: str) -> str:
    return f"""---
chave: {chave}
---

# Casos de teste — {chave}

> Cole aqui os casos de teste BDD gerados para esta tarefa.
"""


def _gerar_execucao_md(chave: str) -> str:
    url_at = f"https://erp-homologacao-{chave.lower()}.viasoftcloud.com.br/"

    return f"""---
chave: {chave}
---

# Execução por estágio — {chave}

> Status possíveis: ✅ Aprovado, ❌ Reprovado, ⬜ Pendente. Os casos
> referenciados são os numerados em `casos_de_teste_{chave}.md` — não
> repita o texto do caso aqui, só o resultado. A geração dos casos só
> acontece uma vez, no estágio Homologação AT; nos demais estágios,
> repete-se os mesmos casos (regressão).

## Homologação AT

- URL: {url_at}
- Data:

| Caso | Status |
|---|---|

## Homologação Master

- URL: https://erp-homologacao.viasoftcloud.com.br/
- Data:

| Caso | Status |
|---|---|

## Produção

- URL: https://app.filterp.com.br/
- Data:

| Caso | Status |
|---|---|
"""


def _gerar_conhecimento_extraido_md(chave: str) -> str:
    return f"""---
chave: {chave}
---

# Conhecimento extraído — {chave}

> Preenchido só quando esta tarefa revelar algo reaproveitável em
> `knowledge/` (regra de negócio, rotina->área, etc.) — a maioria das
> tarefas não gera nada aqui. Ver `core/orquestradores/knowledge_extractor.py`
> para o fluxo de extração (rotina + nota).

*(nada extraído ainda)*
"""


def criar_pasta_tarefa(chave: str, atualizar_jira: bool = False) -> None:
    pasta = TAREFAS_DIR / chave
    pasta.mkdir(parents=True, exist_ok=True)

    contexto = montar_contexto(chave)

    arquivo_tarefa = pasta / f"tarefa_{chave}.md"
    if not arquivo_tarefa.exists() or atualizar_jira:
        arquivo_tarefa.write_text(_gerar_tarefa_md(contexto), encoding="utf-8")
        print(f"[OK] {arquivo_tarefa} gerado/atualizado.")
    else:
        print(f"[SKIP] {arquivo_tarefa} já existe (use --atualizar-jira para regravar).")

    modelos = {
        f"bugs_{chave}.md": lambda: _gerar_bugs_md(chave),
        f"rotinas_{chave}.md": lambda: _gerar_rotinas_md(chave, contexto),
        f"consultas_bd_{chave}.md": lambda: _gerar_consultas_bd_md(chave),
        f"casos_de_teste_{chave}.md": lambda: _gerar_casos_teste_md(chave),
        f"execucao_{chave}.md": lambda: _gerar_execucao_md(chave),
        f"conhecimento_extraido_{chave}.md": lambda: _gerar_conhecimento_extraido_md(chave),
    }

    for nome_arquivo, gerar in modelos.items():
        arquivo = pasta / nome_arquivo
        if arquivo.exists():
            print(f"[SKIP] {arquivo} já existe — não sobrescrito.")
            continue
        arquivo.write_text(gerar(), encoding="utf-8")
        print(f"[OK] {arquivo} criado.")

    for nome_pasta in (f"evidencias_{chave}", f"arquivos_{chave}"):
        subpasta = pasta / nome_pasta
        subpasta.mkdir(exist_ok=True)
        gitkeep = subpasta / ".gitkeep"
        if not gitkeep.exists():
            gitkeep.write_text("", encoding="utf-8")
            print(f"[OK] {subpasta}/ criada.")

    print()
    print(f"Pasta da tarefa: {pasta}")

    registrar_log(_PROCESSO, f"{chave}: pasta criada/verificada em {pasta}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Cria a pasta de registro de uma tarefa em tarefas/<CHAVE>/."
    )

    parser.add_argument("chave", help="Chave da tarefa no Jira (ex: NMTZ-8105).")

    parser.add_argument(
        "--atualizar-jira",
        action="store_true",
        help="Regrava tarefa_<CHAVE>.md com um snapshot mais recente, mesmo se já existir.",
    )

    args = parser.parse_args()

    criar_pasta_tarefa(args.chave, atualizar_jira=args.atualizar_jira)
