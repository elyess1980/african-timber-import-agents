"""LangGraph checkpointer factory."""

from __future__ import annotations

import os

from langgraph.checkpoint.memory import MemorySaver


def get_checkpointer():
    """Return a checkpointer. Uses MemorySaver unless USE_POSTGRES_CHECKPOINTER=1."""
    if os.getenv("USE_POSTGRES_CHECKPOINTER") == "1":
        try:
            from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

            return AsyncPostgresSaver.from_conn_string(os.getenv("DATABASE_URL", ""))
        except Exception:  # noqa: BLE001
            pass
    return MemorySaver()
