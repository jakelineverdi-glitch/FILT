"""Conversor de Atlassian Document Format (ADF) para texto plano.

Compartilhado entre jira_adapter.py e confluence_adapter.py — os dois
sistemas usam o mesmo formato de documento rico. Extraído do
jira_adapter.py (antes `_adf_para_texto`, privado ali) para não duplicar
entre os dois adaptadores.
"""

from __future__ import annotations

from typing import Any

_MARCACAO_MIDIA = "[conteúdo visual omitido — ver página/tarefa original]"


def adf_para_texto(node: Any) -> str:
    """Converte um nó (ou lista de nós) do ADF em texto plano.

    Imagem, vídeo e anexo (nós "media"/"mediaSingle"/"mediaGroup") não são
    convertidos — em vez de sumir silenciosamente, deixam uma marcação
    (_MARCACAO_MIDIA), para quem ler o Markdown saber que algo visual foi
    omitido, em vez de um buraco sem explicação no texto.
    """
    if isinstance(node, list):
        partes = [t for t in (adf_para_texto(n) for n in node) if t]
        return "\n".join(partes)

    if not isinstance(node, dict):
        return ""

    tipo = node.get("type")

    if tipo == "text":
        return node.get("text", "")
    if tipo == "hardBreak":
        return "\n"
    if tipo == "rule":
        return "---"
    if tipo in ("media", "mediaSingle", "mediaGroup"):
        return _MARCACAO_MIDIA

    filhos = node.get("content", []) or []

    if tipo == "codeBlock":
        codigo = "".join(adf_para_texto(c) for c in filhos)
        return f"```\n{codigo}\n```"

    if tipo in ("bulletList", "orderedList"):
        itens = [adf_para_texto(c) for c in filhos]
        return "\n".join(f"- {item}" for item in itens if item)

    if tipo in ("paragraph", "heading"):
        return "".join(adf_para_texto(c) for c in filhos)

    # panel, expand, listItem, blockquote, doc, table, tableRow, tableCell,
    # layoutSection, layoutColumn, e qualquer outro tipo não tratado
    # explicitamente: trata como container genérico e desce nos filhos —
    # tolera tipos de nó desconhecidos sem quebrar (ex: macros/extensions
    # específicas do Confluence).
    partes = [adf_para_texto(c) for c in filhos]
    return "\n".join(p for p in partes if p)
