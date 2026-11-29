---
title: Engineering health of billfern, classmoor, notewren and trackfinch
objective: How billfern, classmoor, notewren and trackfinch do on design, code, tests, delivery and security, judged from evidence and independently checked, with stated limits.
---

```callout tone=info title="A synthetic example"
The products, numbers and findings on this page are invented and internally consistent. The page shows the format; it is not the output of a real evaluation.
```

billfern (invoicing), classmoor (a school portal), notewren (a notes app) and trackfinch (parcel tracking), each read on 2026-11-29 at the branches listed on the methodology page. The evaluation looks at the code and its systems only, never at people. The scorecard keeps the order `scorecard.py` writes (highest combined score first); every other table lists products alphabetically.

It ran in two passes over the same code. The **design pass** asks how well each product solves its hardest problems, whether its complexity is earned, how disciplined its contracts and types are, and how much debt it carries. The **engineering-system pass** asks what its tests prove, whether CI gates merges, how robust, secure and operable it is, and how easy it is to join.

Chapters are marked by priority:

- **P0**: read these if you read nothing else (chapters 1, 3, 4 and 9).
- **P1**: read before you act on a product (chapters 2, 5 to 8, and 10 to 12).
- **P2**: how the evaluation was done and where it can be wrong (chapters 13 and 14).

<!-- chapter: 1. The result (P0) -->

**The scores.** Engineering is the mean of 13 engineering-system dimensions, design the mean of 8 design dimensions, and combined is half of each. The rule was fixed before any score was seen (`aggregation.md`).

| Product | Engineering | Design | Combined |
|---|---|---|---|
| notewren | 6.1 | 6.9 | 6.5 |
| billfern | 6.2 | 6.7 | 6.5 |
| trackfinch | 6.5 | 5.5 | 6.0 |
| classmoor | 5.5 | 4.8 | 5.1 |

**P0.**

- **notewren and billfern tie at the top** (6.5 each; 6.51 and 6.46 before rounding). trackfinch, at 6.0, is 0.5 below both, so the top three are close to a three-way tie. classmoor, at 5.1, is 1.4 below notewren and billfern, a real gap, and 0.9 below trackfinch, a tie. Chapters 3 and 4.
- **The two passes separate the products differently.** On engineering all four are within about 1 point (5.5 to 6.5), with trackfinch highest on operations and gating. On design, notewren (6.9) and billfern (6.7) lead trackfinch (5.5) and classmoor (4.8) by more than a point; trackfinch is held down by an over-built ingest core. Chapters 4 and 8.
- **classmoor has the strongest security and platform and the weakest code hygiene**: isolation in the database and default-deny networking, beside a failing typecheck and 212 lint errors. Chapters 6 and 9.
- **Every other product has at least one route that changes or exposes data without authentication.** Chapter 9.
- **notewren's tests prove the most per test; its server has no CI and nothing gates a merge.** Chapters 7 and 8.

```callout tone=info title="How exact are these numbers?"
Treat every score as plus or minus 1. A gap of more than about a point is real; a smaller one is not.
```

<!-- collapsible: All scores, per dimension -->

| Engineering system | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| Codebase maturity | 7 | 5 | 6 | 7 |
| Organization coherence | 7 | 6 | 7 | 6 |
| Code cleanliness | 7 | 4 | 8 | 5 |
| Architecture fit | 7 | 6 | 7 | 6 |
| Runtime robustness | 7 | 6 | 7 | 7 |
| Modernity | 7 | 4 | 7 | 8 |
| Security posture | 4 | 8 | 5 | 5 |
| Operability and observability | 4 | 8 | 3 | 9 |
| Docs and onboarding | 6 | 6 | 7 | 6 |
| Verification breadth | 7 | 4 | 6 | 7 |
| Verification honesty | 6 | 4 | 7 | 5 |
| CI gating | 6 | 6 | 3 | 8 |
| Test maintainability | 6 | 4 | 6 | 5 |

