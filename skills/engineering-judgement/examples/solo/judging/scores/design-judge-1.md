# Design judge 1: ledgerloom

## Basis

I read the design report and design verification only, with no code access, and scored against the calibration (5 typical, 8 strong professional team, 10 exemplary). Standard patterns done well score 5 on novelty.

## Scores that differ from the verifier

- Implementation quality 7, not 6. The report's evidence (one error shape, tested rounding cases, retries in the SDK) reads closer to a strong team; the swallowed errors in the snapshot job are one job, not a pattern.

## Where the evidence is thin

- Novelty is held at 6 on the report's word that the snapshot rule is applied with care; it is a known technique.

```json
{"judge": "design-1",
 "scores": {"ledgerloom": {"solution_design": 7, "api_contract_discipline": 8, "type_safety": 7, "structure_and_boundaries": 6, "implementation_quality": 7, "engineering_proportionality": 7, "tech_debt": 6, "problem_solving_novelty": 6}},
 "doubts": ["Novelty is the most judgement-heavy cell"]}
```
