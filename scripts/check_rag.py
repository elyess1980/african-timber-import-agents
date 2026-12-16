"""Check RAG retrieval screening.

Run: uv run python scripts/check_rag.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.definitions.rag_tool import rag_search


def main() -> int:
    docs = [
        {"source": "eudr", "score": 0.9, "text": "ok"},
        {"source": "low", "score": 0.1, "text": "low"},
        {"text": "no source", "score": 0.9},
    ]
    out = rag_search("q", docs, min_score=0.3)
    print(f"kept {len(out)} docs")
    if len(out) != 1:
        print("FAIL: expected 1 doc")
        return 1
    print("OK: RAG check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
