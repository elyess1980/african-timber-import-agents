"""Document ingestion pipeline (scaffold)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass
class Chunk:
    text: str
    source: str
    score: float = 0.0


def parse_document(raw: str) -> str:
    return raw.strip()


def chunk_text(text: str, size: int = 500, overlap: int = 50) -> list[str]:
    chunks: list[str] = []
    if not text:
        return chunks
    start = 0
    n = len(text)
    while start < n:
        end = min(start + size, n)
        chunks.append(text[start:end])
        if end >= n:
            break
        start = end - overlap
    return chunks


def to_chunks(text: str, source: str) -> list[Chunk]:
    return [Chunk(text=c, source=source) for c in chunk_text(text)]
