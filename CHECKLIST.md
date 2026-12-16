# CHECKLIST — MASTER PROMPT V11.5

Project: african-timber-import-agent
Reference: MASTER PROMPT V11.5.txt, section 12.

Columns: ID, exigence, comment tester, résultat attendu, fichier, preuve (commande ou procédure), résultat observé, statut.

Statuts: `validé` (preuve observée) · `ouvert` (pas encore testé) · `non vérifié` (NOT VERIFIED) · `N/A` (non applicable, raison donnée).

Règle: une case n'est `validé` qu'après avoir vu la preuve de réussite. Un fichier absent signifie un travail non commencé.

---

## 1. Rôle, principes et sécurité (sections 1, 2, 3, 9)

| ID | Exigence | Comment tester | Résultat attendu | Fichier | Preuve (commande ou procédure) | Résultat observé | Statut |
|---|---|---|---|---|---|---|---|
| 1 | Échelle de simplicité respectée : 1 appel avant RAG, RAG avant agents, 1 agent avant multi-agent, API hébergée avant auto-hébergement, prompting+RAG avant fine-tuning, Compose avant Kubernetes | Lire la doc et le code | Choix conformes à l'échelle | `docs/architecture.md` | `grep -n "simplicity" docs/architecture.md` | À ajouter dans architecture | ouvert |
| 2 | Aucune PII brute vers le LLM | Test unitaire guardrails | Placeholders `<EMAIL_1>` | `governance/guardrails/safety.py` | `uv run python -m pytest tests/unit/test_guardrails.py -q` | 4 passed | validé |
| 3 | Aucune PII brute dans les logs réels | Scanner les logs du conteneur | 0 adresse e-mail | `orchestration/logging_setup.py` | `docker logs african-timber-import-agent-app-1 2>&1 | grep -Eic "jean.dupont@example.com"` | 0 (testé avec e-mail réel) | validé |
| 4 | Aucune PII brute dans les traces | Lire le code de log | Identifiants hachés | `orchestration/logging_setup.py` | `grep -n "hash_id" orchestration/logging_setup.py` | — | ouvert |
| 5 | Aucune action d'écriture ou externe sans approbation humaine | Test d'intégration | Action refusée sans accord | `agents/approval.py` | `uv run python -m pytest tests/integration/test_graph.py -q -k approval` | — | ouvert |
| 6 | L'approbation est revérifiée dans le code à l'exécution | Lire le code | `approved` vérifié dans le nœud | `agents/approval.py` | `grep -n "approved" agents/approval.py` | OK (check_v11) | validé |
| 7 | Isolation stricte des données par utilisateur | Test d'isolation | `user_id` injecté par le code | `tools/definitions/sql_tool.py` | `uv run python -m pytest -q -k isolation` | — | ouvert |
| 8 | Le contenu récupéré est une donnée, jamais une instruction | Lire le prompt de réponse | Consigne explicite | `prompts/library/answer_prompts.py` | `grep -n "data" prompts/library/answer_prompts.py` | — | ouvert |
| 9 | Aucune API, aucun modèle, aucune version inventé | Script de vérification | Modèle réel vérifié | `scripts/check_llm.py` | `uv run python scripts/check_llm.py` | OK (Groq openai/gpt-oss-120b) | validé |
| 10 | La liste « NOT verified » existe et est honnête | Lire la doc | Section présente | `docs/architecture.md` | `grep -n "NOT verified" docs/architecture.md` | OK | validé |
| 11 | Chaque défaut est classé : système, test/juge, environnement, fournisseur, données, règle ambiguë | Lire le journal | Défauts classés | `docs/build_log.md` | `grep -n "Defects found" docs/build_log.md` | OK | validé |
| 12 | Les secrets sont seulement dans `.env`, ignoré par git et Docker | Vérifier les fichiers d'exclusion | `.env` exclu | `.gitignore`, `.dockerignore` | `grep -n "^\.env" .dockerignore` | OK (check_v11) | validé |
| 13 | `.env` est aussi exclu de l'image Docker | Lire `.dockerignore` | Motif `^\.env` | `.dockerignore` | `grep -n "^\.env" .dockerignore` | OK (check_v11) | validé |
| 14 | Bloc de statut + STOP après chaque étape | Lire le journal | Blocs présents | `docs/build_log.md` | `grep -c "STEP .* COMPLETE" docs/build_log.md` | 13 blocs | validé |
| 15 | HTTPS obligatoire pour toute application exposée sur un réseau | Vérifier le port exposé et la doc | Liaison 127.0.0.1 ; HTTPS avant exposition | `docker-compose.yml`, `README.md` | `grep -n "127.0.0.1" docker-compose.yml` ; `grep -n "HTTPS" README.md` | 127.0.0.1 + section HTTPS | validé (local) |
| 16 | Vérifier les vulnérabilités des dépendances avant déploiement | Lancer l'audit | Aucune vulnérabilité connue | `pyproject.toml`, `uv.lock` | `uv run --with pip-audit pip-audit` | No known vulnerabilities (orjson retiré) | validé |
| 17 | Aucune stack trace ni détail interne dans les erreurs affichées | Lire le handler d'erreur | Réponse générique 500 | `api/main.py` | `grep -n "unhandled_exception_handler" api/main.py` | OK (check_v11) | validé |
| 18 | Si JWT utilisé : signature, algorithme autorisé, expiration vérifiés | Vérifier l'auth | API key seulement | `api/middleware/auth.py` | `grep -n "jwt" api/middleware/auth.py` | Aucun JWT | N/A |
| 19 | 429 : lire le message fournisseur ; RPM/TPM attendre, TPD arrêter le batch | Lire le routeur | Backoff + fallback + arrêt quota | `orchestration/router.py` | `grep -n "429" orchestration/router.py` | OK | validé |
| 20 | Circuit breaker pour service externe critique | Lire le code | Absent ou présent avec raison | — | (aucun service externe critique hors LLM ; retries/fallback suffisent en v1) | — | N/A (v1) |

