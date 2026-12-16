"""Run all project checks.

Run: uv run python scripts/check_all.py
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(cmd: list[str]) -> int:
    print(f"\n$ {' '.join(cmd)}")
    return subprocess.run(cmd, cwd=ROOT).returncode


def main() -> int:
    rc = 0
    rc |= run([sys.executable, "scripts/check_rag.py"])
    rc |= run([sys.executable, "scripts/check_supervisor.py"])
    rc |= run([sys.executable, "-m", "pytest", "tests/unit/test_guardrails.py", "-q"])
    print("\n" + ("ALL CHECKS PASSED" if rc == 0 else "SOME CHECKS FAILED"))
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
