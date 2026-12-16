from __future__ import annotations

from tools.definitions.pricing_search import pricing_search
from .base import run_specialist

TOOLS = {"pricing_search": lambda query, user_id: pricing_search(query, user_id)}


def handle(user_input: str, user_id: str) -> str:
    return run_specialist("specialist_pricing.txt", TOOLS, user_input, user_id)