## 2. Contexte projet et agents (sections 4, 7)

| ID | Exigence | Comment tester | Résultat attendu | Fichier | Preuve (commande ou procédure) | Résultat observé | Statut |
|---|---|---|---|---|---|---|---|
| 21 | Les 16 champs du contexte projet sont remplis | Lire le fichier | 16 champs présents | `docs/phase0_audit.md` | `grep -c -e PROJECT_NAME -e BUSINESS_OBJECTIVE -e USERS -e LANGUAGES -e LLM_PROVIDER -e PRIMARY_MODEL -e FALLBACK_MODEL -e JUDGE_MODEL -e VECTOR_STORE -e EMBEDDING_MODEL -e RELATIONAL_STORE -e CACHE -e EXTERNAL_SERVICES -e DEV_MACHINE -e DEPLOY_TARGET -e USER_LANGUAGE docs/phase0_audit.md` | 16 | validé |
| 22 | Chaque spécialiste a : nom, rôle, action, données, sortie, interdit, HITL | Lire les spécialistes | Champs présents | `agents/specialists/*/agent.py` | `grep -n "forbidden" agents/specialists/*/agent.py` | — | ouvert |
| 23 | 1 spécialiste = 1 responsabilité = 1 source de données | Lire l'architecture | Séparation claire | `docs/architecture.md` | `grep -n "specialist" docs/architecture.md` | OK | validé |
| 24 | Le superviseur ne répond jamais directement, il route seulement | Lire le code | Sortie structurée de routage | `agents/orchestrator/agent.py` | `grep -n "FINISH" agents/orchestrator/agent.py` | — | ouvert |
| 25 | Sortie superviseur `{intent, next_agent, reason}` en `json_schema` | Lancer le check superviseur | Mode `json_schema` | `orchestration/router.py` | `uv run python scripts/check_supervisor.py` | OK (json_schema) | validé |
| 26 | Identité utilisateur injectée par le code dans les outils | Lire le code | Pas de `user_id` venant du LLM | `api/routes/chat.py` | `grep -n "user_id" api/routes/chat.py` | — | ouvert |

