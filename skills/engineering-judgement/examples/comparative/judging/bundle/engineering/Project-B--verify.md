# Project-B: verification and delivery

## Test runs

| Repo | Command | Result | Time |
|---|---|---|---|
| api | `CI=true timeout 1200 npm test -- --reporter=json` | 1,960 passed, 0 failed, 9 skipped | 5 min 12 s |
| web | `CI=true timeout 1200 npm test -- --reporter=json` | 812 passed, 0 failed, 3 skipped | 2 min 21 s |
| Project-B repo 2 | `CI=true timeout 1200 npm test -- --reporter=json` | 142 passed, 4 failed, 0 skipped | 3 min 28 s |

The four Project-B repo 2 failures are snapshot mismatches in `Project-B repo 2/test/render.snap.test.ts`. The README asks for a font family to be installed by hand (Project-B repo 2/README.md:22); the repo does not ship it, so the rendered text width differs [ran]. A rerun alone on a quiet machine gave the same four failures [ran].

## What the tests prove

Forty test files were read, the 40 largest by lines.

| Class | Files | Example |
|---|---|---|
| real | 31 | api/src/money/money.test.ts: allocation of 100.00 across 3 lines sums exactly to 100.00 |
| call_only | 3 | web/src/pages/settings.test.tsx: renders and asserts nothing beyond no throw |
| padding | 4 | api/src/customers/customers.test.ts: repeated cases that differ only by name |
| dead | 2 | web/e2e/send.spec.ts and web/e2e/pay.spec.ts: two of the three Playwright files under web/e2e/, which the configured runner never collects; the third is not among the 40 read |

Critical flows with a real test: idempotent send (api/src/invoices/send.test.ts:40-96), webhook signature rejection (api/src/payments/webhook.test.ts:18), tax rounding per region. Critical flow with no meaningful test: the public PDF route (api/src/routes/public.ts:18) [read].

## CI and gating

- api and web run lint, typecheck, unit tests and coverage on every pull request (api/.github/workflows/ci.yml, web/.github/workflows/ci.yml) [read].
- Branch protection requires these checks to pass and requires no review [read: `gh api` branch protection, read-only].
- Project-B repo 2 has no workflow [script: metrics.json ci].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| verification_breadth | 8 | Unit and integration tests on api with a real Postgres; component tests on web; Playwright tests exist but are not run |
| verification_honesty | 7 | Most tests assert computed values; 12 literal or missing assertions in 40 files read |
| ci_gating | 6 | api and web run lint, typecheck and tests, required before merge; Project-B repo 2 has no CI |
| test_maintainability | 6 | Factories for invoices and customers; snapshot files in Project-B repo 2 are large and brittle |

Single best: table-driven money tests on integer minor units (api/src/money/money.test.ts).
Single worst: Project-B repo 2 has no CI and its snapshot tests fail without fonts the repo does not ship.

```json
{"product": "Project-B",
 "mission": "Create, send and collect invoices for small businesses",
 "architecture_summary": "Fastify API, generated React client, queue-driven PDF worker",
 "scores": {"verification_breadth": {"score": 8, "rationale": "Unit and integration tests on api with a real Postgres; component tests on web; Playwright tests exist but are not run"}, "verification_honesty": {"score": 7, "rationale": "Most tests assert computed values; 12 literal or missing assertions in 40 files read"}, "ci_gating": {"score": 6, "rationale": "api and web run lint, typecheck and tests, required before merge; Project-B repo 2 has no CI"}, "test_maintainability": {"score": 6, "rationale": "Factories for invoices and customers; snapshot files in Project-B repo 2 are large and brittle"}},
 "single_best": "Every money path is covered by table-driven tests on integer minor units (api/src/money/money.test.ts)",
 "single_worst": "Project-B repo 2 has no CI and its snapshot tests fail without fonts the repo does not ship",
 "test_runs": [{"repo": "api", "command": "CI=true timeout 1200 npm test -- --reporter=json", "outcome": "passed", "passed": 1960, "failed": 0, "skipped": 9, "seconds": 312, "notes": "Postgres from the repo's compose file"}, {"repo": "web", "command": "CI=true timeout 1200 npm test -- --reporter=json", "outcome": "passed", "passed": 812, "failed": 0, "skipped": 3, "seconds": 141, "notes": ""}, {"repo": "Project-B repo 2", "command": "CI=true timeout 1200 npm test -- --reporter=json", "outcome": "failed", "passed": 142, "failed": 4, "skipped": 0, "seconds": 208, "notes": "snapshot mismatch: fonts named in the README are not in the repo"}],
 "test_classes": {"real": 31, "call_only": 3, "padding": 4, "dead": 2}}
```
