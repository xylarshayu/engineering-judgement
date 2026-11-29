# Project-B: design verification

Inputs: the design report, the engineering verification and the code. Read-only.

## Claims checked (14)

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Money in integer minor units everywhere | Confirmed | [read] api/src/money/money.ts:1-58; Project-B repo 2 imports it |
| 2 | Allocation remainders are exact | Confirmed | [read] money.ts:40-52; [read] money.test.ts covers 1, 3 and 7 lines |
| 3 | Idempotent send | Confirmed | [read] send.ts:31-74 and the unique index |
| 4 | One error shape | Confirmed | [read] api/src/http/errors.ts:5; every route uses it |
| 5 | Routes versioned under /v1 | Confirmed | [read] api/src/server.ts:41 |
| 6 | No contract test between Project-B repo 2 and api | Confirmed | [read] neither repo has one |
| 7 | Tax table rated naive | Confirmed | [read] rates.ts:12-210 |
| 8 | Proportionality 7 | Refuted | the two under-built parts are on the busiest paths [script: churn_90d_top] |

Claims 9 to 14 (escape rates, structure, retries) were confirmed against typesafety.json and the code.

## Contradictions with the engineering reports

| Claim | Engineering says | Code supports |
|---|---|---|
| The public PDF route is low risk | Refuted by the engineering verifier: ids leak through emails | engineering |

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| solution_design | 7 | 7 | Held. |
| api_contract_discipline | 8 | 8 | Held. |
| type_safety | 8 | 8 | Held. |
| structure_and_boundaries | 7 | 7 | Held. |
| implementation_quality | 7 | 7 | Held. |
| engineering_proportionality | 7 | 6 | Two under-built parts sit on the most frequently changed paths |
| tech_debt | 6 | 6 | Held. |
| problem_solving_novelty | 5 | 5 | Held. |

```json
{"product": "Project-B",
 "claims_checked": 14,
 "refuted": [{"claim": "Engineering proportionality 7: nothing over- or under-built", "why": "The design report itself lists two under-built parts (tax table, invoice service) that carry the product's most frequent changes", "evidence": ["api/src/tax/rates.ts:12-210", "api/src/invoices/invoice.service.ts"]}],
 "confirmed": ["Money in integer minor units everywhere", "Allocation remainders are exact", "Idempotent send", "One error shape", "Routes versioned under /v1", "No contract test between Project-B repo 2 and api", "Tax table rated naive"],
 "missed": [],
 "reclassified": [],
 "contradictions": [{"claim": "The public PDF route is low risk", "engineering_says": "Refuted by the engineering verifier: ids leak through emails", "code_supports": "engineering", "evidence": []}],
 "corrected_scores": {"solution_design": 7, "api_contract_discipline": 8, "type_safety": 8, "structure_and_boundaries": 7, "implementation_quality": 7, "engineering_proportionality": 6, "tech_debt": 6, "problem_solving_novelty": 5},
 "verdict_summary": "The design report is accurate; one score was set above its own evidence."}
```
