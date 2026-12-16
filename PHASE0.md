# Phase 0 - Discovery & 160-Concept Audit
Project: african-timber-import-agent

## 5-line architecture summary
1. Multi-agent supervisor + 4 specialists (EUDR compliance, supplier matching, logistics, pricing) on LangGraph with typed read-only tools.
2. RAG over EUDR/supplier/logistics/price documents in pgvector; hosted OpenAI gpt-4o-mini with fallback model.
3. FastAPI with API-key auth, Pydantic v2 schemas, 5 guardrails, structlog, Redis LRU cache.
4. Evals with >=24 golden cases + LLM-as-a-judge; hardened Docker Compose deployment.
5. Windows dev using SelectorEventLoop; 8 GB RAM budget (rerank off, CPU torch, hosted models).

## Section 2 - Project context (filled)
- PROJECT_NAME: african-timber-import-agent
- BUSINESS_OBJECTIVE: Multi-agent AI system that finds solutions for European importers of African wood from Sub-Saharan countries (supplier matching, EUDR compliance, logistics, pricing).
- USERS: European importers; single-tenant; API key auth.
- LANGUAGES: English (technical terms in English); user-facing French.
- LLM_PROVIDER: OpenAI (hosted)
- PRIMARY_MODEL: gpt-4o-mini
- FALLBACK_MODEL: gpt-4o
- JUDGE_MODEL: gpt-4o-mini
- VECTOR_STORE: pgvector (PostgreSQL)
- EMBEDDING_MODEL & DIM: text-embedding-3-small, 1536
- RELATIONAL_STORE: PostgreSQL 16
- CACHE: Redis
- EXTERNAL_SERVICES: EUDR compliance docs (RAG), supplier registry, shipping/logistics feed, price lists (all read-only)
- DEV_MACHINE: Windows 11, PowerShell 5.1, 8 GB RAM
- DEPLOY_TARGET: Docker Compose (local)
- USER_LANGUAGE: French (technical terms in English)
- SPECIALISTS:
  1. eudr_compliance: role=assess EUDR compliance of suppliers/products; action=analyze docs; data=EUDR compliance docs (read); output={compliant:bool, issues:[], citations:[]}; forbidden=write/external; hitl=never
  2. supplier_match: role=match African suppliers to importer needs; action=query registry; data=supplier registry (read); output={suppliers:[{id,name,country,species,capacity,score}]}; forbidden=write; hitl=never
  3. logistics: role=shipping options and lead times; action=query logistics feed; data=shipping/logistics feed (read); output={routes:[{origin,port,destination,lead_days,cost}]}; forbidden=write; hitl=never
  4. pricing: role=price comparison and FX; action=query price lists; data=price lists (read); output={prices:[{species,grade,price_per_m3,currency,source}], comparison}; forbidden=write; hitl=never
  Supervisor: routes only; never answers directly; output={intent,next_agent,reason}; next_agent in specialists or FINISH.

