"""Knowledge Extractor.

Decide, via Claude (raciocínio real, não determinismo), se uma tarefa já
testada deixou algum conhecimento reutilizável. Só EXTRAI — não salva em
lugar nenhum. A publicação com aprovação humana (fila -> RASCUNHO ->
PENDENTE -> APROVADO, ver CONTEXTO_PROJETO.md) ainda precisa ser desenhada
para o formato em arquivo deste projeto.

A extração em si não é uma chamada de API deste módulo — é a mesma
conversa que já gerou o BDD que interpreta `montar_prompt_extracao()` e
produz a resposta que `interpretar_resposta_extracao()` traduz em
`ConhecimentoExtraido`.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from core.orquestradores.context_manager import ContextoTarefa

PROMPTS_ROOT = Path(__file__).resolve().parent.parent.parent / "prompts"

RESPOSTA_NADA = "NADA"
PADRAO_RESPOSTA = re.compile(r"ROTINA:\s*(?P<rotina>.+?)\s*\nNOTA:\s*(?P<nota>.+)", re.DOTALL)


@dataclass
class ConhecimentoExtraido:
    rotina: str
    nota: str


def montar_prompt_extracao(contexto_tarefa: ContextoTarefa, texto_bdd: str, ticket: str, data: str) -> str:
    instrucoes = (PROMPTS_ROOT / "extracao_conhecimento.md").read_text(encoding="utf-8")

    campos_relevantes = "\n\n".join(
        f"### {campo}\n\n{contexto_tarefa.issue.campos[campo]}"
        for campo in ("summary", "customfield_10068", "customfield_10051")
        if campo in contexto_tarefa.issue.campos
    )

    return (
        f"{instrucoes}\n\n---\n\n"
        f"# Contexto da Tarefa\n\n"
        f"Ticket: {ticket}\n"
        f"Data: {data}\n\n"
        f"{campos_relevantes}\n\n---\n\n"
        f"# Casos de Teste Já Gerados\n\n{texto_bdd}"
    )


def interpretar_resposta_extracao(resposta: str) -> ConhecimentoExtraido | None:
    resposta = resposta.strip()
    if resposta == RESPOSTA_NADA:
        return None

    match = PADRAO_RESPOSTA.match(resposta)
    if not match:
        return None

    return ConhecimentoExtraido(rotina=match.group("rotina").strip(), nota=match.group("nota").strip())
