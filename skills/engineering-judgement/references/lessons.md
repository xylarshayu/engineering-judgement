# Lessons from the original run

Failures seen in the run this skill was generalized from, how each was caught, the rule that prevents it and what enforces it. Read it before stage 1; the rules are already built into the prompts and `check_run.py`, but the failures come back whenever a stage is rushed.

## Bias and fairness

### 1. Drift toward the product the author knows best
- **Failure:** every draft page leaned toward the product the requester knew best: its weak spots left out, an excusing note given to it alone, its worst finding softened, a "yes" given on thin evidence. The same drift reappeared after each substantial rewrite.
- **Caught by:** a separate source checker given the page and the sources, not the author's reasoning. It caught it on every page it was run on, and again after rewrites.
- **Rule:** run a fresh checker before handoff and after any substantial rewrite. Verify its findings yourself against the sources before applying them.
- **Enforced by:** property 9 and check 8 (a `checks/<page>--check-<n>.md` per page, each with `## Dispositions`); `prompts/source-checker.md`.
- **Repeated.**

### 2. Over-correction is the opposite failure
- **Failure:** after drift was found, the fear was that fixes would swing against that product and discard accurate, favourable cells.
- **Caught by:** steering the second checker: judge every cell on its merits for every product, never cut a correct fact (add the matching fact for the other product instead), and tag each finding with the product it moves and in which direction. The tally of directions showed no lean.
- **Rule:** apply findings on merits in both directions; an accurate, sourced cell that flatters a product stays. Record rejections with reasons.
- **Enforced by:** property 9 (dispositions in both directions); `prompts/source-checker.md` (direction per finding and a tally per product). Judgment: no script checks that a fix pass did not over-correct.
- **Seen once.**

### 3. One rule per row, even when the rule is harsh
- **Failure:** one product was checked against a stricter rule than the rest (a full-run check and a changed-files-only format check); a "quiet host" excuse was attached to one product though others ran on the same machine.
- **Caught by:** the source checker; fixes made the rule the same for everyone, which moved scores both ways.
- **Rule:** one measurement rule per row. A row that cannot be applied equally is dropped with a reason, not softened for one product.
- **Enforced by:** property 5, `scoring/rows.json` `exclude` reasons and the dropped-rows table.
- **Repeated.**

### 4. A row that cannot differ stops being a row
- **Failure:** a logging row came out a tie across every product once all products were checked the same way; a branch-protection row existed but stopped no merge anywhere.
- **Caught by:** the checker and the fix pass recomputing the row for all products.
- **Rule:** drop rows where every product ties. Branch protection that requires nothing gates nothing: record what merging actually requires (required checks or reviews), not that a rule exists.
- **Enforced by:** property 5 (dropped rows with reasons); `prompts/facts-collector.md`.
- **Seen once.**

### 5. Org context is context, not an excuse
- **Failure:** a real organisational constraint (a plan tier, runner limits) was used to excuse one product's gap.
- **Caught by:** the source checker and the requester's own insistence on not biasing the result.
- **Rule:** a constraint that applies to every product is stated once, for everyone, or not used at all.
- **Enforced by:** judgment: none enforces it beyond properties 5 and 9.
- **Seen once.**

## Measurement

### 6. Gaps under about 1 point are ties; ranks below first are often ties
- **Failure:** pages named a clear second and third when the scores sat on the edge of the tie band, or when judges' own rankings disagreed.
- **Caught by:** the fact check of the health page; a claim "every source gives this order" held for one pass only.
- **Rule:** treat gaps under about 1 point as ties and say so. A rank-based total shows order, not size of gap, and the page must say that.
- **Enforced by:** `references/aggregation.md` tie rule; `scripts/scorecard.py`; property 8.
- **Repeated.**

### 7. Raw counts grow with product size; compare rates
- **Failure:** larger products won raw-count rows by default (more tests, more commits, more findings).
- **Caught by:** requester review of the facts page.
- **Rule:** label every row with its unit (count, per 1,000 lines, percent). Raw counts get a direction mark but no winner; rates decide.
- **Enforced by:** the facts-page row format in `pages.md` and check 4; `score.py --bold` bolds only rows the score uses.
- **Seen once.**

### 8. Tests-per-line is not test value
- **Failure:** a headline "test to app ratio" was called an overstatement, which was unfair: part of that code ran in CI, part was on-demand suites that were actively maintained, and only a small part did nothing.
- **Caught by:** the requester's challenge to the word, then reading the code.
- **Rule:** classify test code the same way for every product before praising or discounting volume: does it run, is it kept up, does it check anything (real, call-only, padding, dead). Report the ratio beside the breakdown.
- **Enforced by:** `prompts/eval-verification.md`; judgment: no script classifies tests.
- **Repeated.**

### 9. Sanity-check the first numbers
- **Failure:** the first size numbers looked wrong (test and markup line counts inflated by generated or fixture files).
- **Caught by:** noticing implausible totals before any judge saw them.
- **Rule:** read the metrics summary and write per-product caveats (docs counted as markup, giant fixtures, CI outside the code host) before anyone builds on it.
- **Enforced by:** stage 4 `metrics/caveats.md`, filled into the shared rules.
- **Seen once.**

