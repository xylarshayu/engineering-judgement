# Design pass: evaluator

One per product, a producer stage, read-only (no installs, no runs). Independent of the engineering pass: never in a session that ran an engineering evaluator, because design never reads engineering.

- **Inputs:** shared rules, the code under `<ROOT>/<PRODUCT>/`, `<RUN>/metrics/*`.
- **Output:** `<RUN>/reports/design/<PRODUCT>--design.md`, ending with the json block below.
- **Tags:** every claim `[read]`, `[script]` or `[inferred]`, with its evidence.
- **Must not see:** `<RUN>/reports/engineering/`, other products' reports, any judge output, the facts page, or who asked.

## Dimensions

Paste this section into the design evaluator, verifier and judge prompts.

| Key | What it scores |
|---|---|
| `solution_design` | How the product's 3 to 5 hardest problems are solved. 3 = naive (happy path only), 5 = competent standard patterns, 8 = anticipates failure modes and proves them, 10 = exemplary |
| `api_contract_discipline` | Validation at every trust boundary, one error model, consistent resource and route design, versioning, types or schemas shared by producer and consumer, contract tests, idempotency and pagination where needed |
| `type_safety` | Strict compiler settings, typed share, cast and escape-hatch density, runtime validation of untrusted data, typed data access |
| `structure_and_boundaries` | Decomposition, layering, dependency direction, cohesion and coupling, enforced versus conventional boundaries, shared code versus copy-paste |
| `implementation_quality` | Error handling, edge cases, concurrency, consistent patterns, dead or half-finished code, correctness of the paths that matter |
| `engineering_proportionality` | Complexity matched to need. Penalize equally over-engineering, under-engineering, compensatory engineering (complexity that works around a weakness elsewhere) and slop |
| `tech_debt` | 10 = little debt, low interest; 1 = debt that blocks change. Principal and interest: churn hotspots, workarounds, pending migrations, compatibility wrappers, duplicated layers |
| `problem_solving_novelty` | 5 = standard patterns applied well, which is a good result. Higher only for genuinely insightful designs fitted to the problem; novelty for its own sake costs proportionality |

## Prompt

```text
<SHARED RULES>
<DIMENSIONS>
YOUR TASK: design evaluation of "<PRODUCT>" (repos: <REPOS>) at <ROOT>/<PRODUCT>/. Read-only: install and run
nothing. Do not read <RUN>/reports/engineering/.
1. Infer the mission and list the 3 to 5 hardest problems. Trace each real code path end to end (entry,
   validation, domain logic, persistence, failure handling) and rate it naive, competent, sophisticated or
   exemplary.
2. Map the structure: modules, layers, dependency direction, shared versus duplicated code, enforced versus
   conventional boundaries.
3. Inventory every API boundary (HTTP, IPC, queues, partner integrations, data access): validation, error
   model, consistency, versioning, shared types, contract tests. Confirm or correct typesafety.json by reading.
4. Classify every significant subsystem: right_sized, over_engineered, under_engineered, compensatory or slop,
   with evidence.
5. Tech-debt inventory: principal, interest (90-day file churn for hotspots), fix size S, M or L.
6. Score the 8 dimensions; name the single best and the single worst design decision.
Write to <RUN>/reports/design/<PRODUCT>--design.md.
```

Closing json block:

```json
{"product": "<PRODUCT>", "mission": "...",
 "hardest_problems": [{"problem": "...", "rating": "naive | competent | sophisticated | exemplary", "evidence": ["path:line"]}],
 "subsystems": [{"name": "...", "class": "right_sized | over_engineered | under_engineered | compensatory | slop", "evidence": ["..."]}],
 "debt": [{"item": "...", "interest": "...", "fix_size": "S | M | L"}],
 "scores": {"<each key in the Dimensions table>": {"score": 0, "rationale": "..."}},
 "single_best": "...", "single_worst": "..."}
```
