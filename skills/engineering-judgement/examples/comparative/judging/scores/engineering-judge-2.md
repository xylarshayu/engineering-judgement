# Engineering judge 2: Project-A, Project-B, Project-C, Project-D

## Basis

Weighting 2: engineering-system maturity and fitness for mission. Is complexity earned, do gates actually gate, and would a strong senior engineer joining tomorrow be productive and safe. Over-engineering and test bloat count as hard as naivety. I started from the verifier's corrected scores.

## Project-A

Mature operations and real gates. The projection framework is complexity the mission did not ask for, and the tests carry bloat: five padding files and four dead files of 40, and large dashboard snapshots. Test maintainability lowered to 3 and verification breadth to 6, since the ingest tests cannot run from the docs.

## Project-B

The most coherent of the four: one generated contract, one money type, one error shape. Organization coherence raised to 8 and verification honesty to 7, since most tests assert computed values on the money paths. A joining engineer is productive on day one in two of its three repos; the PDF repo is the exception.

## Project-C

Earned complexity: the CRDT is the mission. Its gates do not gate: no CI on the server and nothing required before merge.

## Project-D

Platform depth fits a multi-tenant product. Verification breadth raised to 5: the policy tests run against a real Postgres. The unfinished TypeScript move is the main cost to a joining engineer.

## Ranking

1. Project-B: coherent, proportionate and mostly well gated.
2. Project-A: the most mature system around over-built ingest and bloated tests.
3. Project-C: the right design with missing gates.
4. Project-D: strong platform, weakest code hygiene.

B, A and C are within 0.3; the order is a narrow call.

## Where the evidence is thin

- Project-D's coverage figure covers only the api and portal; the infra repo has no tests by design.

```json
{"judge": "engineering-2",
 "scores": {"Project-A": {"codebase_maturity": 7, "organization_coherence": 6, "code_cleanliness": 5, "architecture_fit": 6, "runtime_robustness": 7, "modernity": 8, "security_posture": 5, "operability_observability": 9, "docs_onboarding": 6, "verification_breadth": 6, "verification_honesty": 5, "ci_gating": 8, "test_maintainability": 3}, "Project-B": {"codebase_maturity": 7, "organization_coherence": 8, "code_cleanliness": 7, "architecture_fit": 7, "runtime_robustness": 7, "modernity": 7, "security_posture": 4, "operability_observability": 4, "docs_onboarding": 6, "verification_breadth": 7, "verification_honesty": 7, "ci_gating": 6, "test_maintainability": 6}, "Project-C": {"codebase_maturity": 6, "organization_coherence": 7, "code_cleanliness": 8, "architecture_fit": 7, "runtime_robustness": 7, "modernity": 7, "security_posture": 5, "operability_observability": 3, "docs_onboarding": 7, "verification_breadth": 6, "verification_honesty": 7, "ci_gating": 3, "test_maintainability": 6}, "Project-D": {"codebase_maturity": 5, "organization_coherence": 6, "code_cleanliness": 4, "architecture_fit": 6, "runtime_robustness": 6, "modernity": 4, "security_posture": 8, "operability_observability": 8, "docs_onboarding": 6, "verification_breadth": 5, "verification_honesty": 4, "ci_gating": 6, "test_maintainability": 4}},
 "ranking": [{"product": "Project-B", "rank": 1, "why": "Coherent, proportionate and mostly well gated"}, {"product": "Project-A", "rank": 2, "why": "Most mature system around over-built ingest and bloated tests"}, {"product": "Project-C", "rank": 3, "why": "Right design, missing gates"}, {"product": "Project-D", "rank": 4, "why": "Strong platform, weakest code hygiene"}],
 "dimension_winners": [{"dimension": "organization_coherence", "winner": "Project-B", "runner_up": "Project-C", "why": "One generated contract and one money type across repos"}, {"dimension": "test_maintainability", "winner": "Project-B", "runner_up": "Project-C", "why": "Factories and focused tests; few snapshots"}, {"dimension": "ci_gating", "winner": "Project-A", "runner_up": "Project-B", "why": "Checks and review required everywhere"}],
 "cross_learning": [{"from": "Project-B", "to": "Project-A", "practice": "Generate client types from one contract instead of copying them"}, {"from": "Project-A", "to": "Project-D", "practice": "Require passing checks, not only a review"}, {"from": "Project-D", "to": "Project-C", "practice": "Metrics and alerts with runbooks for the server"}, {"from": "Project-C", "to": "Project-B", "practice": "Property tests on the hardest invariant"}],
 "doubts": ["B, A and C are within 0.3; the order is a narrow call"],
 "overall_score": {"Project-A": 6.2, "Project-B": 6.4, "Project-C": 6.1, "Project-D": 5.5}}
```
