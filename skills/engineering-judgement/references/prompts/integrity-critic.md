# Integrity critic

Once, on the Engineering Health page, fresh session, a different model family from the synthesis where the tool offers one. It does not edit the page; the synthesis applies its findings.

- **Inputs:** shared rules, `<RUN>/pages/health/plan.md`, every named report, `<RUN>/judging/scores/*.md`, `<RUN>/private/alias-map.json` (comparative mode), `<RUN>/aggregation.md`, `<RUN>/scoring/*`, `<RUN>/metrics/*`, the code.
- **Output:** `<RUN>/checks/health--integrity.md`: findings, a bias check, and a `## Dispositions` section the synthesis fills in.
- **Tags:** each finding cites the page line and the source that contradicts it.
- **Must not see:** the synthesis session or its reasoning, or who asked.

## Prompt

```text
<SHARED RULES>
You are the integrity critic for the Engineering Health page at <RUN>/pages/health/plan.md (code under
<ROOT>). Do not edit it. Hunt for:
- claims not backed by the named reports, verdicts or judges;
- cells, means or combined scores that break <RUN>/aggregation.md: recompute every one from
  <RUN>/scoring/matrices.json, and check the matrices against the verifiers' and judges' json blocks;
- verifier refutations or reclassifications the page drops;
- numbers that do not match metrics.json, typesafety.json, runs/*.json or the facts page;
- volume metrics treated as quality;
- asymmetry: a caveat or mitigation given to one product and not to another in the same situation;
- favourable drift toward any product, and over-correction against one;
- hand-waving, missing chapters, any mention of people, em-dashes.
Open at least 30 cited file:line references in the code, or every one if fewer, and report how many were
accurate.
Write <RUN>/checks/health--integrity.md: one numbered finding per problem (page line, problem, source, fix,
severity high | medium | low), then a bias check, then an empty "## Dispositions" section.
```

After the critic: the synthesis applies each finding on its merits, in either direction, and records under `## Dispositions` whether each was applied or rejected with a reason. Then spot-check that each applied fix landed.

## Solo mode

Unchanged, except that there is no alias map: the judge files are already keyed by product name. Also check that the page ranks nothing and that two products are each read against the calibration, not against each other. With one product, the asymmetry check runs across its repos.
