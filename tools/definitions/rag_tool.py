"""RAG retrieval tool with screening."""

from __future__ import annotations

from governance.guardrails.safety import screen_retrieved


def rag_search(query: str, docs: list[dict], min_score: float = 0.3) -> list[dict]:
    return screen_retrieved(docs, min_score=min_score)
