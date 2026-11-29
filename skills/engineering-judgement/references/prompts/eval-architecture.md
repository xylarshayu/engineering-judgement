# Engineering pass: architecture evaluator

One per product, a producer stage (may share a session with other producers), in parallel with the verification evaluator.

- **Inputs:** shared rules, the code under `<ROOT>/<PRODUCT>/`, `<RUN>/metrics/*`, `<RUN>/runs/<PRODUCT>--*.json`.
- **Output:** `<RUN>/reports/engineering/<PRODUCT>--arch.md`, ending with the json block below.
- **Tags:** every claim `[read]`, `[ran]`, `[script]` or `[inferred]`, with its evidence.
- **Must not see:** other products' reports, the verification evaluator's report, any judge output, the facts page, or who asked.

## Dimensions

| Key | What it scores |
|---|---|
| `codebase_maturity` | How settled the code is: conventions followed, migrations finished, few half-built paths |
| `organization_coherence` | Repo and module boundaries, and one set of patterns across the product's repos (shared contracts, not copy-paste) |
| `code_cleanliness` | The inverse of slop: dead code, commented-out blocks, duplication, narrating comments, mega-files, unused dependencies |
| `architecture_fit` | Decomposition, data model, API design, state, config and deployment shape, judged against the mission; both under- and over-engineering cost points |
| `runtime_robustness` | Input validation, error handling, authorization, transactions and data integrity, idempotency, retries and timeouts, failure handling |
| `modernity` | Stack versions and practices as of the snapshot date |
| `security_posture` | Secrets in the repo, authorization checks, injection, CORS, token handling, tenant or account isolation |
| `operability_observability` | Logging, metrics, tracing, health probes, alerts, runbooks |
| `docs_onboarding` | Whether a strong engineer joining tomorrow could build, run and change it from the docs |

## Prompt

```text
<SHARED RULES>
YOUR TASK: deep evaluation of product "<PRODUCT>" (repos: <REPOS>) at <ROOT>/<PRODUCT>/, lens: architecture
and code quality. Judge this product on absolute terms; do not compare it with any other.
Check:
- Infer the mission, with evidence.
- Read at least 3 core domain flows end to end, or every one if fewer (entry, validation, domain logic,
  persistence, failure).
- Module and repo boundaries; whether the product's repos share contracts or copy them.
- Architecture against the mission: decomposition, data model, API design, state, config, deployment.
- Runtime robustness and security posture, each with file:line examples.
- Naive implementations and slop, with file:line examples.
- Where metrics.json misleads for this product (metric_corrections). Use it for scale and hotspots, and
  verify by reading.
Score each dimension 1 to 10 with a rationale grounded in evidence:
<DIMENSIONS: the table above>
Write the report to <RUN>/reports/engineering/<PRODUCT>--arch.md.
```

Closing json block:

```json
{"product": "<PRODUCT>", "mission": "...", "architecture_summary": "...",
 "scores": {"<each key in the Dimensions table>": {"score": 0, "rationale": "..."}},
 "findings": [{"kind": "strength | weakness | risk | naive | slop", "title": "...", "detail": "...",
               "evidence": ["path:line"], "severity": "high | medium | low", "tag": "read | ran | script | inferred"}],
 "single_best": "...", "single_worst": "...", "lacks": ["..."], "metric_corrections": ["..."]}
```
