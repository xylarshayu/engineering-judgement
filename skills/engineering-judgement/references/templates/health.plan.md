---
title: Engineering health of <PRODUCTS>
objective: How <PRODUCTS> do on design, code, tests, delivery and security, judged from evidence and independently checked, with stated limits.
---

`<PRODUCTS>`, each read on `<DATE>` at the branches listed on the methodology page. The evaluation looks at the code and its systems only, never at people. The scorecard keeps the order `scorecard.py` writes (highest combined score first); every other table lists products alphabetically.

It ran in two passes over the same code. The **design pass** asks how well each product solves its hardest problems, whether its complexity is earned, how disciplined its contracts and types are, and how much debt it carries. The **engineering-system pass** asks what its tests prove, whether CI gates merges, how robust, secure and operable it is, and how easy it is to join.

Chapters are marked by priority:

- **P0**: read these if you read nothing else (chapters 1, 3, 4 and 9).
- **P1**: read before you act on a product (chapters 2, 5 to 8, and 10 to 12).
- **P2**: how the evaluation was done and where it can be wrong (chapters 13 and 14).

`<Solo mode: one or two products, each read against the calibration (5 typical, 8 strong professional team, 10 exemplary), not against each other. Remove chapter 11 and every rank, renumber chapters 12 to 14, and update the priority lists. Judges read the named reports, so chapter 13 says so and drops the hiding-names limit.>`

<!-- chapter: 1. The result (P0) -->

**The scores.** Engineering is the mean of 13 engineering-system dimensions, design the mean of 8 design dimensions, and combined is half of each. The rule was fixed before any score was seen (`aggregation.md`).

`<Paste the table from scoring/scorecard.md verbatim.>`

**P0.** `<Three to six bullets: the bottom line, each with its chapter. Name ties: gaps under about 1 point.>`

```callout tone=info title="How exact are these numbers?"
Treat every score as plus or minus 1. A gap of more than about a point is real; a smaller one is not.
```

<!-- collapsible: All scores, per dimension -->

| Engineering system | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| Codebase maturity | `<cell>` | `<cell>` | `<cell>` |
| Organization coherence | `<cell>` | `<cell>` | `<cell>` |
| Code cleanliness | `<cell>` | `<cell>` | `<cell>` |
| Architecture fit | `<cell>` | `<cell>` | `<cell>` |
| Runtime robustness | `<cell>` | `<cell>` | `<cell>` |
| Modernity | `<cell>` | `<cell>` | `<cell>` |
| Security posture | `<cell>` | `<cell>` | `<cell>` |
| Operability and observability | `<cell>` | `<cell>` | `<cell>` |
| Docs and onboarding | `<cell>` | `<cell>` | `<cell>` |
| Verification breadth | `<cell>` | `<cell>` | `<cell>` |
| Verification honesty | `<cell>` | `<cell>` | `<cell>` |
| CI gating | `<cell>` | `<cell>` | `<cell>` |
| Test maintainability | `<cell>` | `<cell>` | `<cell>` |

| Design | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| Solution design | `<cell>` | `<cell>` | `<cell>` |
| API and contract discipline | `<cell>` | `<cell>` | `<cell>` |
| Type safety | `<cell>` | `<cell>` | `<cell>` |
| Structure and boundaries | `<cell>` | `<cell>` | `<cell>` |
| Implementation quality | `<cell>` | `<cell>` | `<cell>` |
| Engineering proportionality | `<cell>` | `<cell>` | `<cell>` |
| Tech debt (10 = little) | `<cell>` | `<cell>` | `<cell>` |
| Problem-solving novelty (5 = standard patterns done well) | `<cell>` | `<cell>` | `<cell>` |

`<Every disagreement from scoring/scorecard.json: the cell, its spread, which source the evidence supports and why. The cell stays as the rule computes it.>`

<!-- collapsible:end -->

<!-- chapter: 2. The products (P1) -->

| Product | What it does | Repos | Branch read | Stack |
|---|---|---|---|---|
| `<PRODUCT>` | `<mission, inferred, with its source>` | `<n>` | `<branch>` | `<stack>` |

<!-- chapter: 3. How each product solves its hardest problems (P0) -->

`<One paragraph: what the hardest problems have in common across products, if anything.>`

<!-- tabs:start -->
<!-- tab: PRODUCT 1 -->

| Hardest problem | Rating | Evidence |
|---|---|---|
| `<problem>` | `<naive, competent, sophisticated or exemplary>` | `<path:line, from which report>` |

