# Project-D: verification and delivery

## Test runs

| Repo | Command | Result | Time |
|---|---|---|---|
| api | `CI=true timeout 1200 npm test -- --json` | 702 passed, 0 failed, 29 skipped | 11 min |
| portal | `CI=true timeout 1200 npm test -- --json` | 506 passed, 3 failed, 12 skipped | 8 min |

The three portal failures are gradebook snapshots (portal/__tests__/gradebook.test.tsx:41, :77, :102) that expect a different rounding of the same averages. The project's own CI shows the same three failures on its last 6 runs [ran; script: metrics.json ci.runs]. Coverage: api 46.0 percent of 30,000 measured lines, portal 37.6 percent of 40,000 [ran].

## What the tests prove

| Class | Files | Example |
|---|---|---|
| real | 22 | api/test/isolation.test.js: two schools, each sees only its own students |
| call_only | 8 | portal/__tests__/Timetable.test.jsx: renders, asserts no throw |
| padding | 6 | api/test/attendance.test.js: 40 cases that differ only by date |
| dead | 4 | portal/__tests__/legacy/: describe blocks with every test skipped |

Critical flows with a real test: isolation between schools, roster re-import. Critical flow with no meaningful test: weighted grade averages across rule configs [read].

## CI and gating

- api and portal run lint, typecheck and tests (api/.github/workflows/ci.yml, portal/.github/workflows/ci.yml) [read].
- The portal typecheck step is `tsc --noEmit || true` (portal/.github/workflows/ci.yml:31), so it never fails [read].
- Branch protection on `develop` requires one review and no status checks [read: read-only `gh api`].
- infra has no workflow [script].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| verification_breadth | 4 | Unit and isolation tests on api; few portal tests; no end-to-end tier |
| verification_honesty | 4 | 17 literal or missing assertions in 40 files read; 3 failing gradebook tests on the branch read |
| ci_gating | 6 | api and portal have CI, but merges require a review, not passing checks; the typecheck cannot fail |
| test_maintainability | 4 | Portal tests are large snapshots; api tests rebuild the database per file |

Single best: isolation tests that prove each school sees only its own rows.
Single worst: a typecheck step in CI that cannot fail.

```json
{"product": "Project-D",
 "mission": "A school portal with one tenant per school",
 "architecture_summary": "Express API with Postgres RLS, Next.js portal, infra repo",
 "scores": {"verification_breadth": {"score": 4, "rationale": "Unit and isolation tests on api; few portal tests; no end-to-end tier"}, "verification_honesty": {"score": 4, "rationale": "17 literal or missing assertions in 40 files read; 3 failing gradebook tests on the branch read"}, "ci_gating": {"score": 6, "rationale": "api and portal have CI, but merges require a review, not passing checks; the typecheck cannot fail"}, "test_maintainability": {"score": 4, "rationale": "Portal tests are large snapshots; api tests rebuild the database per file"}},
 "single_best": "Isolation tests that log in as two schools and prove each sees only its own rows (api/test/isolation.test.js)",
 "single_worst": "The portal typecheck runs in CI with `|| true`, so 143 errors never block a merge (portal/.github/workflows/ci.yml:31)",
 "test_runs": [{"repo": "api", "command": "CI=true timeout 1200 npm test -- --json", "outcome": "passed", "passed": 702, "failed": 0, "skipped": 29, "seconds": 660, "notes": "Postgres with the policy migrations and the seed script, both documented"}, {"repo": "portal", "command": "CI=true timeout 1200 npm test -- --json", "outcome": "failed", "passed": 506, "failed": 3, "skipped": 12, "seconds": 480, "notes": "3 gradebook snapshot tests fail on rounding"}],
 "test_classes": {"real": 22, "call_only": 8, "padding": 6, "dead": 4}}
```
