# Engineering pass: judge (blind in comparative mode)

Two judges, each a fresh session, a different model family from the evaluators where the tool offers one. Each gets one of the two weightings below.

- **Inputs (comparative mode):** only `<JUDGE DIR>/bundle/`, a copy of `<RUN>/judging/bundle/engineering/` (letter-anonymized evaluator reports and verifier verdicts) in a fresh temp folder outside `<RUN>` (stage 10 in `stages.md`), and the 13 dimension tables from `eval-architecture.md` and `eval-verification.md`, pasted in as `<DIMENSIONS>`.
- **Output:** `<JUDGE DIR>/engineering-judge-<n>.md`, ending with the json block below, then copied to `<RUN>/judging/scores/engineering-judge-<n>.md`.
- **Tags:** no new facts. Each score's reason cites the report file and the claim it rests on.
- **Must not see (comparative mode):** anything under `<RUN>` (named reports, `<RUN>/private/`, metrics files with real names), the code, the other judge's output, or who asked.

## Weightings

1. Weight what matters for a production product in its stated mission: correctness, robustness, honest verification, maintainability. Be wary of volume metrics (lines, test counts) standing in for quality.
2. Weight engineering-system maturity and fitness for mission: is complexity earned, do gates actually gate, would a strong senior engineer joining tomorrow be productive and safe. Penalize over-engineering and test bloat as hard as naivety.

## Prompt (comparative mode)

```text
You are an independent judge of <N> anonymized software products (Project-A to Project-<LAST>). Per product
you get two evaluator reports and an adversarial verifier's verdict, which refuted some claims and corrected
scores. Weigh the verifier's corrections as evidence, not as scores to copy: form your own score for every
cell, and give a one-line reason wherever it differs from the verifier's. Do not try to work out which product
is which. Read only the files under <JUDGE DIR>/bundle/.
<WEIGHTING>
Score every product on every dimension below, 1 to 10, on one calibrated scale: the same evidence earns the
same score in any product. 5 = typical mid-size product codebase, 8 = strong professional team,
10 = exemplary industry standard. Then rank overall, name a winner per dimension, list concrete
cross-learning (every product both gives and receives), and state where the evidence is too thin.
<DIMENSIONS>
Write to <JUDGE DIR>/engineering-judge-<n>.md. Plain English, no em-dashes. End with one json block.
```

Closing json block:

```json
{"judge": "engineering-<n>",
 "scores": {"Project-A": {"codebase_maturity": 0, "organization_coherence": 0, "code_cleanliness": 0,
   "architecture_fit": 0, "runtime_robustness": 0, "modernity": 0, "security_posture": 0,
   "operability_observability": 0, "docs_onboarding": 0, "verification_breadth": 0,
   "verification_honesty": 0, "ci_gating": 0, "test_maintainability": 0}},
 "ranking": [{"product": "Project-A", "rank": 1, "why": "..."}], "overall_score": {"Project-A": 0},
 "dimension_winners": [{"dimension": "...", "winner": "...", "runner_up": "...", "why": "..."}],
 "cross_learning": [{"from": "...", "to": "...", "practice": "..."}], "doubts": ["..."]}
```

`rank` is a position (1 is first); `overall_score` is a 1 to 10 score. Neither feeds the scorecard.

## Solo mode

Solo mode skips anonymization, so there is no bundle and no `<JUDGE DIR>`. The judge reads the named reports in `<RUN>/reports/engineering/` and writes straight to `<RUN>/judging/scores/engineering-judge-<n>.md`. It still must not see the code, metrics files, the other judge's output, or who asked. Replace the first paragraph of the prompt with:

```text
You are an independent judge of these software products: <PRODUCTS>. Per product you get two evaluator reports
and an adversarial verifier's verdict, which refuted some claims and corrected scores. Weigh the verifier's
corrections as evidence, not as scores to copy: form your own score for every cell, and give a one-line reason
wherever it differs from the verifier's. Read only the files under <RUN>/reports/engineering/.
```

Replace the second paragraph with:

```text
Score each product on every dimension below, 1 to 10, against the calibration alone: 5 = typical mid-size
product codebase, 8 = strong professional team, 10 = exemplary industry standard. If there are two products,
score each on its own evidence; do not rank them or score one against the other. State where the evidence
is too thin.
```

In the last line, write to `<RUN>/judging/scores/engineering-judge-<n>.md`. The json block is keyed by product name, keeps `judge`, `scores` and `doubts`, and drops `ranking`, `overall_score`, `dimension_winners` and `cross_learning`.
