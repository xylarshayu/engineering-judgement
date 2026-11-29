# Engineering pass: verification evaluator

One per product, a producer stage (may share a session with other producers), in parallel with the architecture evaluator.

- **Inputs:** shared rules, the code under `<ROOT>/<PRODUCT>/`, `<RUN>/metrics/*`, `<RUN>/runs/<PRODUCT>--*.json`.
- **Output:** `<RUN>/reports/engineering/<PRODUCT>--verify.md`, ending with the json block below.
- **Tags:** every claim `[read]`, `[ran]`, `[script]` or `[inferred]`, with its evidence.
- **Must not see:** other products' reports, the architecture evaluator's report, any judge output, the facts page, or who asked.

## Dimensions

| Key | What it scores |
|---|---|
| `verification_breadth` | Unit, integration (real database or HTTP), contract and end-to-end coverage of what matters |
| `verification_honesty` | Whether tests prove behaviour and would fail if the code broke, rather than mirror the implementation, mock the system under test or assert trivia |
| `ci_gating` | Whether CI runs tests, lint, typecheck and build on every change, blocks the merge, and passes |
| `test_maintainability` | Whether the suite is readable, focused and cheap to change, without copy-paste bloat or padding |

## Prompt

```text
<SHARED RULES>
YOUR TASK: deep evaluation of product "<PRODUCT>" (repos: <REPOS>) at <ROOT>/<PRODUCT>/, lens: mechanical
verification. Judge this product on absolute terms; do not compare it with any other.
Check:
1. Inventory per repo: test frameworks and kinds, coverage thresholds, lint, typecheck and format gates,
   pre-commit hooks, every CI definition (all CI systems, not only one host), what each job runs and whether
   it blocks a merge. Read real CI outcomes on the branch read with read-only API calls.
2. Start from <RUN>/runs/<PRODUCT>--*.json. Rerun a suite only to check a result that looks off, by the same
   command and within the shared rules' install line, and record any new run in the same file.
3. Honesty: read at least 15 tests across repos and test kinds, or every one if fewer. Classify each as real,
   call-only, padding or dead. Look for assertions that check nothing, mocks hiding the system under test,
   snapshot abuse and copy-paste. Count weak-test patterns with evidence. Volume is not value.
4. Name the critical flows with no meaningful test.
5. Treat cost to run as evidence: a suite that needs undocumented setup or does not finish is a finding.
Score each dimension 1 to 10 with a rationale grounded in evidence:
<DIMENSIONS: the table above>
Write the report to <RUN>/reports/engineering/<PRODUCT>--verify.md.
```

Closing json block:

```json
{"product": "<PRODUCT>", "mission": "...", "architecture_summary": "...",
 "scores": {"<each key in the Dimensions table>": {"score": 0, "rationale": "..."}},
 "findings": [{"kind": "strength | weakness | risk | naive | slop", "title": "...", "detail": "...",
               "evidence": ["path:line"], "severity": "high | medium | low", "tag": "read | ran | script | inferred"}],
 "single_best": "...", "single_worst": "...", "lacks": ["..."], "metric_corrections": ["..."],
 "test_runs": [{"repo": "...", "command": "...", "outcome": "passed | failed | timed out | not run",
                "passed": 0, "failed": 0, "skipped": 0, "seconds": 0, "notes": "..."}],
 "test_classes": {"real": 0, "call_only": 0, "padding": 0, "dead": 0}}
```
