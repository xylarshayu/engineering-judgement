# Project-B: architecture and code quality

## Mission (inferred)

Create, send and collect invoices for small businesses: line items, tax by region, recurring invoices, PDF delivery and payment reconciliation [inferred: api/src/routes/ (invoices, customers, payments, recurring), api/README.md:1-12].

## Core flows read end to end

1. **Send an invoice** (api/src/invoices/send.ts:31-74) [read]. The route validates the body with zod (api/src/http/validate.ts:8-30), checks the `Idempotency-Key` header, writes a row to `invoice_sends` under a unique index (api/db/migrations/0042_invoice_sends.sql:3) and enqueues a PDF job. A repeated key returns the first result.
2. **Render the PDF** (Project-B repo 2/src/worker.ts:12-88) [read]. The worker pulls a job, loads the invoice through the shared schema package, renders with a template and uploads the file. Failures are retried three times, then marked failed on the invoice (Project-B repo 2/src/worker.ts:70).
3. **Reconcile a payment** (api/src/payments/webhook.ts:20-96) [read]. The provider signature is verified with HMAC before parsing (line 24). Events are stored by provider event id, so a redelivered event is a no-op (line 41).

## Boundaries and shared contracts

- `web` imports a client generated from `api/openapi.yaml` (web/src/api/generated/, `npm run gen:client` at web/package.json:12) [read].
- Money is a single type, integer minor units with an ISO currency code, used by api and Project-B repo 2 (api/src/money/money.ts:1-58) [read].

## Architecture against the mission

- The split fits the mission: a synchronous API, a queue-driven worker for slow PDF work, and idempotent sends [read].
- The recurring scheduler takes a Postgres advisory lock (api/src/recurring/scheduler.ts:27), so two replicas cannot issue the same invoice twice [read].
- `api/src/invoices/invoice.service.ts` holds 1,140 lines and most invoice rules. It is the largest file and the top churn file [script: metrics.json churn_90d_top].
- Tax rates are a hard-coded table per region (api/src/tax/rates.ts:12-210) [read].

## Runtime robustness and security posture

- Strength: every route validates its body and params with zod before use (api/src/http/validate.ts:8-30) [read].
- Weakness: the web client stores the access token in `localStorage` (web/src/auth/session.ts:14), so any injected script can read it [read].
- Weakness: `GET /public/invoices/:id/pdf` serves a PDF to anyone with the invoice id (api/src/routes/public.ts:18). The id is a random UUID [read].
- No rate limiting in the API server or its chart (api/src/server.ts:1-80, api/deploy/chart/) [read].

## Naive implementations and slop

- None found in the flows above. The service file is large but cohesive [read].

## Where metrics.json misleads

- Test lines per app line (0.92) include 3 Playwright files under `web/e2e/` that the unit runner does not collect [ran: vitest list].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| codebase_maturity | 7 | One set of conventions across api and web; migrations numbered and complete (api/db/migrations/) |
| organization_coherence | 7 | web imports a client generated from api/openapi.yaml; Project-B repo 2 shares the invoice schema package |
| code_cleanliness | 7 | Few debug calls or dead code [script]; one 1,140-line service file |
| architecture_fit | 8 | Shape matches the mission: synchronous API, async PDF worker, idempotent send |
| runtime_robustness | 7 | Idempotency keys on send, signed payment webhooks, advisory lock on the recurring scheduler |
| modernity | 7 | Node 22, Fastify 5, React 19, current lockfiles |
| security_posture | 5 | zod at every route and signed webhooks; token in localStorage, no rate limiting, one public PDF route |
| operability_observability | 4 | Structured logs and a metrics endpoint; no tracing, no alerts in the repos |
| docs_onboarding | 6 | Each repo has setup steps; Project-B repo 2 needs fonts its README names but the repo does not ship |

Single best: money as integer minor units with an explicit currency on every amount path (api/src/money/money.ts:1-58).
Single worst: the access token in `localStorage` (web/src/auth/session.ts:14).

```json
{"product": "Project-B",
 "mission": "Create, send and collect invoices for small businesses, with tax, recurring invoices and PDF delivery",
 "architecture_summary": "A Fastify API over Postgres, a React web client generated from the API's OpenAPI spec, and a queue-driven PDF worker",
 "scores": {"codebase_maturity": {"score": 7, "rationale": "One set of conventions across api and web; migrations numbered and complete (api/db/migrations/)"}, "organization_coherence": {"score": 7, "rationale": "web imports a client generated from api/openapi.yaml; Project-B repo 2 shares the invoice schema package"}, "code_cleanliness": {"score": 7, "rationale": "Few debug calls or dead code [script]; one 1,140-line service file"}, "architecture_fit": {"score": 8, "rationale": "Shape matches the mission: synchronous API, async PDF worker, idempotent send"}, "runtime_robustness": {"score": 7, "rationale": "Idempotency keys on send, signed payment webhooks, advisory lock on the recurring scheduler"}, "modernity": {"score": 7, "rationale": "Node 22, Fastify 5, React 19, current lockfiles"}, "security_posture": {"score": 5, "rationale": "zod at every route and signed webhooks; token in localStorage, no rate limiting, one public PDF route"}, "operability_observability": {"score": 4, "rationale": "Structured logs and a metrics endpoint; no tracing, no alerts in the repos"}, "docs_onboarding": {"score": 6, "rationale": "Each repo has setup steps; Project-B repo 2 needs fonts its README names but the repo does not ship"}},
 "single_best": "Money as integer minor units with an explicit currency, used on every amount path (api/src/money/money.ts:1-58)",
 "single_worst": "The web client keeps the access token in localStorage (web/src/auth/session.ts:14)"}
```
