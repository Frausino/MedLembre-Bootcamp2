"""Camada de persistência: leitura e escrita de medicamentos em JSON."""

import json
from pathlib import Path

DEFAULT_FILE = Path.home() / ".medlembre_data.json"


def load(filepath: Path = DEFAULT_FILE) -> list[dict]:
    """Carrega lista de medicamentos do arquivo JSON."""
    if not filepath.exists():
        return []
    with filepath.open("r", encoding="utf-8") as f:
        return json.load(f)


def save(medications: list[dict], filepath: Path = DEFAULT_FILE) -> None:
    """Persiste lista de medicamentos no arquivo JSON."""
    with filepath.open("w", encoding="utf-8") as f:
        json.dump(medications, f, ensure_ascii=False, indent=2)
