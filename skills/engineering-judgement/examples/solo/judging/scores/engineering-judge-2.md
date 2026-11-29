# Engineering judge 2: ledgerloom

## Basis

Weighting 2: engineering-system maturity and fitness for mission. Is complexity earned, do gates actually gate, and would a strong senior engineer joining tomorrow be productive and safe. I read the named reports and started from the verifier's corrected scores.

## Scores that differ from the verifier

- Security posture 5, not 6: request bodies with account holder names in logs (ledgerloom--verification.md, missed item 1).
- Verification honesty 6, not 7: a retry test that depends on wall-clock time and three call-only files (ledgerloom--verify.md, test classes) make a green run slightly less trustworthy than the property tests suggest.

## Where the evidence is thin

- The test classes rest on 40 files read; the verifier spot-checked 10.

```json
{"judge": "engineering-2",
 "scores": {"ledgerloom": {"codebase_maturity": 7, "organization_coherence": 7, "code_cleanliness": 6, "architecture_fit": 7, "runtime_robustness": 7, "modernity": 7, "security_posture": 5, "operability_observability": 5, "docs_onboarding": 6, "verification_breadth": 6, "verification_honesty": 6, "ci_gating": 6, "test_maintainability": 6}},
 "doubts": ["Test classes rest on 40 files read"]}
```
