---
title: Engineering facts for billfern, classmoor, notewren and trackfinch
objective: Only counted, run or read facts about billfern, classmoor, notewren and trackfinch, plus one score computed mechanically from those facts.
---

```callout tone=info title="A synthetic example"
The products, numbers and findings on this page are invented and internally consistent. The page shows the format; it is not the output of a real evaluation.
```

<!-- chapter: 1. What this page is -->

This page holds only facts: counted by a script, produced by a command that was run, or read at a cited file and line. Chapters 2 to 7 hold no scores, ranks or ratings. Chapter 9 adds one score computed from the rows by a fixed rule, which anyone can recompute. The judged evaluation is a separate page, Engineering Health.

Snapshot: 2026-11-29. Each repo was read at the branch and commit listed in chapter 2. Products are listed alphabetically in every table.

Each row label ends with the kind of fact it holds. A cell whose source differs carries its own tag.

| Tag | Kind of fact | Where it comes from |
|---|---|---|
| [script] | A count or ratio from a script | `metrics.py` and `typesafety.py`, output in `metrics/`; `manifest.py`, output in `MANIFEST.tsv` |
| [ran] | The result of a command that was run | `runs/*.json`, one file per repo |
| [read] | Presence, absence or configuration at a cited file and line | The cited file, at the commit read |
| [inferred] | Derived from other facts | The facts it rests on, named in the cell |
| [n/a: reason] | No value, and why | The reason in the tag |

Each row label also starts with a mark for which way is better. Hover over it for the exact meaning.

| Mark | Meaning |
|---|---|
| ↑ | Higher, or yes, is better |
| ↓ | Lower, or no, is better |
| ◦ | Neutral: context, or a count that grows with product size |

**A bold cell is the best value in a row that the score in chapter 9 uses, counts included; tied best values are all bold.** Neutral rows are never bold. `scripts/score.py` sets the bold, not the author.

<!-- chapter: 2. Scope -->

Four products in 12 repos. Every repo was read at its default branch, `develop` for classmoor and `main` for the other three, at its latest commit as of 2026-11-29. No repo or package is shared between products.

| Per product | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| <span title="neutral, context only">◦</span> Repos [script] | 3 (api, pdf-render, web) | 3 (api, infra, portal) | 2 (app, sync-server) | 4 (ops-dashboard, platform-deploy, scan-ingest, tracking-api) |
| <span title="neutral, context only">◦</span> Branch read, from `MANIFEST.tsv` [script] | main | develop | main | main |
| <span title="neutral, context only">◦</span> Commit dates read, from `MANIFEST.tsv` [script] | 2026-11-21 to 2026-11-28 | 2026-11-19 to 2026-11-28 | 2026-11-24 to 2026-11-26 | 2026-11-25 to 2026-11-28 |
| <span title="neutral, context only">◦</span> Main stack [read] | TypeScript: Fastify, React, Postgres, a queue-driven PDF worker | JavaScript and TypeScript: Express, Next.js, Postgres; Helm | TypeScript web app with IndexedDB; Go sync server; protobuf | TypeScript: NestJS, React, Kafka, Postgres; Helm and Terraform |

<!-- collapsible: Every repo: branch and commit -->

| Product | Repo | Branch | Commit | Date |
|---|---|---|---|---|
| billfern | api | main | 4e1c9a7 | 2026-11-27 |
| billfern | pdf-render | main | b83f02d | 2026-11-21 |
| billfern | web | main | 9d27e5c | 2026-11-28 |
| classmoor | api | develop | c5a8d13 | 2026-11-28 |
| classmoor | infra | develop | 71e04bf | 2026-11-19 |
| classmoor | portal | develop | e2b6f90 | 2026-11-28 |
| notewren | app | main | 3fa91c4 | 2026-11-26 |
| notewren | sync-server | main | 8c0d5e2 | 2026-11-24 |
| trackfinch | ops-dashboard | main | d94c2e8 | 2026-11-27 |
| trackfinch | platform-deploy | main | a6f37b1 | 2026-11-25 |
| trackfinch | scan-ingest | main | 15be7a3 | 2026-11-28 |
| trackfinch | tracking-api | main | f07a6d9 | 2026-11-28 |

<!-- collapsible:end -->

<!-- chapter: 3. Code size and habits -->

