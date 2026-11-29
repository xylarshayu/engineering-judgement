---
title: Engineering health of ledgerloom
objective: How ledgerloom does on design, code, tests, delivery and security, judged from evidence and independently checked, with stated limits.
---

```callout tone=info title="A synthetic example"
The product, numbers and findings on this page are invented and internally consistent. The page shows the format; it is not the output of a real evaluation.
```

ledgerloom (a ledger API), read on 2026-11-29 at the branches listed on the methodology page. The evaluation looks at the code and its systems only, never at people. With one product, every score is read against the calibration (5 typical, 8 strong professional team, 10 exemplary), not against another product.

It ran in two passes over the same code. The **design pass** asks how well the product solves its hardest problems, whether its complexity is earned, how disciplined its contracts and types are, and how much debt it carries. The **engineering-system pass** asks what its tests prove, whether CI gates merges, how robust, secure and operable it is, and how easy it is to join.

Chapters are marked by priority:

- **P0**: read these if you read nothing else (chapters 1, 3, 4 and 9).
- **P1**: read before you act on the product (chapters 2, 5 to 8, 10 and 11).
- **P2**: how the evaluation was done and where it can be wrong (chapters 12 and 13).

<!-- chapter: 1. The result (P0) -->

**The scores.** Engineering is the mean of 13 engineering-system dimensions, design the mean of 8 design dimensions, and combined is half of each. The rule was fixed before any score was seen (`aggregation.md`).

| Product | Engineering | Design | Combined |
|---|---|---|---|
| ledgerloom | 6.3 | 6.7 | 6.5 |

**P0.**

- **ledgerloom is between typical and strong** on both passes (engineering 6.3, design 6.7, combined 6.5 on a scale where 5 is typical and 8 strong). The two passes are within 0.4 of each other, a tie.
- **The core is the strength:** an unbalanced entry cannot be committed, and balances as of any date come from snapshots. Chapters 3 and 4.
- **The weak points sit beside the core:** transfers skip the idempotency that posting has, accounts are isolated only in code, and a legacy v0 route keeps a second posting path. Chapters 3, 6 and 9.
- **Operations and delivery lag the code:** no alert rules, no review before merge, and SDK releases that skip the tests. Chapters 8 and 9.

```callout tone=info title="How exact are these numbers?"
Treat every score as plus or minus 1. A gap of more than about a point is real; a smaller one is not.
```

<!-- collapsible: All scores, per dimension -->

| Engineering system | ledgerloom |
|---|---|
| Codebase maturity | 7 |
| Organization coherence | 7 |
| Code cleanliness | 6 |
| Architecture fit | 7 |
| Runtime robustness | 7 |
| Modernity | 7 |
| Security posture | 5 |
| Operability and observability | 5 |
| Docs and onboarding | 6 |
| Verification breadth | 6 |
| Verification honesty | 7 |
| CI gating | 6 |
| Test maintainability | 6 |

| Design | ledgerloom |
|---|---|
| Solution design | 7.0 |
| API and contract discipline | 8.0 |
| Type safety | 7.0 |
| Structure and boundaries | 6.0 |
| Implementation quality | 6.5 |
| Engineering proportionality | 7.0 |
| Tech debt (10 = little) | 6.0 |
| Problem-solving novelty (5 = standard patterns done well) | 6.0 |

No cell had sources 2 or more points apart, so there are no disagreements to report.

<!-- collapsible:end -->

<!-- chapter: 2. The product (P1) -->

| Product | What it does | Repos | Branch read | Stack |
|---|---|---|---|---|
| ledgerloom | Records money movements between accounts for other applications as balanced double entries, and answers balance queries at any date (inferred from api/src/routes/ and api/README.md:1-10) | 2 | main | TypeScript: Fastify, Postgres; a client SDK generated from OpenAPI |

<!-- chapter: 3. How it solves its hardest problems (P0) -->

| Hardest problem | Rating | Evidence |
|---|---|---|
| Every entry balances, even under concurrent posting | sophisticated | a deferred constraint, api/db/migrations/0007_balanced_entries.sql:1-34, design report |
| Posting exactly once when callers retry | competent | api/src/entries/post.ts:22-61; transfers take no key (api/src/transfers/create.ts:18), design verification |
| Balances as of any date without scanning history | sophisticated | api/src/balances/asOf.ts:10-88, design report |
| Amounts in several currencies | competent | integer minor units, one currency per entry, api/src/money/amount.ts:1-40, design report |

