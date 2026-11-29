# Project-C: design verification

Inputs: the design report, the engineering verification and the code. Read-only.

## Claims checked (11)

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Converging CRDT, rated exemplary | Confirmed | [read] rga.ts:140-210; merge.prop.test.ts:12-70 asserts convergence directly |
| 2 | Tombstone compaction keyed to acknowledged versions | Confirmed | [read] compact.ts:22-95 compacts only below the lowest acknowledged version |
| 3 | One-way imports enforced by lint | Confirmed | [read] app/.eslintrc.cjs:22 |
| 4 | Metadata filtered in code only | Confirmed | [read] meta.go:40; no database policy |
| 5 | Tech debt 7 | Refuted | see the engineering verification, missed item 1, and the absent CI |

Claims 6 to 11 (outbox, protocol, escapes) were confirmed against the code and typesafety.json.

## Contradictions with the engineering reports

None. The export route is a weakness in both passes.

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| solution_design | 8 | 8 | Held. |
| api_contract_discipline | 6 | 6 | Held. |
| type_safety | 7 | 7 | Held. |
| structure_and_boundaries | 7 | 7 | Held. |
| implementation_quality | 7 | 7 | Held. |
| engineering_proportionality | 7 | 7 | Held. |
| tech_debt | 7 | 6 | Server basics missing: no CI, no metrics, unchecked module download |
| problem_solving_novelty | 9 | 9 | Held. |

```json
{"product": "Project-C",
 "claims_checked": 11,
 "refuted": [{"claim": "Tech debt 7: little debt", "why": "The engineering verification found a server with no CI, no metrics and a Dockerfile that skips module checksums; that is debt the design report did not count", "evidence": ["Project-C repo 2/Dockerfile:5", "Project-C repo 2/.github (absent)"]}],
 "confirmed": ["Converging CRDT, rated exemplary", "Tombstone compaction keyed to acknowledged versions", "One-way imports enforced by lint", "Metadata filtered in code only"],
 "missed": [],
 "reclassified": [],
 "contradictions": [],
 "corrected_scores": {"solution_design": 8, "api_contract_discipline": 6, "type_safety": 7, "structure_and_boundaries": 7, "implementation_quality": 7, "engineering_proportionality": 7, "tech_debt": 6, "problem_solving_novelty": 9},
 "verdict_summary": "The engine claims hold in full; debt was undercounted on the server side."}
```
