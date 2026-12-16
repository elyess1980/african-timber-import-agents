"""Supplier search tool."""

from __future__ import annotations

from typing import Any


def supplier_search(query: str, user_id: str, top_k: int = 5) -> list[dict[str, Any]]:
    return [{"id": "s1", "name": "Supplier A", "country": "Cameroon", "species": "Sapele", "score": 0.8, "user_id": user_id}][:top_k]
