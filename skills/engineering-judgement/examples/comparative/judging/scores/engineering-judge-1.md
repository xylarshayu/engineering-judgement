# Engineering judge 1: Project-A, Project-B, Project-C, Project-D

## Basis

Weighting 1: correctness, robustness, honest verification and maintainability for a production product in its stated mission. I started from each verifier's corrected scores and moved a score only where the bundle argued for it. Volume (lines, test counts) was not read as quality.

## Project-A (parcel tracking, four repos)

- Strengths: dedup by carrier event id, retries and a dead-letter topic; traces, metrics and SLO alerts with runbooks; CI in every repo with checks and one review required.
- Weaknesses: an unsigned carrier webhook and an unguarded replay route; a carrier key and customer emails in logs; an env file copied into an image; ETA tests that pass only under TZ=UTC.
- Architecture fit lowered to 5: a 2,900-line projection framework serves one projection and is the slowest part to change.

## Project-B (invoicing, three repos)

- Strengths: exact money in integer minor units, idempotent send, signed payment webhooks; required checks on two of three repos.
- Weaknesses: access token in localStorage, no rate limits, a public PDF route keyed by an id that leaks through emails; the PDF repo has no CI and fails four snapshot tests without fonts.
- Runtime robustness lowered to 6: the PDF worker reads secrets from a mounted env file and the chart has no readiness probe.

## Project-C (notes, two repos)

- Strengths: the merge engine is proven by property tests that can fail; small, clean code; protocol types generated from one source.
- Weaknesses: the server has no CI, metrics or alerts; nothing is required before a merge; the export route skips the caller check.
- Modernity lowered to 6: the server image installs modules without checksums.

## Project-D (school portal, three repos)

- Strengths: tenant isolation in the database, default-deny network policy, rate limits, probes, alerts with runbooks.
- Weaknesses: a half-finished move to TypeScript with a failing typecheck, 212 lint errors, coverage of 41.2 percent, and swallowed errors.
- Organization coherence and CI gating lowered to 5: two validation libraries, and a gate that requires a review but no passing check.

## Ranking

1. Project-A: the strongest operations and gating; its security gaps are specific and cheap to close.
2. Project-B: the most correct core, held back by delivery gaps in one repo and three security basics.
3. Project-C: the most honest tests, but no delivery system around the server.
4. Project-D: the best platform security on code that does not typecheck.

A, B and C are within 0.4 of each other; I would not defend that order against a reader who weights the core's correctness above operations.

## Where the evidence is thin

- Project-A's ingest tests never ran, so its breadth rests on reading.
- Project-C's server is small (5,150 Go lines); its gaps may matter less at that size.

```json
{"judge": "engineering-1",
 "scores": {"Project-A": {"codebase_maturity": 7, "organization_coherence": 6, "code_cleanliness": 5, "architecture_fit": 5, "runtime_robustness": 7, "modernity": 8, "security_posture": 5, "operability_observability": 9, "docs_onboarding": 6, "verification_breadth": 7, "verification_honesty": 5, "ci_gating": 8, "test_maintainability": 5}, "Project-B": {"codebase_maturity": 7, "organization_coherence": 7, "code_cleanliness": 7, "architecture_fit": 7, "runtime_robustness": 6, "modernity": 7, "security_posture": 4, "operability_observability": 4, "docs_onboarding": 6, "verification_breadth": 7, "verification_honesty": 6, "ci_gating": 6, "test_maintainability": 6}, "Project-C": {"codebase_maturity": 6, "organization_coherence": 7, "code_cleanliness": 8, "architecture_fit": 7, "runtime_robustness": 7, "modernity": 6, "security_posture": 5, "operability_observability": 3, "docs_onboarding": 7, "verification_breadth": 6, "verification_honesty": 7, "ci_gating": 3, "test_maintainability": 6}, "Project-D": {"codebase_maturity": 5, "organization_coherence": 5, "code_cleanliness": 4, "architecture_fit": 6, "runtime_robustness": 6, "modernity": 4, "security_posture": 8, "operability_observability": 8, "docs_onboarding": 6, "verification_breadth": 4, "verification_honesty": 4, "ci_gating": 5, "test_maintainability": 4}},
 "ranking": [{"product": "Project-A", "rank": 1, "why": "Best operations and gating; security gaps are specific and cheap to close"}, {"product": "Project-B", "rank": 2, "why": "Most correct core; delivery gaps in one repo and three security basics"}, {"product": "Project-C", "rank": 3, "why": "Most honest tests; no delivery system around the server"}, {"product": "Project-D", "rank": 4, "why": "Best platform security on code that does not typecheck"}],
 "dimension_winners": [{"dimension": "security_posture", "winner": "Project-D", "runner_up": "Project-A", "why": "Isolation in the database, default-deny network policy, no open routes"}, {"dimension": "operability_observability", "winner": "Project-A", "runner_up": "Project-D", "why": "Traces, metrics and SLO alerts with runbooks in every service"}, {"dimension": "verification_honesty", "winner": "Project-C", "runner_up": "Project-B", "why": "Property tests that fail on a broken merge; 1 literal assertion in 40 files"}, {"dimension": "ci_gating", "winner": "Project-A", "runner_up": "Project-B", "why": "CI in every repo; checks and one review required"}],
 "cross_learning": [{"from": "Project-A", "to": "Project-C", "practice": "CI in every repo and required checks before merge"}, {"from": "Project-D", "to": "Project-B", "practice": "Tenant isolation below the application and rate limits at the edge"}, {"from": "Project-C", "to": "Project-A", "practice": "Tests that assert the property, not a snapshot"}, {"from": "Project-B", "to": "Project-D", "practice": "One validation library and generated client types"}],
 "doubts": ["Project-A's ingest suite timed out, so its breadth score rests on reading", "The A, B and C order is within 0.4 and could reverse under a different weighting"],
 "overall_score": {"Project-A": 6.4, "Project-B": 6.2, "Project-C": 6.0, "Project-D": 5.3}}
```
