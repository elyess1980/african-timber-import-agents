"""LLM-as-judge evaluation suite.

Run: uv run python -m evals.suites.llm_as_judge
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

try:
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env", override=False)
except Exception:  # noqa: BLE001
    pass

from orchestration.router import route

DATA = ROOT / "evals" / "datasets" / "golden_dataset.json"
REPORT = ROOT / "evals" / "reports" / "last_run.json"


def main() -> int:
    cases = json.loads(DATA.read_text(encoding="utf-8"))
    passed = failed = errored = 0
    results = []
    for c in cases:
        try:
            r = route(c["question"])
            pred = r.get("next_agent")
            ok = pred == c["expected_agent"]
            if ok:
                passed += 1
            else:
                failed += 1
            results.append({"id": c["id"], "expected": c["expected_agent"], "predicted": pred, "passed": ok})
        except Exception as exc:  # noqa: BLE001
            errored += 1
            results.append({"id": c["id"], "error": str(exc), "passed": False})
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({"passed": passed, "failed": failed, "errored": errored, "results": results}, indent=2), encoding="utf-8")
    print(f"passed={passed} failed={failed} errored={errored} total={len(cases)}")
    return 0 if errored == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
