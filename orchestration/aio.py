"""Async helpers for running coroutines across platforms.

Windows note: the default ProactorEventLoop breaks async psycopg. All entry
points (api, scripts, ingestion, evals) MUST use run_async() instead of
asyncio.run() on Windows.
"""

import asyncio
import sys
from typing import Any, Coroutine


def _make_loop() -> asyncio.AbstractEventLoop:
    if sys.platform == "win32":
        return asyncio.SelectorEventLoop()
    return asyncio.new_event_loop()


def run_async(coro: Coroutine[Any, Any, Any]) -> Any:
    """Run a coroutine to completion and close the loop in finally."""
    loop = _make_loop()
    try:
        asyncio.set_event_loop(loop)
        return loop.run_until_complete(coro)
    finally:
        try:
            loop.run_until_complete(loop.shutdown_asyncgens())
        except Exception:  # noqa: BLE001
            pass
        loop.close()
        asyncio.set_event_loop(None)
