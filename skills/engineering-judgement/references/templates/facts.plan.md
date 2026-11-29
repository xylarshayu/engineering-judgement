---
title: Engineering facts for <PRODUCTS>
objective: Only counted, run or read facts about <PRODUCTS>, plus one score computed mechanically from those facts.
---

<!-- chapter: 1. What this page is -->

This page holds only facts: counted by a script, produced by a command that was run, or read at a cited file and line. Chapters 2 to 7 hold no scores, ranks or ratings. Chapter 9 adds one score computed from the rows by a fixed rule, which anyone can recompute. The judged evaluation is a separate page, Engineering Health.

Snapshot: `<DATE>`. Each repo was read at the branch and commit listed in chapter 2. Products are listed alphabetically in every table.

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

**A bold cell is the best value in a row that the score in chapter 9 uses, counts included; tied best values are all bold.** In solo mode, a bold cell meets the row's bar. Neutral rows are never bold. `scripts/score.py` sets the bold, not the author.

<!-- chapter: 2. Scope -->

`<One paragraph: how many products and repos, the branch rule, anything shared between products.>`

| Per product | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| <span title="neutral, context only">◦</span> Repos [script] | `<value>` | `<value>` | `<value>` |
| <span title="neutral, context only">◦</span> Branch read, from `MANIFEST.tsv` [script] | `<value>` | `<value>` | `<value>` |
| <span title="neutral, context only">◦</span> Commit dates read, from `MANIFEST.tsv` [script] | `<value>` | `<value>` | `<value>` |
| <span title="neutral, context only">◦</span> Main stack [read] | `<value>` | `<value>` | `<value>` |

<!-- collapsible: Every repo: branch and commit -->

| Product | Repo | Branch | Commit | Date |
|---|---|---|---|---|
| `<PRODUCT>` | `<repo>` | `<branch>` | `<commit>` | `<date>` |

<!-- collapsible:end -->

<!-- chapter: 3. Code size and habits -->

