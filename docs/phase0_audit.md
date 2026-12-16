# Phase 0 Audit

## Summary
- Project: african-timber-import-agent
- Users: European timber importers
- LLM: Groq (openai/gpt-oss-120b primary, openai/gpt-oss-20b fallback/judge)
- Stack: FastAPI, LangGraph, Postgres+pgvector, Redis
- Deployment: Docker Compose on Windows

## Section 2 (16 fields)
- PROJECT_NAME: african-timber-import-agent
- BUSINESS_OBJECTIVE: Assist European importers of African timber
- USERS: European importers
- LANGUAGES: English
- LLM_PROVIDER: Groq
- PRIMARY_MODEL: openai/gpt-oss-120b
- FALLBACK_MODEL: openai/gpt-oss-20b
- JUDGE_MODEL: openai/gpt-oss-20b
- VECTOR_STORE: pgvector
- EMBEDDING_MODEL: text-embedding-3-small
- RELATIONAL_STORE: PostgreSQL 16
- CACHE: Redis
- EXTERNAL_SERVICES: Groq
- DEV_MACHINE: Windows 11 8GB
- DEPLOY_TARGET: Docker Compose
- USER_LANGUAGE: English

## Out of scope (Phase 0)

- Multi-tenancy and SaaS billing (mono-tenant v1, SKIP).
- Multi-tenant login with JWT or OAuth 2.0 (API key only).
- Kubernetes, autoscaling, load balancing (single Docker Compose instance).
- Multimodal input, fine-tuning, self-hosted GPU models (hosted Groq API).
- MCP servers, A2A protocol, file uploads to S3 (no validated need).
- Selling and commercial release checks (section 8.3) until a sale is planned.

## 160-Concept Audit

Counts: BUILD 58, LATER 63, SKIP 30, LEARN 9. Total 160.

### BUILD and LATER (table)