The hard ledger problems are solved in the database, where code cannot get around them. The one gap is that the transfer route does not use the idempotent posting path, and the SDK retries it on 5xx, so a retried transfer can post twice.

<!-- chapter: 4. Is the complexity earned? (P0) -->

| Subsystem | Class | Evidence |
|---|---|---|
| Posting engine | right_sized | post.ts:22-61 and the deferred constraint; kept by the verifier |
| Balance snapshots | right_sized | asOf.ts:10-88; kept |
| SDK middleware chain | over_engineered | six hooks, one middleware uses them (client-sdk/src/middleware/); kept |
| Account access checks | under_engineered | filtered in code only (api/src/accounts/repo.ts:30); kept |

Complexity is earned where the money is. The over-built part is small and in the SDK; the under-built part is a security boundary.

<!-- chapter: 5. APIs, contracts and type safety (P1) -->

- `api/openapi.yaml` generates the SDK's types, so the client and the server share one contract.
- zod at every v1 route, one problem-details error shape, versioned routes. The v0 route validates by hand.
- All TypeScript, with 0.60 `as any` per 1,000 lines. The non-null rate (5.70 per 1,000) comes mostly from generated SDK code (architecture report).

Type-safety figures are from the facts page, chapter 4.

<!-- chapter: 6. Structure and tech debt (P1) -->

Routes, services and data layers in the api; generated types, a client and a middleware chain in the SDK. Debt: the legacy v0 posting route (M), accounts filtered in code only (S), the SDK middleware chain (S).

**The other dimensions.** The evidence for each dimension no other chapter covers.

| Dimension | ledgerloom |
|---|---|
| Codebase maturity | One set of conventions and complete migrations; a legacy v0 route kept beside v1 (architecture report) |
| Organization coherence | One generated contract and one error shape across both repos (architecture report) |
| Code cleanliness | Few debug calls; commented-out code clusters in the v0 route (architecture report) |
| Architecture fit | One API and one database with snapshots: the shape fits a ledger (architecture report) |
| Runtime robustness | Balanced entries and idempotent posting; transfers are not idempotent (verification) |
| Modernity | Node 22, Fastify 5, current lockfiles (architecture report) |
| Operability and observability | Logs, metrics and traces; no alert rules (verification) |
| Docs and onboarding | Setup in two commands; no architecture notes (architecture report) |
| Implementation quality | Consistent errors and tested rounding; swallowed errors in the snapshot job (design report) |
| Problem-solving novelty | Standard ledger patterns applied with care (design report) |

<!-- chapter: 7. Tests: what a green run proves (P1) -->

Forty test files, the largest by lines, were read and classed. Each file is classed by what it mostly proves. The facts page's "Literal or missing assertions" row counts single test cases in the same 40 files, and its uncollected-files row counts every test file, so those numbers differ from the classes below.

| Class | ledgerloom |
|---|---|
| real | 33 |
| call_only | 3 |
| padding | 3 |
| dead | 1 |

- Property tests post 1,000 random entry batches and assert that every balance equals the sum of its lines (api/test/ledger.prop.test.ts).
- Balanced posting, idempotent posting and balances as of a date have real tests. Retrying a transfer has none.
- One client-sdk test expects a retry within 700 ms of real time (client-sdk/test/retry.test.ts:44). It failed in the reported run and passed on a rerun.
- The v0 tests are skipped (api/test/v0/legacy.test.ts:1), so the second posting path runs untested.

<!-- chapter: 8. CI gating (P1) -->

| What runs | Blocks a merge | Passing on the branch read |
|---|---|---|
| lint, typecheck and tests in api and client-sdk | checks required, no review | 57 of the last 60 runs |

client-sdk publishes a release from any tag without running the test job (client-sdk/.github/workflows/release.yml:8), so a tagged commit can ship with failing tests.

<!-- chapter: 9. Security (P0) -->

