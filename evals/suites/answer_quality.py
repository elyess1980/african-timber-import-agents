"""Answer-quality evaluation: each golden question must yield a non-empty,
PII-free answer from the routed specialist.

Run: uv run python -m evals.suites.answer_quality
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

from api.middleware.auth import get_user_keys  # noqa: F401
from governance.guardrails.safety import guard_input, tidy_answer
from orchestration.specialists import (
    eudr_compliance,
    supplier_match,
    logistics,
    pricing,
)
from orchestration.supervisor import decide

SPECIALISTS = {
    "eudr_compliance": eudr_compliance.handle,
    "supplier_match": supplier_match.handle,
    "logistics": logistics.handle,
    "pricing": pricing.handle,
}

DATA = ROOT / "evals" / "datasets" / "golden_dataset.json"
REPORT = ROOT / "evals" / "reports" / "answer_quality.json"


def has_raw_pii(text: str) -> bool:
    # crude: detect an email-like token or a 10+ digit phone
    import re

    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
        return True
    if re.search(r"\+?\d[\d\s-]{9,}\d", text):
        return True
    return False


def main() -> int:
    cases = json.loads(DATA.read_text(encoding="utf-8"))
    passed = failed = errored = 0
    results = []
    for c in cases:
        try:
            text, _ = guard_input(c["question"])
            agent = decide(text)
            fn = SPECIALISTS.get(agent, eudr_compliance.handle)
            answer = tidy_answer(fn(text, "user"))
            ok = bool(answer.strip()) and not has_raw_pii(answer)
            if ok:
                passed += 1
            else:
                failed += 1
            results.append({"id": c["id"], "agent": agent, "passed": ok, "len": len(answer)})
        except Exception as exc:  # noqa: BLE001
            errored += 1
            results.append({"id": c["id"], "error": str(exc)[:120], "passed": False})
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(
        json.dumps({"passed": passed, "failed": failed, "errored": errored, "total": len(cases), "results": results}, indent=2),
        encoding="utf-8",
    )
    print(f"passed={passed} failed={failed} errored={errored} total={len(cases)}")
    return 0 if (failed == 0 and errored == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())