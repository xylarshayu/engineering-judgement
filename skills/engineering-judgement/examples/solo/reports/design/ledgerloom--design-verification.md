# ledgerloom: design verification

Inputs: the design report, the engineering verification and the code. Read-only.

## Claims checked (10)

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Balance enforced by a deferred constraint | Confirmed | [read] 0007_balanced_entries.sql:1-34 |
| 2 | Idempotent posting | Confirmed | [read] post.ts:22-61 |
| 3 | Posting is exactly once everywhere | Refuted | [read] transfers/create.ts:18 takes no key |
| 4 | Snapshot balances | Confirmed | [read] asOf.ts:10-88 |
| 5 | SDK types generated from the spec | Confirmed | [read] client-sdk/package.json:14 |
| 6 | One error shape | Confirmed | [read] api/src/http/errors.ts:4 |
| 7 | SDK middleware chain over-built | Confirmed | [read] six hooks, one user |
| 8 | Tech debt 7 | Refuted | [read] the v0 tests are skipped (api/test/v0/legacy.test.ts:1) |

Claims 9 and 10 (escape rates, account filter) were confirmed against typesafety.json and the code.

## Contradictions with the engineering reports

| Claim | Engineering says | Code supports |
|---|---|---|
| Every write is idempotent | Refuted by the engineering verifier: transfers have no key | engineering |

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| solution_design | 8 | 7 | Transfers bypass the idempotent posting path |
| api_contract_discipline | 8 | 8 | Held. |
| type_safety | 7 | 7 | Held. |
| structure_and_boundaries | 6 | 6 | Held. |
| implementation_quality | 6 | 6 | Held. |
| engineering_proportionality | 7 | 7 | Held. |
| tech_debt | 7 | 6 | The v0 route is a second, untested posting path |
| problem_solving_novelty | 6 | 6 | Held. |

```json
{"product": "ledgerloom",
 "claims_checked": 10,
 "refuted": [{"claim": "Solution design 8: posting is exactly once", "why": "The transfer route posts entries without an idempotency key, and the SDK retries it on 5xx", "evidence": ["api/src/transfers/create.ts:18", "client-sdk/src/client.ts:96"]}, {"claim": "Tech debt 7", "why": "The v0 route duplicates posting and validation, and its tests are skipped, so it can drift unseen", "evidence": ["api/src/routes/v0/entries.ts:14-120", "api/test/v0/legacy.test.ts:1"]}],
 "confirmed": ["Balance enforced by a deferred constraint", "Idempotent posting", "Snapshot balances", "SDK types generated from the spec", "One error shape", "SDK middleware chain over-built"],
 "missed": [],
 "reclassified": [],
 "contradictions": [{"claim": "Every write is idempotent", "engineering_says": "Refuted by the engineering verifier: transfers have no key", "code_supports": "engineering", "evidence": []}],
 "corrected_scores": {"solution_design": 7, "api_contract_discipline": 8, "type_safety": 7, "structure_and_boundaries": 6, "implementation_quality": 6, "engineering_proportionality": 7, "tech_debt": 6, "problem_solving_novelty": 6},
 "verdict_summary": "The design report is accurate; two scores were set above the evidence on transfers and the v0 route."}
```
