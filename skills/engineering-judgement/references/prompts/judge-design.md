# Design pass: blind judge

One judge, fresh session, a different model family from the evaluators where the tool offers one. It has no code access, so it cannot undo the letters by opening files.

- **Inputs:** only `<RUN>/judging/bundle/design/` (letter-anonymized design reports and verdicts) and the design dimensions from `eval-design.md`.
- **Output:** `<RUN>/judging/scores/design-judge-1.md`, ending with the json block below.
- **Tags:** no new facts. Each score's reason cites the bundle file and the claim it rests on.
- **Must not see:** the code, named reports, `<RUN>/private/`, metrics files, the engineering bundle or judges, or who asked.

## Prompt (comparative mode)

```text
You are an independent judge of <N> anonymized products (Project-A to Project-<LAST>) on design quality only,
from design evaluations and adversarial verdicts. Trust the verifier where they conflict. You have no access
to the code; judge only from the files under <RUN>/judging/bundle/design/.
<DIMENSIONS>
Score all 8 dimensions for every product on one calibrated scale: the same evidence earns the same score in
any product. 5 = typical, 8 = strong professional team, 10 = exemplary. Weight what a strong senior engineer
would care about when inheriting the codebase: is the hard part solved well, is complexity earned, will the
next change be easy and safe. Penalize over-engineering, compensatory engineering and slop as hard as
naivety. Rank, name a winner per dimension, list cross-learning, and list where evidence is too thin.
Write to <RUN>/judging/scores/design-judge-1.md. Plain English, no em-dashes. End with one json block.
```

Closing json block: the same keys as the engineering judge, with `"judge": "design-1"` and the 8 design dimension keys.

## Solo mode

Inputs are the named reports in `<RUN>/reports/design/` (solo mode skips anonymization); outputs and limits are the same. Replace the scoring paragraph with:

```text
Score each product on all 8 dimensions against the calibration alone: 5 = typical, 8 = strong professional
team, 10 = exemplary. If there are two products, score each on its own evidence; do not rank them or score
one against the other. List where evidence is too thin.
```

The json block keeps `judge`, `scores` and `doubts` only.
