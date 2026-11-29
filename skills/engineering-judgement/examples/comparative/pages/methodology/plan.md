---
title: How the evaluation of billfern, classmoor, notewren and trackfinch was done
objective: The method behind the evaluation of billfern, classmoor, notewren and trackfinch, the checks built into it, its fairness rules and limits, and how to run it again, without stating any result.
---

```callout tone=info title="A synthetic example"
This run is synthetic: the products, numbers and findings are invented and internally consistent, made to show the page format, not the output of a real evaluation.
```

This page explains how the evaluation was produced: what was measured, which model did each job, how each score was challenged, and where the method is weak. It states no scores, ranks or findings, so it can be read and judged before the results are seen.

- **P0:** chapters 1, 4, 7 and 8. The pipeline, both passes, the limits and how to rerun it.
- **P1:** chapters 2, 3, 5 and 6. Scope, measurement, the checks and the fairness rules.

<!-- chapter: 1. The pipeline at a glance (P0) -->

```diagram title="Two passes over one snapshot, each checked before it is scored"
flowchart LR
  S["Scope: repos at fixed commits"] --> R["Rules fixed before any score"]
  R --> M["Measure: scripts over every repo"]
  M --> F["Facts: suites run, rows tagged"]
  M --> P1["Engineering pass: 13 dimensions"]
  M --> P2["Design pass: 8 dimensions"]
  P1 --> C["Cells by the fixed rule"]
  P2 --> C
  F --> K["Source check on every page"]
  C --> K
```

**P0.** Comparative mode: four products, ranked against each other. Each pass has the same shape: evaluate, try to refute, judge, combine by fixed rules, then audit the written result. Judges read letter-anonymized reports, with product and repo names replaced.

**Which model did each job.** Every stage was a fresh session that knew only what its prompt gave it.

| Stage | Sessions | Model | Code access |
|---|---|---|---|
| Measurement | 2 scripts | none (deterministic) | yes |
| Facts collector | 1 per product | model family 1 | yes, and ran suites |
| Engineering evaluators (architecture, verification) | 2 per product | model family 1 | yes |
| Engineering verifier | 1 per product | model family 1 | yes |
| Engineering judges | 2 | model family 2 | none, anonymized reports only |
| Design evaluator | 1 per product | model family 1 | yes, read-only |
| Design verifier | 1 per product | model family 1 | yes |
| Design judge | 1 | model family 2 | none, anonymized reports only |
| Synthesis | 1 | model family 1 | yes |
| Integrity critic | 1 | model family 2 | yes |
| Source checkers | 1 per page per check | model family 2 | the page's sources |

Stages ran as parallel subagents where they did not depend on each other: the four products' evaluators side by side, then their verifiers, then the judges.

<!-- chapter: 2. Scope (P1) -->

Four products in 12 repos: billfern (3), classmoor (3), notewren (2) and trackfinch (4). Every repo was read at its default branch, at its latest commit as of 2026-11-29; that is `develop` for classmoor and `main` for the other three. No repo, package or service is shared between products.

<!-- collapsible: Every repo, branch and commit -->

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

<!-- chapter: 3. Measured, not judged: the metrics (P1) -->

- **Counts.** `scripts/metrics.py` counts size, tests, code habits, CI and file-level churn per repo. `scripts/typesafety.py` counts TypeScript share, casts and escape hatches per 1,000 TypeScript lines, and validation libraries. Both are read-only on the code.
- **Runs.** Each repo's own test, lint, typecheck, format and coverage commands ran once with `CI=true` and a hard timeout of 1,200 seconds, after the documented setup. trackfinch's scan-ingest suite hit the timeout waiting for a Kafka broker and did not finish. What it took to run each suite is recorded as a fact.
- **Tags.** Every facts cell is tagged `[script]`, `[ran]`, `[read]` or `[inferred]`, or `[n/a: reason]` for a gap.
- **Languages.** TypeScript and JavaScript were measured in full. notewren's Go server was measured on the language-independent rows only (size, tests, habits, CI, security and platform).
- **Caveats.** Pattern counts match text, not meaning. Literal or missing assertions were read in a sample of 40 test files per product, the largest by lines.

<!-- chapter: 4. The two passes (P0) -->

**Engineering pass, 13 dimensions.** Architecture lens: codebase maturity, organization coherence, code cleanliness, architecture fit, runtime robustness, modernity, security posture, operability and observability, docs and onboarding. Verification lens: verification breadth, verification honesty, CI gating, test maintainability. Two evaluators per product, one per lens, then an adversarial verifier who rechecks the load-bearing claims in the code, in both directions, and corrects scores with evidence. Then two judges with different weightings, reading letter-anonymized reports.

