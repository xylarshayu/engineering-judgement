# Source check 1: facts page

Page: `pages/facts/plan.md`. Sources read: `facts/ledgerloom.md`, `scoring/rows.json`, `scoring/score.json`, `scoring/score.md`, `references/thresholds.md`, `reports/engineering/ledgerloom--verify.md` (test runs) and `MANIFEST.tsv`.

What matched: every cell in chapters 3 to 7 against `facts/ledgerloom.md` and `rows.json`; every Bar cell against `references/thresholds.md`; the chapter 9 table, recomputed from `rows.json` with `score.py` (overall 7.7); the bold cells against `score.py --bold`; the run table against the run records.

## Findings

1. Chapter 4, "Typed contract shared by frontend and backend". ledgerloom has no web frontend, and the row is scored at 2 without saying what the client side is. Source: the architecture report names client-sdk as the only client. Fix: say in the cell that the client is the SDK. Moves: none.
2. Chapter 7, "Where the frontend keeps the access token". The cell was 2 ("no frontend, so no token stored"), a favourable value for a check that does not apply. Fix: `[n/a: no frontend; the SDK takes a key from the calling service]`, which drops the row from the score. Moves: ledgerloom down (security chapter 7.5 to 7.3).
3. Chapter 5. The client-sdk failure passed on a rerun, which the page did not say. Fix: add it to the limits in chapter 8, and keep the reported run as the one counted. Moves: none.

## Dispositions

1. Applied.
2. Applied. The row is listed under "Rows not scored".
3. Applied.
