"""Cache Manager.

Cache local em arquivo, por namespace (jira, confluence, sql, llm, prompts).
Único ponto de leitura/escrita de cache do projeto — nenhum outro componente
deve tocar em `cache/` diretamente.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

CACHE_ROOT = Path(__file__).resolve().parent.parent.parent / "cache"


class CacheManager:
    def __init__(self, root: Path = CACHE_ROOT):
        self.root = root

    def _path(self, namespace: str, key: str) -> Path:
        safe_key = key.replace("/", "_").replace("\\", "_")
        folder = self.root / namespace
        folder.mkdir(parents=True, exist_ok=True)
        return folder / f"{safe_key}.json"

    def get(self, namespace: str, key: str) -> Any | None:
        path = self._path(namespace, key)
        if not path.exists():
            return None
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)["value"]

    def set(self, namespace: str, key: str, value: Any) -> None:
        path = self._path(namespace, key)
        with path.open("w", encoding="utf-8") as f:
            json.dump({"saved_at": time.time(), "value": value}, f, ensure_ascii=False, indent=2)

    def has(self, namespace: str, key: str) -> bool:
        return self._path(namespace, key).exists()
