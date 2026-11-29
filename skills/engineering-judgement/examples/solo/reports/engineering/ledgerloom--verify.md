# ledgerloom: verification and delivery

## Test runs

| Repo | Command | Result | Time |
|---|---|---|---|
| api | `CI=true timeout 1200 npm test -- --reporter=json` | 934 passed, 0 failed, 3 skipped | 4 min 34 s |
| client-sdk | `CI=true timeout 1200 npm test -- --reporter=json` | 212 passed, 1 failed, 0 skipped | 48 s |

The client-sdk failure is `client-sdk/test/retry.test.ts:44`, which expects the third retry within 700 ms of real time. It passed on a second run [ran].

## What the tests prove

Forty test files were read, the 40 largest by lines.

| Class | Files | Example |
|---|---|---|
| real | 33 | api/test/ledger.prop.test.ts: 1,000 random entry batches; every account balance equals the sum of its lines |
| call_only | 3 | client-sdk/test/accounts.test.ts: calls list and asserts no throw |
| padding | 3 | api/test/accounts/names.test.ts: cases that differ only by account name |
| dead | 1 | api/test/v0/legacy.test.ts: skipped with `describe.skip` |

Critical flows with a real test: balanced posting, idempotent posting, balance as of a date. Critical flow with no meaningful test: retrying a transfer (api/src/transfers/create.ts) [read].

## CI and gating

- api and client-sdk run lint, typecheck and tests on every pull request (api/.github/workflows/ci.yml, client-sdk/.github/workflows/ci.yml) [read].
- Branch protection requires the checks to pass [read: `gh api` branch protection, read-only].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| verification_breadth | 6 | Unit and integration tests against a real Postgres, property tests on posting; no end-to-end test through the SDK |
| verification_honesty | 7 | Most tests assert computed balances; 2 literal or missing assertions in 40 files read |
| ci_gating | 7 | Both repos run lint, typecheck and tests on every pull request; checks are required before merge |
| test_maintainability | 6 | Builders for accounts and entries; a few long integration files |

Single best: property tests that assert every balance reconciles (api/test/ledger.prop.test.ts).
Single worst: a timing-dependent retry test that failed on the branch read (client-sdk/test/retry.test.ts:44).

```json
{"product": "ledgerloom",
 "mission": "Record money movements between accounts as balanced double entries",
 "architecture_summary": "Fastify API over Postgres; generated TypeScript client SDK",
 "scores": {"verification_breadth": {"score": 6, "rationale": "Unit and integration tests against a real Postgres, property tests on posting; no end-to-end test through the SDK"}, "verification_honesty": {"score": 7, "rationale": "Most tests assert computed balances; 2 literal or missing assertions in 40 files read"}, "ci_gating": {"score": 7, "rationale": "Both repos run lint, typecheck and tests on every pull request; checks are required before merge"}, "test_maintainability": {"score": 6, "rationale": "Builders for accounts and entries; a few long integration files"}},
 "single_best": "Property tests post random entry batches and assert that every balance reconciles (api/test/ledger.prop.test.ts)",
 "single_worst": "A client-sdk retry test asserts on wall-clock timing and failed on the branch read (client-sdk/test/retry.test.ts:44)",
 "test_runs": [{"repo": "api", "command": "CI=true timeout 1200 npm test -- --reporter=json", "outcome": "passed", "passed": 934, "failed": 0, "skipped": 3, "seconds": 274, "notes": "Postgres from the repo's compose file"}, {"repo": "client-sdk", "command": "CI=true timeout 1200 npm test -- --reporter=json", "outcome": "failed", "passed": 212, "failed": 1, "skipped": 0, "seconds": 48, "notes": "one retry test asserts on elapsed wall-clock time"}],
 "test_classes": {"real": 33, "call_only": 3, "padding": 3, "dead": 1}}
```