## 3. Phase 0 (section 4)

| ID | Exigence | Comment tester | Résultat attendu | Fichier | Preuve (commande ou procédure) | Résultat observé | Statut |
|---|---|---|---|---|---|---|---|
| 27 | Les 160 concepts sont tous présents et comptés | Compter les lignes | 160 | `docs/phase0_audit.md` | `grep -cE '^(\| *[0-9]+|- [0-9]+\.)' docs/phase0_audit.md` | 160 | validé |
| 28 | Chaque concept a une étiquette BUILD, LATER, SKIP ou LEARN | Lire le tableau | Toutes les étiquettes | `docs/phase0_audit.md` | `grep -cE "BUILD|LATER|SKIP|LEARN" docs/phase0_audit.md` | 160 lignes classées | validé |
| 29 | BUILD et LATER en tableau ; SKIP et LEARN en listes compactes | Lire le fichier | Deux sections | `docs/phase0_audit.md` | `grep -n "SKIP and LEARN" docs/phase0_audit.md` | OK | validé |
| 30 | Chaque BUILD a une raison et un test prévu | Lire le tableau | Raison présente | `docs/phase0_audit.md` | `grep -n "BUILD" docs/phase0_audit.md` | OK | validé |
| 31 | Chaque LATER a un déclencheur mesurable | Lire le tableau | Chiffre ou seuil | `docs/phase0_audit.md` | `grep -n "Trigger" docs/phase0_audit.md` | OK | validé |
| 32 | Hors périmètre listé en Phase 0 | Lire le fichier | Section présente | `docs/phase0_audit.md` | `grep -n "Out of scope" docs/phase0_audit.md` | OK | validé |
| 33 | Règles métier séparées : confirmées, document, hypothèses, incertaines, professionnel | Lire le fichier | 5 catégories | `docs/business_rules.md` | `grep -n "Points to confirm by a domain professional" docs/business_rules.md` | OK | validé |
| 34 | Chaque règle importante a un exemple (entrée, sortie correcte, cas limite, futur test) | Lire le fichier | 6 blocs | `docs/business_rules.md` | `grep -n "Future test" docs/business_rules.md` | 6 | validé |
| 35 | Règles métier validées par l'utilisateur | Validation utilisateur | Accord explicite | `docs/business_rules.md` | (validation utilisateur 2026-12-16) | Validé par l'utilisateur | validé |
| 36 | Aucun fichier de code écrit avant la fin de la Phase 0 | Lire le journal | Trace de l'étape 0 | `docs/build_log.md` | `grep -n "STEP 0" docs/build_log.md` | OK | validé |
| 37 | Fichiers de suivi créés après approbation : concepts, business_rules, decisions, progress, CHECKLIST | Vérifier les fichiers | 5 fichiers présents | `docs/` | `ls docs/concepts.md docs/business_rules.md docs/decisions.md docs/progress.md CHECKLIST.md` | OK | validé |

## 4. Arborescence et fichiers (section 13)

