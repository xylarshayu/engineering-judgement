# Stages

The stages below, in order, with what each reads, what it writes and the script it calls. This is guidance, not a rigid script: run the stages in whatever way your tool supports (see `orchestration.md`), as long as the outputs land where listed and the properties in `properties.md` hold.

Placeholders: `<ROOT>` holds the code as `<ROOT>/<product>/<repo>`; `<RUN>` is the run folder; `<SKILL>` is this skill's installed folder; `<PRESENT>` is the `present` skill's folder; `<PRODUCT>` and `<REPOS>` name one product and its repos. Mode: comparative with 3 or more products, solo with 1 or 2.

## Before you start

- **Lessons.** Read `lessons.md` first: the failures from the original run and what prevents each.
- **Untrusted code.** Installing dependencies and running test, lint or typecheck commands runs the target repos' own code (install scripts, test setup, build plugins). Use a container or VM for any repo the user does not trust. Ask the user before installing dependencies, and pass their answer to the facts collector.
- **Languages.** TypeScript and JavaScript are measured on every facts row. Any other stack is measured on the language-independent rows: size, tests run, failures, coverage, CI gating, security, containers. Its type-safety and code-habit rows become `[n/a: no counter for <language>]`, and `score.py` then drops those rows for every product. You may write your own counter for another language if it follows the rules in `CONTRIBUTING.md`: a stated method, `[script]` tags, one rule for every product, and the script saved in `<RUN>/scripts/` so the count can be reproduced. Contributions of such counters are welcome.
- **Prompts.** Each stage's prompt is in `references/prompts/`. Fill its placeholders, paste in `prompts/shared-rules.md` where it says `<SHARED RULES>`, and save the filled prompt as `<RUN>/prompts/<stage>--<product or pass>.md` before sending it.

## The stages

