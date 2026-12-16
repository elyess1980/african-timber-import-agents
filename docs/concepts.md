# Concepts

The 160-concept audit lives in `docs/phase0_audit.md` (section "160-Concept Audit").
Each concept is labeled BUILD, LATER, SKIP, or LEARN with a reason or trigger.

Summary of counts (from phase0_audit.md):
- BUILD: concepts needed now (tokenization, context windows, structured outputs, embeddings, pgvector, tool calling, agent loop, LangGraph, HITL, guardrails, Docker, etc.).
- LATER: concepts deferred behind a measurable trigger (few-shot if accuracy < 90%, HNSW if >100k chunks, reranking if precision < 0.8, etc.).
- SKIP: not applicable (multimodal, fine-tuning, Kubernetes, MCP, etc.).
- LEARN: conceptual background only.

See `docs/phase0_audit.md` for the full table and triggers.