| # | Concept | Label | Reason/Trigger |
|---|---|---|---|
| 1 | Tokenization | BUILD | Needed for prompt sizing. |
| 4 | Context Windows | BUILD | Token budget enforcement. |
| 6 | Temperature and Top-p | BUILD | LLM sampling settings. |
| 7 | System Prompts | BUILD | Specialist prompts versioned. |
| 8 | Few-shot Prompting | LATER | Trigger: accuracy < 90%. |
| 9 | Chain of Thought | LATER | Trigger: reasoning errors. |
| 11 | Structured Outputs | BUILD | Supervisor json_schema. |
| 12 | Prompt Caching | LATER | Trigger: cost > budget. |
| 13 | Token Pricing | BUILD | Cost per request tracked. |
| 14 | Hallucinations | BUILD | Guardrails + citations. |
| 21 | Embeddings | BUILD | text-embedding-3-small. |
| 22 | Cosine Similarity | BUILD | Vector search. |
| 23 | Chunking Strategies | BUILD | Ingestion pipeline. |
| 24 | Vector Databases | BUILD | pgvector. |
| 25 | pgvector | BUILD | Postgres extension. |
| 26 | HNSW Indexes | LATER | Trigger: >100k chunks. |
| 27 | Metadata Filtering | BUILD | Source filtering. |
| 28 | BM25 Keyword Search | LATER | Trigger: recall < 0.8. |
| 29 | Hybrid Search | LATER | Trigger: recall < 0.8. |
| 30 | Reranking | LATER | Trigger: precision < 0.8. |
| 31 | Query Rewriting | LATER | Trigger: low recall. |
| 33 | Contextual Retrieval | LATER | Trigger: recall < 0.8. |
| 34 | Parent-Child Chunking | LATER | Trigger: context loss. |
| 35 | Document Parsing | BUILD | Ingestion pipeline. |
| 36 | Citations | BUILD | Answer includes sources. |
| 38 | Agentic RAG | LATER | Trigger: multi-hop queries. |
| 39 | Recall@k | BUILD | Eval metric. |
| 40 | MRR and nDCG | LATER | Trigger: quality eval. |
| 41 | Tool Calling | BUILD | Specialists use tools. |
| 42 | The Agent Loop | BUILD | tool_loop.py. |
| 43 | ReAct Pattern | BUILD | Tool loop. |
| 44 | Planning | LATER | Trigger: multi-step failures. |
| 45 | Reflection | LATER | Trigger: quality issues. |
| 46 | Short-term Memory | BUILD | State per turn. |
| 47 | Long-term Memory | LATER | Trigger: user demand. |
| 50 | Agent Skills | LATER | Trigger: reuse demand. |
| 51 | Multi-agent Handoffs | BUILD | Supervisor routing. |
| 52 | Orchestrator-Worker Pattern | BUILD | Supervisor + specialists. |
| 53 | LangGraph | BUILD | StateGraph. |
| 55 | State and Checkpoints | BUILD | MemorySaver dev. |
| 56 | Human in the Loop | BUILD | Approval gate. |
| 57 | Context Engineering | LATER | Trigger: token overflow. |
| 58 | Context Compaction | LATER | Trigger: token overflow. |
| 59 | Stop Conditions | BUILD | Max iterations. |
| 61 | Model Routing | BUILD | Supervisor routes. |
| 62 | Model Fallbacks | BUILD | Groq fallback model. |
| 63 | Semantic Caching | LATER | Trigger: cost > budget. |
| 64 | Prefix Caching | LATER | Trigger: cost > budget. |
| 65 | Token Budgets | BUILD | Context window management. |
| 66 | Streaming Responses | LATER | Trigger: UX demand. |
| 67 | Time to First Token | LATER | Trigger: latency SLA. |
| 74 | Batch Inference | LATER | Trigger: offline jobs. |
| 75 | Async Job Pipelines | LATER | Trigger: background jobs. |
| 76 | Provider Rate Limits | BUILD | Backoff + failover. |
| 79 | Context Window Management | BUILD | Token budgets. |
| 80 | Cost Optimization | LATER | Trigger: cost > budget. |
| 81 | REST APIs | BUILD | FastAPI endpoints. |
| 82 | HTTP and Status Codes | BUILD | API responses. |
| 83 | Async and Await | BUILD | Async handlers. |
| 84 | Streaming with SSE | LATER | Trigger: UX demand. |
| 89 | Database Indexing | LATER | Trigger: slow queries. |
| 90 | Transactions and ACID | LATER | Trigger: multi-write. |
| 91 | Caching with Redis | BUILD | Redis cache. |
| 93 | Background Jobs | LATER | Trigger: async tasks. |
| 94 | Rate Limiting | BUILD | Middleware added. |
| 95 | Idempotency Keys | BUILD | Webhook idempotency. |
| 96 | Retries with Backoff | BUILD | LLM failover. |
| 98 | Pagination | LATER | Trigger: large lists. |
| 99 | Input Validation with Pydantic | BUILD | Schemas. |
| 100 | Logging and Monitoring | BUILD | Structlog. |
| 101 | Golden Datasets | BUILD | 24 cases. |
| 102 | Error Analysis | LATER | Trigger: failures. |
| 103 | LLM as a Judge | BUILD | Routing judge. |
| 104 | Pairwise Comparison | LATER | Trigger: quality eval. |
| 105 | Rubric Scoring | LATER | Trigger: quality eval. |
| 106 | Faithfulness | LATER | Trigger: hallucinations. |
| 107 | Answer Relevance | LATER | Trigger: quality eval. |
| 108 | Context Precision | LATER | Trigger: RAG eval. |
| 109 | Tool Call Accuracy | LATER | Trigger: tool errors. |
| 110 | Trajectory Evals | LATER | Trigger: agent errors. |
| 111 | Regression Evals in CI | LATER | Trigger: CI setup. |
| 112 | A/B Testing Prompts | LATER | Trigger: optimization. |
| 113 | Human Labeling | LATER | Trigger: eval gaps. |
| 114 | Synthetic Test Data | LATER | Trigger: data gaps. |
| 115 | Tracing | LATER | Trigger: debugging. |
| 116 | Langfuse | LATER | Trigger: observability. |
| 117 | OpenTelemetry for LLMs | LATER | Trigger: observability. |
| 118 | P95 Latency | LATER | Trigger: SLA. |
| 119 | Cost per Request | BUILD | Tracked. |
| 120 | User Feedback Loops | LATER | Trigger: product growth. |
| 121 | Prompt Injection | BUILD | Input guardrail. |
| 122 | Indirect Prompt Injection | BUILD | Retrieval screening. |
| 123 | Jailbreaks | LATER | Trigger: red team. |
| 125 | Input Guardrails | BUILD | safety.py. |
| 126 | Output Validation | BUILD | tidy_answer. |
| 127 | PII Redaction | BUILD | Placeholders. |
| 128 | Data Leakage | BUILD | No PII to LLM. |
| 129 | Least-privilege Tools | BUILD | Read-only. |
| 130 | Tool Sandboxing | LATER | Trigger: code exec. |
| 131 | Secrets Management | BUILD | .env only. |
| 132 | API Key Rotation | LATER | Trigger: security policy. |
| 133 | Authorization for Agents | LATER | Trigger: multi-user. |
| 134 | Human Approval for Actions | BUILD | Approval gate. |
| 135 | Content Moderation | LATER | Trigger: abuse. |
| 136 | Data Poisoning | LATER | Trigger: RAG abuse. |
| 137 | Access Control in RAG | LATER | Trigger: multi-user. |
| 139 | Audit Logging | BUILD | Correlation logs. |
| 140 | Red Teaming | LATER | Trigger: pre-launch. |
| 141 | Docker | BUILD | Dockerfile. |
| 142 | Docker Compose | BUILD | compose file. |
| 144 | CI/CD Pipelines | LATER | Trigger: team growth. |
| 145 | GitHub Actions | LATER | Trigger: CI setup. |
| 146 | Eval Gates in CI | LATER | Trigger: CI setup. |
| 147 | Environment Configs | BUILD | .env.example. |
| 148 | Infrastructure as Code | LATER | Trigger: scale. |
| 155 | Feature Flags | LATER | Trigger: experiments. |
| 156 | Prompt Versioning | BUILD | Versioned prompts. |
| 157 | Model Versioning | LATER | Trigger: model changes. |
| 158 | Health Checks | BUILD | /health. |
| 159 | Alerts and Dashboards | LATER | Trigger: ops. |
| 160 | Rollbacks | LATER | Trigger: deploy failures. |

