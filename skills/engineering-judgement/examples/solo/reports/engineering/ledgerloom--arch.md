# ledgerloom: architecture and code quality

## Mission (inferred)

Record money movements between accounts for other applications, as balanced double entries, and answer balance queries at any point in time [inferred: api/src/routes/ (entries, transfers, accounts, balances), api/README.md:1-10].

## Core flows read end to end

1. **Post a journal entry** (api/src/entries/post.ts:22-61) [read]. The route validates the body with zod, checks the `Idempotency-Key` header against `entry_keys` (api/db/migrations/0011_entry_keys.sql:2), and inserts the entry and its lines in one transaction. A deferred constraint rejects any entry whose lines do not sum to zero (api/db/migrations/0007_balanced_entries.sql:1-34).
2. **Read a balance as of a date** (api/src/balances/asOf.ts:10-88) [read]. The nearest daily snapshot before the date plus the lines posted since. Snapshots are written by a nightly job under an advisory lock (api/src/jobs/snapshot.ts:19).
3. **Call the API from a client** (client-sdk/src/client.ts:1-140) [read]. Generated request types, an idempotency key per posting call, and retries with backoff on 429 and 5xx.

## Boundaries and shared contracts

- client-sdk is generated from `api/openapi.yaml` (client-sdk/src/generated/, `npm run gen` at client-sdk/package.json:14) [read].
- Amounts are integer minor units with a currency code (api/src/money/amount.ts:1-40) [read].

## Architecture against the mission

- One API and one database, with snapshots for balance reads: the shape fits a ledger [read].
- A legacy `POST /v0/entries` route is kept beside `/v1` with its own validation (api/src/routes/v0/entries.ts:14-120) [read].

## Runtime robustness and security posture

- Strength: an unbalanced entry cannot be committed, whatever the code does [read].
- Strength: the organization comes from the verified API key, never from the request (api/src/auth/verify.ts:12-40) [read].
- Weakness: journal entries have row-level security (api/db/policies/entries.sql:1-22); accounts are filtered by organization in code (api/src/accounts/repo.ts:30) [read].
- Rate limiting covers write routes only (api/src/plugins/rate-limit.ts:8) [read].

## Naive implementations and slop

- Commented-out code in the v0 route (api/src/routes/v0/entries.ts:88-104) [read].

## Where metrics.json misleads

- The non-null assertion rate (5.70 per 1,000) comes mostly from generated SDK code (client-sdk/src/generated/) [read].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| codebase_maturity | 7 | One set of conventions; migrations numbered and complete; a legacy v0 route kept beside v1 |
| organization_coherence | 7 | client-sdk is generated from api/openapi.yaml; one error shape across both repos |
| code_cleanliness | 6 | Few debug calls [script]; commented-out code clusters in the v0 route |
| architecture_fit | 7 | A ledger API with snapshots fits the mission; no extra services |
| runtime_robustness | 8 | Balanced entries enforced in the database, idempotency keys on posting, retries with backoff in the SDK |
| modernity | 7 | Node 22, Fastify 5, current lockfiles |
| security_posture | 6 | API keys verified on every route, organization taken from the key, row-level security on entries; accounts filtered in code |
| operability_observability | 6 | Structured logs, metrics and traces; alert rules are not in the repo |
| docs_onboarding | 6 | Setup in two commands; the OpenAPI spec doubles as reference; no architecture notes |

Single best: balanced entries enforced in the database by a deferred constraint (api/db/migrations/0007_balanced_entries.sql:1-34).
Single worst: accounts filtered by organization in application code only (api/src/accounts/repo.ts:30).

```json
{"product": "ledgerloom",
 "mission": "Record money movements between accounts for other applications, as balanced double entries, and answer balance queries at any point in time",
 "architecture_summary": "A Fastify API over Postgres with balance snapshots, and a TypeScript client SDK generated from the API's OpenAPI spec",
 "scores": {"codebase_maturity": {"score": 7, "rationale": "One set of conventions; migrations numbered and complete; a legacy v0 route kept beside v1"}, "organization_coherence": {"score": 7, "rationale": "client-sdk is generated from api/openapi.yaml; one error shape across both repos"}, "code_cleanliness": {"score": 6, "rationale": "Few debug calls [script]; commented-out code clusters in the v0 route"}, "architecture_fit": {"score": 7, "rationale": "A ledger API with snapshots fits the mission; no extra services"}, "runtime_robustness": {"score": 8, "rationale": "Balanced entries enforced in the database, idempotency keys on posting, retries with backoff in the SDK"}, "modernity": {"score": 7, "rationale": "Node 22, Fastify 5, current lockfiles"}, "security_posture": {"score": 6, "rationale": "API keys verified on every route, organization taken from the key, row-level security on entries; accounts filtered in code"}, "operability_observability": {"score": 6, "rationale": "Structured logs, metrics and traces; alert rules are not in the repo"}, "docs_onboarding": {"score": 6, "rationale": "Setup in two commands; the OpenAPI spec doubles as reference; no architecture notes"}},
 "single_best": "Every journal entry must balance, enforced in the database by a deferred constraint (api/db/migrations/0007_balanced_entries.sql:1-34)",
 "single_worst": "Accounts are filtered by organization in application code only, while journal entries have row-level security (api/src/accounts/repo.ts:30)"}
```
