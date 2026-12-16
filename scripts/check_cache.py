"""Check Redis connectivity.

Run: uv run python scripts/check_cache.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

try:
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)
except Exception:  # noqa: BLE001
    pass

from db.redis_cache import get_client


def main() -> int:
    try:
        c = get_client()
        c.ping()
        print("OK: redis reachable")
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
