# engineering-judgement

An agent skill that evaluates the engineering of one or more software products from their code, CI and real test runs, and writes three self-contained HTML pages: **Methodology**, **Engineering Facts** and **Engineering Health**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/health-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/health-light.png">
  <img alt="The Engineering Health page of the synthetic example: a table of engineering, design and combined scores for four invented products, followed by the five findings that matter most, each pointing at the chapter that backs it." src="docs/images/health-light.png">
</picture>

<sub>From the [comparative example](skills/engineering-judgement/examples/comparative/). The four products, their code, numbers and findings were made up by hand to show the format; this is not the output of a real evaluation. The page itself was rendered by the real `present` renderer from the committed `plan.md`. Chapters are marked P0 (read if nothing else), P1 (read before acting) or P2 (how it was done and where it can be wrong).</sub>

Every fact names its source and how it was found, every score is challenged by a separate session before it counts, and a validator checks the run folder before anything is shared. The eleven rules a run must hold, and how each one is held, are listed [below](#properties-every-run-must-hold).

The skill was generalized from an earlier real evaluation. The failures seen in that run, and the rules added to prevent them, are in [`lessons.md`](skills/engineering-judgement/references/lessons.md); its results are not in this repository.

## Install

```bash
npx skills add xylarshayu/engineering-judgement
npx skills add xylarshayu/local-visual-plan --skill present
```

`npx skills add` runs the open `skills` CLI, which installs agent skills from a GitHub repository. The second line installs `present`, which renders the pages.

The scripts need Python 3 and use only the standard library. Node is needed only to render pages with `present`. Tested on Python 3.12 and Node 22.

The repository's tooling targets Claude Code: the trigger evals drive the `claude` CLI, and the one worked workflow is for Claude Code. Other agent tools that load skills can follow the same instructions, but no mapping for them is included yet.

## Quick start

Clone each product's repos as `./code/<product>/<repo>`, then ask your agent:

> Evaluate the engineering of billfern, classmoor and notewren. The code is in ./code.

The product names are placeholders; use your own folder names.

The agent asks before installing any dependencies, runs the stages, and finishes by running `check_run.py`; a run is done only when that exits 0. With three or more products it ranks them against each other (comparative mode). With one or two it scores the facts against the written bars in [`thresholds.md`](skills/engineering-judgement/references/thresholds.md) and the judged dimensions against written anchors (5 typical, 8 strong professional team, 10 exemplary), with no ranking (solo mode): blind lettering hides nothing with so few products, so two products are shown side by side but each is read against the bars, not against the other.

## The three pages

Both examples are synthetic: the products, code, numbers and findings were made up by hand to show the format, and neither is the output of a real evaluation. Each page was rendered by the real `present` renderer from the `plan.md` committed beside it. Open the `index.html` files in a browser to see the full pages. There is a [comparative example](skills/engineering-judgement/examples/comparative/) with four products and a [solo example](skills/engineering-judgement/examples/solo/) with one.

**Methodology.** Repos, branches and commits, which model did each job, how each score was challenged, the fairness rules and the limits. It states no result, so it can be judged before the results are seen.

**Engineering Facts.** Facts only, no judgement: code size and habits, type safety, tests actually run, CI and merge gating, security and platform. Every cell is tagged `[read]`, `[ran]`, `[script]` or `[inferred]`, every row is marked higher is better, lower is better or neutral (context only), and a final chapter scores the rows by a fixed rule.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/facts-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/facts-light.png">
  <img alt="The Engineering Facts page of the synthetic example, chapter 3, Code size and habits: a per-product table of rows such as test lines per app line and console.log, .debug and .info calls per 1,000 app lines, each tagged [script] and marked higher is better, lower is better or neutral, followed by definitions of the rows." src="docs/images/facts-light.png">
</picture>

**Engineering Health.** The judged result on 13 engineering-system and 8 design dimensions, each scored 1 to 10 against written anchors: the hardest problems, whether the complexity is earned, best and worst, first fixes, and an appendix from which every cell can be recomputed. Its first chapter is shown at the top of this README.

## Properties every run must hold

[`properties.md`](skills/engineering-judgement/references/properties.md) defines eleven properties. Each one leaves an artifact in the run folder.

| # | Property |
|---|---|
| 1 | **People-blind.** No author, reviewer or team data. Churn is counted per file only. |
| 2 | **Target repos left as found.** No source edits, no commits, nothing written to the code host. Commands run once with a hard timeout. |
| 3 | **Every fact tagged** with how it was found, and every gap given a reason. |
| 4 | **Test-running trouble is recorded.** A suite that cannot run, times out or needs undocumented setup is a fact about the product. |
| 5 | **One rule for every product.** A row that cannot apply equally is dropped from the score, with the reason. |
| 6 | **Checked by someone else.** Verifiers, judges and critics are fresh sessions, on a different model where the tool offers one. |
| 7 | **Blind judging** in comparative mode. Judges read reports with products replaced by letters. |
| 8 | **Scoring rule fixed first**, time-stamped before any score, and every cell recomputable. |
| 9 | **Every page source-checked** by a separate session. Findings are accepted or rejected on the evidence, whichever product they help. |
| 10 | **No stage knows who asked.** No stage is told who requested the run or which product they care about. |
| 11 | **Clean final render.** No change highlights and no home or temp paths in the pages. |

How each is held:

- **Checked by `scripts/check_run.py`:** properties 2 (every saved command run records an empty `git status`), 3 (every facts row tagged, no "not checked" cell), 7 (no product name or listed term in the judging bundle), 8 (the time stamp order, and every scorecard line present in the Health page), 9 (a check file with dispositions for every page) and 11 (no change markers, and none of a fixed list of home and temp path prefixes). A run is done only when it exits 0. The script has blind spots. For 2 it reads only the run records that exist, so a folder with none passes, as both committed examples do. For 7 it finds only the names it was given. For 9 it checks that the file exists and has the right shape; it cannot judge the quality of a check.
- **Shown in the run records:** properties 4 and 5, in the saved command runs and in the dropped-rows table that `score.py` writes.
- **Resting on the saved prompts:** properties 1, 6 and 10. The filled prompt for every stage is saved in the run folder, and it is the only evidence for these three.

## Limits

- **Independently checked, not neutral.** Separate sessions, models and blind judges reduce bias. They do not remove it. The Methodology page says where each check is weak.
- **Scores are model judgements.** The skill treats every judged score as plus or minus 1 and calls gaps under about 1 point ties. That is a rule the pages follow ([`pages.md`](skills/engineering-judgement/references/pages.md)), not a measured error.
- **A snapshot** of the checked-out branches at the recorded commits. It does not see production telemetry, incidents, delivery speed or business value.
- **It runs the targets' code.** Installing dependencies and running tests executes the repos' own install and test scripts, and writes dependencies and build output into the local clone. Use a container or VM for code you do not trust. The agent asks before installing anything.
- **Path masking has a gap.** `anonymize.py` replaces the `--mask` path as given and its fully resolved form. A path written through a different symlink route is left in the judging bundle. On macOS this happens with temp folders, because `/var` is a link to `/private/var`. `check_run.py` looks for local paths in the pages, not in the bundle.
- **Cost.** With the reference Claude Code workflow, a run starts at least 6 agent sessions per product (facts, three evaluators, two verifiers) plus 20 more in comparative mode or 16 in solo mode: at least 44 sessions for four products, at least 22 for one. Each repeated round adds two sessions: a source check repeated after a page's numbers, scores, ranks or claims change, or a bundle check repeated after a name leak.

## How it runs

The skill defines the properties and the artifacts, not the mechanism. [`stages.md`](skills/engineering-judgement/references/stages.md) lists the stages and [`orchestration.md`](skills/engineering-judgement/references/orchestration.md) shows how to map them onto parallel subagents, a workflow engine, or one session at a time. [`workflows/claude-code.js`](skills/engineering-judgement/workflows/claude-code.js) is one worked mapping for Claude Code. It is an example, not a requirement.

## Tests

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests
```

138 unit tests cover the scripts (line and habit counts, type-safety counts, scoring, the anonymizer and the run validator) against small synthetic git repos built in a temp folder. The tests that render a page or drive the workflow are skipped when Node or the `present` renderer is missing. `scripts/check_run.py` passes on both committed examples.

On Linux with Python 3.12 and Node 22 the run is green: 136 pass and the two page-render tests are skipped because `present` was not installed there. [`.github/workflows/tests.yml`](.github/workflows/tests.yml) runs the same commands on pushes to `main` and on pull requests, and skips the same two tests.

On macOS two tests in `tests/test_anonymize.py` currently fail:

- `test_output_collision_refused` expects two report files whose names differ only in case (`Acme.md` and `acme.md`) to be refused. The default macOS file system ignores case, so the test's second file replaces the first and there is no collision to refuse.
- `test_mask_symlink_and_trailing_slash` fails because the temp folder is under `/var`, which is a link to `/private/var`. This is the masking gap described under Limits.

Neither cause applies on Linux.

[Trigger evals](evals/README.md) check that the skill fires on the right requests and stays quiet on near misses. Behaviour evals, which would check that a whole run meets the properties, are a known gap.

## Languages and contributing

TypeScript and JavaScript are measured on every row. Other stacks are measured on the language-independent rows (size, tests, coverage, CI, security, containers), and their type-safety and code-habit rows drop out of the score for every product. Contributions are welcome, especially counters for other languages and orchestration mappings for other agent tools. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
