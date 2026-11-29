---
name: engineering-judgement
description: Evaluate, compare or audit the engineering of one or more software products or codebases from their code, CI and real test runs, and produce three evidence-backed pages (Methodology, Engineering Facts, Engineering Health) with sourced facts and independently checked 1 to 10 scores. Use when the user asks for an engineering audit, maturity assessment or due-diligence read of a codebase's engineering quality (for example before an acquisition), wants to know how healthy or mature a codebase's engineering is, wants several products or repos compared on engineering quality, or wants only the sourced engineering facts (the Engineering Facts page). Not for reviewing one PR or diff, finding bugs in a file, or a guided tour of how a codebase works.
license: MIT
metadata:
  source: https://github.com/xylarshayu/engineering-judgement
---

# Engineering judgement

Evaluate the engineering of one or more products and write three pages with the `present` skill: **Methodology** (how it was done, no results), **Engineering Facts** (sourced, tagged facts and a mechanical score) and **Engineering Health** (judged scores, checked by separate sessions). The value is trust: every fact sourced, every score challenged, every rule fixed in advance. The properties are mandatory; how you run the stages is up to you and your tool.

`<SKILL>` below is this skill's folder. `<RUN>` is the run folder, outside the target repos. `<ROOT>` holds the code as `<ROOT>/<product>/<repo>`.

## Before you start

1. **Check for `present`.** Look for `present/renderer/render.mjs` in this order: `<SKILL>/../present/`, `~/.claude/skills/present/`, `~/.agents/skills/present/`, the project's `.claude/skills/present/`. If none has it, tell the user to run `npx skills add xylarshayu/local-visual-plan --skill present` and wait. Its folder is `<PRESENT>`.
2. **Read `references/lessons.md`.** The failures of the original run come back whenever a stage is rushed.
3. **Warn about untrusted code.** Installing dependencies and running tests, lint or typecheck executes the target repos' own code. Recommend a container or VM for any repo the user does not trust. **Ask before installing dependencies**, and fill the answer into the shared rules' install line.
4. **Scope with the user.** Which products, which repos per product, where they are. Clone each repo to `<ROOT>/<product>/<repo>` at its most active integration branch, by one branch rule for every product.
5. **Keep the requester out.** Never tell any stage who asked, or which product, if any, the requester works on.

## Modes

- **Comparative (3 or more products):** facts are scored by rank, and judges read letter-anonymized reports.
- **Solo (1 or 2 products):** facts are scored against the bars in `references/thresholds.md`, no anonymizing, and judges score against the calibration (5 typical, 8 strong professional team, 10 exemplary) without ranking.

## Required properties

Every run meets all eleven, each shown by an artifact: [`references/properties.md`](references/properties.md). In short: people-blind; read-only on targets; every fact sourced and tagged; cost to run is a finding; one rule for every product; producer and checker differ; blind judging (comparative); aggregation fixed before any score; a source checker on every page; no requester stake; clean final render.

## Stages

Follow [`references/stages.md`](references/stages.md): scope, fix the rules, measure, caveats, facts, engineering and design evaluation, verify, anonymize (comparative), judge, synthesize, critique, methodology page, source checks, render. It lists what each stage reads, writes and runs. Map the stages onto your tool with [`references/orchestration.md`](references/orchestration.md). Non-negotiables:

- Every model stage gets one filled prompt from `references/prompts/`, saved as `<RUN>/prompts/<stem>--<product or pass or n>.md` before it is sent (for example `verifier--<product>.md`, `facts-collector--part-2.md`, `judge-engineering--1.md`, `source-checker--facts-1.md`).
- Producer stages may share one session. Verifiers, judges, the integrity critic and source checkers must each be a fresh session. The design evaluator never shares a session with the engineering evaluators, because design never reads engineering.
- Checkers (verifiers, judges, integrity critic, source checkers) use a different model family from producers where your tool offers one.
- `scorecard.py init-rules <RUN>` runs before any score or judge file exists.
- Pages follow [`references/pages.md`](references/pages.md) and the plans in `references/templates/`; aggregation follows [`references/aggregation.md`](references/aggregation.md).

