"""Relatório de métricas de uso (estimativa de consumo).

Lê indices/metricas_uso.jsonl (gravado por Orchestrator.finalizar_caso_teste
a cada geração de caso de teste concluída) e imprime um resumo agregado.

Uso:
    python scripts/relatorio_metricas.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.gerenciadores.metrics import carregar_registros, CHARS_POR_TOKEN  # noqa: E402


def main() -> None:
    registros = carregar_registros()

    if not registros:
        print("Nenhum registro de uso encontrado em indices/metricas_uso.jsonl.")
        print("Rode uma geração de caso de teste completa (preparar + finalizar) primeiro.")
        return

    total_prompt_tokens = sum(r["prompt_tokens_estimados"] for r in registros)
    total_saida_tokens = sum(r["saida_tokens_estimados"] for r in registros)
    total_casos = sum(r["casos_gerados"] for r in registros)

    print("=" * 70)
    print("RELATÓRIO DE MÉTRICAS DE USO (estimativa por heurística de caracteres)")
    print(f"1 token ~ {CHARS_POR_TOKEN} caracteres — não é contagem exata da API")
    print("=" * 70)
    print()
    print(f"Total de chamadas registradas: {len(registros)}")
    print(f"Total de casos de teste gerados: {total_casos}")
    print(f"Tokens estimados (prompt, acumulado): {total_prompt_tokens}")
    print(f"Tokens estimados (saída, acumulado): {total_saida_tokens}")
    print(f"Tokens estimados (total, acumulado): {total_prompt_tokens + total_saida_tokens}")
    print()
    print("Detalhe por chamada:")
    print(f"{'Chave':<15}{'Área':<12}{'Prompt(tok)':<13}{'Saída(tok)':<12}{'Casos':<7}")
    for r in registros:
        print(
            f"{r['chave_jira']:<15}{(r['area'] or '-'):<12}"
            f"{r['prompt_tokens_estimados']:<13}{r['saida_tokens_estimados']:<12}{r['casos_gerados']:<7}"
        )


if __name__ == "__main__":
    main()