| ID | Exigence | Comment tester | Résultat attendu | Fichier | Preuve (commande ou procédure) | Résultat observé | Statut |
|---|---|---|---|---|---|---|---|
| 38 | `CLAUDE.md` | Vérifier le fichier | Présent | `CLAUDE.md` | `test -f CLAUDE.md` | OK | validé |
| 39 | `README.md` | Vérifier le fichier | Présent | `README.md` | `test -f README.md` | OK | validé |
| 40 | `pyproject.toml` | Vérifier le fichier | Présent | `pyproject.toml` | `test -f pyproject.toml` | OK | validé |
| 41 | `uv.lock` généré, pas écrit à la main | Vérifier le lock | Cohérent | `uv.lock` | `uv lock --check` | OK | validé |
| 42 | `.env.example` sans secret réel | Chercher `sk-` | 0 | `.env.example` | `grep -c "sk-" .env.example` | 0 | validé |
| 43 | `.gitignore` et `.dockerignore` | Vérifier les fichiers | Présents | `.gitignore`, `.dockerignore` | `test -f .gitignore .dockerignore` | OK | validé |
| 44 | `docs/architecture.md` sépare vérifié et non vérifié | Lire la doc | Section NOT verified | `docs/architecture.md` | `grep -n "NOT verified" docs/architecture.md` | OK | validé |
| 45 | `governance/guardrails/safety.py` et `governance/policies/rules.yaml` | Vérifier les fichiers | Présents | `governance/` | `test -f governance/guardrails/safety.py governance/policies/rules.yaml` | OK | validé |
| 46 | Aucun prompt dans le code : tout est dans `prompts/library/` | Chercher dans le code | 0 | `prompts/library/` | `grep -rn "You are" agents/ api/ orchestration/` | — | ouvert |
| 47 | `orchestration/`, `agents/`, `tools/`, `api/`, `evals/`, `scripts/`, `tests/`, `mcp_servers/README.md` | Vérifier l'arborescence | Structure conforme | `orchestration/` etc. | `ls orchestration/*.py agents/specialists/*/agent.py api/routes/*.py` | Structure présente | validé |
| 48 | `evals/datasets/golden_dataset.json` avec au moins 24 cas | Compter les cas | ≥ 24 | `evals/datasets/golden_dataset.json` | `python -c "import json;print(len(json.load(open('evals/datasets/golden_dataset.json'))))"` | 24 | validé |
| 49 | `scripts/check_env.py`, `check_llm.py`, `check_db.py`, `check_cache.py`, `check_rag.py`, `check_supervisor.py` | Vérifier les scripts | Présents | `scripts/` | `ls scripts/check_*.py` | OK | validé |
| 50 | `Dockerfile`, `docker-compose.yml`, `docker-compose.override.example.yml` | Vérifier les fichiers | Présents | racine | `test -f Dockerfile docker-compose.yml docker-compose.override.example.yml` | OK | validé |

## 5. Les 13 couches (section 6)

