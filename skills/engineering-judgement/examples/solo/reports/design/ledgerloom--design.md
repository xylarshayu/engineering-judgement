# ledgerloom: design evaluation

Read-only; nothing was installed or run.

## Mission and hardest problems

| Problem | Path traced | Rating |
|---|---|---|
| Every entry balances, even under concurrent posting | deferred constraint on entry lines (api/db/migrations/0007_balanced_entries.sql:1-34) | sophisticated |
| Posting exactly once when callers retry | `Idempotency-Key` stored with the entry (api/src/entries/post.ts:22-61) | competent |
| Balances as of any date without scanning history | daily snapshots plus lines since (api/src/balances/asOf.ts:10-88) | sophisticated |
| Amounts in several currencies | integer minor units with a currency; one currency per entry (api/src/money/amount.ts:1-40) | competent |

## Structure

Two repos: api (routes, services, data, jobs) and client-sdk (generated types, a hand-written client and a middleware chain). The SDK depends on the spec only [read].

## API boundaries

- `api/openapi.yaml` generates the SDK's types (client-sdk/src/generated/) [read].
- zod at every v1 route (api/src/http/validate.ts:6-28); errors use one problem-details shape (api/src/http/errors.ts:4) [read].
- Routes are versioned; the v0 route validates by hand (api/src/routes/v0/entries.ts:14-60) [read].

## Subsystems

| Subsystem | Class | Evidence |
|---|---|---|
| Posting engine | right_sized | api/src/entries/post.ts:22-61 and the deferred constraint |
| Balance snapshots | right_sized | api/src/balances/asOf.ts:10-88 |
| SDK middleware chain | over_engineered | six hooks, one middleware uses them (client-sdk/src/middleware/) |
| Account access checks | under_engineered | filtered in code only (api/src/accounts/repo.ts:30) |

## Tech debt

| Item | Interest | Fix size |
|---|---|---|
| Legacy v0 posting route | a second validation and posting path to keep correct | M |
| Accounts filtered in code only | every new account query must remember the filter | S |
| SDK middleware chain | more surface than the one retry middleware needs | S |

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| solution_design | 8 | Balanced entries, idempotent posting and snapshot balances: the hard paths plan for failure |
| api_contract_discipline | 8 | OpenAPI is the single source for the SDK; zod at every v1 route; one error shape; versioned routes |
| type_safety | 7 | All TypeScript; escapes are rare outside generated code [script]; amounts typed with their currency |
| structure_and_boundaries | 6 | Routes, services and data layers; the v0 route reaches into the data layer directly |
| implementation_quality | 6 | Consistent errors; rounding cases tested; some swallowed errors in the snapshot job |
| engineering_proportionality | 7 | Nothing large is over-built; the SDK middleware chain is more general than its one use |
| tech_debt | 7 | The v0 route and the code-only account filter |
| problem_solving_novelty | 6 | Standard ledger patterns, applied with care; daily snapshots are a known technique |

Single best design decision: balance enforced by the database.
Single worst design decision: a legacy v0 posting route with its own validation path.

```json
{"product": "ledgerloom",
 "mission": "Record money movements between accounts as balanced double entries and answer balance queries at any point in time",
 "hardest_problems": [{"problem": "Every entry balances, even under concurrent posting", "rating": "sophisticated", "evidence": ["deferred constraint on entry lines (api/db/migrations/0007_balanced_entries.sql:1-34)"]}, {"problem": "Posting exactly once when callers retry", "rating": "competent", "evidence": ["`Idempotency-Key` stored with the entry (api/src/entries/post.ts:22-61)"]}, {"problem": "Balances as of any date without scanning history", "rating": "sophisticated", "evidence": ["daily snapshots plus lines since (api/src/balances/asOf.ts:10-88)"]}, {"problem": "Amounts in several currencies", "rating": "competent", "evidence": ["integer minor units with a currency; one currency per entry (api/src/money/amount.ts:1-40)"]}],
 "subsystems": [{"name": "Posting engine", "class": "right_sized", "evidence": ["api/src/entries/post.ts:22-61 and the deferred constraint"]}, {"name": "Balance snapshots", "class": "right_sized", "evidence": ["api/src/balances/asOf.ts:10-88"]}, {"name": "SDK middleware chain", "class": "over_engineered", "evidence": ["six hooks, one middleware uses them (client-sdk/src/middleware/)"]}, {"name": "Account access checks", "class": "under_engineered", "evidence": ["filtered in code only (api/src/accounts/repo.ts:30)"]}],
 "debt": [{"item": "Legacy v0 posting route", "interest": "a second validation and posting path to keep correct", "fix_size": "M"}, {"item": "Accounts filtered in code only", "interest": "every new account query must remember the filter", "fix_size": "S"}, {"item": "SDK middleware chain", "interest": "more surface than the one retry middleware needs", "fix_size": "S"}],
 "scores": {"solution_design": {"score": 8, "rationale": "Balanced entries, idempotent posting and snapshot balances: the hard paths plan for failure"}, "api_contract_discipline": {"score": 8, "rationale": "OpenAPI is the single source for the SDK; zod at every v1 route; one error shape; versioned routes"}, "type_safety": {"score": 7, "rationale": "All TypeScript; escapes are rare outside generated code [script]; amounts typed with their currency"}, "structure_and_boundaries": {"score": 6, "rationale": "Routes, services and data layers; the v0 route reaches into the data layer directly"}, "implementation_quality": {"score": 6, "rationale": "Consistent errors; rounding cases tested; some swallowed errors in the snapshot job"}, "engineering_proportionality": {"score": 7, "rationale": "Nothing large is over-built; the SDK middleware chain is more general than its one use"}, "tech_debt": {"score": 7, "rationale": "The v0 route and the code-only account filter"}, "problem_solving_novelty": {"score": 6, "rationale": "Standard ledger patterns, applied with care; daily snapshots are a known technique"}},
 "single_best": "Balance enforced by the database, not by the code that posts (api/db/migrations/0007_balanced_entries.sql:1-34)",
 "single_worst": "A legacy v0 posting route with its own validation path beside v1 (api/src/routes/v0/entries.ts:14-120)"}
```