## Tailored folder tree (only BUILD modules)
african-timber-import-agent/
  CLAUDE.md
  README.md
  pyproject.toml
  uv.lock
  .env.example
  .gitignore
  docs/architecture.md
  governance/guardrails/safety.py
  governance/policies/rules.yaml
  prompts/library/supervisor_prompt.py
  prompts/library/specialists_prompts.py
  orchestration/aio.py
  orchestration/graph.py
  orchestration/state.py
  orchestration/router.py
  agents/tool_loop.py
  agents/orchestrator/agent.py
  agents/specialists/eudr_compliance_agent/agent.py
  agents/specialists/supplier_match_agent/agent.py
  agents/specialists/logistics_agent/agent.py
  agents/specialists/pricing_agent/agent.py
  tools/registry.py
  tools/ingestion_pipeline.py
  tools/definitions/*.py
  mcp_servers/
  api/__main__.py
  api/main.py
  api/middleware/auth.py
  api/routes/chat.py
  api/routes/webhooks.py
  api/schemas/request_models.py
  evals/datasets/golden_dataset.json
  evals/suites/llm_as_judge.py
  evals/reports/
  scripts/check_env.py
  scripts/check_llm.py
  scripts/check_supervisor.py
  scripts/check_rag.py
  tests/conftest.py
  tests/fakes.py
  tests/unit/
  tests/integration/
  Dockerfile
  docker-compose.yml
  docker-compose.override.example.yml
  CHECKLIST.md

## BUILD & LATER items (table)
| # | Concept | Status | Reason / trigger |
|---|---------|--------|------------------|
| LLM: Context Windows | BUILD | Token budgeting across agents |
| LLM: Temperature and Top-p | BUILD | Set in model config |
| LLM: System Prompts | BUILD | Versioned XML-wrapped prompts |
| LLM: Few-shot Prompting | BUILD | Specialist prompts |
| LLM: Chain of Thought | BUILD | Agent reasoning steps |
| LLM: Structured Outputs | BUILD | Supervisor json_schema + tool args |
| LLM: Token Pricing | BUILD | Cost per request tracking |
| LLM: Hallucinations | BUILD | Guardrails + citations + judge faithfulness |
| RAG: Embeddings | BUILD | Document/query embedding |
| RAG: Cosine Similarity | BUILD | Vector search |
| RAG: Chunking Strategies | BUILD | EUDR doc ingestion |
| RAG: Vector Databases | BUILD | pgvector |
| RAG: pgvector | BUILD | Chosen store |
| RAG: HNSW Indexes | BUILD | pgvector index |
| RAG: Metadata Filtering | BUILD | Filter by source/date/user |
| RAG: Document Parsing | BUILD | Ingestion pipeline |
| RAG: Citations | BUILD | Output guardrail |
| RAG: Agentic RAG | BUILD | Agents retrieve via tools |
| RAG: Recall@k | BUILD | Eval metric |
| AI Agents: Tool Calling | BUILD | Core |
| AI Agents: The Agent Loop | BUILD | Core |
| AI Agents: ReAct Pattern | BUILD | Specialist loop |
| AI Agents: Planning | BUILD | Supervisor routing |
| AI Agents: Short-term Memory | BUILD | State/checkpoint |
| AI Agents: Multi-agent Handoffs | BUILD | Supervisor -> specialist |
| AI Agents: Orchestrator-Worker Pattern | BUILD | Core architecture |
| AI Agents: LangGraph | BUILD | Orchestration engine |
| AI Agents: State and Checkpoints | BUILD | AsyncPostgresSaver |
| AI Agents: Context Engineering | BUILD | Token budgets |
| AI Agents: Stop Conditions | BUILD | Max iterations |
| AI System Design: Model Routing | BUILD | Primary/fallback |
| AI System Design: Model Fallbacks | BUILD | 429 failover |
| AI System Design: Token Budgets | BUILD | Context management |
| AI System Design: Provider Rate Limits | BUILD | 429 backoff |
| AI System Design: Cost Optimization | BUILD | Cost per request |
| AI System Design: Context Window Management | BUILD | Token budgets |
| Backend: REST APIs | BUILD | FastAPI |
| Backend: HTTP and Status Codes | BUILD | API |
| Backend: Async and Await | BUILD | Async endpoints |
| Backend: Database Indexing | BUILD | Postgres indexes |
| Backend: Transactions and ACID | BUILD | Checkpointer |
| Backend: Caching with Redis | BUILD | Redis LRU |
| Backend: Rate Limiting | BUILD | API limits |
| Backend: Idempotency Keys | BUILD | Webhooks |
| Backend: Retries with Backoff | BUILD | 429 |
| Backend: Pagination | BUILD | API lists |
| Backend: Input Validation with Pydantic | BUILD | v2 schemas extra=forbid |
| Backend: Logging and Monitoring | BUILD | structlog |
| Evals: Golden Datasets | BUILD | >=24 cases |
| Evals: Error Analysis | BUILD | Defect classes |
| Evals: LLM as a Judge | BUILD | Judge suite |
| Evals: Rubric Scoring | BUILD | Judge rubric |
| Evals: Faithfulness | BUILD | Judge metric |
| Evals: Answer Relevance | BUILD | Judge metric |
| Evals: Context Precision | BUILD | Judge metric |
| Evals: Tool Call Accuracy | BUILD | Judge metric |
| Evals: Tracing | BUILD | Basic tracing |
| Evals: OpenTelemetry for LLMs | BUILD | Basic |
| Evals: P95 Latency | BUILD | Measure |
| Evals: Cost per Request | BUILD | Measure |
| AI Security: Prompt Injection | BUILD | Input guardrails |
| AI Security: Indirect Prompt Injection | BUILD | Retrieval screening |
| AI Security: Jailbreaks | BUILD | Input rules |
| AI Security: Input Guardrails | BUILD | 5 guardrails |
| AI Security: Output Validation | BUILD | tidy_answer/redact |
| AI Security: PII Redaction | BUILD | Placeholders |
| AI Security: Data Leakage | BUILD | No PII in logs |
| AI Security: Least-privilege Tools | BUILD | Read-only DB role |
| AI Security: Tool Sandboxing | BUILD | AST sandbox (refuse on Windows) |
| AI Security: Secrets Management | BUILD | .env |
| AI Security: Authorization for Agents | BUILD | User vs reviewer keys |
| AI Security: Access Control in RAG | BUILD | User isolation |
| AI Security: Audit Logging | BUILD | structlog hashed IDs |
| Deployment: Docker | BUILD | Dockerfile |
| Deployment: Docker Compose | BUILD | Compose |
| 

## LATER items (with trigger metric)
- LLM: Reasoning Models - trigger: judge faithfulness/accuracy below target on hard cases
- LLM: Prompt Caching - trigger: cost per request exceeds budget
- RAG: BM25 Keyword Search - trigger: recall@k low on keyword-heavy queries
- RAG: Hybrid Search - trigger: BM25 added
- RAG: Reranking - trigger: precision@k below target (RERANK_ENABLED=false due 8GB RAM)
- RAG: Query Rewriting - trigger: retrieval miss rate high
- RAG: HyDE - trigger: query-document mismatch
- RAG: Contextual Retrieval - trigger: chunk context loss
- RAG: Parent-Child Chunking - trigger: small chunks lack context
- RAG: MRR and nDCG - trigger: need ranking-quality metrics
- AI Agents: Reflection - trigger: error rate high
- AI Agents: Long-term Memory - trigger: cross-session personalization needed
- AI Agents: Agent Skills - trigger: repeated reusable workflows
- AI Agents: Human in the Loop - trigger: write actions added (v1 read-only)
- AI Agents: Context Compaction - trigger: context overflow errors
- AI System Design: Semantic Caching - trigger: cost/latency bottleneck
- AI System Design: Prefix Caching - trigger: provider supports + measured gain
- AI System Design: Streaming Responses - trigger: TTFT UX complaint
- AI System Design: Time to First Token - trigger: measure and optimize
- AI System Design: Batch Inference - trigger: eval/batch jobs
- AI System Design: Async Job Pipelines - trigger: long-running tasks
- Backend: Streaming with SSE - trigger: streaming UX
- Backend: Authentication with JWT - trigger: multi-user/tenancy
- Backend: Message Queues - trigger: async jobs
- Backend: Background Jobs - trigger: long tasks
- Backend: File Uploads to S3 - trigger: doc upload API
- Evals: Pairwise Comparison - trigger: prompt A/B testing
- Evals: Trajectory Evals - trigger: agent regression investigations
- Evals: Regression Evals in CI - trigger: CI pipeline added
- Evals: A/B Testing Prompts - trigger: prompt iteration
- Evals: Human Labeling - trigger: judge calibration
- Evals: Synthetic Test Data - trigger: data gaps
- Evals: Langfuse - trigger: need tracing UI
- Evals: User Feedback Loops - trigger: production usage
- AI Security: API Key Rotation - trigger: ops maturity
- AI Security: Human Approval for Actions - trigger: write actions added
- AI Security: Content Moderation - trigger: user-generated content
- AI Security: Red Teaming - trigger: pre-production
- Deployment: CI/CD Pipelines - trigger: production deploy
- Deployment: GitHub Actions - trigger: CI
- Deployment: Eval Gates in CI - trigger: CI
- Deployment: Infrastructure as Code - trigger: cloud deploy
- Deployment: Feature Flags - trigger: gradual rollout
- Deployment: Alerts and Dashboards - trigger: production

## SKIP items
- LLM: Multimodal Inputs - text-only v1
- LLM: Fine-tuning with LoRA - prompting+RAG first
- LLM: QLoRA - no fine-tuning
- LLM: Quantization - hosted API
- LLM: Distillation - not needed
- RAG: GraphRAG - no graph DB
- AI Agents: MCP Servers - not in v1
- AI Agents: MCP Clients - not in v1
- AI Agents: OpenAI Agents SDK - using LangGraph
- AI Agents: A2A Protocol - no cross-org agents
- AI System Design: Inference Serving with vLLM - hosted API
- AI System Design: Continuous Batching - provider-side
- AI System Design: PagedAttention - provider-side
- AI System Design: Speculative Decoding - provider-side
- AI System Design: Multi-tenant Design - single-tenant v1
- Backend: WebSockets - not needed
- Backend: OAuth 2.0 - API keys v1
- AI Security: MCP Server Trust - no MCP
- Deployment: Kubernetes Basics - compose first
- Deployment: Serverless Functions - not target
- Deployment: GPU Instances - hosted API
- Deployment: Ollama for Local Models - hosted API
- Deployment: Autoscaling - single instance
- Deployment: Load Balancing - single instance
- Deployment: Canary Releases - not v1

## LEARN items (conceptual background)
- LLM: Tokenization
- LLM: Transformer Architecture
- LLM: Self-Attention
- LLM: KV Cache
- LLM: Open vs Closed Models
- AI System Design: Throughput vs Latency
- AI System Design: GPU vs API Cost
- AI System Design: RAG vs Fine-tuning
- Backend: SQL vs NoSQL
- AI Security: OWASP Top 10 for LLMs
- AI Security: Data Poisoning
