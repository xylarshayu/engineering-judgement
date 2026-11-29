# classmoor: adversarial verification

Scope: both reports' load-bearing claims were rechecked in the code. The portal suite was rerun alone; the same 3 tests failed [ran].

## Claims checked (15)

| # | Claim (source report) | Verdict | Evidence |
|---|---|---|---|
| 1 | RLS on every table, keyed to the verified school id (arch) | Confirmed | [read] school_isolation.sql:1-40 covers all 23 tables; withSchool.js:12 reads the claim from the verified token |
| 2 | Http-only session cookie (arch) | Confirmed | [read] api/src/auth/session.js:22 |
| 3 | Headers logged on 401 (arch) | Confirmed | [read] api/src/middleware/auth.js:38 logs `req.headers` |
| 4 | Roster import is idempotent (arch) | Confirmed | [read] upsert by student number, import.js:64 |
| 5 | Fan-out retries with backoff (arch) | Confirmed | [read] fanout.js:51 |
| 6 | Grade averages in floats (arch) | Confirmed | [read] weighting.js:212 |
| 7 | No runbooks (arch) | Refuted | [read] infra/alerts/README.md:1-90; each rule links a section (infra/alerts/api.yaml:12) |
| 8 | Typecheck cannot fail in CI (verify) | Confirmed | [read] portal/.github/workflows/ci.yml:31 |
| 9 | Merge requires a review, not checks (verify) | Confirmed | [read] read-only `gh api` |
| 10 | 3 portal failures also fail in project CI (verify) | Confirmed | [script] last 6 portal runs |
| 11 | Node 18 base image in api (arch) | Confirmed | [read] api/Dockerfile:1; Node 18 is past end of life |
| 12 | Committed env file holds no secret (arch) | Confirmed | [read] portal/.env.development:1-4 |
| 13 | Default-deny network policy (arch) | Confirmed | [read] infra/charts/classmoor/templates/networkpolicy.yaml:1-30 |
| 14 | Test classification (verify) | Confirmed | [read] spot-checked 10 of 40 files |
| 15 | No end-to-end tier (verify) | Confirmed | [read] no runner config for one in any repo |

## Missed by both evaluators

1. **Rate limits are keyed by IP only**, so one school behind a shared address can exhaust another school's limit at the ingress (infra/charts/classmoor/templates/ingress.yaml:14) [read].

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| codebase_maturity | 5 | 5 | Held. |
| organization_coherence | 6 | 6 | Held. |
| code_cleanliness | 4 | 4 | Held. |
| architecture_fit | 6 | 6 | Held. |
| runtime_robustness | 6 | 6 | Held. |
| modernity | 4 | 4 | Held. |
| security_posture | 8 | 8 | Held. |
| operability_observability | 7 | 8 | Runbooks exist and every alert links one |
| docs_onboarding | 6 | 6 | Held. |
| verification_breadth | 4 | 4 | Held. |
| verification_honesty | 4 | 4 | Held. |
| ci_gating | 6 | 6 | Held. |
| test_maintainability | 4 | 4 | Held. |

```json
{"product": "classmoor",
 "claims_checked": 15,
 "refuted": [{"claim": "Operability 7: metrics and alerts but no runbooks", "why": "Each alert rule links a runbook section in infra/alerts/README.md, which the evaluator missed; traces cover api and the fan-out worker", "evidence": ["infra/alerts/api.yaml:12", "infra/alerts/README.md:1-90"]}],
 "confirmed": ["RLS on every table, keyed to the verified school id (arch)", "Http-only session cookie (arch)", "Headers logged on 401 (arch)", "Roster import is idempotent (arch)", "Fan-out retries with backoff (arch)", "Grade averages in floats (arch)", "Typecheck cannot fail in CI (verify)", "Merge requires a review, not checks (verify)", "3 portal failures also fail in project CI (verify)", "Node 18 base image in api (arch)", "Committed env file holds no secret (arch)", "Default-deny network policy (arch)", "Test classification (verify)", "No end-to-end tier (verify)"],
 "missed": [{"title": "Rate limits are keyed by IP only", "detail": "so one school behind a shared address can exhaust another school's limit at the ingress (infra/charts/classmoor/templates/ingress.yaml:14) [read].", "evidence": ["infra/charts/classmoor/templates/ingress.yaml:14"]}],
 "score_adjustments": [{"dimension": "operability_observability", "from": 7, "to": 8, "why": "Runbooks exist and every alert links one"}],
 "corrected_scores": {"codebase_maturity": 5, "organization_coherence": 6, "code_cleanliness": 4, "architecture_fit": 6, "runtime_robustness": 6, "modernity": 4, "security_posture": 8, "operability_observability": 8, "docs_onboarding": 6, "verification_breadth": 4, "verification_honesty": 4, "ci_gating": 6, "test_maintainability": 4},
 "verdict_summary": "Accurate reports; the evaluator undercounted operability. The security strengths and the type-safety weakness both hold."}
```
