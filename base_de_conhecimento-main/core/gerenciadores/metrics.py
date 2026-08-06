"""Métricas de uso (estimativa de consumo).

Registro append-only em JSONL, um evento por chamada de geração de caso de
teste concluída (`Orchestrator.finalizar_caso_teste`). A estimativa de
tokens é uma heurística de caracteres/token — não é a contagem exata que a
API da Anthropic cobra, é uma métrica leve para acompanhar consumo ao longo
do tempo sem depender de nenhum provedor externo. Ver CONTEXTO_PROJETO.md
para a discussão que motivou isso.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

METRICAS_PATH = Path(__file__).resolve().parent.parent.parent / "indices" / "metricas_uso.jsonl"

# Heurística usada nas estimativas discutidas com o usuário (chars/token).
# Real varia por tokenizador; isso é só para acompanhar tendência ao longo
# do tempo, não para faturamento exato.
CHARS_POR_TOKEN = 4


def estimar_tokens(texto: str) -> int:
    return max(1, round(len(texto) / CHARS_POR_TOKEN))


@dataclass
class RegistroUso:
    chave_jira: str
    area: str | None
    modulos: list[str]
    prompt_chars: int
    prompt_tokens_estimados: int
    saida_chars: int
    saida_tokens_estimados: int
    casos_gerados: int
    timestamp: float = field(default_factory=time.time)


def registrar_uso(registro: RegistroUso) -> None:
    METRICAS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with METRICAS_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(asdict(registro), ensure_ascii=False) + "\n")


def carregar_registros() -> list[dict]:
    if not METRICAS_PATH.exists():
        return []
    with METRICAS_PATH.open("r", encoding="utf-8") as f:
        return [json.loads(linha) for linha in f if linha.strip()]
