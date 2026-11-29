# Integrity check: health page

Page: `pages/health/plan.md`. Inputs read: the page, the 5 reports, 3 judge files, `aggregation.md`, `scoring/*`, `facts/ledgerloom.md` and `pages/facts/plan.md`. Nothing was edited.

## What was recomputed and found sound

- **Matrices against source json blocks.** Every cell of `scoring/matrices.json` matches the `corrected_scores` block of the matching verification and the json block of the matching judge file.
- **Cells.** All 21 cells recomputed by the rule; all match `scorecard.json` and the page.
- **Means and combined.** Engineering 82 / 13 = 6.31, design 53.5 / 8 = 6.69, combined 6.50.
- **Disagreements.** None; the largest spread is 1.
- **Counts.** Engineering: 14 claims, 3 refuted, 3 scores lowered. Design: 10 claims, 2 refuted, 2 lowered, none reclassified.
- **Code references.** 18 file and line references on the page were opened. All are inside their files and support their claims.
- **Style.** No em-dashes. No contributor, author or team content.

## Findings

1. **Chapter 12. The security cell comes from the judges, not the verifier.** Both engineering judges lowered security posture to 5 for a finding the verifier recorded but did not score. The page should say which cells the judges moved and which of those the rule carried. Severity: medium.
2. **Chapter 1. "Between typical and strong" fits the means (6.3 and 6.7) but not every cell.** Operability (5) and security (5) are typical, not above it. Fix: chapter 1 already names both under "weak points"; no change needed. Severity: low.

## Dispositions

1. Applied. Chapter 12 has a "How far the judges moved" bullet.
2. No change, for the reason given.
