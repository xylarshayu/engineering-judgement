# Project-C: design evaluation

Read-only; nothing was installed or run.

## Mission and hardest problems

| Problem | Path traced | Rating |
|---|---|---|
| Concurrent offline edits that converge | sequence CRDT with id ordering and tombstones (app/src/sync/crdt/rga.ts:1-620, merge.ts:1-240) | exemplary |
| Keeping deleted text from growing forever | tombstones compacted once every device has acknowledged a version (app/src/sync/crdt/compact.ts:1-130) | sophisticated |
| Reliable delivery on flaky networks | outbox with ids, acknowledgement and backoff (app/src/sync/outbox.ts:10-96) | competent |

## Structure

app: `crdt`, `store`, `sync`, `ui`, with imports in one direction, enforced by a lint rule (app/.eslintrc.cjs:22) [read]. Project-C repo 2: `ws`, `http`, `store` [read].

## API boundaries

- The websocket protocol is defined once in protobuf [read].
- The HTTP export route is outside the protocol and has no caller check (Project-C repo 2/internal/http/export.go:22) [read].
- typesafety.json confirmed: escapes are rare; the `!` assertions cluster in the engine's array access [script, read].

## Subsystems

| Subsystem | Class | Evidence |
|---|---|---|
| CRDT engine | right_sized | the mission needs it; 4 files, property-tested |
| Outbox | right_sized | outbox.ts:10-96 |
| Document metadata store | under_engineered | one schema, filtered in code (meta.go:40) |

## Tech debt

| Item | Interest | Fix size |
|---|---|---|
| Metadata filtered only in code | one missed filter exposes another user's titles | M |
| Export route outside the protocol | a second, unchecked way in | S |

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| solution_design | 8 | The hardest problem, concurrent offline edits, is solved by design rather than by conflict dialogs |
| api_contract_discipline | 6 | One proto file for the protocol; the export route sits outside it with no auth |
| type_safety | 7 | 97.6 percent TypeScript, Go on the server, generated protocol types [script] |
| structure_and_boundaries | 7 | Engine, storage, sync and UI are separate modules with one-way imports |
| implementation_quality | 7 | Careful edge handling in the engine; thinner error handling in the server |
| engineering_proportionality | 7 | The CRDT is earned by the mission; the rest is lean |
| tech_debt | 7 | Little, but the server lacks the basics of a service (CI, metrics) |
| problem_solving_novelty | 9 | Tombstone compaction keyed to acknowledged versions is an original fit to the problem |

Single best design decision: a sequence CRDT fitted to plain-text notes, with convergence proven by property tests.
Single worst design decision: shared metadata filtered only in code.

```json
{"product": "Project-C",
 "mission": "An offline-first notes app that syncs between devices",
 "hardest_problems": [{"problem": "Concurrent offline edits that converge", "rating": "exemplary", "evidence": ["sequence CRDT with id ordering and tombstones (app/src/sync/crdt/rga.ts:1-620, merge.ts:1-240)"]}, {"problem": "Keeping deleted text from growing forever", "rating": "sophisticated", "evidence": ["tombstones compacted once every device has acknowledged a version (app/src/sync/crdt/compact.ts:1-130)"]}, {"problem": "Reliable delivery on flaky networks", "rating": "competent", "evidence": ["outbox with ids, acknowledgement and backoff (app/src/sync/outbox.ts:10-96)"]}],
 "subsystems": [{"name": "CRDT engine", "class": "right_sized", "evidence": ["the mission needs it; 4 files, property-tested"]}, {"name": "Outbox", "class": "right_sized", "evidence": ["outbox.ts:10-96"]}, {"name": "Document metadata store", "class": "under_engineered", "evidence": ["one schema, filtered in code (meta.go:40)"]}],
 "debt": [{"item": "Metadata filtered only in code", "interest": "one missed filter exposes another user's titles", "fix_size": "M"}, {"item": "Export route outside the protocol", "interest": "a second, unchecked way in", "fix_size": "S"}],
 "scores": {"solution_design": {"score": 8, "rationale": "The hardest problem, concurrent offline edits, is solved by design rather than by conflict dialogs"}, "api_contract_discipline": {"score": 6, "rationale": "One proto file for the protocol; the export route sits outside it with no auth"}, "type_safety": {"score": 7, "rationale": "97.6 percent TypeScript, Go on the server, generated protocol types [script]"}, "structure_and_boundaries": {"score": 7, "rationale": "Engine, storage, sync and UI are separate modules with one-way imports"}, "implementation_quality": {"score": 7, "rationale": "Careful edge handling in the engine; thinner error handling in the server"}, "engineering_proportionality": {"score": 7, "rationale": "The CRDT is earned by the mission; the rest is lean"}, "tech_debt": {"score": 7, "rationale": "Little, but the server lacks the basics of a service (CI, metrics)"}, "problem_solving_novelty": {"score": 9, "rationale": "Tombstone compaction keyed to acknowledged versions is an original fit to the problem"}},
 "single_best": "A sequence CRDT fitted to plain-text notes, with convergence proven by property tests (app/src/sync/crdt/)",
 "single_worst": "Shared document metadata in one Postgres schema, filtered only in code (Project-C repo 2/internal/store/meta.go:40)"}
```
