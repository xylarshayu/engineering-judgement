# Comparative example (synthetic)

This run is synthetic. billfern (invoicing), classmoor (a school portal), notewren (a notes app) and trackfinch (parcel tracking) are invented products. Their code, numbers and findings are made up and internally consistent, written to show the page format and the run folder. It is not the output of a real evaluation.

Open the pages in a browser:

- `pages/methodology/index.html`: how the run was done, with no results.
- `pages/facts/index.html`: counted, run and read facts, and the score computed from them.
- `pages/health/index.html`: the judged evaluation.

The folder has the layout of a real run, and `scripts/check_run.py` passes on it. `scoring/score.*` and `scoring/scorecard.*` were produced by the skill's scripts from the hand-written `scoring/rows.json` and `scoring/matrices.json`. `judging/bundle/` and `private/alias-map.json` come from `scripts/anonymize.py`, run with the seeded `private/extra-terms.tsv`. The first fresh bundle check (`checks/bundle--check-1.md`) found a third-party carrier name, which was added to that file before the bundle was rebuilt; the second check found nothing.

Left out, to keep the folder small: the cloned code, `prompts/`, `metrics/` and `runs/`. The counted and run figures are carried in `facts/` and `scoring/rows.json` instead.
