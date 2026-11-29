---
title: Engineering facts for ledgerloom
objective: Only counted, run or read facts about ledgerloom, plus one score computed mechanically from those facts against fixed bars.
---

```callout tone=info title="A synthetic example"
The products, numbers and findings on this page are invented and internally consistent. The page shows the format; it is not the output of a real evaluation.
```

<!-- chapter: 1. What this page is -->

This page holds only facts: counted by a script, produced by a command that was run, or read at a cited file and line. Chapters 2 to 7 hold no scores, ranks or ratings. Chapter 9 adds one score computed from the rows by a fixed rule, which anyone can recompute. The judged evaluation is a separate page, Engineering Health.

Snapshot: 2026-11-29. Each repo was read at the branch and commit listed in chapter 2. Each row shows the bar the score in chapter 9 uses, from `references/thresholds.md`.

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

**A bold cell meets the row's bar.** Neutral rows are never bold. `scripts/score.py` sets the bold, not the author.

<!-- chapter: 2. Scope -->

One product in 2 repos, both read at their default branch, `main`, at the latest commit as of 2026-11-29.

| Per product | ledgerloom |
|---|---|
| <span title="neutral, context only">◦</span> Repos [script] | 2 (api, client-sdk) |
| <span title="neutral, context only">◦</span> Branch read, from `MANIFEST.tsv` [script] | main |
| <span title="neutral, context only">◦</span> Commit dates read, from `MANIFEST.tsv` [script] | 2026-11-26 to 2026-11-28 |
| <span title="neutral, context only">◦</span> Main stack [read] | TypeScript: Fastify, Postgres; a client SDK generated from OpenAPI |

<!-- collapsible: Every repo: branch and commit -->

| Product | Repo | Branch | Commit | Date |
|---|---|---|---|---|
| ledgerloom | api | main | 6b2e1f8 | 2026-11-28 |
| ledgerloom | client-sdk | main | d40a7c3 | 2026-11-26 |

<!-- collapsible:end -->

<!-- chapter: 3. Code size and habits -->

| Per product | Bar | ledgerloom |
|---|---|---|
| <span title="neutral, context only">◦</span> App code (lines) [script] | none | 18,420 (api 14,960, client-sdk 3,460) |
| <span title="higher is better">↑</span> Test lines per app line [script] | meets 0.5, partial 0.2 | **0.61** |
| <span title="neutral, context only">◦</span> Assertions per test case [script] | none | 2.6 |
| <span title="lower is better">↓</span> `console.log`, `.debug`, `.info` per 1,000 app lines [script] | meets 1, partial 5 | **0.80** |
| <span title="lower is better">↓</span> Commented-out code lines per 1,000 app lines [script] | meets 1, partial 5 | 2.40 |
| <span title="lower is better">↓</span> App files of 500 lines or more, per 100 app files [script] | meets 2, partial 5 | 3.1 (5 / 162) |
| <span title="lower is better">↓</span> `eslint-disable` per 1,000 app lines [script] | meets 1, partial 3 | **0.40** |
| <span title="lower is better">↓</span> Empty `catch {}` per 1,000 app lines [script] | meets 0, partial 1 | 0.30 |

- **App code:** lines of application code, excluding tests, blanks and comments.
- **Test lines per app line:** test code lines divided by app code lines.
- **Assertions per test case:** assertion calls divided by test cases, as counted by `metrics.py`.
- **Debug output, commented-out code, `eslint-disable`, empty `catch`:** pattern matches per 1,000 app lines.
- **Large files:** app files of 500 lines or more, per 100 app files, with the count in brackets.

<!-- chapter: 4. Type safety and boundary validation -->

