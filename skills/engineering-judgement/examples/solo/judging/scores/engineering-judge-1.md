# Engineering judge 1: ledgerloom

## Basis

Weighting 1: correctness, robustness, honest verification and maintainability for a production product in its stated mission. I read the named reports for ledgerloom and scored against the calibration, starting from the verifier's corrected scores.

## Scores that differ from the verifier

- Security posture 5, not 6. The verifier found that request bodies, which carry account holder names, are logged on 4xx (ledgerloom--verification.md, missed item 1), but held the score. Together with accounts isolated only in code, that is below typical for a service holding financial records.

## Where the evidence is thin

- Alert rules may live outside the repos; operability rests on what the repos show.

```json
{"judge": "engineering-1",
 "scores": {"ledgerloom": {"codebase_maturity": 7, "organization_coherence": 7, "code_cleanliness": 6, "architecture_fit": 7, "runtime_robustness": 7, "modernity": 7, "security_posture": 5, "operability_observability": 5, "docs_onboarding": 6, "verification_breadth": 6, "verification_honesty": 7, "ci_gating": 6, "test_maintainability": 6}},
 "doubts": ["Alert rules may live outside the repos"]}
```