- **Strong:** API keys are verified on every route and the organization comes from the key, never from the request (api/src/auth/verify.ts:12-40). Journal entries have row-level security (api/db/policies/entries.sql:1-22). No open route, no committed env file, no secret in source.
- **Accounts are isolated in code only** (api/src/accounts/repo.ts:30): a query that forgets the filter returns another organization's accounts.
- **Request bodies are logged on 4xx** (api/src/plugins/log.ts:27), and posting bodies carry account holder names. Both evaluators missed this; the verifier found it.
- **Rate limits cover write routes only**, and the chart has no network policy.

<!-- chapter: 10. Best and worst (P1) -->

- **Best:** every journal entry must balance, enforced in the database by a deferred constraint (api/db/migrations/0007_balanced_entries.sql:1-34).
- **Worst:** transfers take no idempotency key while the SDK retries them, so a retried transfer can post twice (api/src/transfers/create.ts:18, client-sdk/src/client.ts:96).

<!-- chapter: 11. First fixes (P1) -->

| Fix | Why first | Size |
|---|---|---|
| Route transfers through the idempotent posting path | a retried transfer can post twice | S |
| Stop logging request bodies on 4xx | account holder names in logs | S |
| Add row-level security to accounts | isolation that does not depend on every query | M |
| Run the tests before an SDK release and require a review | releases and merges that skip the gate | S |
| Add alert rules for failed postings | nothing pages when posting fails | S |

<!-- chapter: 12. How the evaluation was done, and its limits (P2) -->

```diagram title="Two passes over the same code"
flowchart LR
  C["Code at the chosen branch"] --> E1["Engineering pass: two evaluations"]
  C --> E2["Design pass: one evaluation, read-only"]
  E1 --> V1["Adversarial verifier"]
  E2 --> V2["Adversarial verifier"]
  V1 --> J1["Two judges"]
  V2 --> J2["One judge, no code access"]
  J1 --> R["Cells by the fixed rule, then integrity critic and source check"]
  J2 --> R
```

**P2.** The methodology page covers the method in full, with what is needed to rerun it.

- **Adversarial checks.** The engineering verifier checked 14 claims, refuted 3 and lowered 3 scores by 1. The design verifier checked 10 claims, refuted 2 and lowered 2 scores by 1; no subsystem was reclassified.
- **How judges saw the reports.** The named reports, scored against the calibration. With one product there is nothing to hide a name from.
- **Rules fixed in advance.** Engineering cell: the median of the verifier and both judges. Design cell: the mean of the verifier and the judge, rounded to 0.5. Combined: half of each mean. Stamped in `aggregation.md` before any score; unchanged.
- **How far the judges moved.** All three judges started from the verifier's corrected scores. Both engineering judges lowered security posture from 6 to 5 for the request-body logging the verifier found but did not score, so that cell is 5; judge 2 also lowered verification honesty to 6, which the median does not carry. The design judge raised implementation quality from 6 to 7, so that cell is 6.5.
- **Integrity check.** A separate session recomputed every cell and mean from `scoring/matrices.json`, matched the matrices to the json blocks in the reports and judge files, and opened 18 cited references in the code. Its findings and their dispositions are in `checks/health--integrity.md`.

**Limits:**

- Every suite ran; the one failing test is timing-dependent and passed on a rerun.
- Pipelines and settings outside the repos (hosted CI settings beyond branch protection, the alerting system, cloud consoles) were not visible. Alert rules may exist outside the repos.
- Scores describe the code at the snapshot, not its direction.
- Evaluators and verifiers were one model family, judges another; a mistake both families are prone to can survive every stage.
- The facts score and these scores can diverge sharply. The facts score counts checkable rows against fixed bars; these scores are judged against the calibration from what the code does.

<!-- collapsible: Appendix: source matrices for every cell -->

**Engineering pass.**

| Dimension | Product | Verifier | Judge 1 | Judge 2 |
|---|---|---|---|---|
| Codebase maturity | ledgerloom | 7 | 7 | 7 |
| Organization coherence | ledgerloom | 7 | 7 | 7 |
| Code cleanliness | ledgerloom | 6 | 6 | 6 |
| Architecture fit | ledgerloom | 7 | 7 | 7 |
| Runtime robustness | ledgerloom | 7 | 7 | 7 |
| Modernity | ledgerloom | 7 | 7 | 7 |
| Security posture | ledgerloom | 6 | 5 | 5 |
| Operability and observability | ledgerloom | 5 | 5 | 5 |
| Docs and onboarding | ledgerloom | 6 | 6 | 6 |
| Verification breadth | ledgerloom | 6 | 6 | 6 |
| Verification honesty | ledgerloom | 7 | 7 | 6 |
| CI gating | ledgerloom | 6 | 6 | 6 |
| Test maintainability | ledgerloom | 6 | 6 | 6 |