| Design | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| Solution design | 7.0 | 5.0 | 8.0 | 6.0 |
| API and contract discipline | 8.0 | 5.0 | 6.0 | 6.0 |
| Type safety | 8.0 | 3.0 | 7.0 | 6.0 |
| Structure and boundaries | 7.0 | 5.0 | 6.5 | 5.0 |
| Implementation quality | 7.0 | 5.5 | 7.0 | 6.0 |
| Engineering proportionality | 6.0 | 6.0 | 7.0 | 4.0 |
| Tech debt (10 = little) | 5.5 | 4.0 | 6.0 | 5.0 |
| Problem-solving novelty (5 = standard patterns done well) | 5.0 | 5.0 | 8.0 | 6.0 |

Two cells had sources 2 or more points apart. Both stay as the rule computes them.

- **trackfinch, test maintainability (engineering, spread 2).** The verifier and judge 1 gave 5, judge 2 gave 3 for padding files and large dashboard snapshots. The verification report supports 5: the padding sits in one repo's carrier tests, and the shared fixtures in tracking-api are maintainable. The cell is the median, 5.
- **notewren, problem-solving novelty (design, spread 2).** The verifier gave 9, the design judge 7, calling tombstone compaction a known technique applied well. The design report's evidence supports a score above 5 either way; the 9 rests on how original the compaction rule is, which a reader of reports alone cannot settle. The cell is the mean, 8.0.

<!-- collapsible:end -->

<!-- chapter: 2. The products (P1) -->

| Product | What it does | Repos | Branch read | Stack |
|---|---|---|---|---|
| billfern | Creates, sends and collects invoices for small businesses (inferred from api/src/invoices/ and api/src/payments/) | 3 | main | TypeScript: Fastify, React, Postgres, a queue-driven PDF worker |
| classmoor | A school portal: timetables, grades, attendance and messages to families, one tenant per school (inferred from api/src/routes/ and api/db/policies/) | 3 | develop | JavaScript and TypeScript: Express, Next.js, Postgres; Helm |
| notewren | Offline-first notes that sync between a user's devices (inferred from app/README.md:1-8 and app/src/sync/) | 2 | main | TypeScript web app with IndexedDB; Go sync server; protobuf |
| trackfinch | Tracks parcels across carriers for shops and an operations team (inferred from scan-ingest/src/carriers/ and tracking-api/src/tracking/) | 4 | main | TypeScript: NestJS, React, Kafka, Postgres; Helm and Terraform |

<!-- chapter: 3. How each product solves its hardest problems (P0) -->

Each product's hardest problem is about keeping something exact under failure: money (billfern), tenant records (classmoor), concurrent edits (notewren) and repeated carrier events (trackfinch). All four solve that core problem well. The weak ratings sit one step away from it, in rules that change per region, school or carrier.

<!-- tabs:start -->
<!-- tab: billfern -->

| Hardest problem | Rating | Evidence |
|---|---|---|
| Exact money across tax, discounts and allocation | sophisticated | api/src/money/money.ts:1-58, design report |
| Sending an invoice exactly once | sophisticated | api/src/invoices/send.ts:31-74 and a unique index, design report |
| Reconciling payments from webhooks | competent | api/src/payments/webhook.ts:24, design report |
| Tax by region | naive | a hard-coded table, api/src/tax/rates.ts:12-210, design report |

<!-- tab: classmoor -->

| Hardest problem | Rating | Evidence |
|---|---|---|
| Keeping each school's records apart | sophisticated | api/db/policies/school_isolation.sql:1-40, design report |
| Weighted grade averages per school rules | naive | floats in api/src/grades/weighting.js:212, design report |
| Re-importing a roster safely | competent | api/src/roster/import.js:64, design report |
| Messaging every family of a class | competent | api/src/messages/fanout.js:9-77, design report |

<!-- tab: notewren -->

| Hardest problem | Rating | Evidence |
|---|---|---|
| Concurrent offline edits that converge | exemplary | app/src/sync/crdt/rga.ts, merge.ts, design report |
| Keeping deleted text from growing forever | sophisticated | app/src/sync/crdt/compact.ts:1-130, design report |
| Reliable delivery on flaky networks | competent | app/src/sync/outbox.ts:10-96, design report |

<!-- tab: trackfinch -->

