# Facts collector

Two parts, both producer stages (they may share a session with other producers). Part 1 runs once per product. Part 2 runs once, after every Part 1.

- **Inputs:** shared rules, `<RUN>/MANIFEST.tsv`, `<RUN>/metrics/*`, the code under `<ROOT>/<PRODUCT>/`, `references/thresholds.md`, `references/templates/facts.plan.md`.
- **Outputs:** Part 1: `<RUN>/runs/<PRODUCT>--<repo>.json` per repo and `<RUN>/facts/<PRODUCT>.md`. Part 2: `<RUN>/scoring/rows.json`, `<RUN>/pages/facts/plan.md`, `<RUN>/scoring/score.json`, `<RUN>/scoring/score.md`.
- **Tags:** every cell is tagged, by its row label's tag or, where its source differs, by its own: `[script]`, `[ran]`, `[read]`, `[inferred]`, or `[n/a: <reason>]` for a gap. "not checked" is never written.
- **Must not see:** evaluator, verifier or judge reports, any judged score, or who asked for the evaluation.
- **Filling:** append the "Row rules" section verbatim to both parts' prompts, and in solo mode the "Solo mode" section to Part 2.

## Part 1 prompt (per product)

```text
<SHARED RULES>
YOUR TASK: collect the facts rows for product "<PRODUCT>" (repos: <REPOS>) at <ROOT>/<PRODUCT>/.
If installing dependencies is not approved (shared rules), record what needs an install as
[n/a: dependencies not installed for this run].

For each repo:
1. Find the repo's own test, lint, typecheck, format and coverage commands: the ones its CI runs, else its
   package scripts or Makefile. Use the same choice for every repo. Do not invent a stricter command.
2. Run each one-shot: CI=true timeout <SECONDS> <command>. Prefer the runner's JSON output; some runners
   prefix plain output, so do not parse it by eye when JSON exists.
3. Cost to run is a finding. Record setup steps, install time, run time, and anything undocumented the run
   needed (a database, a service, an env var, a manual step). A suite that cannot run or times out is
   recorded with its reason: "not run: needs a database the repo does not provision".
4. Before recording a time-out or an environment failure, rule out the evaluator's machine: check load,
   free memory and disk, and missing host tools. Fix what is yours, rerun once, and record both attempts.
5. Close with `git -C <repo> status --porcelain`. It must print nothing; record the output.
6. Write <RUN>/runs/<PRODUCT>--<repo>.json (format below).

Then answer every row in "Row rules" for this product, by that row's rule and no other. Write
<RUN>/facts/<PRODUCT>.md: one table, | Row | Value | Tag | Source |, where Source is a metrics key,
a command, or a repo-relative path with lines. A row you cannot answer gets [n/a: <reason>].
No adjectives and no judgement: facts only.
```

`runs/<PRODUCT>--<repo>.json` (free-form beyond these keys):

```json
{"generated_at": "<ISO-8601 UTC>", "product": "<PRODUCT>", "repo": "<repo>",
 "setup": [{"command": "<install command>", "seconds": 0, "notes": "<anything undocumented>"}],
 "runs": [{"kind": "test | lint | typecheck | format | coverage", "command": "<exact command>",
           "exit_code": 0, "seconds": 0, "timed_out": false, "passed": 0, "failed": 0,
           "skipped": 0, "summary": "<counts or the reason it did not run>"}],
 "git_status_after": ""}
```

## Part 2 prompt (once)

```text
<SHARED RULES>
YOUR TASK: assemble the facts page from <RUN>/facts/*.md, <RUN>/runs/*.json and <RUN>/metrics/*.
1. One rule for every product: for each row, confirm every product's value was found by the row's rule.
   If one was not, collect it again by the rule. If the rule cannot apply equally, keep the row on the page
   and give it "exclude": "<reason>" in rows.json.
2. Write <RUN>/scoring/rows.json with every up or down row (neutral rows stay on the page only):
   {"generated_at": "<now, ISO-8601 UTC>", "products": [names, alphabetical],
    "rows": [{"chapter": "...", "label": "...", "dir": "up" | "down", "values": {product: number | null},
              "grade": "<how a text cell became a number, if it did>", "exclude": "<reason, optional>"}]}
   - Shares are percent 0 to 100. The facts row for TypeScript share uses metrics.json `app_languages` (see the
     row rules); typesafety.json's ts_share is that script's per-repo fraction; do not use it for this row.
   - Text cells become numbers by the grade scale in references/thresholds.md.
   - null means [n/a]. score.py then drops the row for every product.
   - The label equals the page's row label without its tag.
3. Write <RUN>/pages/facts/plan.md from references/templates/facts.plan.md. Header cells are the exact
   product names, in rows.json order. Each row is
   | <span title="higher is better">↑</span> Label [tag] | value | value |
   with ↓ "lower is better" and ◦ "neutral, context only".
4. Run: python3 <SKILL>/scripts/score.py <RUN>/scoring/rows.json --out <RUN>/scoring/score.json
   --md <RUN>/scoring/score.md --bold <RUN>/pages/facts/plan.md
   Do not bold by hand. Paste score.md's tables into the score chapter.
```

## Row rules

Per-repo rates combine into one product value weighted by the repo's denominator lines: JS and TS app lines (the JS and TS entries of `app_languages`, the denominator `metrics.py` uses) for the `signals_per_1000` rows, `ts_lines` for type safety. Grades follow the scales in `thresholds.md`. Metrics keys are under `repos.<product>.<repo>` unless they start with `totals`.

