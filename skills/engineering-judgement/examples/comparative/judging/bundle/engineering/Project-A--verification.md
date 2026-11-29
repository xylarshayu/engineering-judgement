# Project-A: adversarial verification

Scope: both reports' load-bearing claims were rechecked in the code. The two ETA failures were rerun with `TZ=UTC` (both pass) [ran].

## Claims checked (15)

| # | Claim (source report) | Verdict | Evidence |
|---|---|---|---|
| 1 | Dedup by carrier event id (arch) | Confirmed | [read] Project-A repo 3/src/dedup.ts:18 and a unique key on the event table |
| 2 | Dead-letter topic with retries (arch) | Confirmed | [read] Project-A repo 3/src/consumer.ts:40-88 |
| 3 | Webhook checks no signature (arch) | Confirmed | [read] Project-A repo 3/src/http/webhook.ts:12 |
| 4 | Replay route has no guard (arch) | Confirmed | [read] Project-A repo 4/src/internal/replay.controller.ts:9 |
| 5 | `X-Account-Id` trusted on two routes (arch) | Confirmed | [read] shops.controller.ts:23, :61 |
| 6 | Carrier key and email in logs (arch) | Confirmed | [read] client.ts:77, lookup.service.ts:51 |
| 7 | Env file in the image (arch) | Confirmed | [read] Project-A repo 3/Dockerfile:14 |
| 8 | Traces, metrics and SLO alerts (arch) | Confirmed | [read] Project-A repo 2/alerts/slo.yaml, OpenTelemetry setup in every service |
| 9 | Network policy for ingest only (arch) | Confirmed | [read] Project-A repo 2/charts/Project-A repo 3/templates/networkpolicy.yaml |
| 10 | Organization coherence 7 (arch) | Refuted | [read] copied types; duplicated retry logic in Project-A.ts:30-74 |
| 11 | Architecture fit 7 (arch) | Refuted | [read] projections/framework/ serves one projection |
| 12 | ETA failures are time-zone bugs (verify) | Confirmed | [ran] pass under `TZ=UTC` |
| 13 | Project-A repo 3 needs Kafka (verify) | Confirmed | [read] ci.yml:18 |
| 14 | Checks and one review required (verify) | Confirmed | [read] read-only `gh api` |
| 15 | Verification honesty 6 (verify) | Refuted | [read] 4 dead and 5 padding files of 40 |

## Missed by both evaluators

1. **The refresh token is kept in sessionStorage** in the dashboard (Project-A repo 1/src/auth/refresh.ts:11) [read].

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| codebase_maturity | 7 | 7 | Held. |
| organization_coherence | 7 | 6 | Copied types in the dashboard and duplicated retry logic in two carrier adapters |
| code_cleanliness | 5 | 5 | Held. |
| architecture_fit | 7 | 6 | A general projection framework serves one projection |
| runtime_robustness | 7 | 7 | Held. |
| modernity | 8 | 8 | Held. |
| security_posture | 5 | 5 | Held. |
| operability_observability | 9 | 9 | Held. |
| docs_onboarding | 6 | 6 | Held. |
| verification_breadth | 7 | 7 | Held. |
| verification_honesty | 6 | 5 | Dead and padding files plus time-zone-dependent tests |
| ci_gating | 8 | 8 | Held. |
| test_maintainability | 5 | 5 | Held. |

```json
{"product": "Project-A",
 "claims_checked": 15,
 "refuted": [{"claim": "Organization coherence 7: one platform shared by all services", "why": "The dashboard keeps its own copy of the API's types, and two of six carrier adapters duplicate the retry logic instead of using the shared client", "evidence": ["Project-A repo 1/src/types/tracking.ts", "Project-A repo 3/src/carriers/Project-A.ts:30-74"]}, {"claim": "Architecture fit 7", "why": "The projection framework is 2,900 lines for one projection and is the slowest part of the system to change", "evidence": ["Project-A repo 3/src/projections/framework/"]}, {"claim": "Verification honesty 6", "why": "Four dead files, five padding files and ETA tests that pass only under TZ=UTC", "evidence": ["Project-A repo 3/jest.config.ts:14", "Project-A repo 4/test/eta.spec.ts:88"]}],
 "confirmed": ["Dedup by carrier event id (arch)", "Dead-letter topic with retries (arch)", "Webhook checks no signature (arch)", "Replay route has no guard (arch)", "`X-Account-Id` trusted on two routes (arch)", "Carrier key and email in logs (arch)", "Env file in the image (arch)", "Traces, metrics and SLO alerts (arch)", "Network policy for ingest only (arch)", "ETA failures are time-zone bugs (verify)", "Project-A repo 3 needs Kafka (verify)", "Checks and one review required (verify)"],
 "missed": [{"title": "The refresh token is kept in sessionStorage", "detail": "in the dashboard (Project-A repo 1/src/auth/refresh.ts:11) [read].", "evidence": ["Project-A repo 1/src/auth/refresh.ts:11"]}],
 "score_adjustments": [{"dimension": "organization_coherence", "from": 7, "to": 6, "why": "Copied types in the dashboard and duplicated retry logic in two carrier adapters"}, {"dimension": "architecture_fit", "from": 7, "to": 6, "why": "A general projection framework serves one projection"}, {"dimension": "verification_honesty", "from": 6, "to": 5, "why": "Dead and padding files plus time-zone-dependent tests"}],
 "corrected_scores": {"codebase_maturity": 7, "organization_coherence": 6, "code_cleanliness": 5, "architecture_fit": 6, "runtime_robustness": 7, "modernity": 8, "security_posture": 5, "operability_observability": 9, "docs_onboarding": 6, "verification_breadth": 7, "verification_honesty": 5, "ci_gating": 8, "test_maintainability": 5},
 "verdict_summary": "Strong operations claims hold; coherence, fit and test honesty were scored a point high."}
```
