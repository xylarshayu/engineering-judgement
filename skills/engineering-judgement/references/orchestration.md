# Orchestration

How to run the stages in `stages.md` with whatever your agent tool offers. The skill fixes the properties (`properties.md`) and the artifacts; it does not fix the mechanism. Use your tool's own workflow features.

## What a stage is

A stage receives one filled prompt (shared rules plus the stage prompt, placeholders replaced), saved as `<RUN>/prompts/<stem>--<product or pass or n>.md`, and writes its output to the run folder. Pass inputs as file paths in the run folder, not as pasted conversation history.

## Three ways to map stages

| Your tool offers | Map stages like this |
|---|---|
| Parallel subagents | One subagent per stage instance. Run the per-product stages (facts Part 1, both engineering evaluators, the design evaluator, both verifiers) in parallel across products; wait for each stage's outputs before starting a stage that reads them. Run the two engineering judges and the design judge in parallel. |
| A workflow engine | One workflow step per stage instance, with the dependencies in `stages.md` as edges. Pass prompts in as arguments if the engine cannot read files. Have each step write to the run folder rather than return large results. |
| Neither (one agent, one session at a time) | Run the stages in order. The producer stages can run in your own session; run each checker in a new session (a new chat, or a new CLI invocation with no resume). Never continue a producer's session to do checking. This is slower but meets every property. |

`workflows/claude-code.js` is one worked mapping for Claude Code. It is an example, not a requirement. Mappings for other tools are welcome as contributions.

## What must stay separate

- **Producer and checker.** Producer stages may share one session. Verifiers, judges, the integrity critic and source checkers must each be a fresh session, never a continuation of the session that wrote what they check, and never shown its reasoning. They get the written output and the sources.
- **Design and engineering sessions.** The design evaluator never shares a session with the engineering evaluators, because design never reads engineering.
- **Comparative judges see only the bundle.** In comparative mode, copy `<RUN>/judging/bundle/<pass>/` to a fresh temp folder outside `<RUN>` and give the judge only that folder (stage 10 in `stages.md`); copy its output back to `<RUN>/judging/scores/`. A subagent cannot be confined to a folder, so the judge prompt must contain no run or code path, and the filled judge prompt is saved to `<RUN>/prompts/` only after the judge returns. No code, no named reports, no metrics files, no `<RUN>/private/`, no other judge's output. In solo mode there is no bundle: judges read the named reports in `<RUN>/reports/<pass>/`, and still see no code, metrics files or other judge's output.
- **The two passes.** Design evaluators do not read `<RUN>/reports/engineering/`. Design verifiers do, to surface contradictions.
- **The requester.** No stage is told who asked or which product, if any, the requester works on. Check each filled prompt before sending it.
- **The alias map (comparative mode).** `<RUN>/private/alias-map.json` goes only to the synthesis and the integrity critic. Solo runs have none.

## Choosing models

- Use one model family for producers (facts collector, evaluators, synthesis, page authors) and a different family for checkers (verifiers, judges, integrity critic, source checkers) where your tool offers more than one. A checker with different habits catches more.
- Where only one model family is available, fresh sessions that never see the producer's reasoning are the minimum. The methodology page says so, and gives each checker's model as "same model family, fresh session".
- Use high reasoning effort for every model stage. The scripts need no model.
- Record the exact model of each stage on the methodology page.

## Order and gates

- `scorecard.py init-rules <RUN>` runs before any report, judge or score file exists; it refuses otherwise.
- A stage starts only when the files it reads exist. If a stage fails, rerun that stage alone; do not let a later stage fill the gap.
- Before sharing, every page has a source check with dispositions, and `check_run.py <RUN> [--terms <file>]` exits 0.
