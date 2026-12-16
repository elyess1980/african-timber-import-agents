"""Check that required environment variables are present.

Run: uv run python scripts/check_env.py
"""

import os
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)
except Exception:  # noqa: BLE001
    pass

PROVIDER = os.getenv("LLM_PROVIDER", "openai").lower()
if PROVIDER == "groq":
    LLM_KEY = "GROQ_API_KEY"
else:
    LLM_KEY = "OPENAI_API_KEY"

REQUIRED = [LLM_KEY, "DATABASE_URL", "REDIS_URL"]

OPTIONAL = [
    "LLM_PROVIDER",
    "LLM_MODEL",
    "LLM_FALLBACK_MODEL",
    "LLM_JUDGE_MODEL",
    "OPENAI_EMBEDDING_MODEL",
    "APP_ENV",
    "LANGGRAPH_AES_KEY",
    "API_KEYS",
]


def main() -> int:
    missing = [k for k in REQUIRED if not os.getenv(k)]
    print(f"Python: {sys.version.split()[0]}")
    print(f"Platform: {sys.platform}")
    print("Required env:")
    for k in REQUIRED:
        present = bool(os.getenv(k))
        print(f"  {k}: {'OK' if present else 'MISSING'}")
    print("Optional env:")
    for k in OPTIONAL:
        present = bool(os.getenv(k))
        print(f"  {k}: {'set' if present else 'unset'}")
    if missing:
        print(f"FAIL: missing required env vars: {missing}")
        return 1
    print("OK: environment check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
