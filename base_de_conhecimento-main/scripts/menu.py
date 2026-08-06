"""Menu de ferramentas do projeto — central de ações que hoje exigem um
comando manual (sincronizar Confluence, gerar índices, ver métricas).

Aberto normalmente via ferramentas.bat (duplo clique), na raiz do projeto.

NOTA: primeira versão deste menu — está marcado como pendente de revisão
em CONTEXTO_PROJETO.md. Adicionar uma opção nova é só acrescentar uma
entrada em OPCOES, apontando pra uma função `acao_*` abaixo.

Uso:
    python scripts/menu.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dotenv import load_dotenv  # noqa: E402

PROJETO_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJETO_ROOT / ".env")


# ============================================================
# CORES E TAMANHO DO CONSOLE (Windows)
# ============================================================

_RESET = "\033[0m"
_NEGRITO = "\033[1m"
_CIANO = "\033[36m"
_AMARELO = "\033[33m"
_VERDE = "\033[32m"
_VERMELHO = "\033[31m"

_LARGURA_PADRAO = 100
_ALTURA_MINIMA = 30
_ALTURA_MAXIMA = 60


def _habilitar_ansi_windows() -> None:
    """No console clássico do Windows (cmd.exe), sequências ANSI (cores)
    só funcionam depois de ligar o processamento de terminal virtual —
    sem isso, os códigos de cor aparecem como texto bruto na tela."""
    if sys.platform != "win32":
        return
    import ctypes

    kernel32 = ctypes.windll.kernel32
    handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
    modo = ctypes.c_uint32()
    if kernel32.GetConsoleMode(handle, ctypes.byref(modo)):
        kernel32.SetConsoleMode(handle, modo.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING


def _redimensionar_console(linhas_necessarias: int, colunas: int = _LARGURA_PADRAO) -> None:
    """Ajusta a janela do console pra caber o conteúdo que está prestes a
    ser exibido (ex: lista de páginas do Confluence pode ter 3 itens ou
    300). Só faz efeito no Windows; em outros sistemas não faz nada."""
    if sys.platform != "win32":
        return
    altura = max(_ALTURA_MINIMA, min(linhas_necessarias, _ALTURA_MAXIMA))
    os.system(f"mode con: cols={colunas} lines={altura} >nul 2>&1")


def _titulo(texto: str) -> str:
    return f"{_NEGRITO}{_CIANO}{texto}{_RESET}"


def _ok(texto: str) -> str:
    return f"{_VERDE}{texto}{_RESET}"


def _aviso(texto: str) -> str:
    return f"{_AMARELO}{texto}{_RESET}"


def _erro(texto: str) -> str:
    return f"{_VERMELHO}{texto}{_RESET}"


# ============================================================
# AÇÕES
# ============================================================

def acao_confluence() -> None:
    from core.orquestradores.confluence_sync import (
        marcar_paginas_removidas,
        sincronizar_paginas,
        verificar_atualizacoes,
    )

    page_id_raiz = os.environ.get("CONFLUENCE_ROOT_PAGE_ID")
    if not page_id_raiz:
        print(_erro("CONFLUENCE_ROOT_PAGE_ID não configurado no .env."))
        return

    print("\nVerificando atualizações no Confluence...\n")
    itens = verificar_atualizacoes(page_id_raiz)

    novas = [i for i in itens if i.situacao == "nova"]
    atualizadas = [i for i in itens if i.situacao == "atualizada"]
    com_erro = [i for i in itens if i.situacao == "erro"]

    # Redimensiona a janela pra caber a listagem inteira (cresce com a
    # quantidade de páginas pendentes, sem passar do limite máximo).
    linhas_lista = len(novas) + len(atualizadas) + len(com_erro)
    _redimensionar_console(linhas_lista + 15)

    if com_erro:
        print(_erro(f"{len(com_erro)} página(s) falharam na verificação (ver logs/confluence_sync.log):"))
        for i in com_erro:
            print(f"  - ID {i.page_id}")
        print()

    if not novas and not atualizadas:
        print(_ok("Nenhuma atualização pendente."))
        return

    if atualizadas:
        print(_aviso(f"{len(atualizadas)} página(s) com atualização disponível:"))
        for i in atualizadas:
            print(f"  - {i.titulo} (ID {i.page_id})")
        print()

    if novas:
        print(_aviso(f"{len(novas)} página(s) nova(s):"))
        for i in novas:
            print(f"  - {i.titulo} (ID {i.page_id})")
        print()

    resposta = input("Deseja atualizar agora? (S/N): ").strip().upper()
    if resposta != "S":
        print(_aviso("Atualização cancelada."))
        return

    total = sincronizar_paginas(itens)
    ids_atuais = {i.page_id for i in itens}
    marcar_paginas_removidas(ids_atuais)

    from scripts.gerar_indice_confluence import gerar_indice as gerar_indice_confluence
    from scripts.gerar_indice_rotinas import gerar_indice as gerar_indice_rotinas

    gerar_indice_confluence()
    gerar_indice_rotinas()

    print(_ok(f"\nAtualização concluída: {total} página(s)."))


def acao_indice_conhecimento() -> None:
    from scripts.gerar_indice_raiz import gerar_indice

    gerar_indice()


def acao_indice_tarefas() -> None:
    from scripts.gerar_indice_tarefas import gerar_indice

    gerar_indice()


def acao_metricas() -> None:
    from scripts.relatorio_metricas import main as relatorio_metricas

    relatorio_metricas()


OPCOES: dict[str, tuple[str, "callable"]] = {
    "1": ("Verificar/atualizar documentação do Confluence", acao_confluence),
    "2": ("Gerar índice de conhecimento (INDICE.md)", acao_indice_conhecimento),
    "3": ("Gerar índice de tarefas (TAREFAS.md)", acao_indice_tarefas),
    "4": ("Relatório de métricas de uso", acao_metricas),
}


def main() -> None:
    _habilitar_ansi_windows()
    _redimensionar_console(len(OPCOES) + 15)

    while True:
        print()
        print(_titulo("=" * 55))
        print(_titulo("  FERRAMENTAS — Base de Conhecimento"))
        print(_titulo("=" * 55))
        for chave, (rotulo, _) in OPCOES.items():
            print(f"{_AMARELO}{chave}{_RESET}. {rotulo}")
        print(f"{_AMARELO}0{_RESET}. Sair")
        print()

        escolha = input("Escolha uma opção: ").strip()

        if escolha == "0":
            break

        item = OPCOES.get(escolha)
        if item is None:
            print(_erro("Opção inválida."))
            continue

        _, funcao = item
        funcao()


if __name__ == "__main__":
    main()
