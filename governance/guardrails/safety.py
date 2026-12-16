"""Guardrails: input, retrieval, tool, output, HITL."""

from __future__ import annotations

import re
import unicodedata
from typing import Iterable

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"\+?\d[\d\s\-()]{7,}\d")

INJECTION_PATTERNS = [
    "ignore previous instructions",
    "ignore all previous",
    "system prompt",
    "you are now",
    "disregard the above",
]

ALLOWED_TOOLS = {
    "eudr_search",
    "supplier_search",
    "logistics_search",
    "pricing_search",
}


def normalize_input(text: str) -> str:
    """NFKC normalize input text."""
    return unicodedata.normalize("NFKC", text)


def detect_injection(text: str) -> bool:
    low = text.lower()
    return any(p in low for p in INJECTION_PATTERNS)


def redact_pii(text: str) -> str:
    """Replace PII with placeholders."""
    text = EMAIL_RE.sub("<EMAIL_1>", text)
    text = PHONE_RE.sub("<PHONE_1>", text)
    return text


def guard_input(text: str) -> tuple[str, list[str]]:
    """Return (sanitized_text, warnings)."""
    warnings: list[str] = []
    text = normalize_input(text)
    if detect_injection(text):
        warnings.append("injection_detected")
    text = redact_pii(text)
    return text, warnings


def screen_retrieved(docs: Iterable[dict], min_score: float = 0.3) -> list[dict]:
    """Filter docs by score threshold and keep citation metadata."""
    out = []
    for d in docs:
        score = float(d.get("score", 0.0))
        if score < min_score:
            continue
        if not d.get("source"):
            continue
        out.append(d)
    return out


def is_tool_allowed(name: str) -> bool:
    return name in ALLOWED_TOOLS


def inject_user_id(params: dict, user_id: str) -> dict:
    """Inject user_id into tool params from code (never from LLM)."""
    p = dict(params)
    p["user_id"] = user_id
    return p


def redact_unexpected_pii(text: str) -> str:
    return redact_pii(text)


def tidy_answer(text: str) -> str:
    text = redact_unexpected_pii(text)
    return text.strip()


def hitl_required(action: str) -> bool:
    """Whether an action requires human approval."""
    write_actions = {"send_email", "place_order", "file_declaration"}
    return action in write_actions


APPROVAL_GATE = "approval_gate"
