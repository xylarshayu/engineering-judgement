# Source check 1: facts page

Page: `pages/facts/plan.md`. Sources read: `facts/*.md`, `scoring/rows.json`, `scoring/score.json`, `scoring/score.md`, `reports/engineering/*--verify.md` (test runs) and `MANIFEST.tsv`.

What matched: every cell in chapters 3 to 7 against `facts/<product>.md` and `rows.json`; the chapter 9 table, recomputed from `rows.json` with `score.py` (billfern 6.5, classmoor 3.0, notewren 5.3, trackfinch 5.1); the four rows not scored and their reasons; the bold cells against `score.py --bold`; the per-repo run table against the run records. No cell is empty without an `[n/a: reason]` tag.

## Findings

1. Chapter 5, run table. Claim: scan-ingest "timed out". Sources: the run record gives `timeout 1200` for every repo and 1,200 seconds for scan-ingest, while an earlier draft of the chapter text said 900 seconds. Fix: one timeout, 1,200 seconds, in the chapter text and the table. Moves: none.
2. Chapter 5, "Repos with no test code". trackfinch's cell named a repo that `MANIFEST.tsv` lists as `platform-deploy`. Fix: use the manifest name. Moves: none.
3. Chapter 5, literal or missing assertions. The cells gave a count without saying it came from a 40-file sample, which chapter 8 states only as a limit. Fix: say "in 40 files read" in each cell. Moves: none.
4. Chapter 10. Epilogue row names did not match the page's row labels ("Cost to run" against "Time and setup to run the suites"). Fix: use the page's labels. Moves: none.
5. Chapter 2. "at the latest commit on 2026-11-29" does not match `MANIFEST.tsv`, where no commit carries that date. Fix: "as of". Moves: none.

## Dispositions

1. Applied. Chapter 5 and the run table both say 1,200 seconds.
2. Applied. The cell reads "25.0 (1 of 4: platform-deploy)".
3. Applied. Each cell reads "<rate> (<n> / <cases> cases in 40 files read)".
4. Applied. The epilogue rows use the page's labels.
5. Applied.
