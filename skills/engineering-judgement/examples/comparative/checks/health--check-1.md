# Source check 1: health page

Page: `pages/health/plan.md`. Sources read: all 12 engineering reports, 4 design reports and 4 design verifications, 3 judge files, `scoring/matrices.json`, `scoring/scorecard.json`, `scoring/scorecard.md`, `facts/*.md` and `pages/facts/plan.md`.

What matched: the scorecard table against `scorecard.md`, line for line; every cell in both chapter 1 tables against `scorecard.json`; the two disagreements and their spreads; the test classes in chapter 7 against the `test_classes` blocks; the CI and security facts in chapters 8 and 9 against `facts/*.md`; the hardest problems, subsystems and debt against the design reports and verifications; the chapter 11 practices against the judges' `cross_learning` blocks.

## Findings

1. Chapter 1, second P0 bullet. Claim: "trackfinch leads engineering (6.5)". Source: `scorecard.json` means: trackfinch 6.46, billfern 6.23, notewren 6.08, classmoor 5.46. A 0.23 lead is a tie by the page's own rule. Fix: say all four are within about 1 point on engineering, and keep the real gaps to the design pass. Moves: trackfinch down.
2. Chapter 13. Claim: "two judges" check the engineering scores. Source: `matrices.json`. Each engineering judge moved 5 of 52 cells and never the same cell, so every engineering median equals the verifier's score. The page does not say this. Fix: state it plainly next to the rule. Moves: none.
3. Chapter 13, adversarial checks. Claim: "9 down and 1 up". Source: the verification json blocks list 11 adjustments: 10 down and 1 up. Fix: correct the count. Moves: none.
4. Chapter 7, last line. Claim: "notewren the fewest real gaps per file read" has no source measure. Source: `test_classes` gives notewren 37 real of 40, the most; the facts files give 1,377 passing tests for notewren and 1,208 for classmoor, the fewest. Fix: state those figures. Moves: none.

## Dispositions

1. Applied. The bullet now says the four are within about 1 point on engineering and gives the design gaps, which are over 1 point.
2. Applied. Chapter 13 has a "How far the judges moved" bullet.
3. Applied. It now reads "10 down and 1 up".
4. Applied.
