"""Knowledge Manager.

Fatia conhecimento acumulado em um único markdown por área em arquivos
pequenos por assunto, e monta um índice simples por termo. Sem dependência
de banco de dados — a versão original também carregava cada rotina em
`knowledge_chunks` (Postgres); essa função foi removida aqui.
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

CABECALHO_ROTINA = re.compile(r"^## (.+)$", re.MULTILINE)


@dataclass
class RotinaFatiada:
    rotina: str
    slug: str
    conteudo: str


def _normalizar(texto: str) -> str:
    texto_normalizado = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return texto_normalizado.lower()


def slug(texto: str) -> str:
    """Converte um título de rotina em um nome de arquivo seguro (trunca em
    parênteses/colchetes, para não gerar nomes de arquivo gigantes)."""
    texto_normalizado = _normalizar(texto)
    texto_normalizado = re.split(r"[(\[]", texto_normalizado)[0]
    texto_normalizado = re.sub(r"[^a-z0-9]+", "_", texto_normalizado)
    return texto_normalizado.strip("_")


def fatiar_conhecimento_md(caminho: Path) -> list[RotinaFatiada]:
    """Divide um conhecimento.md em uma lista de rotinas, por cabeçalho `##`.

    Retorna lista vazia se o arquivo não tiver nenhum cabeçalho `##`.
    """
    texto = caminho.read_text(encoding="utf-8")

    cabecalhos = list(CABECALHO_ROTINA.finditer(texto))
    if not cabecalhos:
        return []

    rotinas: list[RotinaFatiada] = []
    for i, match in enumerate(cabecalhos):
        titulo = match.group(1).strip()
        inicio_conteudo = match.end()
        fim_conteudo = cabecalhos[i + 1].start() if i + 1 < len(cabecalhos) else len(texto)
        conteudo = texto[inicio_conteudo:fim_conteudo].strip()
        rotinas.append(RotinaFatiada(rotina=titulo, slug=slug(titulo), conteudo=conteudo))

    return rotinas


def escrever_arquivo_rotina(contextos_root: Path, area: str, rotina_fatiada: RotinaFatiada) -> Path:
    pasta = contextos_root / area
    pasta.mkdir(parents=True, exist_ok=True)
    caminho = pasta / f"{rotina_fatiada.slug}.md"
    caminho.write_text(
        f"# {rotina_fatiada.rotina}\n\n{rotina_fatiada.conteudo}\n",
        encoding="utf-8",
    )
    return caminho


def montar_indice(area: str, rotinas: list[RotinaFatiada]) -> dict[str, str]:
    """Mapeia palavras do título de cada rotina para o caminho do arquivo."""
    indice: dict[str, str] = {}
    for r in rotinas:
        caminho_relativo = f"contextos/{area}/{r.slug}.md"
        indice[r.rotina.lower()] = caminho_relativo
        palavras_titulo_completo = re.sub(r"[^a-z0-9]+", " ", _normalizar(r.rotina)).split()
        for palavra in palavras_titulo_completo:
            if len(palavra) > 2:
                indice.setdefault(palavra, caminho_relativo)
    return indice


def adicionar_nota_rotina(contextos_root: Path, area: str, rotina_texto: str, nota: str) -> Path:
    """Acrescenta uma nota a um arquivo de rotina — cria o arquivo se a
    rotina for nova, ou anexa ao final se já existir. Nunca sobrescreve
    conteúdo existente."""
    rotina_slug = slug(rotina_texto)
    pasta = contextos_root / area
    pasta.mkdir(parents=True, exist_ok=True)
    caminho = pasta / f"{rotina_slug}.md"

    if caminho.exists():
        conteudo_atual = caminho.read_text(encoding="utf-8")
        caminho.write_text(conteudo_atual.rstrip("\n") + f"\n{nota}\n", encoding="utf-8")
    else:
        titulo = rotina_texto.strip().capitalize()
        caminho.write_text(f"# {titulo}\n\n{nota}\n", encoding="utf-8")

    return caminho


def atualizar_indice(indices_root: Path, area: str, rotina_texto: str) -> Path:
    """Mescla uma nova entrada de rotina no índice da área — lê o índice
    existente (se houver) e só acrescenta, nunca sobrescreve entradas já
    presentes."""
    rotina_slug = slug(rotina_texto)
    caminho_indice = indices_root / f"indice_{area}.json"

    indice: dict[str, str] = {}
    if caminho_indice.exists():
        indice = json.loads(caminho_indice.read_text(encoding="utf-8"))

    caminho_relativo = f"contextos/{area}/{rotina_slug}.md"
    indice[rotina_texto.lower()] = caminho_relativo
    for palavra in re.sub(r"[^a-z0-9]+", " ", _normalizar(rotina_texto)).split():
        if len(palavra) > 2:
            indice.setdefault(palavra, caminho_relativo)

    indices_root.mkdir(parents=True, exist_ok=True)
    caminho_indice.write_text(json.dumps(indice, ensure_ascii=False, indent=2), encoding="utf-8")
    return caminho_indice
