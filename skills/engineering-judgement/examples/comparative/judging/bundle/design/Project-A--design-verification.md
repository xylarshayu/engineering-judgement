# Project-A: design verification

Inputs: the design report, the engineering verification and the code. Read-only.

## Claims checked (12)

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Projection framework serves one projection | Confirmed | [read] one subclass of `Projection` in the repo |
| 2 | Handlers carry unused hooks | Confirmed | [read] every upcaster returns its input |
| 3 | ETA uses local-time math | Confirmed | [read] eta.ts:41; the engineering verifier reran with TZ=UTC |
| 4 | Dashboard copies the API's types | Confirmed | [read] Project-A repo 1/src/types/tracking.ts |
| 5 | Solution design 7 | Refuted | the report's own ratings put the core paths below 7 |
| 6 | Novelty 7 | Refuted | the novelty is in the over-built part |

Claims 7 to 12 (adapters, dedup, DTOs, escapes) were confirmed against the code and typesafety.json.

## Contradictions with the engineering reports

None.

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| solution_design | 7 | 6 | Naive ETA and an over-built framework sit on the core paths |
| api_contract_discipline | 6 | 6 | Held. |
| type_safety | 6 | 6 | Held. |
| structure_and_boundaries | 5 | 5 | Held. |
| implementation_quality | 6 | 6 | Held. |
| engineering_proportionality | 4 | 4 | Held. |
| tech_debt | 5 | 5 | Held. |
| problem_solving_novelty | 7 | 6 | Invention went into the part that did not need it |

```json
{"product": "Project-A",
 "claims_checked": 12,
 "refuted": [{"claim": "Solution design 7", "why": "The design report rates ETA as naive and the framework as over-engineered, which together cap the solution below 7", "evidence": ["Project-A repo 4/src/tracking/eta.ts:1-160", "Project-A repo 3/src/projections/framework/"]}, {"claim": "Problem-solving novelty 7", "why": "The novel part is the framework, which the report itself classes as over-engineered; the adapters are a standard pattern", "evidence": ["Project-A repo 3/src/projections/framework/"]}],
 "confirmed": ["Projection framework serves one projection", "Handlers carry unused hooks", "ETA uses local-time math", "Dashboard copies the API's types"],
 "missed": [],
 "reclassified": [],
 "contradictions": [],
 "corrected_scores": {"solution_design": 6, "api_contract_discipline": 6, "type_safety": 6, "structure_and_boundaries": 5, "implementation_quality": 6, "engineering_proportionality": 4, "tech_debt": 5, "problem_solving_novelty": 6},
 "verdict_summary": "Structure and debt findings hold; two scores were above the report's own evidence."}
```
