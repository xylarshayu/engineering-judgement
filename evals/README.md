# Trigger evals

`evals/run.mjs` checks that `engineering-judgement` fires on the requests it should and stays quiet on near misses. It drives the real `claude` CLI against `evals/cases/triggers.json` and grades by code: a case passes when the `Skill` tool is called with this skill's name (positives) or never called (negatives). There is no LLM judge and there are no dependencies beyond Node and the `claude` CLI.

These are trigger evals only. Behaviour evals (does a run meet the properties and produce correct pages) are a known gap; for now the unit tests cover the scripts, and `check_run.py` checks a finished run's artifacts.

Each run gets a throwaway `CLAUDE_CONFIG_DIR` (credentials copied, no user skills) and a throwaway workspace with only this skill installed, so other installed skills cannot leak in. Both are deleted afterwards, including on failure or Ctrl-C.

## Run it

```sh
node evals/run.mjs --dry-run                  # list the cases, run nothing
node evals/run.mjs --model haiku              # full run on the cheapest model
node evals/run.mjs                            # full run on the default model (sonnet)
node evals/run.mjs --split validation --runs 1
node evals/run.mjs --cases neg --model haiku  # only case ids containing "neg"
```

Options: `--model`, `--runs` (default 3), `--max-turns` (default 4), `--cases <id substring>`, `--split train|validation`, `--keep` (keep temp dirs), `--dry-run`. The exit code is non-zero if any case fails.

Verdicts: a positive passes when it fires on at least two thirds of runs. A negative passes only when it never fires.

## Cost

One `claude` CLI call per case per run: 20 cases at the default 3 runs is 60 calls. Use `--model haiku` or `--runs 1` for routine checks, and the full default for a release or after any edit to the `description` in `SKILL.md`.

## Add a case

Append to `triggers` in `evals/cases/triggers.json`:

```json
{"id": "ej-pos-compare-go-services", "query": "Compare the engineering health of our three Go services.",
 "expect_skill": "engineering-judgement", "split": "validation"}
```

Use `"expect_skill": null` for a near miss that must not fire. Make negatives strong: shared keywords, different intent. Keep wording fictional and impersonal (no real organisation, product or person names). Never weaken or delete a failing case to get a pass; fix the skill description instead.
