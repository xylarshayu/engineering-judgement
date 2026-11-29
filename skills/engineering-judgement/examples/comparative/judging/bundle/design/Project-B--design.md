# Project-B: design evaluation

Read-only; nothing was installed or run.

## Mission and hardest problems

| Problem | Path traced | Rating |
|---|---|---|
| Exact money across tax, discounts and allocation | `Money` in integer minor units; `allocate` gives the remainder to the first lines (api/src/money/money.ts:1-58) | sophisticated |
| Sending an invoice exactly once | `Idempotency-Key` plus a unique index (api/src/invoices/send.ts:31-74, api/db/migrations/0042_invoice_sends.sql:3) | sophisticated |
| Reconciling payments from webhooks | signature check, then store by provider event id (api/src/payments/webhook.ts:24, :41) | competent |
| Tax by region | a hard-coded table of rates (api/src/tax/rates.ts:12-210) | naive |

## Structure

Three repos: api (routes, services, data), web (pages, generated client), Project-B repo 2 (worker). Boundaries are enforced by the generated client and a shared schema package [read]. `invoice.service.ts` holds 1,140 lines [script].

## API boundaries

- OpenAPI in api is the source for the web client (web/src/api/generated/) [read].
- zod at every route (api/src/http/validate.ts:8-30); errors use one problem-details shape (api/src/http/errors.ts:5) [read].
- Routes are versioned under `/v1` [read]. No contract test between Project-B repo 2 and api [read].
- typesafety.json confirmed by reading: escapes are rare and mostly in test helpers [script, read].

## Subsystems

| Subsystem | Class | Evidence |
|---|---|---|
| Money type | right_sized | api/src/money/money.ts:1-58 |
| Idempotent send | right_sized | api/src/invoices/send.ts:31-74 |
| PDF worker and queue | right_sized | Project-B repo 2/src/worker.ts:12-88 |
| Invoice service | under_engineered | one 1,140-line file for all invoice rules |
| Tax rates | under_engineered | hard-coded table (api/src/tax/rates.ts:12-210) |

## Tech debt

| Item | Interest | Fix size |
|---|---|---|
| Hard-coded tax table | a deploy for every rate change | M |
| 1,140-line invoice service | every invoice change touches one file | M |

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| solution_design | 7 | Idempotent send, exact money and signed webhooks: the hard paths plan for failure |
| api_contract_discipline | 8 | OpenAPI is the single source; zod at every route; one error shape |
| type_safety | 8 | 99.2 percent TypeScript, almost no escapes [script], amounts typed by currency |
| structure_and_boundaries | 7 | Clear routes, services and data layers; one oversized service |
| implementation_quality | 7 | Consistent error handling and retries; edge cases in rounding covered |
| engineering_proportionality | 7 | Nothing over-built; a queue for PDF work is earned |
| tech_debt | 6 | The large service and the tax table charge interest on every rule change |
| problem_solving_novelty | 5 | Standard patterns done well |

Single best design decision: one Money type in integer minor units, shared by api and Project-B repo 2.
Single worst design decision: tax rates as a hard-coded table in code.

```json
{"product": "Project-B",
 "mission": "Create, send and collect invoices for small businesses",
 "hardest_problems": [{"problem": "Exact money across tax, discounts and allocation", "rating": "sophisticated", "evidence": ["`Money` in integer minor units; `allocate` gives the remainder to the first lines (api/src/money/money.ts:1-58)"]}, {"problem": "Sending an invoice exactly once", "rating": "sophisticated", "evidence": ["`Idempotency-Key` plus a unique index (api/src/invoices/send.ts:31-74, api/db/migrations/0042_invoice_sends.sql:3)"]}, {"problem": "Reconciling payments from webhooks", "rating": "competent", "evidence": ["signature check, then store by provider event id (api/src/payments/webhook.ts:24, :41)"]}, {"problem": "Tax by region", "rating": "naive", "evidence": ["a hard-coded table of rates (api/src/tax/rates.ts:12-210)"]}],
 "subsystems": [{"name": "Money type", "class": "right_sized", "evidence": ["api/src/money/money.ts:1-58"]}, {"name": "Idempotent send", "class": "right_sized", "evidence": ["api/src/invoices/send.ts:31-74"]}, {"name": "PDF worker and queue", "class": "right_sized", "evidence": ["Project-B repo 2/src/worker.ts:12-88"]}, {"name": "Invoice service", "class": "under_engineered", "evidence": ["one 1,140-line file for all invoice rules"]}, {"name": "Tax rates", "class": "under_engineered", "evidence": ["hard-coded table (api/src/tax/rates.ts:12-210)"]}],
 "debt": [{"item": "Hard-coded tax table", "interest": "a deploy for every rate change", "fix_size": "M"}, {"item": "1,140-line invoice service", "interest": "every invoice change touches one file", "fix_size": "M"}],
 "scores": {"solution_design": {"score": 7, "rationale": "Idempotent send, exact money and signed webhooks: the hard paths plan for failure"}, "api_contract_discipline": {"score": 8, "rationale": "OpenAPI is the single source; zod at every route; one error shape"}, "type_safety": {"score": 8, "rationale": "99.2 percent TypeScript, almost no escapes [script], amounts typed by currency"}, "structure_and_boundaries": {"score": 7, "rationale": "Clear routes, services and data layers; one oversized service"}, "implementation_quality": {"score": 7, "rationale": "Consistent error handling and retries; edge cases in rounding covered"}, "engineering_proportionality": {"score": 7, "rationale": "Nothing over-built; a queue for PDF work is earned"}, "tech_debt": {"score": 6, "rationale": "The large service and the tax table charge interest on every rule change"}, "problem_solving_novelty": {"score": 5, "rationale": "Standard patterns done well"}},
 "single_best": "One Money type in integer minor units, shared by api and Project-B repo 2 (api/src/money/money.ts:1-58)",
 "single_worst": "Tax rates as a hard-coded table in code (api/src/tax/rates.ts:12-210)"}
```
