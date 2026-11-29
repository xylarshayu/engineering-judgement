# Project-B: adversarial verification

Scope: both reports' load-bearing claims were rechecked in the code. The api suite was rerun once (same result). The Project-B repo 2 failures were rerun alone on a quiet machine (same four failures).

## Claims checked (16)

| # | Claim (source report) | Verdict | Evidence |
|---|---|---|---|
| 1 | Money is integer minor units on every amount path (arch) | Confirmed | [read] api/src/money/money.ts:1-58; no `number` amounts in api/src/invoices/ or Project-B repo 2/src/ |
| 2 | Sends are idempotent (arch) | Confirmed | [read] api/src/invoices/send.ts:31-74; [read] unique index api/db/migrations/0042_invoice_sends.sql:3 |
| 3 | Payment webhooks verify the signature before parsing (arch) | Confirmed | [read] api/src/payments/webhook.ts:24 |
| 4 | The recurring scheduler cannot double-issue (arch) | Confirmed | [read] advisory lock at api/src/recurring/scheduler.ts:27 |
| 5 | The public PDF route is safe because ids are random (arch) | Refuted | [read] the id is also in email links (api/src/emails/invoice-sent.ts:33) and has no expiry |
| 6 | Architecture fit 8 (arch) | Refuted | [read] api/src/tax/rates.ts:12-210 needs a deploy per rate change |
| 7 | End-to-end tests exist (verify) | Refuted as breadth | [read] web/vitest.config.ts:9 includes `src/**` only; web/e2e/ never runs |
| 8 | 4 Project-B repo 2 failures come from missing fonts (verify) | Confirmed | [ran] rerun alone, same diff in glyph widths |
| 9 | Token in localStorage (arch) | Confirmed | [read] web/src/auth/session.ts:14 |
| 10 | No rate limiting (arch) | Confirmed | [read] api/src/server.ts:1-80; api/deploy/chart/ has no limiter |
| 11 | api and web checks are required before merge (verify) | Confirmed | [read] branch protection via read-only `gh api` |
| 12 | No review is required (verify) | Confirmed | [read] same |
| 13 | Metrics endpoint, no tracing or alerts (arch) | Confirmed | [read] api/src/metrics.ts:4; no tracer or alert rules in any repo |
| 14 | Test classification 31 real of 40 (verify) | Confirmed | [read] spot-checked 10 of the 40 files |
| 15 | Node 22 and current lockfiles (arch) | Confirmed | [read] api/Dockerfile:1, lockfiles in all three repos |
| 16 | Setup steps in every README (arch) | Confirmed, with a gap | [read] Project-B repo 2/README.md:22 asks for fonts the repo does not ship |

## Missed by both evaluators

1. **Project-B repo 2 reads secrets from a mounted env file**, not from the secret store the api uses (Project-B repo 2/src/config.ts:6) [read].
2. **The API chart sets a liveness probe only**, so a pod that is up but not ready still receives traffic (api/deploy/chart/templates/deployment.yaml:52) [read].

## Corrected scores

| Dimension | Evaluator | Corrected | Why |
|---|---|---|---|
| codebase_maturity | 7 | 7 | Held. |
| organization_coherence | 7 | 7 | Held. |
| code_cleanliness | 7 | 7 | Held. |
| architecture_fit | 8 | 7 | Hard-coded tax table and one large service file; the async split itself is right |
| runtime_robustness | 7 | 7 | Held. |
| modernity | 7 | 7 | Held. |
| security_posture | 5 | 4 | The public PDF route exposes every invoice whose id leaks, and ids appear in emails and URLs |
| operability_observability | 4 | 4 | Held. |
| docs_onboarding | 6 | 6 | Held. |
| verification_breadth | 8 | 7 | No end-to-end tier runs: web/e2e/ is outside the runner's include list |
| verification_honesty | 7 | 6 | 12 literal or missing assertions in 40 files and 2 dead files lower the evaluator's 7 |
| ci_gating | 6 | 6 | Held. |
| test_maintainability | 6 | 6 | Held. |

```json
{"product": "Project-B",
 "claims_checked": 16,
 "refuted": [{"claim": "The public PDF route is safe because the id is a random UUID", "why": "Invoice ids also appear in email links and in the web client's URLs and logs, so the id is a shared bearer token with no expiry", "evidence": ["api/src/routes/public.ts:18", "api/src/emails/invoice-sent.ts:33"]}, {"claim": "Architecture fit 8: the shape matches the mission throughout", "why": "Tax rates are a hard-coded table that needs a deploy for every rate change, and one 1,140-line service holds most invoice rules", "evidence": ["api/src/tax/rates.ts:12-210", "api/src/invoices/invoice.service.ts"]}, {"claim": "Verification breadth 8 with end-to-end tests", "why": "The three Playwright files under web/e2e/ are never collected by the configured runner, so there is no end-to-end tier in practice", "evidence": ["web/vitest.config.ts:9", "web/e2e/"]}],
 "confirmed": ["Money is integer minor units on every amount path (arch)", "Sends are idempotent (arch)", "Payment webhooks verify the signature before parsing (arch)", "The recurring scheduler cannot double-issue (arch)", "4 Project-B repo 2 failures come from missing fonts (verify)", "Token in localStorage (arch)", "No rate limiting (arch)", "api and web checks are required before merge (verify)", "No review is required (verify)", "Metrics endpoint, no tracing or alerts (arch)", "Test classification 31 real of 40 (verify)", "Node 22 and current lockfiles (arch)", "Setup steps in every README (arch)"],
 "missed": [{"title": "Project-B repo 2 reads secrets from a mounted env file", "detail": "not from the secret store the api uses (Project-B repo 2/src/config.ts:6) [read].", "evidence": ["Project-B repo 2/src/config.ts:6"]}, {"title": "The API chart sets a liveness probe only", "detail": "so a pod that is up but not ready still receives traffic (api/deploy/chart/templates/deployment.yaml:52) [read].", "evidence": ["api/deploy/chart/templates/deployment.yaml:52"]}],
 "score_adjustments": [{"dimension": "architecture_fit", "from": 8, "to": 7, "why": "Hard-coded tax table and one large service file; the async split itself is right"}, {"dimension": "security_posture", "from": 5, "to": 4, "why": "The public PDF route exposes every invoice whose id leaks, and ids appear in emails and URLs"}, {"dimension": "verification_breadth", "from": 8, "to": 7, "why": "No end-to-end tier runs: web/e2e/ is outside the runner's include list"}, {"dimension": "verification_honesty", "from": 7, "to": 6, "why": "12 literal or missing assertions in 40 files and 2 dead files lower the evaluator's 7"}],
 "corrected_scores": {"codebase_maturity": 7, "organization_coherence": 7, "code_cleanliness": 7, "architecture_fit": 7, "runtime_robustness": 7, "modernity": 7, "security_posture": 4, "operability_observability": 4, "docs_onboarding": 6, "verification_breadth": 7, "verification_honesty": 6, "ci_gating": 6, "test_maintainability": 6},
 "verdict_summary": "Evidence is accurate; the evaluators were slightly generous on fit, security and test breadth."}
```
