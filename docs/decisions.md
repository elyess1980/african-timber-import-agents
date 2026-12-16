# Decisions (ADR)

## 2026-12-12 — LLM provider: Groq
- Decision: Use Groq (openai/gpt-oss-120b primary, openai/gpt-oss-20b fallback/judge).
- Reason: Hosted API, low cost, OpenAI-compatible client.
- Options rejected: self-hosted vLLM, OpenAI direct (higher cost).
- Consequences: Dependent on Groq availability and rate limits.

## 2026-12-12 — Orchestration: LangGraph
- Decision: Use LangGraph StateGraph with supervisor routing.
- Reason: State/checkpoints, HITL interrupt_before support.
- Options rejected: OpenAI Agents SDK, single-agent loop.
- Consequences: MemorySaver in dev only; persistent checkpointer needed for prod.

## 2026-12-12 — Vector store: pgvector on PostgreSQL 16
- Decision: pgvector extension in Postgres.
- Reason: Single relational store, metadata filtering.
- Consequences: HNSW deferred until >100k chunks.

## 2026-12-12 — Cache: Redis
- Decision: Redis for caching.
- Reason: Simple, Compose-friendly.
- Consequences: Ephemeral cache under cap_drop ALL.

## 2026-12-12 — Deployment: Docker Compose
- Decision: Docker Compose, hardened (non-root, cap_drop ALL, read_only + tmpfs).
- Reason: Monolith first; Kubernetes deferred.
- Consequences: Single instance; no autoscaling.

## 2026-12-12 — Multi-tenancy: SKIP
- Decision: Mono-tenant v1.
- Reason: No validated need for multi-org.
- Consequences: Revisit if multi-org demand appears.

## 2026-12-16 — Adopt MASTER PROMPT V11.5 as project reference
- Decision: Align project tracking and docs with MASTER PROMPT V11.5.
- Reason: User chose V11.5 as the reference mold.
- Consequences: CHECKLIST.md uses the 8 columns of section 12; business rules use the 4.B format; Phase 0 audit lists out-of-scope items.

## 2026-12-16 — HTTPS and network exposure
- Decision: The app binds to 127.0.0.1 only. HTTPS is required before any network exposure.
- Reason: Section 2.2 requires HTTPS for any application exposed on a network.
- Consequences: A TLS reverse proxy or HTTPS terminator is needed before public deployment. Status: local only, not exposed yet.

## 2026-12-16 — Dependency vulnerability check
- Decision: Remove unused `orjson` dependency; run `pip-audit` before each deployment.
- Reason: `pip-audit` found 4 known vulnerabilities in orjson 3.13.0 with no fix version.
- Consequences: Lockfile updated; `pip-audit` now reports no known vulnerabilities.

## 2026-12-16 — RPO and RTO
- Decision: RPO = 1 day (maximum data loss acceptable). RTO = 1 day (maximum downtime acceptable).
- Reason: Values chosen by the user.
- Consequences: Backup and restore must be tested against these targets before claiming READY FOR CONTROLLED PRODUCTION.

## 2026-12-16 — Commercial release checks (section 8.3): SKIP for now
- Decision: Do not run sale-readiness checks until a sale is planned.
- Reason: The project is not offered for sale.
- Consequences: Licenses, support, legal obligations remain open for a future release.

## 2026-12-16 — API versioning: SKIP for now
- Decision: No API versioning while there are no external clients.
- Reason: Section 16 applies only when the API has external clients.
- Consequences: Add versioning before any external client uses the API.
