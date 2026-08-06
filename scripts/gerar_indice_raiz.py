import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.gerenciadores.logger import registrar_log  # noqa: E402

PROJETO_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_ROOT = PROJETO_ROOT / "knowledge"

# Ver core/pontes/database_helper.py para o motivo: no Windows, sys.stdout
# cai pro codepage cp1252 quando não é console interativo, corrompendo
# mensagens de log acentuadas mesmo vindo corretas.
if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

_PROCESSO = "indice_conhecimento"

# `confluence/` fica de fora: é conteúdo sincronizado (não autoral) e já tem
# seus próprios geradores dedicados (gerar_indice_confluence.py,
# gerar_indice_rotinas.py) — não precisa (nem deve) entrar nesta varredura.
AREAS = [
    ("dominio", "Domínios disponíveis"),
    ("investigacao", "Investigação disponível"),
    ("ferramentas", "Ferramentas disponíveis"),
    ("produto", "Produto disponível"),
    ("testes", "Testes disponíveis"),
    ("conhecimento", "Conhecimento disponível"),
]


def _varrer_area(area_dir: Path) -> dict[str, list[dict[str, str]]]:
    """Mesmo princípio usado para knowledge/dominio/: cada subpasta (ex:
    fiscal, banco_dados) pode ter um indice.md próprio, e cada subpasta dela
    (ex: sped/ecd, banco_dados/schema) também — dois níveis de indice.md."""
    grupos: dict[str, list[dict[str, str]]] = {}

    for grupo_path in sorted(area_dir.glob("*/")):
        if not grupo_path.is_dir():
            continue

        grupo = grupo_path.name
        grupos[grupo] = []

        indice_proprio = grupo_path / "indice.md"
        if indice_proprio.exists():
            caminho_relativo = indice_proprio.relative_to(KNOWLEDGE_ROOT)
            grupos[grupo].append({
                "nome": grupo,
                "caminho": str(caminho_relativo).replace("\\", "/"),
            })

        for indice in sorted(grupo_path.glob("*/indice.md")):
            subgrupo = indice.parent.name
            caminho_relativo = indice.relative_to(KNOWLEDGE_ROOT)
            grupos[grupo].append({
                "nome": subgrupo,
                "caminho": str(caminho_relativo).replace("\\", "/"),
            })

    # Remove grupos sem nenhum indice.md encontrado (pasta existe mas ainda
    # não tem índice próprio nem de subpasta) — não gera entrada vazia.
    return {g: subs for g, subs in grupos.items() if subs}


def gerar_indice() -> None:
    """Varre todas as áreas de knowledge/ (exceto confluence/) e gera
    INDICE.md centralizado — um hub de links, não o conteúdo em si."""

    if not KNOWLEDGE_ROOT.exists():
        print(f"[ERRO] Pasta nao encontrada: {KNOWLEDGE_ROOT}")
        return

    resultado: dict[str, tuple[str, dict[str, list[dict[str, str]]]]] = {}

    for nome_area, titulo_secao in AREAS:
        area_dir = KNOWLEDGE_ROOT / nome_area
        if not area_dir.exists():
            continue
        grupos = _varrer_area(area_dir)
        if grupos:
            resultado[nome_area] = (titulo_secao, grupos)

    if not resultado:
        print("[AVISO] Nenhum indice.md encontrado em nenhuma área de knowledge/.")
        return

    linhas = [
        "# Base de Conhecimento — Índice Centralizado\n",
        "Índice gerado automaticamente. Não editar manualmente.\n",
        "\n",
    ]

    for nome_area, (titulo_secao, grupos) in resultado.items():
        linhas.append(f"## {titulo_secao}\n")
        linhas.append("\n")

        for grupo in sorted(grupos.keys()):
            linhas.append(f"### {grupo.upper()}\n")
            linhas.append("\n")
            for sub in sorted(grupos[grupo], key=lambda x: x["nome"]):
                linhas.append(f"- [{sub['nome'].upper()}]({sub['caminho']})\n")
            linhas.append("\n")

    indice_path = PROJETO_ROOT / "INDICE.md"
    indice_path.write_text("".join(linhas), encoding="utf-8")

    total_grupos = sum(len(grupos) for _, grupos in resultado.values())
    print("[OK] Indice centralizado gerado com sucesso!")
    print(f"  Arquivo: {indice_path}")
    print(f"  Areas encontradas: {len(resultado)} ({total_grupos} grupo(s) no total)")
    for nome_area, (_, grupos) in resultado.items():
        print(f"    - {nome_area}: {len(grupos)} grupo(s)")

    registrar_log(_PROCESSO, f"INDICE.md gerado: {len(resultado)} área(s), {total_grupos} grupo(s)")


if __name__ == "__main__":
    gerar_indice()
