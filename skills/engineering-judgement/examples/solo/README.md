# Solo example (synthetic)

This run is synthetic. ledgerloom (a ledger API with a client SDK) is an invented product. Its code, numbers and findings are made up and internally consistent, written to show the solo page format and run folder. It is not the output of a real evaluation.

Open the pages in a browser:

- `pages/methodology/index.html`: how the run was done, with no results.
- `pages/facts/index.html`: counted, run and read facts, each row with its bar, and the score computed against the bars.
- `pages/health/index.html`: the judged evaluation, against the calibration.

The folder has the layout of a real solo run, and `scripts/check_run.py` passes on it. There is no judging bundle: in solo mode the judges read the named reports. `scoring/score.*` and `scoring/scorecard.*` were produced by the skill's scripts from the hand-written `scoring/rows.json` and `scoring/matrices.json`.

Left out, to keep the folder small: the cloned code, `prompts/`, `metrics/` and `runs/`. The counted and run figures are carried in `facts/` and `scoring/rows.json` instead.
