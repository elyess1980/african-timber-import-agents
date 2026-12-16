from __future__ import annotations

from tools.definitions.eudr_search import eudr_search
from .base import run_specialist

TOOLS = {"eudr_search": lambda query, user_id: eudr_search(query, user_id)}


def handle(user_input: str, user_id: str) -> str:
    return run_specialist("specialist_eudr.txt", TOOLS, user_input, user_id)
