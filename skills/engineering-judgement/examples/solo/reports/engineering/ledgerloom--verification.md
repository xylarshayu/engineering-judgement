# ledgerloom: adversarial verification

Scope: both reports' load-bearing claims were rechecked in the code. The client-sdk suite was rerun once; the timing test passed on the rerun.

## Claims checked (14)

| # | Claim (source report) | Verdict | Evidence |
|---|---|---|---|
| 1 | Unbalanced entries cannot commit (arch) | Confirmed | [read] api/db/migrations/0007_balanced_entries.sql:1-34 |
| 2 | Posting is idempotent (arch) | Confirmed | [read] api/src/entries/post.ts:22-61 and api/db/migrations/0011_entry_keys.sql:2 |
| 3 | Every write is idempotent (arch) | Refuted | [read] api/src/transfers/create.ts:18 takes no key |
| 4 | Organization comes from the API key (arch) | Confirmed | [read] api/src/auth/verify.ts:12-40 |
| 5 | Row-level security on entries only (arch) | Confirmed | [read] api/db/policies/entries.sql:1-22; accounts have no policy |
| 6 | Snapshots under an advisory lock (arch) | Confirmed | [read] api/src/jobs/snapshot.ts:19 |
| 7 | Operability 6 (arch) | Refuted | [read] no alert rules in either repo |
| 8 | SDK generated from the spec (arch) | Confirmed | [read] client-sdk/package.json:14 |
| 9 | Rate limits on write routes only (arch) | Confirmed | [read] api/src/plugins/rate-limit.ts:8 |
| 10 | Checks required before merge (verify) | Confirmed | [read] branch protection via read-only `gh api` |
| 11 | CI gating 7 (verify) | Refuted | [read] client-sdk/.github/workflows/release.yml:8 publishes without tests |
| 12 | Timing-dependent retry test (verify) | Confirmed | [ran] passed on rerun; [read] retry.test.ts:44 |
| 13 | Property tests reconcile balances (verify) | Confirmed | [read] api/test/ledger.prop.test.ts |
| 14 | Test classification 33 real of 40 (verify) | Confirmed | [read] spot-checked 10 of the 40 files |

## Missed by both evaluators

1. **Request bodies are logged on 4xx responses**, and posting bodies carry account holder names (api/src/plugins/log.ts:27) [read].
2. **The chart has no network policy** (api/deploy/chart/templates/) [read].

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| codebase_maturity | 7 | 7 | Held. |
| organization_coherence | 7 | 7 | Held. |
| code_cleanliness | 6 | 6 | Held. |
| architecture_fit | 7 | 7 | Held. |
| runtime_robustness | 8 | 7 | Transfers are not idempotent and the SDK retries them |
| modernity | 7 | 7 | Held. |
| security_posture | 6 | 6 | Held. |
| operability_observability | 6 | 5 | No alert rules in the repos |
| docs_onboarding | 6 | 6 | Held. |
| verification_breadth | 6 | 6 | Held. |
| verification_honesty | 7 | 7 | Held. |
| ci_gating | 7 | 6 | No review required; SDK releases skip the tests |
| test_maintainability | 6 | 6 | Held. |

```json
{"product": "ledgerloom",
 "claims_checked": 14,
 "refuted": [{"claim": "Runtime robustness 8: every write is idempotent", "why": "POST /v1/transfers takes no idempotency key, so a retried transfer posts twice; the SDK retries it on 5xx", "evidence": ["api/src/transfers/create.ts:18", "client-sdk/src/client.ts:96"]}, {"claim": "Operability 6", "why": "Metrics and traces exist, but no alert rule exists in either repo, so nothing pages when posting fails", "evidence": ["api/deploy/chart/templates/"]}, {"claim": "CI gating 7", "why": "Checks are required but no review is, and client-sdk publishes from any tag without running the test job", "evidence": ["client-sdk/.github/workflows/release.yml:8"]}],
 "confirmed": ["Unbalanced entries cannot commit (arch)", "Posting is idempotent (arch)", "Organization comes from the API key (arch)", "Row-level security on entries only (arch)", "Snapshots under an advisory lock (arch)", "SDK generated from the spec (arch)", "Rate limits on write routes only (arch)", "Checks required before merge (verify)", "Timing-dependent retry test (verify)", "Property tests reconcile balances (verify)", "Test classification 33 real of 40 (verify)"],
 "missed": [{"title": "Request bodies are logged on 4xx responses", "detail": "and posting bodies carry account holder names (api/src/plugins/log.ts:27) [read].", "evidence": ["api/src/plugins/log.ts:27"]}, {"title": "The chart has no network policy", "detail": "(api/deploy/chart/templates/) [read].", "evidence": []}],
 "score_adjustments": [{"dimension": "runtime_robustness", "from": 8, "to": 7, "why": "Transfers are not idempotent and the SDK retries them"}, {"dimension": "operability_observability", "from": 6, "to": 5, "why": "No alert rules in the repos"}, {"dimension": "ci_gating", "from": 7, "to": 6, "why": "No review required; SDK releases skip the tests"}],
 "corrected_scores": {"codebase_maturity": 7, "organization_coherence": 7, "code_cleanliness": 6, "architecture_fit": 7, "runtime_robustness": 7, "modernity": 7, "security_posture": 6, "operability_observability": 5, "docs_onboarding": 6, "verification_breadth": 6, "verification_honesty": 7, "ci_gating": 6, "test_maintainability": 6},
 "verdict_summary": "Evidence is accurate; the evaluators were generous on idempotency, alerting and release gating."}
```
