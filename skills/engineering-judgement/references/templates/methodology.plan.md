---
title: How the evaluation of <PRODUCTS> was done
objective: The method behind the evaluation of <PRODUCTS>, the checks built into it, its fairness rules and limits, and how to run it again, without stating any result.
---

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

**P0.** `<Mode: comparative (3 or more products, ranked) or solo (1 or 2, against stated bars and the calibration).>` Each pass has the same shape: evaluate, try to refute, judge, combine by fixed rules, then audit the written result. `<Comparative: judges read letter-anonymized reports. Solo: judges read the named reports and score against the calibration; there is no anonymizing step.>`

**Which model did each job.** `<Every stage was a fresh session that knew only what its prompt gave it. Or: the producer stages shared one session; verifiers, judges, the integrity critic and source checkers were each a fresh session.>`

| Stage | Sessions | Model | Code access |
|---|---|---|---|
| Measurement | `<n>` scripts | none (deterministic) | yes |
| Facts collector | `<n>` | `<model>` | yes, and ran suites |
| Engineering evaluators (architecture, verification) | `<n>` per product | `<model>` | yes |
| Engineering verifier | 1 per product | `<model>` | yes |
| Engineering judges | 2 | `<model>` | `<none, anonymized reports only (comparative) or none, named reports only (solo)>` |
| Design evaluator | 1 per product | `<model>` | yes, read-only |
| Design verifier | 1 per product | `<model>` | yes |
| Design judge | 1 | `<model>` | `<none, anonymized reports only (comparative) or none, named reports only (solo)>` |
| Synthesis | 1 | `<model>` | yes |
| Integrity critic | 1 | `<model>` | yes |
| Source checkers | 1 per page per check | `<model>` | the page's sources |

`<Tool used and how stages were run: parallel subagents, a workflow engine, or sequential sessions (producers sharing one, each checker fresh). If only one model family was available, say so here and fill the checker rows' Model cells as "same model family, fresh session".>`

<!-- chapter: 2. Scope (P1) -->

`<Products, repo counts, and the branch rule, applied to every product. Anything shared between products, and how it was counted.>`

<!-- collapsible: Every repo, branch and commit -->

| Product | Repo | Branch | Commit | Date |
|---|---|---|---|---|
| `<PRODUCT>` | `<repo>` | `<branch>` | `<commit>` | `<date>` |

<!-- collapsible:end -->

<!-- chapter: 3. Measured, not judged: the metrics (P1) -->

- **Counts.** `scripts/metrics.py` counts size, tests, code habits, CI and file-level churn per repo. `scripts/typesafety.py` counts TypeScript share, casts and escape hatches per 1,000 TypeScript lines, and validation libraries. Both are read-only on the code.
- **Runs.** `<Which of each repo's own test, lint, typecheck, format and coverage commands ran, one-shot with CI=true and a hard timeout; or that none ran, and why.>` What it took to run them is recorded as a fact.
- **Tags.** Every facts cell is tagged `[script]`, `[ran]`, `[read]` or `[inferred]`, or `[n/a: reason]` for a gap.
- **Languages.** `<Stacks measured in full, and stacks measured on the language-independent rows only.>`
- **Caveats.** `<Where the counts mislead for this run, from metrics/caveats.md.>`

<!-- chapter: 4. The two passes (P0) -->

**Engineering pass, 13 dimensions.** Architecture lens: codebase maturity, organization coherence, code cleanliness, architecture fit, runtime robustness, modernity, security posture, operability and observability, docs and onboarding. Verification lens: verification breadth, verification honesty, CI gating, test maintainability. Two evaluators per product, one per lens, then an adversarial verifier who rechecks the load-bearing claims in the code, in both directions, and corrects scores with evidence. Then two judges with different weightings, `<comparative: reading letter-anonymized reports; solo: reading the named reports against the calibration>`.

**Design pass, 8 dimensions.** Solution design, API and contract discipline, type safety, structure and boundaries, implementation quality, engineering proportionality, tech debt (10 = little), problem-solving novelty (5 = standard patterns done well). One read-only evaluator per product, which does not read the engineering reports; a verifier who does, to surface contradictions; one judge with no code access, `<comparative: reading letter-anonymized reports; solo: reading the named reports against the calibration>`.

**Calibration.** Every score is 1 to 10: 5 is a typical mid-size product codebase, 8 a strong professional team, 10 exemplary.

**The rule, fixed before any score.** Engineering cell: the median of the verifier and both judges. Design cell: the mean of the verifier and the judge, rounded to 0.5. Combined: half the engineering mean plus half the design mean. Stamped at `<fixed-before-scores time>`. `<Any change to the rule, made before the stamp.>`

<!-- chapter: 5. Checking the final pages (P1) -->

- **Integrity critic.** A separate session recomputed every cell from the source matrices, opened cited references in the code, and hunted for asymmetry, drift and unbacked claims. Each finding was applied or answered in writing.
- **Source checkers.** Each page was checked by a fresh session given the page and its sources, not the author's reasoning: numbers, attribution, comparative words ("only", "all", "first"), and symmetry between products. Findings were applied on their merits, in either direction, and rejections recorded with reasons. `<How many checks per page.>`
- **Run validator.** `scripts/check_run.py` checked the run folder: manifest, rule stamp before scores, tags, no gaps without a reason, no local paths or private terms, fresh renders, checker dispositions, the scorecard on the page, `<comparative: and a leak-free judging bundle; solo: no bundle check, since judges read named reports>`.

<!-- chapter: 6. Fairness rules (P1) -->

- **People-blind.** No stage mentioned, counted or reasoned about contributors, authorship, reviewers, team size or whether AI tools were used. File churn was allowed; author data was not.
- **No requester stake.** No stage was told who asked for the evaluation, or which product, if any, the requester works on.
- **One rule for every product.** Same dimensions, same calibration, same branch rule and the same measurement rule per facts row. A row that could not apply equally was dropped from the score with its reason.
- **Both directions.** Praise needs evidence as much as criticism; over-building is penalized as hard as naivety; verifiers refute in both directions.
- **Read-only.** No edits, commits or writes to the code host.

<!-- chapter: 7. Limits: how to read the results (P0) -->

- **Plus or minus 1 on every score.** Gaps under about 1 point are ties.
- **Suites not run.** `<Which, and why.>`
- **Outside the repos.** `<Pipelines, services or config the evaluation could not see.>`
- **Hiding names.** `<Comparative: imperfect, since a product's stack or problem can hint at which one it is. Solo: not used; judges read the named reports, scored against the calibration.>`
- **Shared blind spots.** `<One model family, or two; a mistake every model is prone to can survive every stage.>`
- **A snapshot.** The code at `<DATE>`. A fix merged later is not reflected.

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
> Evaluators, verifiers, scripts/anonymize.py and blind judges (comparative mode) or judges on the named reports (solo mode), then the synthesis and scripts/scorecard.py.
# Check and render
> Integrity critic, a source check on every page, render with --fresh, then scripts/check_run.py until it exits 0.
```

`<Deviations from the stages in this run, if any.>`

A rerun on a different model mix will differ in detail. The part to compare is the ranking and the size of the gaps, or in solo mode the scores against the calibration.