<!-- tab: PRODUCT 2 -->

`<Same table.>`

<!-- tabs:end -->

<!-- chapter: 4. Is the complexity earned? (P0) -->

| Subsystem | Product | Class | Evidence |
|---|---|---|---|
| `<subsystem>` | `<PRODUCT>` | `<right_sized, over_engineered, under_engineered, compensatory or slop>` | `<evidence, and whether the verifier kept the class>` |

`<What each product's pattern of over- and under-building is, one line each.>`

<!-- chapter: 5. APIs, contracts and type safety (P1) -->

`<Validation at trust boundaries, error model, versioning, shared types, contract tests, per product. Type-safety figures as on the facts page.>`

<!-- chapter: 6. Structure and tech debt (P1) -->

`<Structure and boundaries per product; the debt items that charge the most interest, with fix size S, M or L.>`

**The other dimensions.** The evidence for each dimension no other chapter covers.

| Dimension | `<PRODUCT 1>` | `<PRODUCT 2>` | `<PRODUCT 3>` |
|---|---|---|---|
| Codebase maturity | `<evidence, from which report>` | `<evidence>` | `<evidence>` |
| Organization coherence | `<evidence>` | `<evidence>` | `<evidence>` |
| Code cleanliness | `<evidence>` | `<evidence>` | `<evidence>` |
| Architecture fit | `<evidence>` | `<evidence>` | `<evidence>` |
| Runtime robustness | `<evidence>` | `<evidence>` | `<evidence>` |
| Modernity | `<evidence>` | `<evidence>` | `<evidence>` |
| Operability and observability | `<evidence>` | `<evidence>` | `<evidence>` |
| Docs and onboarding | `<evidence>` | `<evidence>` | `<evidence>` |
| Implementation quality | `<evidence>` | `<evidence>` | `<evidence>` |
| Problem-solving novelty | `<evidence>` | `<evidence>` | `<evidence>` |

<!-- chapter: 7. Tests: what a green run proves (P1) -->

`<What the suites prove, from the test classification (real, call-only, padding, dead) and the runs; critical flows with no meaningful test; cost to run. Volume is not value.>`

<!-- chapter: 8. CI gating (P1) -->

`<What each pipeline runs, whether it blocks a merge, and whether it passes on the branch read. A gate that requires nothing gates nothing.>`

<!-- chapter: 9. Security (P0) -->

`<The most serious security findings, each with evidence and the product it applies to. Apply the same standard to every product.>`

<!-- chapter: 10. Each product's best and worst (P1) -->

<!-- tabs:start -->
<!-- tab: PRODUCT 1 -->

- **Best:** `<single best, with evidence>`
- **Worst:** `<single worst, with evidence>`

<!-- tab: PRODUCT 2 -->

`<Same list.>`

<!-- tabs:end -->

<!-- chapter: 11. What each can learn from the others (P1, comparative only) -->

| From | To | Practice | Evidence |
|---|---|---|---|
| `<PRODUCT>` | `<PRODUCT>` | `<practice>` | `<where it is done well>` |

`<Every product both gives and receives.>`

<!-- chapter: 12. First fixes (P1) -->

| Product | Fix | Why first | Size |
|---|---|---|---|
| `<PRODUCT>` | `<fix>` | `<the finding it addresses>` | `<S, M or L>` |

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

- **Adversarial checks.** `<How many claims the verifiers checked, refuted and corrected, per pass.>`
- **How judges saw the reports.** `<Comparative: letter-anonymized, with the leak check. Solo: the named reports, scored against the calibration.>`
- **Rules fixed in advance.** `<The rule, the stamp time, and any change made before it.>`
- **Integrity check.** `<What the critic recomputed, how many references it opened, how many were accurate, and what changed.>`

**Limits:**

- `<Suites not run, and where their status came from.>`
- `<Pipelines or parts of a product outside the repos read.>`
- `<Products at different ages or stages; scores describe the code at the snapshot, not its direction.>`
- `<Comparative: where hiding names was imperfect. Solo: remove this line.>`
- `<Model limits: one family, or two.>`
- The facts score and these scores can diverge sharply. The facts score counts checkable rows (by rank, or against fixed bars in solo mode); these scores are judged against the calibration from what the code does.

<!-- collapsible: Appendix: source matrices for every cell -->

`<From scoring/matrices.json: per pass, the verifier's corrected scores and each judge's scores, per product and dimension, so every cell above can be recomputed by the rule in aggregation.md.>`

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