| Per product | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| <span title="neutral, context only">◦</span> App code (lines) [script] | 48,210 | 71,940 | 22,630 (Go 5,150) | 96,380 |
| <span title="higher is better">↑</span> Test lines per app line [script] | **0.92** | 0.38 | 0.71 | 0.64 |
| <span title="neutral, context only">◦</span> Assertions per test case [script] | 2.4 | 1.6 | 3.1 (app only: no case counter for Go) | 2.0 |
| <span title="lower is better">↓</span> `console.log`, `.debug`, `.info` per 1,000 app lines [script] | 0.41 | 3.82 | **0.23** | 1.12 |
| <span title="lower is better">↓</span> Commented-out code lines per 1,000 app lines [script] | 1.20 | 4.61 | **0.86** | 2.30 |
| <span title="lower is better">↓</span> App files of 500 lines or more, per 100 app files [script] | 1.8 (6 / 334) | **1.2 (6 / 500)** | 2.9 (4 / 138) | 3.5 (19 / 543) |
| <span title="lower is better">↓</span> `eslint-disable` per 1,000 app lines [script] | 1.48 | 2.94 | 1.37 | **0.83** |
| <span title="lower is better">↓</span> Empty `catch {}` per 1,000 app lines [script] | 0.10 | 0.68 | **0.00** | 0.21 |

- **App code:** lines of application code, excluding tests, blanks and comments.
- **Test lines per app line:** test code lines divided by app code lines.
- **Assertions per test case:** assertion calls divided by test cases, as counted by `metrics.py`.
- **Debug output, commented-out code, `eslint-disable`, empty `catch`:** pattern matches per 1,000 app lines.
- **Large files:** app files of 500 lines or more, per 100 app files, with the count in brackets.

<!-- chapter: 4. Type safety and boundary validation -->

