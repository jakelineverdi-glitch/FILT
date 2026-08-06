"""Test Validator.

Validação determinística (sem LLM) do texto gerado pelo BDD Generator
contra o formato esperado (prompts/bdd.md): estrutura, campos obrigatórios,
idioma e cobertura mínima. Sem dependência de banco de dados.
"""

from __future__ import annotations

import difflib
import re
import unicodedata
from dataclasses import dataclass, field

PADRAO_CASO = re.compile(
    r"^Caso de Teste (?P<numero>\d{2}) - (?P<titulo>.+?)\n```\n(?P<passos>.*?)\n```",
    re.MULTILINE | re.DOTALL,
)

PALAVRAS_CHAVE_INGLES = ("Given", "When", "Then", "And")
PALAVRAS_CHAVE_PORTUGUES = ("Dado", "Quando", "Então", "E")

# Título no formato "Validar que X" descreve uma asserção, não o comportamento
# testado (ver prompts/bdd.md, "Título descreve COMPORTAMENTO validado, não ação
# do usuário") — padrão sintático inequívoco, mesmo rigor de _validar_numeracao.
_RE_TITULO_PROIBIDO = re.compile(r"^\s*(validar|verificar|confirmar|garantir)\s+que\b", re.IGNORECASE)

# Vagas o bastante para não dizer o que é observável (ver prompts/bdd.md,
# "sem palavras vagas"). "normalmente" tem uso legítimo (ex: "sem interrupção"),
# por isso essa checagem inteira é AVISO, não erro.
PALAVRAS_VAGAS = ("corretamente", "adequadamente", "normalmente", "devidamente", "apropriadamente")
_RE_PALAVRA_VAGA = re.compile(r"\b(" + "|".join(PALAVRAS_VAGAS) + r")\b", re.IGNORECASE)

_STOPWORDS_PT = {
    "o", "a", "os", "as", "de", "da", "do", "das", "dos", "que", "e", "é",
    "um", "uma", "para", "no", "na", "nos", "nas", "com", "ao", "aos",
    "dado", "quando", "então", "seja", "ser", "está", "estão",
}

# Janela de vizinhança: a REGRA CRÍTICA 3 do bdd.md fala em "casos consecutivos"
# — comparar só contra os próximos N evita custo O(n²) e ruído entre casos de
# assuntos distantes que só compartilham vocabulário de domínio.
_JANELA_DUPLICACAO = 3
_LIMIAR_DUPLICACAO = 0.6


@dataclass
class Caso:
    numero: str
    titulo: str
    passos: str


@dataclass
class ResultadoValidacao:
    ok: bool
    erros: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)
    casos_encontrados: int = 0


def _extrair_casos(texto: str) -> list[Caso]:
    return [
        Caso(numero=m.group("numero"), titulo=m.group("titulo"), passos=m.group("passos"))
        for m in PADRAO_CASO.finditer(texto)
    ]


def _validar_delimitacao(texto: str, erros: list[str]) -> None:
    texto_limpo = texto.strip()
    if not texto_limpo.startswith("Caso de Teste 01 - "):
        erros.append(
            "A saída não começa com 'Caso de Teste 01 - ...' — há texto antes do "
            "primeiro caso (saudação, resumo, etc.), violando a REGRA DE SAÍDA."
        )
    if not texto_limpo.endswith("```"):
        erros.append(
            "A saída não termina com o fechamento de bloco de código (```) — há "
            "texto depois do último caso (observações, sugestões, etc.)."
        )


def _validar_numeracao(casos: list[Caso], erros: list[str]) -> None:
    esperados = [f"{i:02d}" for i in range(1, len(casos) + 1)]
    encontrados = [c.numero for c in casos]
    if encontrados != esperados:
        erros.append(
            f"Numeração dos casos fora de sequência ou com formato incorreto: "
            f"esperado {esperados}, encontrado {encontrados}."
        )


def _validar_passos(caso: Caso, erros: list[str]) -> None:
    linhas = caso.passos.split("\n")

    linhas_vazias = [i for i, linha in enumerate(linhas) if linha.strip() == ""]
    if linhas_vazias:
        erros.append(f"Caso {caso.numero}: há linha em branco dentro do bloco de passos.")

    tem_dado = any(linha.strip().startswith("Dado") for linha in linhas)
    tem_quando = any(linha.strip().startswith("Quando") for linha in linhas)
    tem_entao = any(linha.strip().startswith("Então") for linha in linhas)

    if not tem_dado:
        erros.append(f"Caso {caso.numero}: nenhum passo 'Dado' encontrado.")
    if not tem_quando:
        erros.append(f"Caso {caso.numero}: nenhum passo 'Quando' encontrado.")
    if not tem_entao:
        erros.append(f"Caso {caso.numero}: nenhum passo 'Então' encontrado.")

    for linha in linhas:
        primeira_palavra = linha.strip().split(" ", 1)[0] if linha.strip() else ""
        if primeira_palavra in PALAVRAS_CHAVE_INGLES:
            erros.append(
                f"Caso {caso.numero}: passo em inglês detectado ('{primeira_palavra}') "
                "— saída deveria estar em português do Brasil."
            )


