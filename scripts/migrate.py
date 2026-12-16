"""Run database migrations.

Run: uv run python scripts/migrate.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from db.postgres import run_migration


def main() -> int:
    sql_path = Path(__file__).resolve().parents[1] / "db" / "migrations" / "001_init.sql"
    sql = sql_path.read_text(encoding="utf-8")
    try:
        run_migration(sql)
        print("OK: migration applied")
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