| Per product | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| <span title="neutral, context only">◦</span> App code (lines) [script] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Test lines per app line [script] | `<value>` | `<value>` | `<value>` |
| <span title="neutral, context only">◦</span> Assertions per test case [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> `console.log`, `.debug`, `.info` per 1,000 app lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Commented-out code lines per 1,000 app lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> App files of 500 lines or more, per 100 app files [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> `eslint-disable` per 1,000 app lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Empty `catch {}` per 1,000 app lines [script] | `<value>` | `<value>` | `<value>` |

`<What each row counts: one line per row, from the row rules in prompts/facts-collector.md.>`

<!-- chapter: 4. Type safety and boundary validation -->

| Per product | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| <span title="higher is better">↑</span> TypeScript share of JS and TS lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> `as any` per 1,000 TypeScript lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> `: any`, `<any>`, `any[]` per 1,000 TypeScript lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> `as unknown as` per 1,000 TypeScript lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> `as never` per 1,000 TypeScript lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Non-null assertion `!` per 1,000 TypeScript lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines [script] | `<value>` | `<value>` | `<value>` |
| <span title="neutral, context only">◦</span> Runtime validation libraries [script] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Typed contract shared by frontend and backend [read] | `<value>` | `<value>` | `<value>` |

`<For a product with no TS or JS code: [n/a: no TS/JS code] in that product's cells, and one line saying the rows are dropped from the score for every product.>`

<!-- chapter: 5. Tests that were run -->

`<Which declared commands ran, one-shot with CI=true and a hard timeout, by each repo's own command; or that no suite ran, and why. Which repos declare no command.>` What it took to run them is a fact about the product, recorded below.

| Per product | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| <span title="lower is better">↓</span> Repos with no test code, percent of repos [script] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Unit runs that did not finish, percent of unit runs [ran] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Repos with a failing test, percent of repos with a reported run [ran] | `<value>` | `<value>` | `<value>` |
| <span title="neutral, context only">◦</span> Tests passed, failed, skipped [ran] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Typecheck [ran] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Lint errors per 1,000 app and test lines [ran] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Files failing the format check, per 100 app and test files [ran] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Test files the runner does not collect, per 100 test files [ran] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Literal or missing assertions per 100 test cases read [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Line coverage, weighted by lines [ran] | `<value>` | `<value>` | `<value>` |
| <span title="neutral, context only">◦</span> Time and setup to run the suites [ran] | `<value>` | `<value>` | `<value>` |

<!-- collapsible: Per repo: command, result, time and setup -->

| Product | Repo | Command | Result | Time | Setup and gaps |
|---|---|---|---|---|---|
| `<PRODUCT>` | `<repo>` | `<command>` | `<result>` | `<time>` | `<setup, or [n/a: reason]>` |

<!-- collapsible:end -->

<!-- chapter: 6. CI and merge gating -->

| Per product | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| <span title="higher is better">↑</span> Repos with a CI workflow on the branch read [script] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Required checks and reviews before merge [read] | `<value>` | `<value>` | `<value>` |
| <span title="neutral, context only">◦</span> Recent CI runs on the branch read [script] | `<value>` | `<value>` | `<value>` |

<!-- chapter: 7. Security and platform -->

| Per product | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| <span title="higher is better">↑</span> Caller identity checked by the server in every service [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Where the frontend keeps the access token [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Source of the tenant or account ID [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Data isolation enforced below the application [read] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Routes that change or expose data without authentication [read] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Production env file copied into the image [read] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Committed env file [read] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Key material or secret in source or frontend bundle [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Secrets mounted from a secret store [read] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Credentials or identifiers written to logs [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Rate limiting [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Network policy in the repos [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Deployment manifests that run as non-root with a read-only root filesystem [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Liveness and readiness probes [read] | `<value>` | `<value>` | `<value>` |
| <span title="lower is better">↓</span> Dependency install without a lockfile in Dockerfiles [read] | `<value>` | `<value>` | `<value>` |
| <span title="higher is better">↑</span> Metrics, tracing, alerts [read] | `<value>` | `<value>` | `<value>` |

<!-- chapter: 8. What this page leaves out, and why -->

Chapters 2 to 7 carry no judgement; the only step beyond the facts is the direction mark on each row, which chapter 9 uses.

| Left out | Why |
|---|---|
| Judged scores, ranks and order of finish | They are judgements; they are on the Engineering Health page |
| Ratings and size classes (right-sized, over-engineered and similar) | They need a reviewer's judgement |
| Best and worst lists, lessons between products, fixes | They are recommendations, not facts |
| Test classifications (real, call-only, padding, dead) | They need a reader to judge intent |
| People: authors, reviewers, team size | Never measured |
| `<Any row dropped from this page>` | `<why>` |

| Limit | Effect |
|---|---|
| Patterns match text, not meaning | Counts can include false positives and miss disguised cases |
| Line counts skip blank and comment lines | Sizes are smaller than a raw line count |
| `<Suites that could not run>` | `<their rows carry [n/a: reason]>` |

<!-- chapter: 9. A score computed from the rows -->

This chapter turns the rows above into one number per product by a fixed rule. No reviewer judged the code for this score.

**The rule.**

- **Rows used:** every ↑ or ↓ row with a value for every product. Rows with a gap, rows where every product ties (comparative only), and rows that cannot use one rule for every product are left out and listed below.
- **Comparative (3 or more products):** a product gets 1 point for each product it beats on a row and 0.5 for each tie. A chapter's score is the mean of its rows' points, times 10 divided by one less than the number of products, so 0 to 10.
- **Solo (1 or 2 products):** a row scores 1 if it meets its bar, 0.5 if it reaches the partial bar, 0 otherwise; bars are in `references/thresholds.md`. A chapter's score is the mean times 10.
- **Overall:** the mean of the chapter scores, so a chapter with many rows does not outweigh one with few.

Computed by `scripts/score.py` from `scoring/rows.json`, which also sets the bold cells. Rerun it to check every number here.

`<Paste the chapter table from scoring/score.md.>`

`<Paste the "Rows not scored" table from scoring/score.md.>`

What this score suggests: where each product stands, row by row, on the facts this page could check for every product. What it does not show: how large a gap is, which rows matter most, anything that could not be checked for every product, or the quality of the design. It is a summary of the tables, not a verdict.

<!-- chapter: 10. Epilogue: reading the metrics -->

Every number on this page answers a narrow question. Read a row together with its limits: no single row says whether a product is good.

| Metric | Why it matters | What a better value suggests | What it does not show |
|---|---|---|---|
| App code (lines) | The denominator for every rate | How much code there is to maintain | Features delivered; copied or generated code inflates it |
| Test lines per app line | How much has been invested in tests | Broad test effort | Test quality; fixtures and copied tests inflate it |
| Assertions per test case | How much each test checks | A value near 0 can point to call-only tests, which assert nothing | That more is better, so the row is neutral |
| Debug output and commented-out code | Noise, possible data exposure, dead code that misleads | Review removes them | Risk; a little is harmless |
| Large files | Harder to review and change | Where module structure lags | Whether a file is cohesive; generated files are fine large |
| Type escapes (`any`, casts, `!`, ignores) | Each one turns off checking at that point | The type system is trusted, not bypassed | Whether untrusted input is validated at runtime |
| Tests run and failures | A green run on the branch read is evidence; a red or unrunnable one is a gap | The suite works as a gate | What the tests prove; see test honesty on the Health page |
| Line coverage | Lines no test runs are certainly untested | How much code the suite reaches | That the lines it runs are checked |
| Cost to run | A suite that is hard to run is run less | Developers can verify a change quickly | Whether the suite is valuable once it runs |
| CI and merge gating | A gate that requires nothing gates nothing | Changes are checked before they land | Pipelines outside the repos |
| Security and platform rows | Each is a common, checkable failure | The basics are in place | Threats these rows do not name, or live exposure |
| `<Any other row>` | `<why>` | `<suggests>` | `<does not show>` |
