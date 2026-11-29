# Source check 1: methodology page

Page: `pages/methodology/plan.md`. Sources read: `MANIFEST.tsv`, `aggregation.md`, `reports/engineering/*--verify.md` (test runs), `facts/*.md` and the health and facts pages for any result that leaked onto this page.

What matched: the repo table against `MANIFEST.tsv` (12 rows, branch, commit and date), the stamp time against `aggregation.md`, the 1,200-second timeout and the scan-ingest timeout against the run records, and the stage table against the files in `reports/` and `judging/scores/`. The page states no score, rank or finding.

## Findings

1. Chapter 2. Claim: every repo was read "at the latest commit on 2026-11-29". Source: `MANIFEST.tsv` dates run from 2026-11-19 to 2026-11-28; no commit is dated 2026-11-29. Fix: "at its latest commit as of 2026-11-29". Moves: none.
2. Chapter 7, hiding names. Claim: names were hidden. Source: `judging/bundle/` keeps the generic repo names api, app, infra, portal and web, which `anonymize.py` leaves in place by design. Fix: say so. Moves: none.
3. Chapter 8. The page lists `metrics/` and `runs/` as run outputs, but this example folder has neither. Fix: one line saying which folders the example keeps and where the counted and run figures are carried instead. Moves: none.

## Dispositions

1. Applied. Chapter 2 now reads "at its latest commit as of 2026-11-29"; the facts page had the same wording and was fixed too.
2. Applied. Chapter 7 names the generic repo names left in place.
3. Applied. Chapter 8 ends with a line on what the example keeps and leaves out.
