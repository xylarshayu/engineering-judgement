# Design pass: verifier

One per product, fresh session, a different model family from the evaluators where the tool offers one.

- **Inputs:** shared rules, the design dimensions (`eval-design.md`), this product's design report, its engineering verification (`<RUN>/reports/engineering/<PRODUCT>--verification.md`), the code, `<RUN>/metrics/*`.
- **Output:** `<RUN>/reports/design/<PRODUCT>--design-verification.md`, ending with the json block below.
- **Tags:** every refutation, confirmation and missed item carries its own evidence and tag.
- **Must not see:** the evaluator's session or reasoning, other products' reports, any judge output, or who asked.

## Prompt

```text
<SHARED RULES>
<DIMENSIONS>
YOU ARE AN ADVERSARIAL VERIFIER for the design evaluation of "<PRODUCT>" at <ROOT>/<PRODUCT>/. Refute what does
not hold up, in both directions. Check at least 15 load-bearing claims in the code, or every one if fewer,
first:
- the hardest-problem ratings;
- every subsystem labelled over_engineered, compensatory or slop (demand concrete evidence that the
  complexity is unneeded or compensating);
- high-rated debt items;
- API and type-safety claims, against typesafety.json;
- the single best and single worst.
Read this product's engineering verification and list each contradiction with the design report, saying which
side the code supports. Record what was missed. Correct scores only with evidence, and count the claims checked.
Write to <RUN>/reports/design/<PRODUCT>--design-verification.md.
EVALUATION: <RUN>/reports/design/<PRODUCT>--design.md
```

Closing json block:

```json
{"product": "<PRODUCT>", "claims_checked": 0,
 "refuted": [{"claim": "...", "why": "...", "evidence": ["..."]}], "confirmed": ["..."],
 "missed": [{"title": "...", "detail": "...", "evidence": ["..."]}],
 "reclassified": [{"subsystem": "...", "from": "...", "to": "...", "why": "..."}],
 "contradictions": [{"claim": "...", "engineering_says": "...", "code_supports": "design | engineering", "evidence": ["..."]}],
 "corrected_scores": {"solution_design": 0, "api_contract_discipline": 0, "type_safety": 0,
   "structure_and_boundaries": 0, "implementation_quality": 0, "engineering_proportionality": 0,
   "tech_debt": 0, "problem_solving_novelty": 0},
 "verdict_summary": "..."}
```

`corrected_scores` is the `verifier` source for this product in the design block of `scoring/matrices.json`.
