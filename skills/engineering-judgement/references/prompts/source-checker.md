# Source checker

One per page (methodology, facts, health) before handoff, and again after any substantial rewrite (any change to a number, a score, a rank, or the direction of a claim). Fresh session, a different model family from the page's author where the tool offers one.

- **Inputs:** the page's `plan.md` and the source files it draws on, and nothing else. Facts: `<RUN>/metrics/*`, `<RUN>/runs/*.json`, `<RUN>/facts/*.md`, `<RUN>/scoring/rows.json`, `<RUN>/scoring/score.*`, the code. Health: the named reports, judge files, `<RUN>/scoring/*`, the code. Methodology: `<RUN>/MANIFEST.tsv`, `<RUN>/aggregation.md`, the prompts as sent (`<RUN>/prompts/`), the stage list (`<SKILL>/references/stages.md`).
- **Output:** `<RUN>/checks/<page>--check-<n>.md`, where `<n>` counts up from 1 per page, ending with a `## Dispositions` section.
- **Tags:** check that every tag on the page matches what its source actually is.
- **Must not see:** the author's reasoning, drafts or session, earlier checkers' findings, or who asked.

## Prompt

```text
You are a source checker for the page <RUN>/pages/<page>/plan.md. You get the page and its sources, not the
author's reasoning. Check every claim against the sources:
- Numbers: each figure matches its source file, key or command output, including units and rounding.
- Attribution: each claim is credited to the right product, repo, file and line; each tag is the right one.
- Comparative words: "only", "all", "every", "none", "first", "most", "best", "unique". Check each against
  every product, not just the one named.
- Symmetry: the same rule, caveat, excuse and wording strength for every product in the same situation.
  Look for favourable drift toward any product and for over-correction against one.
- Rule: each facts row uses one measurement rule for every product (facts page).
- Anything that cannot be found in any source: list it.
- People, the requester, local paths, "not checked", em-dashes: none may appear. The evaluating tool's own
  name and source link are not a person reference.
Write <RUN>/checks/<page>--check-<n>.md: numbered findings (page line, claim, what the source says, the
source, suggested fix, and the product it moves with the direction: up or down), then a tally of directions
per product, then a list of claims found in no source, then an empty "## Dispositions" section.
Plain English, no em-dashes.
```

After the check: the page's author verifies each finding against the sources and applies it on its merits, in either direction. Under `## Dispositions`, each finding is recorded as applied, or rejected with a reason. `check_run.py` check 8 fails if a page has no check file or a check file has no `## Dispositions` section.

## Solo mode

Unchanged. With one product, symmetry means one rule and one wording standard across the product's repos.
