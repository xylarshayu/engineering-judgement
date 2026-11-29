# Design judge 1: Project-A, Project-B, Project-C, Project-D

## Basis

I read the design reports and design verifications only, with no code access, and scored against the calibration (5 typical, 8 strong professional team, 10 exemplary). Standard patterns done well score 5 on novelty.

## Project-A

Carrier normalization and dedup solve the real problem. The projection framework is the largest over-build in the four, and ETA date math is naive. I kept the verifier's corrected scores.

## Project-B

Exact money and idempotent send are planned for failure. The tax table and the 1,140-line invoice service are under-built on the busiest paths. Tech debt lowered to 5: both items charge interest on every rule change.

## Project-C

The CRDT and tombstone compaction are the strongest design work in the four, fitted closely to the problem. Shared metadata filtered only in code is the main gap. Structure lowered to 6 for the export route outside the protocol; novelty set at 7, below the verifier's 9, since the compaction idea is a known technique applied well rather than an invention.

## Project-D

Isolation in the database is right; grade weighting, the hardest domain problem, is computed in floats and rounded only in the portal. Implementation quality raised to 6 for the roster import, which is idempotent and retried.

## Ranking

1. Project-C: the hardest problem solved by design.
2. Project-B: exact and failure-aware, with debt on its busiest paths.
3. Project-A: strong adapters around an over-built core.
4. Project-D: right platform choices, weak on its own domain logic.

C and B are within 0.2, a tie.

```json
{"judge": "design-1",
 "scores": {"Project-A": {"solution_design": 6, "api_contract_discipline": 6, "type_safety": 6, "structure_and_boundaries": 5, "implementation_quality": 6, "engineering_proportionality": 4, "tech_debt": 5, "problem_solving_novelty": 6}, "Project-B": {"solution_design": 7, "api_contract_discipline": 8, "type_safety": 8, "structure_and_boundaries": 7, "implementation_quality": 7, "engineering_proportionality": 6, "tech_debt": 5, "problem_solving_novelty": 5}, "Project-C": {"solution_design": 8, "api_contract_discipline": 6, "type_safety": 7, "structure_and_boundaries": 6, "implementation_quality": 7, "engineering_proportionality": 7, "tech_debt": 6, "problem_solving_novelty": 7}, "Project-D": {"solution_design": 5, "api_contract_discipline": 5, "type_safety": 3, "structure_and_boundaries": 5, "implementation_quality": 6, "engineering_proportionality": 6, "tech_debt": 4, "problem_solving_novelty": 5}},
 "ranking": [{"product": "Project-C", "rank": 1, "why": "Hardest problem solved by design"}, {"product": "Project-B", "rank": 2, "why": "Exact and failure-aware, with debt on its busiest paths"}, {"product": "Project-A", "rank": 3, "why": "Strong adapters around an over-built core"}, {"product": "Project-D", "rank": 4, "why": "Right platform choices, weak domain logic"}],
 "dimension_winners": [{"dimension": "solution_design", "winner": "Project-C", "runner_up": "Project-B", "why": "Convergence by design, proven by property tests"}, {"dimension": "type_safety", "winner": "Project-B", "runner_up": "Project-C", "why": "Almost no escapes; amounts typed by currency"}, {"dimension": "engineering_proportionality", "winner": "Project-C", "runner_up": "Project-D", "why": "Complexity earned by the mission"}],
 "cross_learning": [{"from": "Project-B", "to": "Project-D", "practice": "Integer money arithmetic for grade weighting"}, {"from": "Project-D", "to": "Project-C", "practice": "Isolation in the database for shared metadata"}, {"from": "Project-C", "to": "Project-A", "practice": "A small purpose-built core instead of a general framework"}, {"from": "Project-A", "to": "Project-B", "practice": "Rules held as data per provider instead of a hard-coded table"}],
 "doubts": ["Novelty for Project-C is the most judgement-heavy cell in the pass"],
 "overall_score": {"Project-A": 5.5, "Project-B": 6.6, "Project-C": 6.8, "Project-D": 4.9}}
```
