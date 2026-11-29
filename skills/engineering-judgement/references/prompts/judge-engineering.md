# Engineering pass: blind judge

Two judges, each a fresh session, a different model family from the evaluators where the tool offers one. Each gets one of the two weightings below.

- **Inputs:** only `<RUN>/judging/bundle/engineering/` (letter-anonymized evaluator reports and verifier verdicts), and the 13 dimension tables from `eval-architecture.md` and `eval-verification.md`.
- **Output:** `<RUN>/judging/scores/engineering-judge-<n>.md`, ending with the json block below.
- **Tags:** no new facts. Each score's reason cites the bundle file and the claim it rests on.
- **Must not see:** the code, named reports, `<RUN>/private/`, metrics files (they carry real names), the other judge's output, or who asked.

## Weightings

1. Weight what matters for a production product in its stated mission: correctness, robustness, honest verification, maintainability. Be wary of volume metrics (lines, test counts) standing in for quality.
2. Weight engineering-system maturity and fitness for mission: is complexity earned, do gates actually gate, would a strong senior engineer joining tomorrow be productive and safe. Penalize over-engineering and test bloat as hard as naivety.

## Prompt (comparative mode)

```text
You are an independent judge of <N> anonymized software products (Project-A to Project-<LAST>). Per product you
get two evaluator reports and an adversarial verifier's verdict, which refuted some claims and corrected
scores. Trust the verifier's corrections where they conflict with an evaluator. Do not try to work out which
product is which. Read only the files under <RUN>/judging/bundle/engineering/.
<WEIGHTING>
Score every product on every dimension below, 1 to 10, on one calibrated scale: the same evidence earns the
same score in any product. 5 = typical mid-size product codebase, 8 = strong professional team,
10 = exemplary industry standard. Then rank overall, name a winner per dimension, list concrete
cross-learning (every product both gives and receives), and state where the evidence is too thin.
<DIMENSIONS>
Write to <RUN>/judging/scores/engineering-judge-<n>.md. Plain English, no em-dashes. End with one json block.
```

Closing json block:

```json
{"judge": "engineering-<n>", "scores": {"Project-A": {"<dimension key>": 0}},
 "ranking": [{"product": "Project-A", "overall": 0, "why": "..."}],
 "dimension_winners": [{"dimension": "...", "winner": "...", "runner_up": "...", "why": "..."}],
 "cross_learning": [{"from": "...", "to": "...", "practice": "..."}], "doubts": ["..."]}
```

## Solo mode

Inputs are the named reports in `<RUN>/reports/engineering/` (solo mode skips anonymization); outputs and limits are the same. Replace the second paragraph of the prompt with:

```text
Score each product on every dimension below, 1 to 10, against the calibration alone: 5 = typical mid-size
product codebase, 8 = strong professional team, 10 = exemplary industry standard. If there are two products,
score each on its own evidence; do not rank them or score one against the other. State where the evidence
is too thin.
```

The json block keeps `judge`, `scores` and `doubts` and drops `ranking`, `dimension_winners` and `cross_learning`.