| Per product | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| <span title="higher is better">↑</span> TypeScript share of JS and TS lines [script] | **99.2** | 58.4 | 97.6 | 94.1 |
| <span title="lower is better">↓</span> `as any` per 1,000 TypeScript lines [script] | **0.31** | 6.84 | 0.92 | 1.73 |
| <span title="lower is better">↓</span> `: any`, `<any>`, `any[]` per 1,000 TypeScript lines [script] | **1.12** | 14.20 | 2.41 | 3.86 |
| <span title="lower is better">↓</span> `as unknown as` per 1,000 TypeScript lines [script] | **0.22** | 1.94 | 0.61 | 0.38 |
| <span title="lower is better">↓</span> `as never` per 1,000 TypeScript lines [script] | **0.00** | 0.31 | **0.00** | 0.12 |
| <span title="lower is better">↓</span> Non-null assertion `!` per 1,000 TypeScript lines [script] | 2.84 | 9.62 | 4.13 | **1.91** |
| <span title="lower is better">↓</span> `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines [script] | **0.09** | 3.18 | 0.40 | 0.52 |
| <span title="neutral, context only">◦</span> Runtime validation libraries [script] | zod | joi, yup | zod | zod, class-validator |
| <span title="higher is better">↑</span> Typed contract shared by frontend and backend [read] | **2: one shared source (web/src/api/generated/ from api/openapi.yaml)** | 0: none (portal/lib/api.js hand-written fetch calls) | **2: one shared source (app/src/sync/proto/ from sync-server/proto/sync.proto)** | 1: partly (ops-dashboard/src/types/tracking.ts copied, not imported) |

notewren's Go server has no TypeScript, so its type rows cover the app repo only; the Go code is in the app-lines count.

<!-- chapter: 5. Tests that were run -->

Each repo's own test command ran once with `CI=true` and a hard timeout of 1,200 seconds, after the repo's documented setup. The typecheck, lint and format commands each repo declares ran the same way. classmoor's infra and trackfinch's platform-deploy hold no test code and declare no test command. What it took to run the suites is a fact about the product, recorded below.

| Per product | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| <span title="lower is better">↓</span> Repos with no test code, percent of repos [script] | **0.0 (0 of 3)** | 33.3 (1 of 3: infra) | **0.0 (0 of 2)** | 25.0 (1 of 4: platform-deploy) |
| <span title="lower is better">↓</span> Unit runs that did not finish, percent of unit runs [ran] | **0.0 (0 of 3)** | **0.0 (0 of 2)** | **0.0 (0 of 2)** | 33.3 (1 of 3: scan-ingest timed out at 1,200 s waiting for a Kafka broker) |
| <span title="lower is better">↓</span> Repos with a failing test, percent of repos with a reported run [ran] | 33.3 (1 of 3: pdf-render, 4 snapshot tests) | 50.0 (1 of 2: portal, 3 tests) | **0.0 (0 of 2)** | 50.0 (1 of 2: tracking-api, 2 tests; scan-ingest did not report) |
| <span title="neutral, context only">◦</span> Tests passed, failed, skipped [ran] | 2,914 / 4 / 12 | 1,208 / 3 / 41 | 1,377 / 0 / 4 | 2,431 / 2 / 66 (scan-ingest not counted) |
| <span title="higher is better">↑</span> Typecheck [ran] | **2: passes** | 0: fails (portal: 143 errors) | **2: passes** | 1: passes with errors suppressed (ops-dashboard: `strict` off) |
| <span title="lower is better">↓</span> Lint errors per 1,000 app and test lines [ran] | **0.00 (0 / 92,560)** | 2.14 (212 / 99,280) | 0.08 (3 / 38,700) | 0.11 (18 / 158,060) |
| <span title="lower is better">↓</span> Files failing the format check, per 100 app and test files [ran] | **0.0 (0 / 546)** | 9.6 (64 / 668) | **0.0 (0 / 235)** | 0.9 (7 / 779) |
| <span title="lower is better">↓</span> Test files the runner does not collect, per 100 test files [ran] | 1.4 (3 / 212: web/e2e/) | 5.4 (9 / 168) | 0.0 (0 / 71, app only) [n/a: sync-server, Go lists packages] | 1.7 (4 / 236) |
| <span title="lower is better">↓</span> Literal or missing assertions per 100 test cases read [read] | 2.7 (12 / 440 cases in 40 files read) | 4.1 (17 / 410 cases in 40 files read) | **0.2 (1 / 450 cases in 40 files read)** | 2.6 (11 / 420 cases in 40 files read) |
| <span title="higher is better">↑</span> Line coverage, weighted by lines [ran] | 74.6 | 41.2 | **77.3** | 63.5 (scan-ingest unmeasured) |
| <span title="neutral, context only">◦</span> Time and setup to run the suites [ran] | 11 min; Postgres from the repo's compose file; pdf-render needs fonts the repo does not ship | 19 min; Postgres with the policy migrations and a seed script, both documented | 6 min; no services | 27 min, plus 20 min timed out; scan-ingest needs a Kafka broker the repo does not provision |

<!-- collapsible: Per repo: command, result, time and setup -->

| Product | Repo | Command | Result | Time | Setup and gaps |
|---|---|---|---|---|---|
| billfern | api | `CI=true timeout 1200 npm test -- --reporter=json` | 1,960 passed, 0 failed, 9 skipped | 5 min 12 s | Postgres from the repo's compose file |
| billfern | pdf-render | `CI=true timeout 1200 npm test -- --reporter=json` | 142 passed, 4 failed, 0 skipped | 3 min 28 s | snapshot mismatch: fonts named in the README are not in the repo |
| billfern | web | `CI=true timeout 1200 npm test -- --reporter=json` | 812 passed, 0 failed, 3 skipped | 2 min 21 s | none |
| classmoor | api | `CI=true timeout 1200 npm test -- --json` | 702 passed, 0 failed, 29 skipped | 11 min | Postgres with the policy migrations and the seed script, both documented |
| classmoor | infra | none declared | [n/a: no test code] | | |
| classmoor | portal | `CI=true timeout 1200 npm test -- --json` | 506 passed, 3 failed, 12 skipped | 8 min | 3 gradebook snapshot tests fail on rounding |
| notewren | app | `CI=true timeout 1200 npm test -- --reporter=json` | 1,201 passed, 0 failed, 4 skipped | 4 min 30 s | none |
| notewren | sync-server | `CI=true timeout 1200 go test -json ./...` | 176 passed, 0 failed, 0 skipped | 1 min 30 s | no services needed |
| trackfinch | ops-dashboard | `CI=true timeout 1200 npm test -- --reporter=json` | 819 passed, 0 failed, 15 skipped | 10 min | none |
| trackfinch | platform-deploy | none declared | [n/a: no test code] | | |
| trackfinch | scan-ingest | `CI=true timeout 1200 npm test -- --reporter=json` | timed out | 20 min | waits for a Kafka broker; CI starts one as a service container (scan-ingest/.github/workflows/ci.yml:18), the README does not mention it |
| trackfinch | tracking-api | `CI=true timeout 1200 npm test -- --reporter=json` | 1,612 passed, 2 failed, 51 skipped | 17 min | Postgres from the repo's compose file; the 2 failures are ETA tests that assume TZ=UTC |

<!-- collapsible:end -->

<!-- chapter: 6. CI and merge gating -->

| Per product | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| <span title="higher is better">↑</span> Repos with a CI workflow on the branch read [script] | 66.7 (2 of 3: no CI in pdf-render) | 66.7 (2 of 3: no CI in infra) | 50.0 (1 of 2: no CI in sync-server) | **100.0 (4 of 4)** |
| <span title="higher is better">↑</span> Required checks and reviews before merge [read] | 1: checks required, no review | 1: one review required, no checks | 0: none | **2: checks and one review** |
| <span title="neutral, context only">◦</span> Recent CI runs on the branch read [script] | 98 of last 100 passed (api, web) | 75 of last 100 passed (api, portal) | 47 of last 50 passed (app) | 182 of last 200 passed (4 repos) |

<!-- chapter: 7. Security and platform -->

| Per product | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| <span title="higher is better">↑</span> Caller identity checked by the server in every service [read] | **2: every service** | **2: every service** | 1: some (export route skips it) | 1: some (carrier webhook skips it) |
| <span title="higher is better">↑</span> Where the frontend keeps the access token [read] | 0: localStorage (web/src/auth/session.ts:14) | **2: http-only cookie (api/src/auth/session.js:22)** | **2: memory, refreshed by http-only cookie (app/src/auth/token.ts:9)** | 1: mixed (ops-dashboard keeps a refresh token in sessionStorage) |
| <span title="higher is better">↑</span> Source of the tenant or account ID [read] | **2: verified identity** | **2: verified identity** | **2: verified identity** | 1: mixed (two routes trust an `X-Account-Id` header) |
| <span title="higher is better">↑</span> Data isolation enforced below the application [read] | 0: application filters only | **2: row-level security per school (api/db/policies/)** | 1: partly (per-user document store; shared metadata tables) | 0: application filters only |
| <span title="lower is better">↓</span> Routes that change or expose data without authentication [read] | 1 (public invoice PDF by id) | **0** | 1 (document export) | 2 (carrier webhook, replay route) |
| <span title="lower is better">↓</span> Production env file copied into the image [read] | **0** | **0** | **0** | 1 (scan-ingest/Dockerfile:14) |
| <span title="lower is better">↓</span> Committed env file [read] | **0** | 1 (portal/.env.development) | 1 (sync-server/.env) | **0** |
| <span title="lower is better">↓</span> Key material or secret in source or frontend bundle [read] | 0 | 0 | 0 | 0 |
| <span title="higher is better">↑</span> Secrets mounted from a secret store [read] | 1: partly (api yes, pdf-render reads a mounted env file) | **2: yes** | 0: no | **2: yes** |
| <span title="lower is better">↓</span> Credentials or identifiers written to logs [read] | **0** | 1 (request headers on 401) | **0** | 2 (carrier key on retry, customer email on lookup) |
| <span title="higher is better">↑</span> Rate limiting [read] | 0: none | **2: all public entry points** | 1: login only | **2: all public entry points** |
| <span title="higher is better">↑</span> Network policy in the repos [read] | 0: none | **2: default-deny with allow rules** | 0: none | 1: partial (ingest only) |
| <span title="higher is better">↑</span> Deployment manifests that run as non-root with a read-only root filesystem [read] | 1: non-root only | 2: both | [n/a: no deployment manifests in the repos; a compose file only] | 2: both |
| <span title="higher is better">↑</span> Liveness and readiness probes [read] | 1: liveness only | 2: both | [n/a: no deployment manifests in the repos; a compose file only] | 2: both |
| <span title="lower is better">↓</span> Dependency install without a lockfile in Dockerfiles [read] | **0** | **0** | 1 (sync-server copies go.mod without go.sum) | **0** |
| <span title="higher is better">↑</span> Metrics, tracing, alerts [read] | 1: metrics only | **2: all three** | 0: none | **2: all three** |

<!-- chapter: 8. What this page leaves out, and why -->

Chapters 2 to 7 carry no judgement; the only step beyond the facts is the direction mark on each row, which chapter 9 uses.

| Left out | Why |
|---|---|
| Judged scores, ranks and order of finish | They are judgements; they are on the Engineering Health page |
| Ratings and size classes (right-sized, over-engineered and similar) | They need judgement |
| Best and worst lists, lessons between products, fixes | They are recommendations, not facts |
| Test classifications (real, call-only, padding, dead) | They need a reader to judge intent |
| Who wrote or reviewed the code | Never measured |

| Limit | Effect |
|---|---|
| Patterns match text, not meaning | Counts can include false positives and miss disguised cases |
| Line counts skip blank and comment lines | Sizes are smaller than a raw line count |
| trackfinch's scan-ingest suite timed out waiting for a Kafka broker | Its tests and coverage are missing from trackfinch's totals, which say so |
| Literal or missing assertions are read in 40 files per product, the largest by lines | A sample, the same size for every product |

<!-- chapter: 9. A score computed from the rows -->

This chapter turns the rows above into one number per product by a fixed rule. No judgement was applied to the code for this score.

**The rule.**

- **Rows used:** every ↑ or ↓ row with a value for every product. Rows with a gap, rows where every product ties, and rows that cannot use one rule for every product are left out and listed below.
- **Comparative (3 or more products):** a product gets 1 point for each product it beats on a row and 0.5 for each tie. A chapter's score is the mean of its rows' points, times 10 divided by one less than the number of products, so 0 to 10.
- **Overall:** the mean of the chapter scores, so a chapter with many rows does not outweigh one with few.

Computed by `scripts/score.py` from `scoring/rows.json`, which also sets the bold cells. Rerun it to check every number here.

| Chapter | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| Code size and habits | 6.7 | 1.7 | 7.8 | 3.9 |
| Type safety | 9.2 | 0.0 | 6.2 | 4.6 |
| Tests run | 7.3 | 1.0 | 8.5 | 3.1 |
| CI and gating | 5.0 | 5.0 | 0.0 | 10.0 |
| Security and platform | 4.6 | 7.4 | 3.8 | 4.1 |
| **Overall** | **6.5** | **3.0** | **5.3** | **5.1** |

**Rows not scored.**

| Row | Reason |
|---|---|
| Test files the runner does not collect, per 100 test files | the Go test runner lists packages, not files, so the row cannot use one rule for notewren's sync-server |
| Key material or secret in source or frontend bundle | all tie |
| Deployment manifests that run as non-root with a read-only root filesystem | n/a for notewren |
| Liveness and readiness probes | n/a for notewren |

What this score suggests: where each product stands, row by row, on the facts this page could check for every product. What it does not show: how large a gap is, which rows matter most, anything that could not be checked for every product, or the quality of the design. It is a summary of the tables, not a verdict. classmoor scores lowest here and highest of the four on the security chapter, which is the kind of split the overall number hides.

<!-- chapter: 10. Epilogue: reading the metrics -->

Every number on this page answers a narrow question. Read a row together with its limits: no single row says whether a product is good.

| Metric | Why it matters | What a better value suggests | What it does not show |
|---|---|---|---|
| App code (lines) | The denominator for every rate | How much code there is to maintain | Features delivered; copied or generated code inflates it |
| Test lines per app line | How much has been invested in tests | Broad test effort | Test quality; fixtures and copied tests inflate it |
| Assertions per test case | How much each test checks | A value near 0 can point to call-only tests, which assert nothing | That more is better, so the row is neutral |
| Debug output and commented-out code per 1,000 app lines | Noise, possible data exposure, dead code that misleads | Review removes them | Risk; a little is harmless |
| App files of 500 lines or more | Harder to review and change | Where module structure lags | Whether a file is cohesive; generated files are fine large |
| Type escapes (`any`, casts, `!`, ignores) | Each one turns off checking at that point | The type system is trusted, not bypassed | Whether untrusted input is validated at runtime |
| Tests passed, failed, skipped | A green run on the branch read is evidence; a red or unrunnable one is a gap | The suite works as a gate | What the tests prove; see test honesty on the Health page |
| Line coverage, weighted by lines | Lines no test runs are certainly untested | How much code the suite reaches | That the lines it runs are checked |
| Time and setup to run the suites | A suite that is hard to run is run less | Developers can verify a change quickly | Whether the suite is valuable once it runs |
| CI and merge gating | A gate that requires nothing gates nothing | Changes are checked before they land | Pipelines outside the repos |
| Security and platform rows | Each is a common, checkable failure | The basics are in place | Threats these rows do not name, or live exposure |
