# Project-A: design evaluation

Read-only; nothing was installed or run.

## Mission and hardest problems

| Problem | Path traced | Rating |
|---|---|---|
| Six carrier formats, one timeline | adapters map each format to one event type (Project-A repo 3/src/carriers/*.ts) | sophisticated |
| Repeated and out-of-order carrier events | dedup by carrier event id (Project-A repo 3/src/dedup.ts:18); timeline sorted by event time | competent |
| ETA from partial scans | rule table per carrier (Project-A repo 4/src/tracking/eta.ts:1-160); local-time date math | naive |

## Structure

Four repos: Project-A repo 3 (adapters, consumer, projections), Project-A repo 4 (NestJS modules), Project-A repo 1 (React), Project-A repo 2 (charts, Terraform, alerts) [read]. Projection handlers extend framework base classes with snapshot and upcaster hooks they never use [read].

## API boundaries

- class-validator DTOs on every Project-A repo 4 route [read].
- The dashboard copies the API's response types (Project-A repo 1/src/types/tracking.ts) [read].
- The webhook parses any JSON body before checking anything (Project-A repo 3/src/http/webhook.ts:12) [read].
- typesafety.json confirmed: non-null assertions are low; `any` clusters in the dashboard, where `strict` is off (Project-A repo 1/tsconfig.json:6) [script, read].

## Subsystems

| Subsystem | Class | Evidence |
|---|---|---|
| Carrier adapters | right_sized | one file per carrier, shared client |
| Projection framework | over_engineered | 2,900 lines, one projection |
| Alerting and runbooks | right_sized | Project-A repo 2/alerts/ |
| ETA rules | under_engineered | local-time math in eta.ts |

## Tech debt

| Item | Interest | Fix size |
|---|---|---|
| Projection framework | every timeline change goes through framework hooks | L |
| Copied API types | the dashboard drifts from the API | S |
| Unsigned webhook | anyone can post scan events | S |

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| solution_design | 7 | Normalization and dedup solve the real problem; event sourcing is more than the timeline needs |
| api_contract_discipline | 6 | class-validator on API routes; the dashboard copies the API's types; the webhook takes any body |
| type_safety | 6 | 94.1 percent TypeScript; `strict` off in the dashboard [script, read] |
| structure_and_boundaries | 5 | Clear services, but the projection framework leaks its abstractions into every handler |
| implementation_quality | 6 | Careful retries and dead-lettering; time-zone handling in ETA is fragile |
| engineering_proportionality | 4 | The projection framework is a large over-build for a single projection |
| tech_debt | 5 | The framework, the copied types and the unchecked webhook all charge interest |
| problem_solving_novelty | 7 | Adapter normalization is well done; the framework is invention where a library or a table would do |

Single best design decision: carrier adapters behind one normalized event type, with dedup by carrier event id.
Single worst design decision: a general projection framework built for one projection.

```json
{"product": "Project-A",
 "mission": "Track parcels across carriers and show shops and an operations team where each parcel is",
 "hardest_problems": [{"problem": "Six carrier formats, one timeline", "rating": "sophisticated", "evidence": ["adapters map each format to one event type (Project-A repo 3/src/carriers/*.ts)"]}, {"problem": "Repeated and out-of-order carrier events", "rating": "competent", "evidence": ["dedup by carrier event id (Project-A repo 3/src/dedup.ts:18); timeline sorted by event time"]}, {"problem": "ETA from partial scans", "rating": "naive", "evidence": ["rule table per carrier (Project-A repo 4/src/tracking/eta.ts:1-160); local-time date math"]}],
 "subsystems": [{"name": "Carrier adapters", "class": "right_sized", "evidence": ["one file per carrier, shared client"]}, {"name": "Projection framework", "class": "over_engineered", "evidence": ["2,900 lines, one projection"]}, {"name": "Alerting and runbooks", "class": "right_sized", "evidence": ["Project-A repo 2/alerts/"]}, {"name": "ETA rules", "class": "under_engineered", "evidence": ["local-time math in eta.ts"]}],
 "debt": [{"item": "Projection framework", "interest": "every timeline change goes through framework hooks", "fix_size": "L"}, {"item": "Copied API types", "interest": "the dashboard drifts from the API", "fix_size": "S"}, {"item": "Unsigned webhook", "interest": "anyone can post scan events", "fix_size": "S"}],
 "scores": {"solution_design": {"score": 7, "rationale": "Normalization and dedup solve the real problem; event sourcing is more than the timeline needs"}, "api_contract_discipline": {"score": 6, "rationale": "class-validator on API routes; the dashboard copies the API's types; the webhook takes any body"}, "type_safety": {"score": 6, "rationale": "94.1 percent TypeScript; `strict` off in the dashboard [script, read]"}, "structure_and_boundaries": {"score": 5, "rationale": "Clear services, but the projection framework leaks its abstractions into every handler"}, "implementation_quality": {"score": 6, "rationale": "Careful retries and dead-lettering; time-zone handling in ETA is fragile"}, "engineering_proportionality": {"score": 4, "rationale": "The projection framework is a large over-build for a single projection"}, "tech_debt": {"score": 5, "rationale": "The framework, the copied types and the unchecked webhook all charge interest"}, "problem_solving_novelty": {"score": 7, "rationale": "Adapter normalization is well done; the framework is invention where a library or a table would do"}},
 "single_best": "Carrier adapters behind one normalized event type, with dedup by carrier event id (Project-A repo 3/src/carriers/, Project-A repo 3/src/dedup.ts:18)",
 "single_worst": "A 2,900-line general projection framework built for a single projection (Project-A repo 3/src/projections/framework/)"}
```
