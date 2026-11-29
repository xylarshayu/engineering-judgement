# Project-A: verification and delivery

## Test runs

| Repo | Command | Result | Time |
|---|---|---|---|
| Project-A repo 4 | `CI=true timeout 1200 npm test -- --reporter=json` | 1,612 passed, 2 failed, 51 skipped | 17 min |
| Project-A repo 1 | `CI=true timeout 1200 npm test -- --reporter=json` | 819 passed, 0 failed, 15 skipped | 10 min |
| Project-A repo 3 | `CI=true timeout 1200 npm test -- --reporter=json` | timed out | 20 min |

The two Project-A repo 4 failures are ETA tests that build dates in local time and compare them with UTC strings (Project-A repo 4/test/eta.spec.ts:88, :104). CI sets `TZ=UTC`, so they pass there [ran, read]. Project-A repo 3 waits for a Kafka broker. CI starts one as a service container (Project-A repo 3/.github/workflows/ci.yml:18); the README does not say so [ran, read].

Coverage: Project-A repo 4 67.8 percent of 40,000 measured lines, Project-A repo 1 56.0 percent of 23,000; Project-A repo 3 unmeasured [ran].

## What the tests prove

Forty test files were read, the 40 largest by lines.

| Class | Files | Example |
|---|---|---|
| real | 26 | Project-A repo 4/test/lookup.spec.ts: a parcel with out-of-order scans returns the timeline in event order |
| call_only | 5 | Project-A repo 1/src/map/MapPanel.test.tsx: renders and matches a 2,000-line snapshot |
| padding | 5 | Project-A repo 3/test/carriers/*.spec.ts: the same fixture under six carrier names |
| dead | 4 | Project-A repo 3/test/legacy/: excluded in jest.config.ts:14 |

Critical flows with a real test: dedup of repeated carrier events (Project-A repo 3/test/dedup.spec.ts), lookup order. Critical flows with no meaningful test: the webhook signature (there is none to test) and the replay route [read].

## CI and gating

- All four repos run CI on pull requests; Project-A repo 2 validates charts and runs `terraform plan` [read].
- Branch protection requires passing checks and one review in every repo [read: read-only `gh api`].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| verification_breadth | 7 | Unit and API tests in Project-A repo 4 with a real Postgres, component tests in the dashboard, consumer tests in ingest |
| verification_honesty | 6 | 11 literal or missing assertions in 40 files read; ETA tests pass only when TZ is UTC |
| ci_gating | 8 | Four of four repos run CI; checks and one review are required before merge |
| test_maintainability | 5 | Shared fixtures in Project-A repo 4; dashboard tests lean on large snapshots |

Single best: every repo has CI, and merges need checks and one review.
Single worst: Project-A repo 3 tests need a Kafka broker that only CI provides.

```json
{"product": "Project-A",
 "mission": "Track parcels across carriers: ingest carrier scan events, serve tracking to shops, and give an operations team a live view",
 "architecture_summary": "TypeScript ingest service on Kafka, NestJS Project-A repo 4, React operations dashboard, Project-A repo 2 repo",
 "scores": {"verification_breadth": {"score": 7, "rationale": "Unit and API tests in Project-A repo 4 with a real Postgres, component tests in the dashboard, consumer tests in ingest"}, "verification_honesty": {"score": 6, "rationale": "11 literal or missing assertions in 40 files read; ETA tests pass only when TZ is UTC"}, "ci_gating": {"score": 8, "rationale": "Four of four repos run CI; checks and one review are required before merge"}, "test_maintainability": {"score": 5, "rationale": "Shared fixtures in Project-A repo 4; dashboard tests lean on large snapshots"}},
 "single_best": "Every repo has CI, and merges need passing checks and one review",
 "single_worst": "Project-A repo 3 tests need a Kafka broker that only CI provides, so they cannot run locally from the docs",
 "test_runs": [{"repo": "Project-A repo 4", "command": "CI=true timeout 1200 npm test -- --reporter=json", "outcome": "failed", "passed": 1612, "failed": 2, "skipped": 51, "seconds": 1020, "notes": "Postgres from the repo's compose file; the 2 failures are ETA tests that assume TZ=UTC"}, {"repo": "Project-A repo 1", "command": "CI=true timeout 1200 npm test -- --reporter=json", "outcome": "passed", "passed": 819, "failed": 0, "skipped": 15, "seconds": 600, "notes": ""}, {"repo": "Project-A repo 3", "command": "CI=true timeout 1200 npm test -- --reporter=json", "outcome": "timed out", "passed": 0, "failed": 0, "skipped": 0, "seconds": 1200, "notes": "waits for a Kafka broker; CI starts one as a service container (Project-A repo 3/.github/workflows/ci.yml:18), the README does not mention it"}],
 "test_classes": {"real": 26, "call_only": 5, "padding": 5, "dead": 4}}
```