| Hardest problem | Rating | Evidence |
|---|---|---|
| Six carrier formats, one timeline | sophisticated | scan-ingest/src/carriers/, design report |
| Repeated and out-of-order carrier events | competent | scan-ingest/src/dedup.ts:18, design report |
| ETA from partial scans | naive | local-time math in tracking-api/src/tracking/eta.ts, design report and engineering verification |

<!-- tabs:end -->

<!-- chapter: 4. Is the complexity earned? (P0) -->

| Subsystem | Product | Class | Evidence |
|---|---|---|---|
| Money type | billfern | right_sized | api/src/money/money.ts:1-58; kept by the verifier |
| Invoice service | billfern | under_engineered | one 1,140-line file for all invoice rules; kept |
| Tax rates | billfern | under_engineered | api/src/tax/rates.ts:12-210; kept |
| Tenant isolation | classmoor | right_sized | school_isolation.sql:1-40; kept |
| Grade weighting | classmoor | under_engineered | weighting.js:212; kept |
| Platform (infra) | classmoor | right_sized | charts, policies and alerts for two apps; kept |
| CRDT engine | notewren | right_sized | the mission needs it, property-tested; kept |
| Document metadata store | notewren | under_engineered | filtered in code only, meta.go:40; kept |
| Carrier adapters | trackfinch | right_sized | one file per carrier, shared client; kept |
| Projection framework | trackfinch | over_engineered | 2,900 lines for one projection; kept |
| ETA rules | trackfinch | under_engineered | local-time math in eta.ts; kept |

- **billfern** under-builds on its busiest paths: tax and the invoice service carry most rule changes.
- **classmoor** builds the platform to fit and under-builds its own domain rule, grade weighting.
- **notewren** builds the hard part to fit and leaves one store under-built.
- **trackfinch** is the only product with an over-built subsystem, and also under-builds ETA.

<!-- chapter: 5. APIs, contracts and type safety (P1) -->

- **billfern.** zod at every route, one problem-details error shape, routes under `/v1`, and a web client generated from `api/openapi.yaml`. No contract test between pdf-render and api. 99.2 percent TypeScript with 0.31 `as any` per 1,000 lines.
- **classmoor.** joi on most API routes, yup in the portal; no shared types, no versioning, no contract tests. 58.4 percent TypeScript, 6.84 `as any` and 14.20 `: any` per 1,000 lines, and a typecheck that fails with 143 errors.
- **notewren.** One protobuf file generates the protocol types on both sides; the export route sits outside the protocol. 97.6 percent TypeScript; non-null assertions (4.13 per 1,000) cluster in the engine's array access.
- **trackfinch.** class-validator DTOs on every API route; the dashboard copies the API's types; the webhook parses any body before checking anything. 94.1 percent TypeScript with `strict` off in the dashboard.

Type-safety figures are from the facts page, chapter 4.

<!-- chapter: 6. Structure and tech debt (P1) -->

- **billfern.** Clear routes, services and data layers. Debt: the hard-coded tax table (M) and the 1,140-line invoice service (M).
- **classmoor.** Layered API; portal pages call fetch helpers directly. Debt: the unfinished move to TypeScript (L), float grade averages (M), joi and yup side by side (M).
- **notewren.** Engine, storage, sync and UI with one-way imports enforced by lint. Debt: metadata filtered only in code (M), the export route outside the protocol (S).
- **trackfinch.** Clear services; the projection framework leaks its hooks into every handler. Debt: the framework (L), copied API types (S), the unsigned webhook (S).

**The other dimensions.** The evidence for each dimension no other chapter covers.

