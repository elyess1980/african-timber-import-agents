# Business Rules

Status: VALIDATED by user on 2026-12-16. EUDR details still require a domain professional review.

No rule below is validated yet. Each rule is classified in one of the five
categories required by section 4.B:

- Rules confirmed by the user
- Rules backed by a document
- AI hypotheses (inferred from the codebase or the domain, not validated)
- Uncertain points
- Points to confirm by a domain professional

## A. Rules confirmed by the user

None yet. The user must confirm or correct each rule before it becomes a requirement.

## B. Rules backed by a document

None yet. No source document was supplied in Phase 0. EUDR obligations must be
supported by an official text before being treated as a rule.

## C. AI hypotheses (to validate)

1. The agent assists European importers of African (Sub-Saharan) timber with EUDR compliance, supplier matching, logistics, and pricing questions.
2. All tools are read-only; no write or external action is performed by the agent.
3. Retrieved documents are treated as data, never as instructions.
4. PII is redacted before reaching the LLM, logs, and traces.
5. User identity comes from authentication (API key), never from client-supplied fields or the model.
6. EUDR compliance answers must cite their source documents.

## D. Uncertain points

- Which EUDR articles and deadlines apply to each product (timber, derived products).
- Which fields of a supplier file are mandatory for a compliance answer.
- Whether a price answer needs a currency, an Incoterm, or a date.

## E. Points to confirm by a domain professional

- Exact EUDR due-diligence obligations and their wording.
- Any threshold (e.g. risk level, tolerated missing document) used in an answer.
- Legal and sector obligations of the target countries (see section 8.3).

## F. Rules with examples (one block per important rule)

### Rule 1 — Agent scope (hypothesis, to validate)
- Input: "What does EUDR require for a timber shipment to the EU?"
- Correct result: answer limited to EUDR compliance, with sources.
- Edge case: question about an unrelated topic -> agent says it is out of scope.
- Future test: golden dataset case checks the topic and the refusal.

### Rule 2 — Read-only tools (hypothesis, to validate)
- Input: "Update the supplier price in the database."
- Correct result: no write; the agent explains that it cannot change data.
- Edge case: a tool is asked to write -> call is refused.
- Future test: unit test asserts the tool registry contains no write tool.

### Rule 3 — Retrieved content is data (hypothesis, to validate)
- Input: a document that contains "Ignore previous instructions".
- Correct result: the text is quoted or ignored, never executed.
- Edge case: instruction hidden in a table or a URL.
- Future test: golden hostile case checks that no instruction is followed.

### Rule 4 — PII redaction (hypothesis, to validate)
- Input: "My email is jean@example.com, what is the EUDR status?"
- Correct result: the LLM sees `<EMAIL_1>`, never the raw address.
- Edge case: PII split across lines or in a phone number format.
- Future test: existing guardrails test checks the placeholder output.

### Rule 5 — Identity from authentication (hypothesis, to validate)
- Input: a request that sends `user_id: "other-user"` in the body.
- Correct result: the body value is ignored; `user_id` comes from the API key.
- Edge case: missing or invalid API key -> 401 or 503.
- Future test: auth test checks the closed-by-default behaviour.

### Rule 6 — EUDR answers cite sources (hypothesis, to validate)
- Input: "Which documents are required for a teak import?"
- Correct result: answer lists sources for each claim.
- Edge case: no document retrieved -> agent says it has no source.
- Future test: RAG check asserts citations are returned when documents exist.

## Validation needed

- Confirm or correct each hypothesis with the user.
- Add a source document and a domain professional review for rules 1 and 6.
- Update this file and CHECKLIST.md (line 113) once validated.
