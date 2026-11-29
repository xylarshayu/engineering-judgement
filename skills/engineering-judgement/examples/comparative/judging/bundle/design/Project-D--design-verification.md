# Project-D: design verification

Inputs: the design report, the engineering verification and the code. Read-only.

## Claims checked (12)

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Isolation on every table | Confirmed | [read] 23 of 23 tables have a policy |
| 2 | Grade averages in floats | Confirmed | [read] weighting.js:212 |
| 3 | Rounding applied only in the portal | Confirmed | [read] Gradebook.jsx:88; the API returns raw floats |
| 4 | Roster upsert by student number | Confirmed | [read] import.js:64 |
| 5 | joi and yup side by side | Confirmed | [read] package.json files of api and portal |
| 6 | Type safety 4 | Refuted | [ran: engineering verification] typecheck fails with 143 errors; CI step cannot fail |

Claims 7 to 12 (structure, fan-out, platform) were confirmed against the code.

## Contradictions with the engineering reports

None. Both passes rate isolation as the strongest decision and the TypeScript move as the weakest.

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| solution_design | 5 | 5 | Held. |
| api_contract_discipline | 5 | 5 | Held. |
| type_safety | 4 | 3 | The typed half is not checked: 143 errors and a CI step that cannot fail |
| structure_and_boundaries | 5 | 5 | Held. |
| implementation_quality | 5 | 5 | Held. |
| engineering_proportionality | 6 | 6 | Held. |
| tech_debt | 4 | 4 | Held. |
| problem_solving_novelty | 5 | 5 | Held. |

```json
{"product": "Project-D",
 "claims_checked": 12,
 "refuted": [{"claim": "Type safety 4: the TypeScript move is well under way", "why": "The converted pages hold most of the `any` annotations and the typecheck fails with 143 errors, so the typed half is not checked either", "evidence": ["portal/pages/", "portal/.github/workflows/ci.yml:31"]}],
 "confirmed": ["Isolation on every table", "Grade averages in floats", "Rounding applied only in the portal", "Roster upsert by student number", "joi and yup side by side"],
 "missed": [],
 "reclassified": [],
 "contradictions": [],
 "corrected_scores": {"solution_design": 5, "api_contract_discipline": 5, "type_safety": 3, "structure_and_boundaries": 5, "implementation_quality": 5, "engineering_proportionality": 6, "tech_debt": 4, "problem_solving_novelty": 5},
 "verdict_summary": "Accurate report; type safety was scored above its evidence."}
```