| Dimension | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| Codebase maturity | One set of conventions; migrations complete (architecture report) | Two conventions side by side during the TypeScript move (architecture report) | Settled in app; the server is younger and thinner (architecture report) | Consistent NestJS conventions; migrations complete (architecture report) |
| Organization coherence | Generated client and a shared schema package (architecture report) | infra serves both apps; no shared contract (architecture report) | One protobuf file drives both sides (architecture report) | Copied types; retry logic duplicated in two adapters (verification) |
| Code cleanliness | Few debug calls; one 1,140-line file (architecture report) | High debug and dead-code rates; 212 lint errors (architecture report) | Lowest debug and dead-code rates (facts page) | 19 files of 500 lines or more (facts page) |
| Architecture fit | Async split right; tax table and large service lower it (verification) | Multi-tenant shape right for schools (architecture report) | CRDT is the right shape for offline notes (architecture report) | A general framework for one projection (verification) |
| Runtime robustness | Idempotent send, signed webhooks, scheduler lock (architecture report) | Idempotent import, retried fan-out; float grades (architecture report) | Outbox, idempotent ops, reconnect with backoff (architecture report) | Dedup, retries, dead-letter topic (architecture report) |
| Modernity | Node 22, Fastify 5, React 19 (architecture report) | Express 4, Node 18 base image, past end of life (verification) | Current TypeScript, Vite and Go (architecture report) | Node 22, NestJS 11, React 19 (architecture report) |
| Operability and observability | Logs and a metrics endpoint; no tracing or alerts (architecture report) | Metrics, traces, alerts with runbooks (verification) | Logs only (architecture report) | Traces, metrics, SLO alerts and runbooks (architecture report) |
| Docs and onboarding | Setup in every README; fonts not shipped (architecture report) | Setup with a seed script (architecture report) | Protocol document; setup in two commands (architecture report) | Service READMEs; the Kafka need is undocumented (verify report) |
| Implementation quality | Consistent error handling; rounding edge cases covered (design report) | Retries and upserts; swallowed errors (design report) | Careful engine; thinner server error handling (design report) | Careful retries; fragile time zones in ETA (design report) |
| Problem-solving novelty | Standard patterns done well (design report) | Standard patterns; RLS used well (design report) | Tombstone compaction keyed to acknowledged versions (design report) | Adapter normalization well done; framework invention (design verification) |

<!-- chapter: 7. Tests: what a green run proves (P1) -->

Forty test files per product, the largest by lines, were read and classed. Each file is classed by what it mostly proves. The facts page's "Literal or missing assertions" row counts single test cases in the same 40 files, and its uncollected-files row counts every test file, so those numbers differ from the classes below.

| Class | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| real | 31 | 22 | 37 | 26 |
| call_only | 3 | 8 | 1 | 5 |
| padding | 4 | 6 | 2 | 5 |
| dead | 2 | 4 | 0 | 4 |

- **billfern.** The money paths are tested on computed values. The three Playwright files under web/e2e/ are never collected, so there is no end-to-end tier. The public PDF route has no meaningful test. pdf-render fails four snapshot tests without fonts the repo does not ship.
- **classmoor.** The isolation tests run against a real Postgres and assert that one school cannot read another's rows. Portal tests are mostly large snapshots; 3 gradebook tests fail on the branch read.
- **notewren.** Property tests merge 500 random interleavings from three replicas and assert one result. No test runs the app and server together.
- **trackfinch.** Lookup and dedup are tested on real behaviour. scan-ingest's suite needs a Kafka broker that only CI provides, so it did not finish here. Two ETA tests pass only under `TZ=UTC`.

Volume is not value: billfern has the most passing tests (2,914) and classmoor the fewest (1,208), while notewren, with 1,377, has the most real tests in the 40 files read (37).

<!-- chapter: 8. CI gating (P1) -->

| Product | What runs | Blocks a merge | Passing on the branch read |
|---|---|---|---|
| billfern | lint, typecheck, tests, coverage in api and web; nothing in pdf-render | checks required, no review | 98 of the last 100 runs |
| classmoor | lint, tests and a typecheck that cannot fail in api and portal; nothing in infra | one review required, no checks | 75 of the last 100 runs |
| notewren | lint, typecheck and tests in app; nothing in sync-server | nothing required | 47 of the last 50 runs |
| trackfinch | every repo; platform-deploy validates charts and runs `terraform plan` | checks and one review | 182 of the last 200 runs |

A gate that requires nothing gates nothing: notewren's merges need neither checks nor review, and classmoor's typecheck step is set so it cannot fail (portal/.github/workflows/ci.yml:31).

<!-- chapter: 9. Security (P0) -->

The same checks were applied to every product. The most serious findings, by product:

