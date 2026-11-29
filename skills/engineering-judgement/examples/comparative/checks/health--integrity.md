# Integrity check: health page

Page: `pages/health/plan.md`. Inputs read: the page, all 20 reports, 3 judge files, `private/alias-map.json`, `aggregation.md`, `scoring/*`, `facts/*.md` and `pages/facts/plan.md`. Nothing was edited.

## What was recomputed and found sound

- **Matrices against source json blocks.** Every cell of `scoring/matrices.json` (13 engineering dimensions x 4 products x the verifier and 2 judges; 8 design dimensions x 4 products x the verifier and 1 judge) matches the `corrected_scores` block of the matching verification and the json block of the matching judge file, after mapping letters through the alias map.
- **Cells.** Engineering medians and design means (to the nearest 0.5, halves up) recomputed for all 84 cells; all match `scorecard.json` and the page.
- **Means and combined.** billfern 6.23, 6.69, 6.46; classmoor 5.46, 4.81, 5.14; notewren 6.08, 6.94, 6.51; trackfinch 6.46, 5.50, 5.98. The page states its gaps from the table's rounded figures (6.5, 6.5, 6.0, 5.1): 0.5 to trackfinch, 1.4 to classmoor and 0.9 between trackfinch and classmoor, with 0.05 between the top two before rounding. Unrounded, they are 0.48 to 0.53, 1.32 to 1.37 and 0.84, and every one falls on the same side of 1 point.
- **Disagreements.** Two, both with spread 2, as the page says.
- **Counts.** Engineering: 60 claims (billfern 16, classmoor 15, notewren 14, trackfinch 15), 9 refuted, 11 score changes. Design: 49 claims, 5 refuted, 5 changes, none reclassified.
- **Code references.** 30 file and line references on the page were opened. All are inside their files and support their claims.
- **Style.** No em-dashes. No contributor, author or team content.

## Findings

1. **Chapter 13. The engineering median is the verifier's score in every cell.** Each engineering judge moved 5 cells and the two never moved the same one, so the median of three always lands on the verifier. The two judges add a check on the order, through their rankings, but not on any cell. Fix: state it on the page. Severity: high.
2. **Chapter 1. The top of the scorecard is a tie and should read as one.** notewren and billfern differ by 0.05 combined, and trackfinch is 0.5 below both on the table's figures. Fix: say "tie" for the top two and "close to a three-way tie" with trackfinch. Severity: medium.
3. **Chapter 9. "Every other product has at least one route that changes or exposes data without authentication."** billfern's public PDF route requires the invoice id, which the code treats as a secret. Source: `facts/billfern.md` counts it as one such route, and the engineering verifier refuted the claim that the id is safe because it leaks through email links. The sentence holds. Severity: none; recorded so a later reader does not reopen it.

## Dispositions

1. Applied. Chapter 13 has a "How far the judges moved" bullet.
2. Applied. The first P0 bullet says "tie at the top" and "close to a three-way tie".
3. No change, for the reason given in the finding.