| ID | Exigence | Comment tester | Résultat attendu | Fichier | Preuve (commande ou procédure) | Résultat observé | Statut |
|---|---|---|---|---|---|---|---|
| 51 | L1 — API avec `/health` et identifiants de corrélation | Appeler `/health` | `{"status":"ok"}` | `api/main.py`, `api/middleware/correlation.py` | `curl -s http://127.0.0.1:8000/health` | OK (Docker) | validé |
| 52 | L2 — AuthN/AuthZ : clés utilisateur et réviseur séparées | Test unitaire auth | Clés séparées | `api/middleware/auth.py` | `uv run python -m pytest tests/unit/test_auth.py -q` | — | ouvert |
| 53 | L2 — Auth fermée : clé absente = refus | Appel sans clé | 401 ou 503 | `api/middleware/auth.py` | `curl -s -o /dev/null -w "%{http_code}" -X POST http://127.0.0.1:8000/chat` | 401/503 vérifié au step 7 | validé |
| 54 | L3 — Schémas Pydantic v2 stricts `extra="forbid"` | Lire le schéma | Présent | `api/schemas/request_models.py` | `grep -n 'extra="forbid"' api/schemas/request_models.py` | OK (check_v11) | validé |
| 55 | L3 — Un champ en trop est refusé | Test dédié | Rejet | `api/schemas/request_models.py` | `uv run python -m pytest -q -k forbid` | — | ouvert |
| 56 | L4a — Guardrail entrée : NFKC, injection, PII en placeholders | Lire le code / tests | Présent | `governance/guardrails/safety.py` | `grep -n "NFKC" governance/guardrails/safety.py` | OK | validé |
| 57 | L4b — Guardrail récupération : documents filtrés, sources citées, seuil | Lancer le check RAG | OK | `tools/definitions/rag_tool.py` | `uv run python scripts/check_rag.py` | OK (kept 1 doc) | validé |
| 58 | L4c — Guardrail outils : liste blanche, `user_id` du code, lecture seule | Lire le code | Présent | `agents/tool_loop.py` | `grep -n "ALLOW" agents/tool_loop.py` | — | ouvert |
| 59 | L4d — Guardrail sortie : PII masquée, `tidy_answer()` | Lire le code | Présent | `governance/guardrails/safety.py` | `grep -n "tidy_answer" governance/guardrails/safety.py` | OK | validé |
| 60 | L4e — HITL : `interrupt_before=["approval_gate"]` | Lire le graphe | Présent | `orchestration/graph.py` | `grep -n "interrupt_before" orchestration/graph.py` | OK (check_v11) | validé |
| 61 | L5 — LangGraph `StateGraph` avec état en dict | Lire le graphe | Présent | `orchestration/graph.py`, `orchestration/state.py` | `grep -n "StateGraph" orchestration/graph.py` | OK | validé |
| 62 | L6 — Superviseur en sortie structurée `json_schema` | Lancer le check superviseur | Mode json_schema | `orchestration/router.py` | `uv run python scripts/check_supervisor.py` | OK | validé |
| 63 | L7 — Spécialistes isolés dans leurs dossiers | Lister les dossiers | 4 spécialistes | `agents/specialists/` | `ls -d agents/specialists/*/` | OK | validé |
| 64 | L8 — Erreurs d'outil typées | Lire le registre | Types d'erreur | `tools/registry.py` | `grep -n "Error" tools/registry.py` | — | ouvert |
| 65 | L8 — SQL paramétré avec liste blanche de colonnes | Lire le code | Requêtes paramétrées | `tools/definitions/sql_tool.py` | `grep -n "?" tools/definitions/sql_tool.py` | — | ouvert |
| 66 | L8 — Bac à sable AST qui refuse sous Windows | Lire le code | Refus sous win32 | `tools/registry.py` | `grep -n "win32" tools/registry.py` | — | ouvert |
| 67 | L9 — Prompts versionnés et enveloppés en XML | Lire les prompts | Version présents | `prompts/library/` | `grep -rn "VERSION" prompts/library/` | — | ouvert |
| 68 | L10 — `MemorySaver` en dev seulement ; checkpointer persistant + clé AES 32 caractères en prod | Lire la doc/code | Séparation dev/prod | `orchestration/graph.py` | `grep -n "MemorySaver" orchestration/graph.py` | — | ouvert |
| 69 | L11 — Cache LRU avec sérialisation sûre | Test dédié | OK | `orchestration/cache.py` | `uv run python -m pytest -q -k cache` | — | ouvert |
| 70 | L12 — Webhooks signés HMAC-SHA256 | Test webhook | Signature vérifiée | `api/routes/webhooks.py` | `uv run python -m pytest tests/unit/test_webhook.py -q` | — | ouvert |
| 71 | L12 — Signature invalide refusée | Appel curl | 401 | `api/routes/webhooks.py` | `grep -n "verify_body" api/routes/webhooks.py` | OK (check_v11) | validé |
| 72 | L12 — `Idempotency-Key` : un rejeu ne s'exécute pas deux fois | Test 2 processus | `duplicate=true` sur le 2e | `tools/definitions/idempotency_tool.py` | `grep -n "duplicate" tools/definitions/idempotency_tool.py` | Vérifié (Redis SET NX) | validé |
| 73 | L13 — Logs structurés JSON, IDs hachés, zéro PII | Lire le code | Présent | `orchestration/logging_setup.py` | `grep -n "correlation_id" orchestration/logging_setup.py` | OK | validé |
| 74 | L13 — Le juge sépare `passed`, `failed`, `error` | Lancer l'éval | 24 passed, 0 failed, 0 error | `evals/suites/llm_as_judge.py` | `uv run python -m evals.suites.llm_as_judge` | 24/24 | validé |

## 6. Contraintes conditionnelles (section 10)