- **billfern.** The web client keeps the access token in localStorage (web/src/auth/session.ts:14). The public PDF route serves any invoice whose id is known, and ids appear in emails (api/src/routes/public.ts:18). No rate limiting.
- **classmoor.** On a 401 the auth middleware logs every request header, including `Authorization` (api/src/middleware/auth.js:38). Rate limits are keyed by IP only, so schools behind one address share a limit (infra/charts/classmoor/templates/ingress.yaml:14).
- **notewren.** The export route returns any document by id without checking the caller (sync-server/internal/http/export.go:22). Only login is rate limited.
- **trackfinch.** The carrier webhook checks no signature (scan-ingest/src/http/webhook.ts:12) and the replay route has no guard (tracking-api/src/internal/replay.controller.ts:9). Two shop routes trust an `X-Account-Id` header (tracking-api/src/shops/shops.controller.ts:23, :61). A carrier key and customer emails reach the logs, and an env file is copied into an image (scan-ingest/Dockerfile:14).

classmoor is the only product with no open route, isolation enforced in the database and a default-deny network policy.

<!-- chapter: 10. Each product's best and worst (P1) -->

<!-- tabs:start -->
<!-- tab: billfern -->

- **Best:** money as integer minor units with an explicit currency, on every amount path (api/src/money/money.ts:1-58).
- **Worst:** the web client keeps the access token in localStorage (web/src/auth/session.ts:14).

<!-- tab: classmoor -->

- **Best:** tenant isolation enforced by row-level security keyed to the verified school id (api/db/policies/school_isolation.sql:1-40).
- **Worst:** a half-finished move to TypeScript: 58.4 percent TypeScript and a portal typecheck that fails with 143 errors.

<!-- tab: notewren -->

- **Best:** a CRDT merge engine whose convergence is tested on random interleavings (app/src/sync/crdt/merge.prop.test.ts).
- **Worst:** the sync server has no CI, no metrics and no alerts, and merges need neither checks nor review.

<!-- tab: trackfinch -->

- **Best:** end-to-end tracing from carrier event to API response, with alert rules tied to service-level objectives (platform-deploy/alerts/slo.yaml).
- **Worst:** the carrier webhook accepts events without checking a signature (scan-ingest/src/http/webhook.ts:12).

<!-- tabs:end -->

<!-- chapter: 11. What each can learn from the others (P1, comparative only) -->

| From | To | Practice | Evidence |
|---|---|---|---|
| billfern | classmoor | Integer arithmetic for grade weighting, as for money | api/src/money/money.ts:1-58 |
| billfern | trackfinch | Generate client types from one contract instead of copying them | web/src/api/generated/ |
| classmoor | billfern | Isolation below the application and rate limits at the edge | api/db/policies/school_isolation.sql:1-40 |
| classmoor | notewren | Isolation in the database for shared metadata | api/src/db/withSchool.js:12 |
| notewren | trackfinch | Tests that assert a property, not a snapshot | app/src/sync/crdt/merge.prop.test.ts:12-70 |
| notewren | billfern | Property tests on the hardest invariant (allocation) | the same file |
| trackfinch | notewren | CI in every repo and required checks before merge | branch protection, every trackfinch repo |
| trackfinch | classmoor | Require passing checks, not only a review | the same |

Every product gives two practices and receives two.

<!-- chapter: 12. First fixes (P1) -->

| Product | Fix | Why first | Size |
|---|---|---|---|
| billfern | Move the access token out of localStorage | the worst finding; any script on the page can read it | S |
| classmoor | Stop logging request headers on 401 | credentials in logs | S |
| classmoor | Make the typecheck step able to fail, then burn down the 143 errors | the gate gates nothing | M |
| notewren | Check the caller on the export route | any document readable by id | S |
| notewren | Add CI to sync-server and require checks before merge | nothing gates a merge | S |
| trackfinch | Verify carrier webhook signatures and guard the replay route | two open routes | S |
| trackfinch | Remove the env file from the image and the key from logs | secrets outside the secret store | S |

<!-- chapter: 13. How the evaluation was done, and its limits (P2) -->

