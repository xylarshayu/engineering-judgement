# engineering-judgement

An agent skill that evaluates the engineering of one or more software products from their code, CI and real test runs, and writes three self-contained HTML pages: **Methodology**, **Engineering Facts** and **Engineering Health**.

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

Screenshots from the synthetic [comparative example](skills/engineering-judgement/examples/comparative/); there is also a [solo example](skills/engineering-judgement/examples/solo/).

**Methodology.** Repos, branches and commits, which model did each job, how each score was challenged, the fairness rules and the limits. It states no result, so it can be judged before the results are seen.

![Methodology page](docs/images/methodology.png)

**Engineering Facts.** Facts only, no judgement: code size and habits, type safety, tests actually run, CI and merge gating, security and platform. Every cell is tagged `[read]`, `[ran]`, `[script]` or `[inferred]`, every row says whether higher or lower is better, and a final chapter scores the rows by a mechanical rule.

![Engineering Facts page](docs/images/facts.png)

**Engineering Health.** The judged result on 13 engineering-system and 8 design dimensions, on a calibrated 1 to 10 scale: the hardest problems, proportionality, best and worst, first fixes, and an appendix from which every cell can be recomputed.

![Engineering Health page](docs/images/health.png)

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
- **Cost.** A run starts about 6N + 18 agent sessions for N products in comparative mode (6N + 16 in solo mode), plus two for each extra source check after a substantial rewrite.

## How it runs

The skill fixes the properties and the artifacts, not the mechanism. [`stages.md`](skills/engineering-judgement/references/stages.md) lists the stages and [`orchestration.md`](skills/engineering-judgement/references/orchestration.md) shows how to map them onto parallel subagents, a workflow engine, or one session at a time. [`workflows/claude-code.js`](skills/engineering-judgement/workflows/claude-code.js) is one worked mapping for Claude Code. It is an example, not a requirement.

## Languages and contributing

TypeScript and JavaScript are measured on every row. Other stacks are measured on the language-independent rows (size, tests, coverage, CI, security, containers), and their type-safety and code-habit rows drop out of the score for every product. Contributions are welcome, especially counters for other languages and orchestration mappings for other agent tools (Codex and others). See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
