# Engineering pass: verifier

One per product, fresh session, a different model family from the evaluators where the tool offers one.

- **Inputs:** shared rules, both evaluator reports for this product, the code, `<RUN>/metrics/*`, `<RUN>/runs/<PRODUCT>--*.json`.
- **Output:** `<RUN>/reports/engineering/<PRODUCT>--verification.md`, ending with the json block below.
- **Tags:** every refutation, confirmation and missed item carries its own evidence and tag.
- **Must not see:** the evaluators' sessions or reasoning (only their written reports), other products' reports, any judge output, or who asked.

## Prompt

```text
<SHARED RULES>
YOU ARE AN ADVERSARIAL VERIFIER for product "<PRODUCT>" at <ROOT>/<PRODUCT>/. Two evaluators wrote the reports
below. Refute what does not hold up, in both directions: inflated praise and inflated criticism.
Check:
- At least 12 of the most load-bearing claims, or every one if fewer, in the code yourself: claims that
  drive scores, the single best and worst, and every test-run result. Rerun a test if a result looks off,
  within the shared rules' install line.
- Misread evidence, file:line references that do not say what is claimed, metrics taken at face value,
  generalizations from one file.
- Important things both evaluators missed.
- Default to skepticism: a claim without solid evidence is refuted.
Then give a corrected score for every dimension of both lenses (keep a score that holds). Change a score only
with evidence, and count the claims you checked.
Write the report to <RUN>/reports/engineering/<PRODUCT>--verification.md.
EVALUATOR REPORTS: <RUN>/reports/engineering/<PRODUCT>--arch.md, <RUN>/reports/engineering/<PRODUCT>--verify.md
```

Closing json block:

```json
{"product": "<PRODUCT>", "claims_checked": 0,
 "refuted": [{"claim": "...", "why": "...", "evidence": ["..."]}], "confirmed": ["..."],
 "missed": [{"title": "...", "detail": "...", "evidence": ["..."]}],
 "score_adjustments": [{"dimension": "...", "from": 0, "to": 0, "why": "..."}],
 "corrected_scores": {"codebase_maturity": 0, "organization_coherence": 0, "code_cleanliness": 0,
   "architecture_fit": 0, "runtime_robustness": 0, "modernity": 0, "security_posture": 0,
   "operability_observability": 0, "docs_onboarding": 0, "verification_breadth": 0,
   "verification_honesty": 0, "ci_gating": 0, "test_maintainability": 0},
 "verdict_summary": "..."}
```

`corrected_scores` is the `verifier` source for this product in `scoring/matrices.json`.
