# Contributing

Two kinds of contribution are most useful: **counters for other languages**, so more facts rows apply beyond TypeScript and JavaScript, and **orchestration mappings for other agent tools**, alongside `workflows/claude-code.js`. Fixes to prompts, bars and docs are welcome too.

Keep everything impersonal: fictional products and generic wording only, no real organization, product, customer or person names, and no local paths. Prose is plain English with no em-dashes.

## Adding a language counter

A counter is a script in `skills/engineering-judgement/scripts/` (for example `gosafety.py` for Go escape hatches, alongside `typesafety.py`). It must follow this contract:

- **Python 3 standard library only.** No pip installs.
- **Reads from a manifest.** Takes `--manifest <RUN>/MANIFEST.tsv`, `--root <ROOT>` and `--out <file>`, and walks `<ROOT>/<product>/<repo>` for each manifest row.
- **Writes JSON with `generated_at`**, the current UTC time in ISO 8601, at the top level.
- **Never writes in a target repo**, never runs the target's code, and reads no author, reviewer or team data.
- **States its method.** The script's docstring says what it counts and how, so a facts row can cite it. Values it produces are tagged `[script]` on the page.
- **One rule for every product.** The same count for every repo. A repo it cannot measure gets `{"applicable": false, "reason": "..."}`, not a zero.
- **Rates, not raw counts.** Report counts per 1,000 lines of the language so products of different sizes compare.

Then add the rows it feeds to `references/prompts/facts-collector.md` (row rules) and `references/templates/facts.plan.md`, and a bar for each scored row to `references/thresholds.md` with a one-line reason.

## A fixture repo

Add a small synthetic repo to `FILES` in `tests/fixtures/build.py`, keyed `<product>/<repo>`, with a few files that exercise every pattern the counter looks for, and at least one it must ignore (a comment, a string, a test file). `build(root)` writes each repo and commits it, so tests run against real git repos.

## A unit test

Add `tests/test_<script>.py` with `unittest`, building the fixtures in a temp folder as the existing tests do. Assert exact counts on the fixture, the not-applicable case and its reason, and that the target repo is unchanged after the run (`git status --porcelain` prints nothing). Run the whole suite from the repo root:

```bash
python3 -m unittest discover -s tests
```

## A trigger eval case

The skill must still fire on the right requests. Add at least one case to `evals/cases/triggers.json` that names the new language, for example:

```json
{"id": "ej-pos-compare-go-services", "query": "Compare the engineering health of our three Go services.",
 "expect_skill": "engineering-judgement", "split": "validation"}
```

and, where a near miss is likely, a case that must not fire, with `"expect_skill": null`.

## Adding an orchestration mapping

A mapping runs the stages in `references/stages.md` and keeps every rule in `references/orchestration.md`: fresh sessions per stage, checkers on a different model where the tool offers one, comparative judges given only a copy of their bundle outside the run folder, `scorecard.py init-rules` before any report or score, and `check_run.py` as the last step. Put it in `skills/engineering-judgement/workflows/<tool>.<ext>`, say which tool and version it was run with, and attach the `check_run.py` output of a run on the fixture repos.

## Before opening a pull request

- `python3 -m unittest discover -s tests` passes.
- `grep -rnP '\x{2014}' skills/ README.md CONTRIBUTING.md` prints nothing (no em-dashes).
- Nothing in the change names a real organization, product, customer or person.

Run the suite with `node evals/run.mjs --model haiku`; see `evals/README.md`.