**Design pass.**

| Dimension | Product | Verifier | Judge 1 |
|---|---|---|---|
| Solution design | ledgerloom | 7 | 7 |
| API and contract discipline | ledgerloom | 8 | 8 |
| Type safety | ledgerloom | 7 | 7 |
| Structure and boundaries | ledgerloom | 6 | 6 |
| Implementation quality | ledgerloom | 6 | 7 |
| Engineering proportionality | ledgerloom | 7 | 7 |
| Tech debt (10 = little) | ledgerloom | 6 | 6 |
| Problem-solving novelty (5 = standard patterns done well) | ledgerloom | 6 | 6 |

<!-- collapsible:end -->

<!-- chapter: 13. Epilogue: reading the scores (P2) -->

**P2.** Each score answers a narrow question. This chapter says why each question matters, what a high score suggests, and what it cannot show.

### Design dimensions

| Dimension | Why it matters | A high score suggests | It does not show |
|---|---|---|---|
| Solution design | The hardest problems are where failures cost most | Hard paths that plan for failure and prove it | Feature completeness or business fit |
| API and contract discipline | Bad data and breaking changes enter at boundaries | Validated, consistent, versioned boundaries | How clients find and use the API |
| Type safety | The compiler catches errors more cheaply than users do | Few escape hatches, and untrusted data checked at runtime | That the logic is correct |
| Structure and boundaries | It decides how far a change spreads | Layers and dependencies that are enforced, not only agreed | That the split will suit future needs |
| Implementation quality | Everyday failure handling | Consistent error handling and covered edge cases | That the code has no bugs |
| Engineering proportionality | Excess complexity taxes every change; too little causes incidents | Complexity the problem earns | Delivery speed; this is the most judgement-heavy dimension |
| Tech debt (10 = little) | Debt charges interest on every change | Few hotspots, workarounds or half-finished migrations | Age effects: a young product has had less time to build up debt |
| Problem-solving novelty | Designs fitted closely to the problem can solve what standard patterns cannot | Original ideas that work | Value; standard patterns done well score 5, and that is a good result |

### Engineering-system dimensions

| Dimension | Why it matters | A high score suggests | It does not show |
|---|---|---|---|
| Codebase maturity | Settled code is cheaper to change | Conventions followed, migrations finished | Age or stability in production |
| Organization coherence | One set of patterns lowers the cost of moving between repos | Shared contracts, consistent layout | That the boundaries are the right ones |
| Code cleanliness | Slop hides intent and bugs | Little dead, duplicated or narrating code | Design quality |
| Architecture fit | The shape should match the mission | Neither over- nor under-built | That the mission will not change |
| Runtime robustness | Failures happen on the paths nobody tested | Validation, timeouts, retries and integrity where needed | Behaviour under real load |
| Modernity | Old stacks carry security and hiring cost | Current, supported versions and practices | That newer is better for this product |
| Security posture | Breaches cost most | The common failures are closed | Threats not looked for; live exposure |
| Operability and observability | You cannot fix what you cannot see | Logs, metrics, traces, probes and alerts | Incident history |
| Docs and onboarding | New engineers cost less when they can start alone | A stranger can build, run and change it | Docs outside the repos |
| Verification breadth | Untested kinds of failure ship | Unit, integration and end-to-end where they matter | That the tests are honest |
| Verification honesty | A test that cannot fail proves nothing | Tests that fail when the code breaks | Coverage of every path |
| CI gating | A gate that requires nothing gates nothing | Checks that run on every change and block a merge | Pipelines outside the repos |
| Test maintainability | A brittle suite gets skipped | Focused, readable tests, cheap to change | That the suite is complete |

### The combined score

Half design mean, half engineering mean, by a rule fixed before any score was seen. It summarizes 21 judged dimensions; read the dimensions before the total, and treat gaps under about 1 point as ties.
