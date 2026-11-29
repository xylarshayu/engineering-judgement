# Design pass: judge (blind in comparative mode)

One judge, fresh session, a different model family from the evaluators where the tool offers one. In comparative mode it works in a temp folder outside `<RUN>` holding only the design bundle, with no code access, so it cannot undo the letters by opening files.

- **Inputs (comparative mode):** only `<JUDGE DIR>/bundle/`, a copy of `<RUN>/judging/bundle/design/` (letter-anonymized design reports and verdicts) in a fresh temp folder outside `<RUN>` (stage 10 in `stages.md`), and the design dimensions from `eval-design.md`, pasted in as `<DIMENSIONS>`.
- **Output:** `<JUDGE DIR>/design-judge-1.md`, ending with the json block below, then copied to `<RUN>/judging/scores/design-judge-1.md`.
- **Tags:** no new facts. Each score's reason cites the report file and the claim it rests on.
- **Must not see (comparative mode):** anything under `<RUN>` (named reports, `<RUN>/private/`, metrics files), the code, the engineering bundle or judges, or who asked.

## Prompt (comparative mode)

```text
You are an independent judge of <N> anonymized products (Project-A to Project-<LAST>) on design quality only,
from design evaluations and adversarial verdicts. Weigh the verifier's corrections as evidence, not as scores
to copy: form your own score for every cell, and give a one-line reason wherever it differs from the
verifier's. You have no access to the code; judge only from the files under <JUDGE DIR>/bundle/.
<DIMENSIONS>
Score all 8 dimensions for every product on one calibrated scale: the same evidence earns the same score in
any product. 5 = typical, 8 = strong professional team, 10 = exemplary. Weight what a strong senior engineer
would care about when inheriting the codebase: is the hard part solved well, is complexity earned, will the
next change be easy and safe. Penalize over-engineering, compensatory engineering and slop as hard as
naivety. Rank, name a winner per dimension, list cross-learning, and list where evidence is too thin.
Write to <JUDGE DIR>/design-judge-1.md. Plain English, no em-dashes. End with one json block.
```

Closing json block:

```json
{"judge": "design-1",
 "scores": {"Project-A": {"solution_design": 0, "api_contract_discipline": 0, "type_safety": 0,
   "structure_and_boundaries": 0, "implementation_quality": 0, "engineering_proportionality": 0,
   "tech_debt": 0, "problem_solving_novelty": 0}},
 "ranking": [{"product": "Project-A", "rank": 1, "why": "..."}], "overall_score": {"Project-A": 0},
 "dimension_winners": [{"dimension": "...", "winner": "...", "runner_up": "...", "why": "..."}],
 "cross_learning": [{"from": "...", "to": "...", "practice": "..."}], "doubts": ["..."]}
```

`rank` is a position (1 is first); `overall_score` is a 1 to 10 score. Neither feeds the scorecard.

## Solo mode

Solo mode skips anonymization, so there is no bundle and no `<JUDGE DIR>`. The judge reads the named reports in `<RUN>/reports/design/` and writes straight to `<RUN>/judging/scores/design-judge-1.md`. It still must not see the code, metrics files, the engineering reports or judges, or who asked. Replace the first paragraph of the prompt with:

```text
You are an independent judge of these products on design quality only: <PRODUCTS>. You get design evaluations
and adversarial verdicts. Weigh the verifier's corrections as evidence, not as scores to copy: form your own
score for every cell, and give a one-line reason wherever it differs from the verifier's. You have no access
to the code; judge only from the files under <RUN>/reports/design/.
```

Replace the scoring paragraph with:

```text
Score each product on all 8 dimensions against the calibration alone: 5 = typical, 8 = strong professional
team, 10 = exemplary. If there are two products, score each on its own evidence; do not rank them or score
one against the other. List where evidence is too thin.
```

In the last line, write to `<RUN>/judging/scores/design-judge-1.md`. The json block is keyed by product name and keeps `judge`, `scores` and `doubts` only.
