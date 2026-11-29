# Source check 1: health page

Page: `pages/health/plan.md`. Sources read: the 5 reports, 3 judge files, `scoring/matrices.json`, `scoring/scorecard.json`, `scoring/scorecard.md`, `facts/ledgerloom.md` and `pages/facts/plan.md`.

What matched: the scorecard against `scorecard.md`; every cell in both chapter 1 tables against `scorecard.json`; the test classes against the `test_classes` block; the CI and security facts against `facts/ledgerloom.md`; the hardest problems, subsystems and debt against the design report and verification.

## Findings

1. Chapter 10. Worst: the page first named the code-only account filter, the architecture report's choice, while chapter 3 and the verification put the transfer gap first. Source: the engineering verification refuted "every write is idempotent" and lowered runtime robustness; the design verification lowered solution design for the same gap. Fix: name the transfer gap as the worst and keep the account filter in chapter 9. Moves: none.
2. Chapter 9. Claim: "Both evaluators missed" the request-body logging. Source: the verification lists it as missed item 1. Holds.
3. Chapter 1. Claim: the two passes are "a tie". Source: means 6.31 and 6.69, 0.38 apart. Holds.

## Dispositions

1. Applied.
2. No change.
3. No change.
