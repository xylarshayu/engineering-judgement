# engineering-judgement

An agent skill that evaluates the engineering of one or more software products from their code, CI and real test runs, and writes three self-contained HTML pages: **Methodology**, **Engineering Facts** and **Engineering Health**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/health-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/health-light.png">
  <img alt="The Engineering Health page: a table of engineering, design and combined scores for four products, followed by the five findings that matter most, each pointing at the chapter that backs it." src="docs/images/health-light.png">
</picture>

<sub>The Engineering Health page from the synthetic [comparative example](skills/engineering-judgement/examples/comparative/): four invented products. Pages are rendered by the `present` skill from [local-visual-plan](https://github.com/xylarshayu/local-visual-plan).</sub>

It is built to be trusted rather than to sound confident. Every fact names its source and how it was found. Suites are run where the user allows installs, and a suite that cannot run is recorded with its reason. Every score is challenged by a separate session before it counts, on a different model where the tool offers one. Judges compare products blind, the scoring rule is fixed before any score exists, and a validator checks the run folder before anything is shared.

## Install

```bash
npx skills add xylarshayu/engineering-judgement
npx skills add xylarshayu/local-visual-plan --skill present
```

`present` renders the pages. Scripts need Python 3 (standard library only); rendering needs Node 18 or later.

## Quick start

Clone the code as `<root>/<product>/<repo>`, then ask your agent:

> Evaluate the engineering of ledgerly, tallyhub and parcelpoint. The code is in ./code.

The agent asks before installing any dependencies, runs the stages, and stops when `check_run.py` passes. With three or more products it ranks them (comparative mode); with one or two it scores each against stated bars and a fixed calibration (solo mode).

## The three pages

Every screenshot here is from the synthetic [comparative example](skills/engineering-judgement/examples/comparative/), rendered from the `plan.md` committed beside each page. There is also a [solo example](skills/engineering-judgement/examples/solo/).

**Methodology.** Repos, branches and commits, which model did each job, how each score was challenged, the fairness rules and the limits. It states no result, so it can be judged before the results are seen.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/methodology-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/methodology-light.png">
  <img alt="The Methodology page: a table of every stage of the run with how many sessions it used, which model family ran it, and what code access it had. Judges read anonymized reports only." src="docs/images/methodology-light.png">
</picture>

**Engineering Facts.** Facts only, no judgement: code size and habits, type safety, tests actually run, CI and merge gating, security and platform. Every cell is tagged `[read]`, `[ran]`, `[script]` or `[inferred]`, every row says whether higher or lower is better, and a final chapter scores the rows by a mechanical rule.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/facts-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/facts-light.png">
  <img alt="The Engineering Facts page: a per-product table of type-safety rates such as as-any casts per 1,000 TypeScript lines, each row tagged with how it was measured and whether higher or lower is better." src="docs/images/facts-light.png">
</picture>

**Engineering Health.** The judged result on 13 engineering-system and 8 design dimensions, on a calibrated 1 to 10 scale: the hardest problems, proportionality, best and worst, first fixes, and an appendix from which every cell can be recomputed. The page is shown at the top of this README.

## Why it can be trusted

Every run meets these eleven properties, and each leaves an artifact that shows it ([details](skills/engineering-judgement/references/properties.md)):

| # | Property |
|---|---|
| 1 | **People-blind.** No author, reviewer or team data; file-level churn only. |
| 2 | **Read-only on targets.** No edits, commits or writes to the code host; commands run one-shot with a hard timeout. |
| 3 | **Every fact sourced and tagged**, and every gap given a reason. |
| 4 | **Cost to run is a finding.** A suite that cannot run or needs undocumented setup is recorded as a fact about the product. |
| 5 | **One rule for every product.** A row that cannot apply equally is dropped from the score, with the reason. |
| 6 | **Producer and checker differ.** Verifiers, judges and critics are fresh sessions on a different model where the tool offers one. |
| 7 | **Blind judging** in comparative mode: judges read letter-anonymized reports, and the anonymizer fails on any listed name or term. |
| 8 | **Aggregation fixed before any score**, stamped in the run folder, and every cell recomputable. |
| 9 | **A separate source checker on every page**, with findings applied on merits in both directions. |
| 10 | **No requester stake leaks.** No stage is told who asked or which product they care about. |
| 11 | **Clean final render**: no change highlights, no local paths. |

`scripts/check_run.py` validates the artifacts behind these properties. A run is done only when it exits 0.

## Limits

- **Independently checked, not neutral.** Separate sessions, models and blind judges reduce bias; they do not remove it. The Methodology page says where each check is weak.
- **Scores are model judgements**, good to about plus or minus 1. Gaps under about 1 point are ties.
- **A snapshot** of the checked-out branches at the recorded commits. It does not see production telemetry, incidents, delivery speed or business value.
- **It runs the targets' code.** Installing dependencies and running tests executes the repos' own install and test scripts. Use a container or VM for code you do not trust; the agent asks before installing anything.
- **Cost.** A run starts about 6N + 20 agent sessions for N products in comparative mode (6N + 16 in solo mode), plus two for each extra source check after a substantial rewrite.

## How it runs

The skill fixes the properties and the artifacts, not the mechanism. [`stages.md`](skills/engineering-judgement/references/stages.md) lists the stages and [`orchestration.md`](skills/engineering-judgement/references/orchestration.md) shows how to map them onto parallel subagents, a workflow engine, or one session at a time. [`workflows/claude-code.js`](skills/engineering-judgement/workflows/claude-code.js) is one worked mapping for Claude Code. It is an example, not a requirement.

## Tests

```bash
python3 -m unittest discover -s tests
```

138 unit tests cover the scripts (line and habit counts, type-safety counts, scoring, the anonymizer and the run validator) against small synthetic git repos built in a temp folder. The tests that render a page or drive the workflow are skipped when Node or the `present` renderer is missing. `scripts/check_run.py` passes on both committed examples.

[Trigger evals](evals/README.md) check that the skill fires on the right requests and stays quiet on near misses. Behaviour evals, which would check that a whole run meets the properties, are a known gap.

## Languages and contributing

TypeScript and JavaScript are measured on every row. Other stacks are measured on the language-independent rows (size, tests, coverage, CI, security, containers), and their type-safety and code-habit rows drop out of the score for every product. Contributions are welcome, especially counters for other languages and orchestration mappings for other agent tools (Codex and others). See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