- A count of things (Dockerfiles, workflows) is 0 when the thing is absent. A rate or quality row about a thing that does not exist is `[n/a: no <thing>]`.
- A repo whose `notes` in `metrics.json` include `loc: no counted code` adds nothing to a size or rate row; a product with no counted code in any repo is `[n/a: no counted code]` on those rows.
- Every rate cell shows its count and denominator, for example `2.14 (212 / 99,280)`.
- For a product with no TS or JS code, the four `signals_per_1000` rows and every type-safety row are `[n/a: no TS/JS code]`. The other rows apply to any language; a null metric keeps the reason `metrics.json` gives.

| Chapter | Row | Dir | Tag | Rule |
|---|---|---|---|---|
| Code size and habits | App code (lines) | ◦ | [script] | `totals.<product>.loc.app` |
| Code size and habits | Test lines per app line | ↑ | [script] | `totals...loc.test` / `totals...loc.app` |
| Code size and habits | Assertions per test case | ◦ | [script] | `totals...tests.assertions` / `totals...tests.test_cases` |
| Code size and habits | `console.log`, `.debug`, `.info` per 1,000 app lines | ↓ | [script] | `signals_per_1000.console_log` |
| Code size and habits | Commented-out code lines per 1,000 app lines | ↓ | [script] | `signals_per_1000.commented_code` |
| Code size and habits | App files of 500 lines or more, per 100 app files | ↓ | [script] | `files_over_500` / `files_app` x 100, summed first |
| Code size and habits | `eslint-disable` per 1,000 app lines | ↓ | [script] | `signals_per_1000.lint_disable` |
| Code size and habits | Empty `catch {}` per 1,000 app lines | ↓ | [script] | `signals_per_1000.empty_catch` |
| Type safety | TypeScript share of JS and TS lines | ↑ | [script] | From metrics.json `app_languages`, summed over the product's repos: (`.ts` + `.tsx`) over (`.ts` + `.tsx` + `.js` + `.jsx` + `.mjs` + `.cjs`), x 100 |
| Type safety | `as any` per 1,000 TypeScript lines | ↓ | [script] | `per_1000.as_any` in typesafety.json |
| Type safety | `: any`, `<any>`, `any[]` per 1,000 TypeScript lines | ↓ | [script] | `per_1000.any_annotation` |
| Type safety | `as unknown as` per 1,000 TypeScript lines | ↓ | [script] | `per_1000.as_unknown_as` |
| Type safety | `as never` per 1,000 TypeScript lines | ↓ | [script] | `per_1000.as_never` |
| Type safety | Non-null assertion `!` per 1,000 TypeScript lines | ↓ | [script] | `per_1000.non_null` |
| Type safety | `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines | ↓ | [script] | `per_1000.ts_ignore` |
| Type safety | Runtime validation libraries | ◦ | [script] | `validation_libraries`, listed |
| Type safety | Typed contract shared by frontend and backend | ↑ | [read] | Grade, from imports of shared types or a generated client |
| Tests run | Repos with no test code, percent of repos | ↓ | [script] | Repos with `tests.test_files` = 0, over all repos, x 100 |
| Tests run | Unit runs that did not finish, percent of unit runs | ↓ | [ran] | Repos whose latest full unit run timed out, crashed or could not start, over repos with a unit suite, x 100 |
| Tests run | Repos with a failing test, percent of repos with a reported run | ↓ | [ran] | Repos with `failed` above 0 in their latest full run, over repos whose run reported results, x 100 |
| Tests run | Tests passed, failed, skipped | ◦ | [ran] | Summed from `runs/*.json` |
| Tests run | Typecheck | ↑ | [ran] | Grade of the product's worst repo |
| Tests run | Lint errors per 1,000 app and test lines | ↓ | [ran] | Errors from each repo's own lint command, summed, over `totals...loc.app` + `totals...loc.test`, x 1,000 |
| Tests run | Files failing the format check, per 100 app and test files | ↓ | [ran] | Files each repo's own format gate reports, summed, over `files_app` + `tests.test_files` summed, x 100 |
| Tests run | Test files the runner does not collect, per 100 test files | ↓ | [ran] | Test files on disk missing from the runner's own JSON listing, over `totals...tests.test_files`, x 100 |
| Tests run | Literal or missing assertions per 100 test cases read | ↓ | [read] | Test cases with no assertion or only a literal one, over the test cases in the files read, x 100 |
| Tests run | Line coverage, weighted by lines | ↑ | [ran] | Each repo's own coverage command, weighted by lines measured; unmeasured repos listed |
| Tests run | Time and setup to run the suites | ◦ | [ran] | From `runs/*.json`: setup steps, minutes, undocumented needs |
| CI and gating | Repos with a CI workflow on the branch read | ↑ | [script] | Repos with `ci.github_workflows` or `ci.other_ci_files` above 0, as a percent |
| CI and gating | Required checks and reviews before merge | ↑ | [read] | Grade, from branch protection or rulesets read with read-only `gh api` |
| CI and gating | Recent CI runs on the branch read | ◦ | [script] | `ci.runs` when `metrics.py` ran with `--gh-repo-prefix`, counting only runs whose `headBranch` is the branch read |
| Security and platform | Every security and platform row in `thresholds.md` | as listed there | [read] | Grade or count by the reason column there, each with a path and lines |

## Solo mode

Part 1 is unchanged. In Part 2, give every up or down row in `rows.json` the bar from `references/thresholds.md` as `"threshold": {"meets": n, "partial": n}`. A changed bar adds `"reason"` inside `threshold`, and the page says so. Add a Bar column after the row label on the page, showing meets and partial. `score.py` then scores each product against the bars, bolds the cells that meet them, and drops a row with no bar as "no threshold".
