from __future__ import annotations

from tools.definitions.logistics_search import logistics_search
from .base import run_specialist

TOOLS = {"logistics_search": lambda query, user_id: logistics_search(query, user_id)}


def handle(user_input: str, user_id: str) -> str:
    return run_specialist("specialist_logistics.txt", TOOLS, user_input, user_id)
