"""EUDR compliance search tool."""

from __future__ import annotations

from typing import Any


def eudr_search(query: str, user_id: str, top_k: int = 5) -> list[dict[str, Any]]:
    return [{"source": "eudr_doc", "score": 0.9, "text": f"EUDR info for: {query}", "user_id": user_id}][:top_k]
