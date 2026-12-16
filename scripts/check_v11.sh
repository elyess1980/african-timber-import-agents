#!/usr/bin/env bash
set -u
fail=0
need() {
  if grep -q "$2" "$1" 2>/dev/null; then echo "OK   $1 : $2"
  else echo "FAIL $1 : $2"; fail=1; fi
}
need orchestration/graph.py 'interrupt_before'
need agents/approval.py 'approved'
need api/schemas/request_models.py 'extra="forbid"'
need api/middleware/auth.py 'compare_digest'
need api/routes/webhooks.py 'verify_body'
need tools/definitions/webhook_tool.py 'hmac'
need orchestration/aio.py 'SelectorEventLoop'
need orchestration/router.py 'json_schema'
need docker-compose.yml 'no-new-privileges'
need docker-compose.yml 'cap_drop'
need .dockerignore '^\.env'
cases=$(python -c "import json;print(len(json.load(open('evals/datasets/golden_dataset.json'))))" 2>/dev/null || echo 0)
if [ "$cases" -ge 24 ]; then echo "OK   golden dataset : $cases cas"; else echo "FAIL golden dataset : $cases cas"; fail=1; fi
need api/main.py 'unhandled_exception_handler'
need docs/business_rules.md 'Points to confirm by a domain professional'
need README.md 'HTTPS'
need docs/decisions.md 'RPO'
concepts=$(grep -cE '^(\| *[0-9]+|- [0-9]+\.)' docs/phase0_audit.md 2>/dev/null || echo 0)
if [ "$concepts" -eq 160 ]; then echo "OK   phase 0 : $concepts concepts"; else echo "FAIL phase 0 : $concepts concepts"; fail=1; fi
exit $fail