### 10. Say what a coverage number covers
- **Failure:** coverage figures from different tools disagreed by more than a few points because they measured different things (line only versus line plus branch, unit tests only versus wider tiers, different include and exclude scopes, a different commit).
- **Caught by:** recording scope and tier next to every figure and comparing figures from two sources.
- **Rule:** use each repo's own coverage command and config, record what it includes and excludes, and never merge figures from different sources into one number. Where only percentages exist, give the median and range, not an invented weighting.
- **Enforced by:** `prompts/facts-collector.md`; `[ran]` tags with the command. Judgment: none checks scope notes.
- **Seen once.**

### 11. Collect test files by parsing structured output
- **Failure:** listing test files through a runner that prefixes its output (for example a list command) gave polluted file names.
- **Caught by:** a bad count in a script run.
- **Rule:** parse the runner's JSON output, not its text lines.
- **Enforced by:** `prompts/facts-collector.md`; judgment for any counter you write.
- **Seen once.**

## Running suites

### 12. Slow or unrunnable suites are findings, after ruling out your machine
- **Failure:** a full suite "failed" on a loaded host and passed on a quiet one; elsewhere a suite hung on the evaluator's host and was almost recorded as a project fault.
- **Caught by:** re-running on a quiet machine; checking the project's own CI history (for example a unit job cancelled at its time limit on every recent run).
- **Rule:** before recording a failure, re-run alone with one suite at a time, then compare with the project's own CI. Classify each gap as the project's, the evaluator's environment, or unknown, with the command and error. Record the effort it took to get a run (extra installs, services, config not in the repo, wall time). Never present host load as a project fact, and never drop a real failure because it is awkward.
- **Enforced by:** property 4, `runs/*.json`, the facts page tests chapter.
- **Repeated.**

### 13. Do not chase an unbounded run
- **Failure:** a coverage run on one suite ran for well over an hour while the rest of the work waited.
- **Caught by:** the requester noticing the elapsed time.
- **Rule:** hard-timeout every run, record "did not finish" with the reason, and move on. Run one suite at a time.
- **Enforced by:** property 2 (hard timeout, one-shot, `CI=true`).
- **Seen once.**

### 14. Keep targets untouched
- **Failure risk seen throughout:** installs and test runs can leave files and containers behind.
- **Caught by:** comparing `git status --porcelain` and the container list before and after every run.
- **Rule:** snapshot before, restore after, remove only what you started, kill by process id.
- **Enforced by:** property 2, `git_status_after` in `runs/*.json`.
- **Repeated.**

## Judging

### 15. Blind means every leak, not just the obvious ones
- **Failure:** short nicknames for repos survived the first masking pass in the judges' evidence; a customer branch name and an organisation name appeared in a shareable kit.
- **Caught by:** a manual masking check before judges ran, and the fact check of the kit.
- **Rule:** run the anonymizer, add every leaking fragment to the extra-terms file and run it again until it exits 0. Check shareable files for customer and branch names.
- **Enforced by:** property 7, `scripts/anonymize.py`, check 10 and check 6 with `--terms`.
- **Repeated.**

### 16. Do not overstate independence between passes
- **Failure:** pages said two evaluation passes were separate when the later checkers or judge saw the earlier pass's corrected scores.
- **Caught by:** the second source checker.
- **Rule:** state exactly what each stage read. A judge that saw checker scores gives a second reading of the same evidence, not an independent one.
- **Enforced by:** property 6 and the methodology page's stage table.
- **Seen once.**

### 17. Fix aggregation before any score; disclose anything chosen later
- **Failure:** a rounding direction was chosen after seeing results. No rank moved, but it could have.
- **Caught by:** the requester asking whether the method read as blind.
- **Rule:** fix rules first; state any later choice plainly on the methodology page. Findings made after scoring are noted with their direction and do not change scores, for every product alike.
- **Enforced by:** property 8, check 2.
- **Seen once.**

## Pages

### 18. The methodology page states no result
- **Failure:** the first methodology page carried scores, ranks and per-product correction counts, so it could not be handed to readers before the results.
- **Caught by:** the requester asking for a results-blind page.
- **Rule:** describe stages, rules and tools only; no score, rank or hint of outcome.
- **Enforced by:** `templates/methodology.plan.md`; judgment: check 8 reads it, no script tests for it.
- **Seen once.**

### 19. Presentation can be biased too
- **Failure:** one product was the only filled marker in a chart; products were not in a neutral order; rows lacked units; a label ("overstatement") implied a judgement.
- **Caught by:** requester review of the rendered page.
- **Rule:** plain identical markers, alphabetical order, units on every row, neutral words.
- **Enforced by:** `pages.md`; judgment: none enforces it.
- **Repeated.**

### 20. Render final pages without change highlights, with no local paths
- **Failure:** shareable pages embedded earlier versions or change highlights, and local paths and a customer branch name appeared in a page.
- **Caught by:** the fact check and the requester.
- **Rule:** render with `--fresh`; fix the renderer's source path; keep the final version as the only version.
- **Enforced by:** property 11, checks 6 and 7.
- **Repeated.**
