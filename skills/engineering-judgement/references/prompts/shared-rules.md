# Shared rules

Paste this block, filled in, at the top of every prompt that reads code: facts collector, evaluators, verifiers, synthesis and integrity critic. Judges and source checkers get their own rules in their files.

- **Fill in:** `<N>` (number of products), `<ROOT>`, `<RUN>`, `<METRIC CAVEATS>` (from `<RUN>/metrics/caveats.md`), `<INSTALL: approved | not approved>` (the user's answer to the install question).
- **Never add:** who asked for the evaluation, or which product, if any, the requester works on (property 10).

```text
CONTEXT
Products in this run: <N>. Each is cloned under <ROOT>/<product>/<repo>, each repo at the branch and commit
in <RUN>/MANIFEST.tsv. Every product was read by the same branch rule.
Deterministic counts: <RUN>/metrics/metrics.json, <RUN>/metrics/metrics-summary.md, <RUN>/metrics/typesafety.json.
Recorded command runs: <RUN>/runs/*.json.
Installing dependencies: <INSTALL: approved | not approved>. If not approved, install nothing and run only
what needs no install.
Metric caveats to account for, not repeat blindly: <METRIC CAVEATS>

HARD RULES
- Judge code and engineering systems only. Be blind to people: do not mention, count or reason about
  contributors, authors, reviewers, team size, who wrote what, or whether AI tools were used. Assume equal
  teams. File-level churn (git log --format= --name-only) is allowed; author data is not. The evaluating
  tool's own name and source link are not a person reference.
- Read-only on targets: no edits to tracked files, no commits, pushes, pull requests or writes to the code
  host. Read-only API calls are fine. Where your task allows running commands: run them one-shot with CI=true
  and a hard timeout (for example `timeout 900`), never a watch mode. Do not fix anything to make it pass.
- Every claim carries evidence and a tag: [read] with a repo-relative path and line numbers, [ran] with the
  command and its result, [script] with the metrics file and key, or [inferred] with what it rests on.
  Positive claims need evidence as much as negative ones.
- Judge sophistication relative to mission: infer what the product must do from its READMEs, routes and
  domain models. Over-engineering counts against a product as much as naivety.
- Sincerity: no padding, no hand-waving, no softening, no inflating. Name the single best and the single
  worst thing you found.
- Calibration for every 1 to 10 score: 5 = typical mid-size product codebase, 8 = strong professional team,
  10 = exemplary industry standard.
- Plain English, no em-dashes.
- Write the full report as markdown to the path given. End it with the one fenced json block your task asks
  for, if any, and nothing after it.
```
