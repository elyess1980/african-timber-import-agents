"""Check supervisor router schema.

Run: uv run python scripts/check_supervisor.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from orchestration.router import ROUTE_SCHEMA, STRUCTURED_OUTPUT_MODE


def main() -> int:
    print("mode:", STRUCTURED_OUTPUT_MODE)
    assert "intent" in ROUTE_SCHEMA["properties"]
    assert "next_agent" in ROUTE_SCHEMA["properties"]
    assert "reason" in ROUTE_SCHEMA["properties"]
    print("OK: supervisor check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