**Design pass, 8 dimensions.** Solution design, API and contract discipline, type safety, structure and boundaries, implementation quality, engineering proportionality, tech debt (10 = little), problem-solving novelty (5 = standard patterns done well). One read-only evaluator per product, which does not read the engineering reports; a verifier who does, to surface contradictions; one judge with no code access, reading letter-anonymized reports.

**Calibration.** Every score is 1 to 10: 5 is a typical mid-size product codebase, 8 a strong professional team, 10 exemplary.

**The rule, fixed before any score.** Engineering cell: the median of the verifier and both judges. Design cell: the mean of the verifier and the judge, rounded to 0.5. Combined: half the engineering mean plus half the design mean. Stamped at 2026-11-29T13:28:02Z. The rule was used as shipped, with no change.

<!-- chapter: 5. Checking the final pages (P1) -->

- **Integrity critic.** A separate session recomputed every cell from the source matrices, opened cited references in the code, and hunted for asymmetry, drift and unbacked claims. Each finding was applied or answered in writing.
- **Source checkers.** Each page was checked by a fresh session given the page and its sources, not the author's reasoning: numbers, attribution, comparative words ("only", "all", "first"), and symmetry between products. Findings were applied on their merits, in either direction, and rejections recorded with reasons. One check per page.
- **Run validator.** `scripts/check_run.py` checked the run folder: manifest, rule stamp before scores, tags, no gaps without a reason, no local paths or private terms, fresh renders, checker dispositions, the scorecard on the page, and a leak-free judging bundle.

<!-- chapter: 6. Fairness rules (P1) -->

- **People-blind.** No stage mentioned, counted or reasoned about contributors, authorship, reviewers, team size or whether AI tools were used. File churn was allowed; author data was not.
- **No requester stake.** No stage was told who asked for the evaluation, or which product, if any, the requester works on.
- **One rule for every product.** Same dimensions, same calibration, same branch rule and the same measurement rule per facts row. A row that could not apply equally was dropped from the score with its reason.
- **Both directions.** Praise needs evidence as much as criticism; over-building is penalized as hard as naivety; verifiers refute in both directions.
- **Read-only.** No edits, commits or writes to the code host.

<!-- chapter: 7. Limits: how to read the results (P0) -->

- **Plus or minus 1 on every score.** Gaps under about 1 point are ties.
- **Suites not run.** trackfinch's scan-ingest suite needs a Kafka broker that only its CI provides; it timed out at 1,200 seconds, so its test results come from reading and CI history.
- **Outside the repos.** Hosted CI settings beyond branch protection, cloud consoles and running services were not visible.
- **Hiding names.** Imperfect: each product's problem (invoices, schools, notes, parcels) shows in its reports, so a judge can tell the products apart, though not which name each letter stands for. Generic repo names such as api and web were left as they are.
- **Shared blind spots.** Two model families, one producing and one judging and checking; a mistake both are prone to can survive every stage.
- **A snapshot.** The code at 2026-11-29. A fix merged later is not reflected.

<!-- chapter: 8. Running it yourself (P0) -->

Install the skill with `npx skills add xylarshayu/engineering-judgement`, and `present` for the pages. The stages, prompts and scripts are in the skill: `references/stages.md` lists them in order.

```steps
# Clone and pin the snapshot
new <ROOT>/<product>/<repo> -- every repo, at one branch rule for every product
new <RUN>/MANIFEST.tsv -- scripts/manifest.py
# Fix the rules
new <RUN>/aggregation.md -- scripts/scorecard.py init-rules, before any score
# Measure and collect facts
new <RUN>/metrics/ -- scripts/metrics.py and scripts/typesafety.py
new <RUN>/scoring/rows.json -- the facts collector, then scripts/score.py
# Run both passes
> Evaluators, verifiers, scripts/anonymize.py and blind judges, then the synthesis and scripts/scorecard.py.
# Check and render
> Integrity critic, a source check on every page, render with --fresh, then scripts/check_run.py until it exits 0.
```

This example folder keeps the run's reports, judging bundle, scoring files and pages. It leaves out the cloned code, `metrics/` and `runs/`; the counted and run figures are carried in `facts/` and `scoring/rows.json`.

A rerun on a different model mix will differ in detail. The part to compare is the ranking and the size of the gaps.