| Per product | Bar | ledgerloom |
|---|---|---|
| <span title="higher is better">↑</span> TypeScript share of JS and TS lines [script] | meets 95, partial 70 | **100.0** |
| <span title="lower is better">↓</span> `as any` per 1,000 TypeScript lines [script] | meets 1, partial 5 | **0.60** |
| <span title="lower is better">↓</span> `: any`, `<any>`, `any[]` per 1,000 TypeScript lines [script] | meets 2, partial 10 | 3.20 |
| <span title="lower is better">↓</span> `as unknown as` per 1,000 TypeScript lines [script] | meets 0.5, partial 2 | **0.40** |
| <span title="lower is better">↓</span> `as never` per 1,000 TypeScript lines [script] | meets 0, partial 1 | **0.00** |
| <span title="lower is better">↓</span> Non-null assertion `!` per 1,000 TypeScript lines [script] | meets 2, partial 10 | 5.70 |
| <span title="lower is better">↓</span> `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines [script] | meets 0.5, partial 2 | **0.20** |
| <span title="neutral, context only">◦</span> Runtime validation libraries [script] | none | zod (api) |
| <span title="higher is better">↑</span> Typed contract shared by frontend and backend [read] | meets 2, partial 1 | **2: one shared source (client-sdk/src/generated/ from api/openapi.yaml); the client is the SDK, there is no web frontend** |

Both repos are TypeScript. The SDK's generated types (client-sdk/src/generated/) are counted as app code, so they are in every type-safety rate.

<!-- chapter: 5. Tests that were run -->

Each repo's own test command ran once with `CI=true` and a hard timeout of 1,200 seconds, after the repo's documented setup. The typecheck, lint and format commands each repo declares ran the same way. Both repos hold test code and declare a test command. What it took to run the suites is a fact about the product, recorded below.

| Per product | Bar | ledgerloom |
|---|---|---|
| <span title="lower is better">↓</span> Repos with no test code, percent of repos [script] | meets 0, partial 0 | **0.0 (0 of 2)** |
| <span title="lower is better">↓</span> Unit runs that did not finish, percent of unit runs [ran] | meets 0, partial 0 | **0.0 (0 of 2)** |
| <span title="lower is better">↓</span> Repos with a failing test, percent of repos with a reported run [ran] | meets 0, partial 0 | 50.0 (1 of 2: client-sdk, one retry-timing test) |
| <span title="neutral, context only">◦</span> Tests passed, failed, skipped [ran] | none | 1,146 / 1 / 3 |
| <span title="higher is better">↑</span> Typecheck [ran] | meets 2, partial 1 | **2: passes** |
| <span title="lower is better">↓</span> Lint errors per 1,000 app and test lines [ran] | meets 0, partial 1 | 0.13 (4 / 29,660; all in client-sdk) |
| <span title="lower is better">↓</span> Files failing the format check, per 100 app and test files [ran] | meets 0, partial 2 | **0.0 (0 / 258)** |
| <span title="lower is better">↓</span> Test files the runner does not collect, per 100 test files [ran] | meets 0, partial 2 | **0.0 (0 / 96)** |
| <span title="lower is better">↓</span> Literal or missing assertions per 100 test cases read [read] | meets 0, partial 3 | 0.5 (2 / 380 cases in 40 files read) |
| <span title="higher is better">↑</span> Line coverage, weighted by lines [ran] | meets 70, partial 50 | 66.2 |
| <span title="neutral, context only">◦</span> Time and setup to run the suites [ran] | none | 5 min 22 s; Postgres from the repo's compose file |

<!-- collapsible: Per repo: command, result, time and setup -->

| Product | Repo | Command | Result | Time | Setup and gaps |
|---|---|---|---|---|---|
| ledgerloom | api | `CI=true timeout 1200 npm test -- --reporter=json` | 934 passed, 0 failed, 3 skipped | 4 min 34 s | Postgres from the repo's compose file |
| ledgerloom | client-sdk | `CI=true timeout 1200 npm test -- --reporter=json` | 212 passed, 1 failed, 0 skipped | 0 min 48 s | one retry test asserts on elapsed wall-clock time |

<!-- collapsible:end -->

<!-- chapter: 6. CI and merge gating -->

| Per product | Bar | ledgerloom |
|---|---|---|
| <span title="higher is better">↑</span> Repos with a CI workflow on the branch read [script] | meets 100, partial 50 | **100.0 (2 of 2)** |
| <span title="higher is better">↑</span> Required checks and reviews before merge [read] | meets 2, partial 1 | 1: checks required, no review |
| <span title="neutral, context only">◦</span> Recent CI runs on the branch read [script] | none | 57 of last 60 passed (api, client-sdk) |

<!-- chapter: 7. Security and platform -->

| Per product | Bar | ledgerloom |
|---|---|---|
| <span title="higher is better">↑</span> Caller identity checked by the server in every service [read] | meets 2, partial 1 | **2: every route (api/src/auth/verify.ts:12)** |
| <span title="higher is better">↑</span> Where the frontend keeps the access token [read] | meets 2, partial 1 | [n/a: no frontend; the SDK takes a key from the calling service] |
| <span title="higher is better">↑</span> Source of the tenant or account ID [read] | meets 2, partial 1 | **2: verified identity (the API key's organization)** |
| <span title="higher is better">↑</span> Data isolation enforced below the application [read] | meets 2, partial 1 | 1: partly (row-level security on journal entries; accounts filtered in code) |
| <span title="lower is better">↓</span> Routes that change or expose data without authentication [read] | meets 0, partial 1 | **0** |
| <span title="lower is better">↓</span> Production env file copied into the image [read] | meets 0, partial 0 | **0** |
| <span title="lower is better">↓</span> Committed env file [read] | meets 0, partial 0 | **0** |
| <span title="lower is better">↓</span> Key material or secret in source or frontend bundle [read] | meets 0, partial 0 | **0** |
| <span title="higher is better">↑</span> Secrets mounted from a secret store [read] | meets 2, partial 1 | 1: partly (database URL from a secret; webhook signing key from a ConfigMap, api/deploy/chart/templates/configmap.yaml:9) |
| <span title="lower is better">↓</span> Credentials or identifiers written to logs [read] | meets 0, partial 1 | 1 (request bodies on 4xx: api/src/plugins/log.ts:27) |
| <span title="higher is better">↑</span> Rate limiting [read] | meets 2, partial 1 | 1: write routes only |
| <span title="higher is better">↑</span> Network policy in the repos [read] | meets 2, partial 1 | 0: none |
| <span title="higher is better">↑</span> Deployment manifests that run as non-root with a read-only root filesystem [read] | meets 2, partial 1 | 1: non-root only |
| <span title="higher is better">↑</span> Liveness and readiness probes [read] | meets 2, partial 1 | **2: both** |
| <span title="lower is better">↓</span> Dependency install without a lockfile in Dockerfiles [read] | meets 0, partial 1 | **0** |
| <span title="higher is better">↑</span> Metrics, tracing, alerts [read] | meets 2, partial 1 | 1: metrics and traces, no alerts |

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
| One client-sdk test depends on wall-clock time | It failed in the reported run and passed on a rerun; the reported run counts |
| Literal or missing assertions are read in 40 files, the largest by lines | A sample, not every test file |

<!-- chapter: 9. A score computed from the rows -->

This chapter turns the rows above into one number per product by a fixed rule. No judgement was applied to the code for this score.

**The rule.**

- **Rows used:** every ↑ or ↓ row with a value and a bar. Rows with a gap are left out and listed below.
- **Solo (1 or 2 products):** a row scores 1 if it meets its bar, 0.5 if it reaches the partial bar, 0 otherwise; bars are in `references/thresholds.md`. A chapter's score is the mean times 10.
- **Overall:** the mean of the chapter scores, so a chapter with many rows does not outweigh one with few.

Computed by `scripts/score.py` from `scoring/rows.json`, which also sets the bold cells. Rerun it to check every number here.

| Chapter | ledgerloom |
|---|---|
| Code size and habits | 7.5 |
| Type safety | 8.8 |
| Tests run | 7.2 |
| CI and gating | 7.5 |
| Security and platform | 7.3 |
| **Overall** | **7.7** |

**Rows not scored.**

| Row | Reason |
|---|---|
| Where the frontend keeps the access token | n/a for ledgerloom |

What this score suggests: how many of the checkable rows meet a common bar. What it does not show: how far a value misses its bar, which rows matter most, anything the rows cannot check, or the quality of the design. It is a summary of the tables, not a verdict.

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
