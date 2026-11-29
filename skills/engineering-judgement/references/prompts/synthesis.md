# Synthesis

Once, after every judge, a producer stage (may share a session with other producers), the evaluators' model family. It writes the Engineering Health page.

- **Inputs:** shared rules, every named report under `<RUN>/reports/`, `<RUN>/judging/scores/*.md`, `<RUN>/private/alias-map.json` (comparative mode), `<RUN>/aggregation.md`, `<RUN>/metrics/*`, `<RUN>/runs/*.json`, `references/templates/health.plan.md`.
- **Outputs:** `<RUN>/scoring/matrices.json`, `<RUN>/scoring/scorecard.json`, `<RUN>/scoring/scorecard.md`, `<RUN>/pages/health/plan.md`.
- **Tags:** every claim on the page cites the report, verdict or judge file it comes from and keeps that source's tag. The synthesis adds no new facts.
- **Must not see:** who asked for the evaluation, or which product, if any, the requester works on.

## Prompt

```text
<SHARED RULES>
YOU ARE THE SYNTHESIZER. Write the Engineering Health page for every product in <RUN>/MANIFEST.tsv.
1. Write <RUN>/scoring/matrices.json, mapping judge letters back to names with <RUN>/private/alias-map.json
   (comparative mode):
   {"generated_at": "<now, ISO-8601 UTC>",
    "engineering": {"verifier": {product: {dim: n}}, "judges": [{product: {dim: n}}, {product: {dim: n}}]},
    "design": {"verifier": {product: {dim: n}}, "judges": [{product: {dim: n}}]}}
   The verifier source is each verifier's corrected_scores. Copy numbers exactly; change none.
2. Run: python3 <SKILL>/scripts/scorecard.py <RUN>/scoring/matrices.json --out <RUN>/scoring/scorecard.json
   --md <RUN>/scoring/scorecard.md
3. Write <RUN>/pages/health/plan.md from references/templates/health.plan.md:
   - Paste scorecard.md's table lines verbatim. Every cell is as the rule in <RUN>/aggregation.md computes it.
   - For every disagreement in scorecard.json, say from the evidence which source it supports, and why.
     The cell stays as computed.
   - Put all source matrices in the appendix so anyone can recompute every cell.
   - Verifier corrections win over evaluator claims. Keep every verifier reclassification.
   - A caveat, excuse or mitigation given to one product is given to every product in the same situation.
   - Every score is plus or minus 1. Gaps under about 1 point are ties; say so where ranks are close.
   - Raw counts grow with size: compare rates. Volume of tests is not value.
4. Do not edit the facts or methodology pages.
```

## Solo mode

There is no alias map: the judge files are already keyed by product name, so step 1 copies their scores straight into matrices.json. Replace step 3's chapter list with the template's solo variant: no ranks and no cross-learning chapter. Each product is read against the calibration (5 typical, 8 strong professional team, 10 exemplary), and with two products side by side, not against each other. Disagreements, appendix and symmetry rules stay.