## Claude Code

`workflows/claude-code.js` is one worked mapping of the stages onto a Claude Code workflow. It is an example, not a requirement; mappings for other tools (Codex and others) are welcome as contributions. To use it, clone the repos, ask the install question, read every file in `references/prompts/`, then run the Workflow tool with `scriptPath: <SKILL>/workflows/claude-code.js` and these args:

```json
{"run": "<RUN>", "root": "<ROOT>", "skill": "<SKILL>", "present": "<PRESENT>",
 "products": [{"name": "ledgerly", "repos": ["api", "web"]}],
 "mode": "comparative | solo", "install": true,
 "prompts": {"<file stem, for example facts-collector>": "<that file's text>"},
 "models": {"producer": "<model>", "checker": "<a different model>"},
 "terms": "<optional private terms file>", "timeout_seconds": 900, "gh_repo_prefix": "<optional owner>"}
```

It returns `check_run.py`'s exit code and output. If a stage fails it stops and names it; rerun that stage alone.

## Scripts

Python 3 standard library only, read-only on targets. Run from anywhere:

| Script | Command |
|---|---|
| Manifest | `python3 <SKILL>/scripts/manifest.py <ROOT> --out <RUN>/MANIFEST.tsv` |
| Fix the rules | `python3 <SKILL>/scripts/scorecard.py init-rules <RUN>` |
| Counts | `python3 <SKILL>/scripts/metrics.py <ROOT> --manifest <RUN>/MANIFEST.tsv --out <RUN>/metrics [--gh-repo-prefix <owner>]` |
| Type safety | `python3 <SKILL>/scripts/typesafety.py --manifest <RUN>/MANIFEST.tsv --root <ROOT> --out <RUN>/metrics/typesafety.json` |
| Anonymize | `python3 <SKILL>/scripts/anonymize.py --manifest <RUN>/MANIFEST.tsv --in <RUN>/reports --out <RUN>/judging/bundle --map <RUN>/private/alias-map.json --seed <random string> --mask <ROOT> [--extra-terms <file>]` |
| Facts score | `python3 <SKILL>/scripts/score.py <RUN>/scoring/rows.json --out <RUN>/scoring/score.json --md <RUN>/scoring/score.md --bold <RUN>/pages/facts/plan.md` |
| Scorecard | `python3 <SKILL>/scripts/scorecard.py <RUN>/scoring/matrices.json --out <RUN>/scoring/scorecard.json --md <RUN>/scoring/scorecard.md` |
| Validate | `python3 <SKILL>/scripts/check_run.py <RUN> [--terms <file>]` |

## Languages

TypeScript and JavaScript are measured on every facts row. Other stacks are measured on the language-independent rows (size, tests run, failures, coverage, CI gating, security, containers); their type-safety and code-habit rows become `[n/a: no TS/JS code]` and drop from the score for every product. You may write your own counter for another language, provided it states its method, tags its output `[script]`, applies one rule to every product, and is saved in `<RUN>/scripts/` so the count can be reproduced. Contributions of such counters are welcome (see [CONTRIBUTING.md](https://github.com/xylarshayu/engineering-judgement/blob/main/CONTRIBUTING.md)).

## Done

A run is done only when every page has a source check with dispositions, the pages are rendered with `--fresh`, and `python3 <SKILL>/scripts/check_run.py <RUN> [--terms <file>]` exits 0. Then hand over the three `index.html` files, Methodology first. If the user asked for facts only, still run the full method (the facts page cites the same run) and hand over the Facts page on its own. That page holds the sourced, tagged fact rows and the mechanical facts score (`score.py`'s chapter and Overall rows), so tell the user it carries that score. The judged scores stay on the Health page, which with Methodology stays available.
