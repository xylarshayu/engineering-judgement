# Pages

Three pages per run, each a `present` plan rendered to one self-contained HTML file:

| Page | Folder | Template | Written by |
|---|---|---|---|
| Methodology | `<RUN>/pages/methodology/` | `templates/methodology.plan.md` | the orchestrating agent (stage 13) |
| Engineering Facts | `<RUN>/pages/facts/` | `templates/facts.plan.md` | facts collector, Part 2 (stage 5) |
| Engineering Health | `<RUN>/pages/health/` | `templates/health.plan.md` | synthesis (stage 11) |

Copy the template to `plan.md`, keep its chapters in order, and replace every placeholder. Placeholders are written in backticks (`` `<PRODUCT>` ``) so they show when a template is rendered; replace the backticks with them. A chapter that does not apply keeps its heading and says why in one line, except where the template marks it as comparative only.

## Conventions

- **Methodology states no result.** No score, rank or finding, so it can be handed over first.
- **Facts carry no judgement.** No scores, ranks, ratings or adjectives outside the score chapter.
- **Tags.** Each facts row label ends with its tag: `[script]` (a script's count), `[ran]` (a command that was run), `[read]` (presence, absence or configuration at a cited file and line), `[inferred]` (derived, with what it rests on). A cell whose source differs carries its own tag. A gap is `[n/a: <reason>]`. "not checked" never appears.
- **Direction marks.** Each facts row label starts with `<span title="higher is better">↑</span>`, `<span title="lower is better">↓</span>` or `<span title="neutral, context only">◦</span>`. Raw counts that grow with product size are neutral; compare their rates.
- **Row format.** `| <span title="higher is better">↑</span> Label [tag] | value | value |`. Header cells are the exact product names, in `rows.json` order. The label in `rows.json` equals the label without the tag. `score.py --bold` and check 4 parse this format.
- **Bold.** Never bold facts cells by hand. `score.py --bold` bolds the best value of each scored row (comparative) or each value that meets its bar (solo), and unbolds every other cell.
- **Score chapter.** The facts page ends with a score chapter that states the rule, cites `scripts/score.py` and `scoring/rows.json`, pastes the tables from `scoring/score.md`, and lists the rows not scored with their reasons.
- **Scorecard.** The health page pastes every table from `scoring/scorecard.md` verbatim (the means, then the Engineering system and Design tables); check 9 fails otherwise. Its appendix holds the source matrices so every cell can be recomputed.
- **Epilogues.** Facts and Health end with an epilogue: for each metric or dimension, why it matters, what a better value suggests, and what it does not show.
- **Priorities.** Health and Methodology mark chapters P0 (read if nothing else), P1 (read before acting) and P2 (how it was done and where it can be wrong), in the chapter title and in the intro.
- **Ties and precision.** Every judged score is plus or minus 1; gaps under about 1 point are ties. Say so where ranks are close.
- **Order.** Products appear in the same order in every table: alphabetical, unless the page says otherwise.
- **Prose.** Plain English, no em-dashes, no people, no requester, no local paths.

## Render

For each page:

```bash
node <PRESENT>/renderer/render.mjs <RUN>/pages/<page>/plan.md --out <RUN>/pages/<page>/index.html --fresh
node <PRESENT>/renderer/check.mjs <RUN>/pages/<page>/index.html
```

- `--fresh` renders without change highlights (check 7). Add `--lean` only if size matters.
- When the plan is not inside a git repo, the renderer writes the plan's absolute path into a `"source":"..."` JSON field. Replace it with `plan.md`, or check 6 fails on the local path:

  ```bash
  python3 -c "import re,sys; p=sys.argv[1]; t=open(p).read(); open(p,'w').write(re.sub(r'\"source\":\"[^\"]*\"', '\"source\":\"plan.md\"', t))" <RUN>/pages/<page>/index.html
  ```

- `check.mjs` opens the page in a local headless browser and fails on a diagram that does not render. The renderer's own warnings must be zero.
- Rerender after every edit to `plan.md`, then rerun `check_run.py`.

If `<PRESENT>` is missing, install it: `npx skills add xylarshayu/local-visual-plan --skill present`.
