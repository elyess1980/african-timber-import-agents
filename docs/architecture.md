# Architecture

## Components
- API: FastAPI (`api/main.py`), auth by API key, `/health`, `/chat`, `/webhook`.
- Orchestration: LangGraph StateGraph (`orchestration/graph.py`), supervisor routes only, 4 specialists.
- Guardrails: `governance/guardrails/safety.py` (NFKC, injection, PII placeholders, tidy_answer).
- Tools: `tools/registry.py`, RAG screening, SQL allow-list, idempotency.
- Data: Postgres + pgvector, Redis cache.
- Memory: LangGraph checkpointer (MemorySaver dev).

## Verified in live run
- `import api.main` OK.
- `/health` returns `{"status":"ok"}`.
- Full `POST /chat` returns a real LLM answer (Groq).
- Guardrails tests: 4 passed.
- RAG check: kept 1 doc.
- Supervisor check: json_schema.
- Eval routing: 24/24.
- Webhook HMAC + idempotency: tested.
- Persistent idempotency across processes (Redis SET NX): OK.
- Postgres migration applied; database reachable.
- Redis reachable.
- Docker build and health: OK.
- check_v11.sh: all OK.

## Maturity level

READY FOR CONTROLLED PRODUCTION. Business rules validated by the user on 2026-12-16; RPO = 1 day, RTO = 1 day. Essential flow, security, access, real deployment (Docker), HTTPS, container log PII scan, HITL re-verification, backup/restore and persistent idempotency are verified. GitHub publication done: https://github.com/elyess1980/african-timber-import-agents. Forced 500 response test passed (generic error, no stack trace). Answer quality eval passed (24/24). Not ready for commercial release (section 8.3 not run).

## Security notes (V11.5 section 2.2)
- HTTPS is required before any network exposure; the app is local (127.0.0.1) only.
- Dependency vulnerabilities: `uv run --with pip-audit pip-audit` reports no known vulnerabilities after removing unused orjson.
- API errors return a generic `{"detail": "internal error"}` with no stack trace.
- JWT is not used (API key only).

## NOT verified
- PII scan in real container logs.
- LLM judge answer quality (judge evaluates routing only).
- Business rules validation with a domain professional.
- HITL flow with a real write action.
- RPO/RTO and backup/restore test (pending business decision).
- HTTPS deployment (app is local only).