| # | Stage | Reads | Writes | Script or prompt |
|---|---|---|---|---|
| 1 | Scope | the repos, cloned to `<ROOT>/<product>/<repo>`, each at its most active integration branch (one branch rule for every product) | `<RUN>/MANIFEST.tsv` | `python3 <SKILL>/scripts/manifest.py <ROOT> --out <RUN>/MANIFEST.tsv` |
| 2 | Fix the rules | `references/aggregation.md` | `<RUN>/aggregation.md` with its `fixed-before-scores` stamp | `python3 <SKILL>/scripts/scorecard.py init-rules <RUN>`. Run it before any judge or score file exists; it refuses otherwise. To use a different rule, follow "Changing the rule" in `aggregation.md`. |
| 3 | Measure | `<RUN>/MANIFEST.tsv`, the code | `<RUN>/metrics/metrics.json`, `metrics-summary.md`, `typesafety.json` | `python3 <SKILL>/scripts/metrics.py <ROOT> --manifest <RUN>/MANIFEST.tsv --out <RUN>/metrics [--gh-repo-prefix <owner>]` and `python3 <SKILL>/scripts/typesafety.py --manifest <RUN>/MANIFEST.tsv --root <ROOT> --out <RUN>/metrics/typesafety.json` |
| 4 | Caveats | `metrics-summary.md` | `<RUN>/metrics/caveats.md` | Read the summary and write down, per product, where the numbers will mislead (unusual branches, docs counted as markup, giant fixture files, CI outside the code host). It fills `<METRIC CAVEATS>` in the shared rules. |
| 5 | Facts | stages 1 to 4, the code | `<RUN>/runs/<PRODUCT>--<repo>.json`, `<RUN>/facts/<PRODUCT>.md`, `<RUN>/scoring/rows.json`, `score.json`, `score.md`, `<RUN>/pages/facts/plan.md` | `prompts/facts-collector.md` (Part 1 per product, Part 2 once), which runs `score.py` |
| 6 | Engineering evaluation | the code, metrics, runs | `<RUN>/reports/engineering/<PRODUCT>--arch.md`, `--verify.md` | `prompts/eval-architecture.md` and `prompts/eval-verification.md`, per product |
| 7 | Design evaluation | the code, metrics | `<RUN>/reports/design/<PRODUCT>--design.md` | `prompts/eval-design.md`, per product. Never reads `reports/engineering/`. Can run alongside stage 6. |
| 8 | Verify | stage 6 or 7 reports, the code | `<RUN>/reports/engineering/<PRODUCT>--verification.md`, `<RUN>/reports/design/<PRODUCT>--design-verification.md` | `prompts/verifier.md` and `prompts/verifier-design.md`, per product. The design verifier also reads the engineering verification. |
| 9 | Anonymize | `<RUN>/reports/` | `<RUN>/judging/bundle/{engineering,design}/`, `<RUN>/private/alias-map.json` | `python3 <SKILL>/scripts/anonymize.py --manifest <RUN>/MANIFEST.tsv --in <RUN>/reports --out <RUN>/judging/bundle --map <RUN>/private/alias-map.json --seed <random string> --mask <ROOT> [--extra-terms <file>]`. It exits 1 and lists every leak; add the leaking fragment to the extra-terms file (`product<TAB>term`, or a bare term to check only), delete `judging/bundle/` and run it again. |
| 10 | Judge | comparative mode: a copy of `<RUN>/judging/bundle/<pass>/` only; solo mode: `<RUN>/reports/<pass>/` | `<RUN>/judging/scores/engineering-judge-1.md`, `-2.md`, `design-judge-1.md` | `prompts/judge-engineering.md` (two weightings) and `prompts/judge-design.md`. In comparative mode, per judge: `d=$(mktemp -d) && cp -r <RUN>/judging/bundle/<pass> "$d/bundle"`, give the judge only `$d` as `<JUDGE DIR>` (its working folder, with no access to `<RUN>` or the code), then copy its output file from `$d` to `<RUN>/judging/scores/`. |
| 11 | Score and synthesize | named reports, judge files, the alias map (comparative mode) | `<RUN>/scoring/matrices.json`, `scorecard.json`, `scorecard.md`, `<RUN>/pages/health/plan.md` | `prompts/synthesis.md`, which runs `python3 <SKILL>/scripts/scorecard.py <RUN>/scoring/matrices.json --out <RUN>/scoring/scorecard.json --md <RUN>/scoring/scorecard.md` |
| 12 | Critique | the health page and its sources | `<RUN>/checks/health--integrity.md` | `prompts/integrity-critic.md`; the synthesis applies the findings and fills `## Dispositions` |
| 13 | Methodology page | `MANIFEST.tsv`, `aggregation.md`, `<RUN>/prompts/`, the models and tools used, any deviation | `<RUN>/pages/methodology/plan.md` | `templates/methodology.plan.md`. It states no result. It can be written as soon as stage 2 is done and finished at the end. |
| 14 | Source check | each page and its sources | `<RUN>/checks/<page>--check-<n>.md` | `prompts/source-checker.md`, once per page and again after any substantial rewrite; the page's author fills `## Dispositions` |
| 15 | Render and validate | the three `plan.md` files | `<RUN>/pages/<page>/index.html` | See `pages.md` for the render command, the source-path fix and `check.mjs`. Then `python3 <SKILL>/scripts/check_run.py <RUN> [--terms <file>]`. Exit 0 is the finish line. |

Every JSON file under `<RUN>/scoring/` carries `"generated_at"`. The scripts write it; when you write `rows.json` or `matrices.json` yourself, add it with the current UTC time. Check 2 fails on any scoring file without it, or stamped before `aggregation.md`.

## Solo mode (1 or 2 products)

- **Facts:** in `rows.json`, give each up or down row the `threshold` from `references/thresholds.md` (`{"meets": n, "partial": n}`). A changed bar carries a reason and the page says so. `score.py` scores against the bars and drops a row with no bar. The facts page prints each row's bar.
- **Judging:** keep the verifier and the integrity critic. Judges use the solo sections of their prompts: they score against the calibration and do not rank. Skip stage 9: with one or two products a letter hides nothing, so judges read the named reports in `<RUN>/reports/<pass>/`, and check 10 does not apply.
- **Health page:** the template's solo notes apply: no ranks, no cross-learning chapter. With two products, both are shown side by side but read against the calibration, not against each other.
