"""Orchestrator — ponto de entrada único do projeto.

`processar()` é o esqueleto mínimo: roteamento e cache em arquivo, sem
chamar nada externo.

`preparar_prompt_caso_teste()` faz Jira -> contexto (área + conhecimento
relevante) -> prompt. A geração do texto BDD em si acontece na conversa em
que este pipeline está rodando, não por chamada de API dentro deste módulo
— quem gerou o texto chama `finalizar_caso_teste()` para validar.

A versão original também registrava métricas (tokens, custo, latência) em
Postgres a cada chamada. Aqui isso volta como `core/gerenciadores/metrics.py`,
gravando em `indices/metricas_uso.jsonl` (estimativa por heurística de
caracteres, não contagem exata da API) — sem banco de dados.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from core.pontes.cache_manager import CacheManager
from core.orquestradores.context_manager import ContextoTarefa, montar_contexto
from core.gerenciadores.prompt_builder import ContextoPrompt, montar_prompt, selecionar_modulos
from core.gerenciadores.router import RotaIdentificada, rotear
from core.gerenciadores.test_validator import validar_saida_bdd
from core.gerenciadores.metrics import RegistroUso, estimar_tokens, registrar_uso
from core.gerenciadores.logger import registrar_log

_PROCESSO = "orchestrator"


def _contar_criterios_aceite(description: str | None) -> int | None:
    """Heurística: conta bullets ('- ...') na seção 'Critérios de Aceite' da
    description do Jira. Usada só como piso mínimo de cobertura para o
    validador — não precisa ser perfeita."""
    if not description:
        return None
    marcador = re.search(r"crit[ée]rios de aceite", description, re.IGNORECASE)
    if not marcador:
        return None
    trecho = description[marcador.end():]
    linhas = trecho.split("\n")
    total = 0
    for linha in linhas:
        linha_limpa = linha.strip()
        if linha_limpa == "---":
            break
        if linha_limpa.startswith("- "):
            total += 1
    return total or None


@dataclass
class ResultadoOrquestracao:
    rota: RotaIdentificada
    veio_do_cache: bool
    mensagem: str


@dataclass
class PromptCasoTeste:
    contexto_tarefa: ContextoTarefa
    prompt: str
    minimo_casos: int | None
    modulos: list[str]


class Orchestrator:
    def __init__(self, cache: CacheManager | None = None):
        self.cache = cache or CacheManager()

    def processar(self, texto_solicitacao: str) -> ResultadoOrquestracao:
        rota = rotear(texto_solicitacao)

        cache_key = texto_solicitacao.strip().lower()
        if self.cache.has("orchestrator", cache_key):
            valor = self.cache.get("orchestrator", cache_key)
            registrar_log(_PROCESSO, f"processar(): cache hit (etapa={rota.etapa}, contexto={rota.contexto})")
            return ResultadoOrquestracao(rota=rota, veio_do_cache=True, mensagem=valor)

        mensagem = (
            "Pipeline completo (Jira, busca de conhecimento, Claude) ainda não "
            "implementado. Etapa identificada: "
            f"{rota.etapa or 'não identificada'}. Contexto identificado: "
            f"{rota.contexto or 'não identificado'}."
        )
        self.cache.set("orchestrator", cache_key, mensagem)
        return ResultadoOrquestracao(rota=rota, veio_do_cache=False, mensagem=mensagem)

    def preparar_prompt_caso_teste(self, chave_jira: str) -> PromptCasoTeste:
        """Metade local do pipeline: Jira -> contexto -> prompt.

        Não chama o Claude. O texto BDD é gerado por quem está conduzindo
        esta conversa, a partir do `prompt` retornado aqui, e depois passa
        por `finalizar_caso_teste()`.
        """
        contexto_tarefa = montar_contexto(chave_jira)

        modulos = selecionar_modulos(
            area=contexto_tarefa.area,
            tem_jira=True,
            gerar_bdd=True,
        )
        prompt = montar_prompt(
            modulos,
            ContextoPrompt(
                jira_campos=contexto_tarefa.issue.campos,
                trechos_conhecimento=contexto_tarefa.trechos_conhecimento,
            ),
        )

        minimo_casos = _contar_criterios_aceite(contexto_tarefa.issue.campos.get("description"))

        registrar_log(
            _PROCESSO,
            f"{chave_jira}: prompt preparado (área={contexto_tarefa.area}, "
            f"{len(prompt)} chars, mínimo {minimo_casos} caso(s))",
        )

        return PromptCasoTeste(
            contexto_tarefa=contexto_tarefa, prompt=prompt, minimo_casos=minimo_casos, modulos=modulos
        )

    def finalizar_caso_teste(self, preparo: PromptCasoTeste, texto_bdd: str) -> str:
        """Valida o texto BDD já gerado para o prompt de `preparo` e registra
        a métrica de uso desta chamada (ver `core/gerenciadores/metrics.py`)."""
        resultado_validacao = validar_saida_bdd(texto_bdd, minimo_casos=preparo.minimo_casos)
        if not resultado_validacao.ok:
            print(f"[orchestrator] AVISO: saída de {preparo.contexto_tarefa.issue.chave} com problemas de formato:")
            for erro in resultado_validacao.erros:
                print(f"  - {erro}")
        for aviso in resultado_validacao.avisos:
            print(f"[orchestrator] AVISO: {aviso}")

        registrar_uso(
            RegistroUso(
                chave_jira=preparo.contexto_tarefa.issue.chave,
                area=preparo.contexto_tarefa.area,
                modulos=preparo.modulos,
                prompt_chars=len(preparo.prompt),
                prompt_tokens_estimados=estimar_tokens(preparo.prompt),
                saida_chars=len(texto_bdd),
                saida_tokens_estimados=estimar_tokens(texto_bdd),
                casos_gerados=resultado_validacao.casos_encontrados,
            )
        )

        registrar_log(
            _PROCESSO,
            f"{preparo.contexto_tarefa.issue.chave}: finalizado "
            f"(ok={resultado_validacao.ok}, {resultado_validacao.casos_encontrados} caso(s))",
        )

        return texto_bdd
