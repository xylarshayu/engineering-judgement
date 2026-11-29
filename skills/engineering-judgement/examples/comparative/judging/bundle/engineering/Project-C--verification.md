# Project-C: adversarial verification

Scope: both reports' load-bearing claims were rechecked in the code. No suite was rerun; both results looked plausible against the project's CI history for app.

## Claims checked (14)

| # | Claim (source report) | Verdict | Evidence |
|---|---|---|---|
| 1 | Ops are idempotent by id (arch) | Confirmed | [read] handler.go:88 drops a known id |
| 2 | CRDT orders by id and tombstones deletes (arch) | Confirmed | [read] rga.ts:140-210 |
| 3 | Protocol types generated from one proto file (arch) | Confirmed | [read] app/buf.gen.yaml:1-9 |
| 4 | Token in memory (arch) | Confirmed | [read] app/src/auth/token.ts:9 |
| 5 | Identity checked on every connection (arch, security 6) | Refuted | [read] export.go:22 has no caller check |
| 6 | Only login is rate limited (arch) | Confirmed | [read] login.go:15 |
| 7 | Committed `.env` (arch) | Confirmed | [read] Project-C repo 2/.env:1-3, a local database URL and a development password |
| 8 | Property tests on 500 interleavings (verify) | Confirmed | [read] merge.prop.test.ts:12-70 |
| 9 | Breadth 7 (verify) | Refuted | [read] no test starts both sides |
| 10 | No CI in Project-C repo 2 (verify) | Confirmed | [script] |
| 11 | Nothing required before merge (verify) | Confirmed | [read] read-only `gh api` |
| 12 | Logs only (arch) | Confirmed | [read] zerolog only, no metrics package |
| 13 | eslint-disable lines carry reasons (arch) | Confirmed | [read] 9 of 9 in rga.ts |
| 14 | Compose file only (arch) | Confirmed | [read] Project-C repo 2/compose.yaml |

## Missed by both evaluators

1. **The Project-C repo 2 Dockerfile copies `go.mod` but not `go.sum` before downloading modules**, so the image build does not verify module checksums (Project-C repo 2/Dockerfile:5) [read].

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| codebase_maturity | 6 | 6 | Held. |
| organization_coherence | 7 | 7 | Held. |
| code_cleanliness | 8 | 8 | Held. |
| architecture_fit | 7 | 7 | Held. |
| runtime_robustness | 7 | 7 | Held. |
| modernity | 7 | 7 | Held. |
| security_posture | 6 | 5 | The export route skips the caller check |
| operability_observability | 3 | 3 | Held. |
| docs_onboarding | 7 | 7 | Held. |
| verification_breadth | 7 | 6 | No test exercises the two sides of the protocol together |
| verification_honesty | 8 | 7 | Honest tests, but the export route and reconnect paths are untested, which the 8 did not reflect |
| ci_gating | 3 | 3 | Held. |
| test_maintainability | 6 | 6 | Held. |

```json
{"product": "Project-C",
 "claims_checked": 14,
 "refuted": [{"claim": "Security 6: identity is checked on every connection", "why": "The export route reads any document by id without checking the caller", "evidence": ["Project-C repo 2/internal/http/export.go:22"]}, {"claim": "Verification breadth 7", "why": "No test runs app and Project-C repo 2 together, so the protocol is tested only on each side", "evidence": ["app/src/sync/", "Project-C repo 2/internal/ws/"]}],
 "confirmed": ["Ops are idempotent by id (arch)", "CRDT orders by id and tombstones deletes (arch)", "Protocol types generated from one proto file (arch)", "Token in memory (arch)", "Only login is rate limited (arch)", "Committed `.env` (arch)", "Property tests on 500 interleavings (verify)", "No CI in Project-C repo 2 (verify)", "Nothing required before merge (verify)", "Logs only (arch)", "eslint-disable lines carry reasons (arch)", "Compose file only (arch)"],
 "missed": [{"title": "The Project-C repo 2 Dockerfile copies `go.mod` but not `go.sum` before downloading modules", "detail": "so the image build does not verify module checksums (Project-C repo 2/Dockerfile:5) [read].", "evidence": ["Project-C repo 2/Dockerfile:5"]}],
 "score_adjustments": [{"dimension": "security_posture", "from": 6, "to": 5, "why": "The export route skips the caller check"}, {"dimension": "verification_breadth", "from": 7, "to": 6, "why": "No test exercises the two sides of the protocol together"}, {"dimension": "verification_honesty", "from": 8, "to": 7, "why": "Honest tests, but the export route and reconnect paths are untested, which the 8 did not reflect"}],
 "corrected_scores": {"codebase_maturity": 6, "organization_coherence": 7, "code_cleanliness": 8, "architecture_fit": 7, "runtime_robustness": 7, "modernity": 7, "security_posture": 5, "operability_observability": 3, "docs_onboarding": 7, "verification_breadth": 6, "verification_honesty": 7, "ci_gating": 3, "test_maintainability": 6},
 "verdict_summary": "Accurate reports; security and breadth were scored a point high."}
```