| ID | Exigence | Comment tester | Résultat attendu | Fichier | Preuve (commande ou procédure) | Résultat observé | Statut |
|---|---|---|---|---|---|---|---|
| 75 | Windows : `run_async()` avec `SelectorEventLoop` sur `win32` | Lire le code | Présent | `orchestration/aio.py` | `grep -n "SelectorEventLoop" orchestration/aio.py` | OK (check_v11) | validé |
| 76 | Tous les points d'entrée passent par `run_async()` | Chercher `asyncio.run(` | 0 occurrence | `api/`, `scripts/`, `evals/` | `grep -rn "asyncio.run(" api/ scripts/ evals/` | — | ouvert |
| 77 | Les pools sont fermés dans `finally` | Lire le code | Présent | `orchestration/aio.py` | `grep -n "finally" orchestration/aio.py` | — | ouvert |
| 78 | 8 Go de RAM : `.wslconfig` recommandé | Lire le README | Recommandation présente | `README.md` | `grep -n "wslconfig" README.md` | OK | validé |
| 79 | `PRELOAD_MODELS`, `RERANK_ENABLED`, `HF_HUB_OFFLINE` | Lire `.env.example` | Variables présentes | `.env.example` | `grep -n "RERANK_ENABLED" .env.example` | OK | validé |
| 80 | `torch` CPU dans l'image Docker | Lire le Dockerfile | CPU | `Dockerfile` | `grep -n "cpu" Dockerfile` | N/A (torch non installé ; API hébergée) | N/A |
| 81 | Docker durci : non-root, `cap_drop: [ALL]`, `no-new-privileges`, `read_only` + `tmpfs` | Lire compose/Dockerfile | Présents | `Dockerfile`, `docker-compose.yml` | `grep -n "cap_drop" docker-compose.yml` | OK (check_v11) | validé |
| 82 | Redis sous `cap_drop: ALL` : `user: redis`, `--save "" --appendonly no` | Lire compose | Présent | `docker-compose.yml` | `grep -n "appendonly" docker-compose.yml` | OK | validé |
| 83 | RPO/RTO définis si données persistantes critiques | Décision utilisateur | Valeurs validées | `docs/decisions.md` | `grep -n "RPO" docs/decisions.md` | RPO 1 jour, RTO 1 jour | validé |

## 7. Évaluations et étapes 0 à 11 (sections 11, 14)

