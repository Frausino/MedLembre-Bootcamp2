"""Regras de negócio: adicionar, listar, remover e checar medicamentos."""

from __future__ import annotations

import re
from datetime import datetime


TIME_PATTERN = re.compile(r"^\d{2}:\d{2}$")


def validate_time(time_str: str) -> bool:
    """Retorna True se time_str está no formato HH:MM válido."""
    if not TIME_PATTERN.match(time_str):
        return False
    hour, minute = map(int, time_str.split(":"))
    return 0 <= hour <= 23 and 0 <= minute <= 59


def add_medication(
    medications: list[dict],
    name: str,
    dosage: str,
    times: list[str],
) -> dict:
    """
    Adiciona um medicamento à lista.

    Raises:
        ValueError: se nome vazio, dosagem vazia ou algum horário inválido.
    """
    name = name.strip()
    dosage = dosage.strip()

    if not name:
        raise ValueError("Nome do medicamento não pode ser vazio.")
    if not dosage:
        raise ValueError("Dosagem não pode ser vazia.")
    if not times:
        raise ValueError("Informe pelo menos um horário.")
    for t in times:
        if not validate_time(t):
            raise ValueError(f"Horário inválido: '{t}'. Use o formato HH:MM.")

    medication = {
        "id": _next_id(medications),
        "name": name,
        "dosage": dosage,
        "times": sorted(set(times)),
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    medications.append(medication)
    return medication


def remove_medication(medications: list[dict], med_id: int) -> dict:
    """
    Remove medicamento pelo ID.

    Raises:
        ValueError: se ID não encontrado.
    """
    for i, med in enumerate(medications):
        if med["id"] == med_id:
            return medications.pop(i)
    raise ValueError(f"Medicamento com ID {med_id} não encontrado.")


def get_due_now(medications: list[dict], current_time: str | None = None) -> list[dict]:
    """
    Retorna medicamentos cujo horário coincide com current_time (HH:MM).
    Se current_time for None, usa o horário atual do sistema.
    """
    if current_time is None:
        current_time = datetime.now().strftime("%H:%M")
    return [m for m in medications if current_time in m["times"]]


def _next_id(medications: list[dict]) -> int:
    if not medications:
        return 1
    return max(m["id"] for m in medications) + 1