### SKIP and LEARN (compact list)

- 2. Transformer Architecture — LEARN: Conceptual background.
- 3. Self-Attention — LEARN: Conceptual background.
- 5. KV Cache — LEARN: Conceptual background.
- 10. Reasoning Models — SKIP: Using chat models only.
- 15. Multimodal Inputs — SKIP: Text-only agent.
- 16. Fine-tuning with LoRA — SKIP: Prompting+RAG first.
- 17. QLoRA — SKIP: Not needed v1.
- 18. Quantization — SKIP: Hosted API.
- 19. Distillation — SKIP: Not needed v1.
- 20. Open vs Closed Models — LEARN: Conceptual background.
- 32. HyDE — SKIP: Not needed v1.
- 37. GraphRAG — SKIP: Not needed v1.
- 48. MCP Servers — SKIP: No MCP v1.
- 49. MCP Clients — SKIP: No MCP v1.
- 54. OpenAI Agents SDK — SKIP: Using LangGraph.
- 60. A2A Protocol — SKIP: Not needed v1.
- 68. Throughput vs Latency — LEARN: Conceptual background.
- 69. Inference Serving with vLLM — SKIP: Hosted API.
- 70. Continuous Batching — SKIP: Hosted API.
- 71. PagedAttention — SKIP: Hosted API.
- 72. Speculative Decoding — SKIP: Hosted API.
- 73. GPU vs API Cost — LEARN: Conceptual background.
- 77. Multi-tenant Design — SKIP: Mono-tenant.
- 78. RAG vs Fine-tuning — LEARN: Conceptual background.
- 85. WebSockets — SKIP: Not needed v1.
- 86. Authentication with JWT — SKIP: API key only.
- 87. OAuth 2.0 — SKIP: API key only.
- 88. SQL vs NoSQL — LEARN: Conceptual background.
- 92. Message Queues — SKIP: Not needed v1.
- 97. File Uploads to S3 — SKIP: No uploads.
- 124. OWASP Top 10 for LLMs — LEARN: Conceptual background.
- 138. MCP Server Trust — SKIP: No MCP.
- 143. Kubernetes Basics — SKIP: Compose first.
- 149. Serverless Functions — SKIP: Container first.
- 150. GPU Instances — SKIP: Hosted API.
- 151. Ollama for Local Models — SKIP: Hosted API.
- 152. Autoscaling — SKIP: Single instance.
- 153. Load Balancing — SKIP: Single instance.
- 154. Canary Releases — SKIP: Not needed v1.
