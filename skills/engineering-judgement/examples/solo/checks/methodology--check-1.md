# Source check 1: methodology page

Page: `pages/methodology/plan.md`. Sources read: `MANIFEST.tsv`, `aggregation.md`, `reports/engineering/ledgerloom--verify.md` (test runs) and the facts and health pages for any result that leaked onto this page.

What matched: the repo table against `MANIFEST.tsv`, the stamp time against `aggregation.md`, the 1,200-second timeout against the run records, and the stage table against `reports/` and `judging/scores/`. The page states no score or finding.

## Findings

1. Chapter 1. The page called the judges "blind". Source: in solo mode the judges read the named reports, and there is no bundle. Fix: say the judges read named reports and score against the calibration. Moves: none.
2. Chapter 3, caveats. The non-null assertion rate is raised by generated SDK code, which the architecture report notes and this page did not. Fix: add it to the caveats. Moves: none.

## Dispositions

1. Applied. Chapters 1 and 4 say the judges read the named reports.
2. Applied.