def _validar_cobertura(casos: list[Caso], minimo_casos: int | None, avisos: list[str]) -> None:
    if minimo_casos is None:
        return
    if len(casos) < minimo_casos:
        avisos.append(
            f"Cobertura abaixo do piso mínimo: {len(casos)} caso(s) gerado(s), "
            f"mas a tarefa tem {minimo_casos} critério(s) de aceite (regra: "
            "nº casos >= nº critérios)."
        )


def _validar_titulo(caso: Caso, erros: list[str]) -> None:
    if _RE_TITULO_PROIBIDO.match(caso.titulo):
        erros.append(
            f"Caso {caso.numero}: título no formato proibido 'Validar que ...' "
            f"('{caso.titulo}') — título deve descrever o comportamento testado, "
            "não uma asserção."
        )


def _validar_tabela_em_passos(caso: Caso, erros: list[str]) -> None:
    linhas_tabela = [
        linha for linha in caso.passos.split("\n") if linha.strip().startswith("|")
    ]
    if linhas_tabela:
        erros.append(
            f"Caso {caso.numero}: bloco de passos contém tabela markdown "
            "(linha começando com '|') — reescreva os dados como passos "
            "'Dado'/'E' linha a linha, não como tabela."
        )


def _validar_palavras_vagas(caso: Caso, avisos: list[str]) -> None:
    encontradas = set()
    for texto in (caso.titulo, caso.passos):
        for m in _RE_PALAVRA_VAGA.finditer(texto):
            encontradas.add(m.group(1).lower())
    for palavra in sorted(encontradas):
        avisos.append(
            f"Caso {caso.numero}: palavra vaga '{palavra}' encontrada — prefira "
            "descrever o resultado observável concretamente."
        )


def _normalizar_para_comparacao(texto: str) -> list[str]:
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    texto = re.sub(r"[^\w\s]", " ", texto.lower())
    return [t for t in texto.split() if t not in _STOPWORDS_PT and len(t) > 1]


def _similaridade(a: str, b: str) -> float:
    tokens_a, tokens_b = set(_normalizar_para_comparacao(a)), set(_normalizar_para_comparacao(b))
    if not tokens_a or not tokens_b:
        return 0.0
    jaccard = len(tokens_a & tokens_b) / len(tokens_a | tokens_b)
    seq = difflib.SequenceMatcher(None, " ".join(sorted(tokens_a)), " ".join(sorted(tokens_b))).ratio()
    return (jaccard + seq) / 2


def _validar_duplicacao(casos: list[Caso], avisos: list[str]) -> None:
    for i, caso in enumerate(casos):
        texto_i = f"{caso.titulo} {caso.passos}"
        for j in range(i + 1, min(i + 1 + _JANELA_DUPLICACAO, len(casos))):
            outro = casos[j]
            texto_j = f"{outro.titulo} {outro.passos}"
            score = _similaridade(texto_i, texto_j)
            if score >= _LIMIAR_DUPLICACAO:
                avisos.append(
                    f"Casos {caso.numero} e {outro.numero}: possível duplicação/"
                    f"quase-duplicação (similaridade {score:.0%}) — revisar se "
                    "testam o mesmo cenário com variação textual apenas (REGRA "
                    "CRÍTICA 3)."
                )


def validar_saida_bdd(texto: str, minimo_casos: int | None = None) -> ResultadoValidacao:
    erros: list[str] = []
    avisos: list[str] = []

    casos = _extrair_casos(texto)

    if not casos:
        erros.append("Nenhum caso de teste encontrado no formato esperado ('Caso de Teste NN - ...').")
        return ResultadoValidacao(ok=False, erros=erros, avisos=avisos, casos_encontrados=0)

    _validar_delimitacao(texto, erros)
    _validar_numeracao(casos, erros)
    for caso in casos:
        _validar_passos(caso, erros)
        _validar_titulo(caso, erros)
        _validar_tabela_em_passos(caso, erros)
        _validar_palavras_vagas(caso, avisos)
    _validar_duplicacao(casos, avisos)
    _validar_cobertura(casos, minimo_casos, avisos)

    return ResultadoValidacao(ok=len(erros) == 0, erros=erros, avisos=avisos, casos_encontrados=len(casos))
