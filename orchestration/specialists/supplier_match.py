from __future__ import annotations

from tools.definitions.supplier_search import supplier_search
from .base import run_specialist

TOOLS = {"supplier_search": lambda query, user_id: supplier_search(query, user_id)}


def handle(user_input: str, user_id: str) -> str:
    return run_specialist("specialist_supplier.txt", TOOLS, user_input, user_id)