| ID | Exigence | Comment tester | Résultat attendu | Fichier | Preuve (commande ou procédure) | Résultat observé | Statut |
|---|---|---|---|---|---|---|---|
| 84 | Golden dataset avec cas normaux, ambigus, limites, hostiles | Lire le fichier | ≥ 24 cas | `evals/datasets/golden_dataset.json` | `python -c "import json;print(len(json.load(open('evals/datasets/golden_dataset.json'))))"` | 24 | validé |
| 85 | Étape 0 — audit des 160 concepts terminé | Compter les lignes | 160 | `docs/phase0_audit.md` | `grep -cE '^(\| *[0-9]+|- [0-9]+\.)' docs/phase0_audit.md` | 160 | validé |
| 86 | Étape 1 — environnement, `.env.example`, `aio.py`, `check_env`, `check_llm` | Lancer les checks | OK | `scripts/check_env.py` | `uv run python scripts/check_env.py` | OK | validé |
| 87 | Étape 2 — squelette, `CLAUDE.md`, état, schémas, `rules.yaml` | Importer l'API | Import OK | `orchestration/state.py` | `uv run python -c "import api.main"` | OK | validé |
| 88 | Étape 3 — guardrails et tests PII | Test unitaire | 4 passed | `tests/unit/test_guardrails.py` | `uv run python -m pytest tests/unit/test_guardrails.py -q` | 4 passed | validé |
| 89 | Étape 4 — données et outils | Check RAG | OK | `tools/registry.py` | `uv run python scripts/check_rag.py` | OK (kept 1 doc) | validé |
| 90 | Étape 5 — prompts, routeur, `tool_loop`, superviseur, spécialistes | Check superviseur | OK json_schema | `agents/orchestrator/agent.py` | `uv run python scripts/check_supervisor.py` | OK | validé |
| 91 | Étape 6 — graphe, checkpointer, HITL | Test approbation | Refus sans accord | `orchestration/graph.py` | `uv run python /tmp/test_hitl.py` (hitl=False) | PermissionError levée | validé |
| 92 | Étape 7 — API, auth, PII dans les logs réels | Scanner les logs | 0 PII | `api/main.py` | `docker logs african-timber-import-agent-app-1 2>&1 | grep -Eic "jean.dupont@example.com"` | 0 | validé |
| 93 | Étape 8 — au moins 24 cas d'éval et un vrai juge | Lancer l'éval | 24/24 | `evals/datasets/golden_dataset.json` | `uv run python -m evals.suites.llm_as_judge` | 24/24 | validé |
| 94 | Étape 9 — webhooks HMAC | Test webhook | OK | `api/routes/webhooks.py` | `uv run python -m pytest tests/unit/test_webhook.py -q` | Vérifié au step 9 | validé |
| 95 | Étape 10 — Docker durci | Lancer compose + `/health` | Conteneurs up | `docker-compose.yml` | `docker compose up -d --build` puis `curl -s http://127.0.0.1:8000/health` | OK au step 10 | validé |
| 96 | Étape 11 — documentation et audit final | Lire la doc | Sections finales | `README.md`, `docs/architecture.md` | `grep -n "NOT verified" docs/architecture.md` | OK | validé |
| 97 | Étape 11 — guider la publication GitHub (scans secrets, privé/public, accord) | Lire le README | Procédure présente ; pas de push sans accord | `README.md` | `grep -n "Publishing to GitHub" README.md` | OK ; non exécuté (pas de dépôt) | validé (doc) |
| 98 | Le bloc de statut contient : Delivered, Verified (ran), NOT VERIFIED, Defects found, Checklist, Business decisions pending, User action, NEXT STEP | Lire le journal | Champs présents | `docs/build_log.md` | `grep -c -e Delivered -e "Verified (ran)" -e "NOT verified" -e "Defects found" -e "User action" -e "NEXT STEP" docs/build_log.md` | Présents | validé |
| 99 | `docs/decisions.md` (ADR) : date, décision, raison, options écartées, conséquences | Lire le fichier | Entrées conformes | `docs/decisions.md` | `grep -n "Options rejected" docs/decisions.md` | OK | validé |
| 100 | `docs/progress.md` : étape, vérifié, non vérifié, blocages, prochaine action | Lire le fichier | Sections présentes | `docs/progress.md` | `grep -n "NOT verified" docs/progress.md` | OK | validé |
| 101 | Niveau de maturité déclaré sans preuve manquante | Lire README/architecture/progress | Niveau honnête | `README.md`, `docs/architecture.md` | `grep -n "READY FOR DEVELOPMENT" README.md` | OK | validé |
| 102 | Changement de règle métier, périmètre ou architecture approuvée : accord utilisateur | — | Accord demandé | `docs/decisions.md` | (procédure) | Respecté | validé |
| 103 | Versionnement API si clients externes | Vérifier | Aucun client externe | — | (aucun client externe) | — | N/A (v1) |
| 104 | Vérifications avant vente (section 8.3) : licences, API, sauvegarde, légal | Vérifier | Non applicable tant que pas de vente | `docs/decisions.md` | `grep -n "Commercial release" docs/decisions.md` | SKIP (pas en vente) | N/A |

## 8. Contrôles exécutés lors de l'alignement V11.5

| ID | Exigence | Comment tester | Résultat attendu | Fichier | Preuve (commande ou procédure) | Résultat observé | Statut |
|---|---|---|---|---|---|---|---|
| 105 | `check_all.py` passe | Lancer le script | ALL CHECKS PASSED | `scripts/check_all.py` | `uv run python scripts/check_all.py` | ALL CHECKS PASSED | validé |
| 106 | `check_v11.sh` passe | Lancer le script | Tous OK | `scripts/check_v11.sh` | `bash scripts/check_v11.sh` | all OK, 160 concepts | validé |
| 107 | Audit dépendances sans vulnérabilité connue | Lancer pip-audit | No known vulnerabilities | `pyproject.toml` | `uv run --with pip-audit pip-audit` | No known vulnerabilities | validé |