```diagram title="Two passes over the same code"
flowchart LR
  C["Code at the chosen branch"] --> E1["Engineering pass: two evaluations per product"]
  C --> E2["Design pass: one evaluation per product, read-only"]
  E1 --> V1["Adversarial verifier per product"]
  E2 --> V2["Adversarial verifier per product"]
  V1 --> J1["Two judges"]
  V2 --> J2["One judge, no code access"]
  J1 --> R["Cells by the fixed rule, then integrity critic and source check"]
  J2 --> R
```

**P2.** The methodology page covers the method in full, with what is needed to rerun it.

- **Adversarial checks.** Engineering verifiers checked 60 claims, refuted 9 and changed 11 scores, each by 1 point, 10 down and 1 up (classmoor's operability, for runbooks the evaluator missed). Design verifiers checked 49 claims, refuted 5 and lowered 5 scores by 1; no subsystem was reclassified.
- **How judges saw the reports.** Letter-anonymized: product and repo names were replaced by `Project-A` to `Project-D` and `Project-X repo n`, and the bundle passed the leak check. Generic repo names (api, app, infra, portal, web) were left as they are.
- **Rules fixed in advance.** Engineering cell: the median of the verifier and both judges. Design cell: the mean of the verifier and the judge, rounded to 0.5. Combined: half of each mean. Stamped in `aggregation.md` before any score; unchanged.
- **How far the judges moved.** All three judges started from the verifier's corrected scores. Each engineering judge moved 5 of 52 cells by 1 or 2 points, and never the same cell as the other, so every engineering cell equals the verifier's score: the judges' changes show in the appendix but not in the cells. The design judge moved 4 of 32 cells, and those 4 design cells differ from the verifier's.
- **Integrity check.** A separate session recomputed every cell, mean and disagreement from `scoring/matrices.json`, matched the matrices to the json blocks in the reports and judge files, and opened 30 cited references in the code. Its findings and their dispositions are in `checks/health--integrity.md`.

**Limits:**

- trackfinch's scan-ingest suite did not finish without a Kafka broker; its test status comes from reading and from CI history.
- Pipelines and settings outside the repos (hosted CI settings beyond branch protection, cloud consoles) were not visible.
- The products differ in age and size (22,630 to 96,380 app lines); scores describe the code at the snapshot, not its direction.
- Hiding names was imperfect: each product's domain (invoices, schools, notes, parcels) is visible in its reports.
- Evaluators and verifiers were one model family, judges another; a mistake both families are prone to can survive every stage.
- The facts score and these scores can diverge sharply. The facts score counts checkable rows by rank; these scores are judged against the calibration from what the code does. classmoor is last on the facts score (3.0) and first on security here.

<!-- collapsible: Appendix: source matrices for every cell -->

**Engineering pass.**

| Dimension | Product | Verifier | Judge 1 | Judge 2 |
|---|---|---|---|---|
| Codebase maturity | billfern | 7 | 7 | 7 |
| Codebase maturity | classmoor | 5 | 5 | 5 |
| Codebase maturity | notewren | 6 | 6 | 6 |
| Codebase maturity | trackfinch | 7 | 7 | 7 |
| Organization coherence | billfern | 7 | 7 | 8 |
| Organization coherence | classmoor | 6 | 5 | 6 |
| Organization coherence | notewren | 7 | 7 | 7 |
| Organization coherence | trackfinch | 6 | 6 | 6 |
| Code cleanliness | billfern | 7 | 7 | 7 |
| Code cleanliness | classmoor | 4 | 4 | 4 |
| Code cleanliness | notewren | 8 | 8 | 8 |
| Code cleanliness | trackfinch | 5 | 5 | 5 |
| Architecture fit | billfern | 7 | 7 | 7 |
| Architecture fit | classmoor | 6 | 6 | 6 |
| Architecture fit | notewren | 7 | 7 | 7 |
| Architecture fit | trackfinch | 6 | 5 | 6 |
| Runtime robustness | billfern | 7 | 6 | 7 |
| Runtime robustness | classmoor | 6 | 6 | 6 |
| Runtime robustness | notewren | 7 | 7 | 7 |
| Runtime robustness | trackfinch | 7 | 7 | 7 |
| Modernity | billfern | 7 | 7 | 7 |
| Modernity | classmoor | 4 | 4 | 4 |
| Modernity | notewren | 7 | 6 | 7 |
| Modernity | trackfinch | 8 | 8 | 8 |
| Security posture | billfern | 4 | 4 | 4 |
| Security posture | classmoor | 8 | 8 | 8 |
| Security posture | notewren | 5 | 5 | 5 |
| Security posture | trackfinch | 5 | 5 | 5 |
| Operability and observability | billfern | 4 | 4 | 4 |
| Operability and observability | classmoor | 8 | 8 | 8 |
| Operability and observability | notewren | 3 | 3 | 3 |
| Operability and observability | trackfinch | 9 | 9 | 9 |
| Docs and onboarding | billfern | 6 | 6 | 6 |
| Docs and onboarding | classmoor | 6 | 6 | 6 |
| Docs and onboarding | notewren | 7 | 7 | 7 |
| Docs and onboarding | trackfinch | 6 | 6 | 6 |
| Verification breadth | billfern | 7 | 7 | 7 |
| Verification breadth | classmoor | 4 | 4 | 5 |
| Verification breadth | notewren | 6 | 6 | 6 |
| Verification breadth | trackfinch | 7 | 7 | 6 |
| Verification honesty | billfern | 6 | 6 | 7 |
| Verification honesty | classmoor | 4 | 4 | 4 |
| Verification honesty | notewren | 7 | 7 | 7 |
| Verification honesty | trackfinch | 5 | 5 | 5 |
| CI gating | billfern | 6 | 6 | 6 |
| CI gating | classmoor | 6 | 5 | 6 |
| CI gating | notewren | 3 | 3 | 3 |
| CI gating | trackfinch | 8 | 8 | 8 |
| Test maintainability | billfern | 6 | 6 | 6 |
| Test maintainability | classmoor | 4 | 4 | 4 |
| Test maintainability | notewren | 6 | 6 | 6 |
| Test maintainability | trackfinch | 5 | 5 | 3 |

**Design pass.**

| Dimension | Product | Verifier | Judge 1 |
|---|---|---|---|
| Solution design | billfern | 7 | 7 |
| Solution design | classmoor | 5 | 5 |
| Solution design | notewren | 8 | 8 |
| Solution design | trackfinch | 6 | 6 |
| API and contract discipline | billfern | 8 | 8 |
| API and contract discipline | classmoor | 5 | 5 |
| API and contract discipline | notewren | 6 | 6 |
| API and contract discipline | trackfinch | 6 | 6 |
| Type safety | billfern | 8 | 8 |
| Type safety | classmoor | 3 | 3 |
| Type safety | notewren | 7 | 7 |
| Type safety | trackfinch | 6 | 6 |
| Structure and boundaries | billfern | 7 | 7 |
| Structure and boundaries | classmoor | 5 | 5 |
| Structure and boundaries | notewren | 7 | 6 |
| Structure and boundaries | trackfinch | 5 | 5 |
| Implementation quality | billfern | 7 | 7 |
| Implementation quality | classmoor | 5 | 6 |
| Implementation quality | notewren | 7 | 7 |
| Implementation quality | trackfinch | 6 | 6 |
| Engineering proportionality | billfern | 6 | 6 |
| Engineering proportionality | classmoor | 6 | 6 |
| Engineering proportionality | notewren | 7 | 7 |
| Engineering proportionality | trackfinch | 4 | 4 |
| Tech debt (10 = little) | billfern | 6 | 5 |
| Tech debt (10 = little) | classmoor | 4 | 4 |
| Tech debt (10 = little) | notewren | 6 | 6 |
| Tech debt (10 = little) | trackfinch | 5 | 5 |
| Problem-solving novelty (5 = standard patterns done well) | billfern | 5 | 5 |
| Problem-solving novelty (5 = standard patterns done well) | classmoor | 5 | 5 |
| Problem-solving novelty (5 = standard patterns done well) | notewren | 9 | 7 |
| Problem-solving novelty (5 = standard patterns done well) | trackfinch | 6 | 6 |

<!-- collapsible:end -->

<!-- chapter: 14. Epilogue: reading the scores (P2) -->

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
