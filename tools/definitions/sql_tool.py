"""Parameterized SQL with column allow-list (scaffold)."""

from __future__ import annotations

ALLOWED_COLUMNS = {"id", "name", "country", "species", "price"}


def build_select(columns: list[str], table: str) -> str:
    cols = [c for c in columns if c in ALLOWED_COLUMNS]
    if not cols:
        raise ValueError("no allowed columns")
    return f"SELECT {', '.join(cols)} FROM {table}"
