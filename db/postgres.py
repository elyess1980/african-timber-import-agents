"""PostgreSQL helpers."""

from __future__ import annotations

import os
from contextlib import contextmanager

import psycopg
from psycopg.rows import dict_row


def database_url() -> str:
    url = os.getenv("DATABASE_URL", "postgresql://app:app@localhost:5432/timber")
    return url.replace("postgresql+psycopg://", "postgresql://")


@contextmanager
def get_conn():
    conn = psycopg.connect(database_url(), row_factory=dict_row)
    try:
        yield conn
    finally:
        conn.close()


def run_migration(sql: str) -> None:
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()
