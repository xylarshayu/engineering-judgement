# classmoor: design evaluation

Read-only; nothing was installed or run.

## Mission and hardest problems

| Problem | Path traced | Rating |
|---|---|---|
| Keeping each school's records apart | RLS on every table, school id from the verified token (api/db/policies/school_isolation.sql:1-40, api/src/db/withSchool.js:12) | sophisticated |
| Weighted grade averages per school rules | float arithmetic over a JSON rule config (api/src/grades/weighting.js:1-310) | naive |
| Re-importing a roster safely | streamed CSV, upsert by student number (api/src/roster/import.js:64) | competent |
| Messaging every family of a class | one job row per recipient, retried (api/src/messages/fanout.js:9-77) | competent |

## Structure

api has routes, services and a data layer. The portal mixes `.jsx` and `.tsx` pages, and pages call `portal/lib/api.js` directly with local types [read].

## API boundaries

- joi validates most API routes (api/src/routes/*.js); the portal uses yup for forms [read].
- No shared types, no versioning, no contract tests [read].
- typesafety.json confirmed by reading: `any` clusters in the converted portal pages [script, read].

## Subsystems

| Subsystem | Class | Evidence |
|---|---|---|
| Tenant isolation | right_sized | school_isolation.sql:1-40 |
| Grade weighting | under_engineered | weighting.js:212 floats; rounding only in the portal |
| Message fan-out | right_sized | fanout.js:9-77 |
| Platform (infra) | right_sized | charts, policies and alerts for two apps |

## Tech debt

| Item | Interest | Fix size |
|---|---|---|
| Unfinished move to TypeScript | two conventions in every change; 143 type errors | L |
| Float grade averages | rounding disputes per school | M |
| joi and yup side by side | two schemas for one form | M |

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| solution_design | 5 | Isolation and roster import are solid; grade weighting, the hardest domain problem, is not |
| api_contract_discipline | 5 | joi at most API routes; no shared types with the portal; no versioning |
| type_safety | 4 | The TypeScript move is unfinished; 14.2 `: any` per 1,000 TypeScript lines [script] |
| structure_and_boundaries | 5 | Routes, services and data layers in api; portal pages call fetch helpers directly |
| implementation_quality | 5 | Retries and upserts where they matter; float rounding and swallowed errors elsewhere |
| engineering_proportionality | 6 | Platform depth matches a multi-tenant product holding many schools' records |
| tech_debt | 4 | Two languages, two validation libraries and an unfinished migration |
| problem_solving_novelty | 5 | Standard patterns; RLS is used well, not invented |

Single best design decision: tenant isolation in the database, set from the verified identity.
Single worst design decision: grade weighting in floats, rounded only in the portal.

```json
{"product": "classmoor",
 "mission": "A school portal with one tenant per school",
 "hardest_problems": [{"problem": "Keeping each school's records apart", "rating": "sophisticated", "evidence": ["RLS on every table, school id from the verified token (api/db/policies/school_isolation.sql:1-40, api/src/db/withSchool.js:12)"]}, {"problem": "Weighted grade averages per school rules", "rating": "naive", "evidence": ["float arithmetic over a JSON rule config (api/src/grades/weighting.js:1-310)"]}, {"problem": "Re-importing a roster safely", "rating": "competent", "evidence": ["streamed CSV, upsert by student number (api/src/roster/import.js:64)"]}, {"problem": "Messaging every family of a class", "rating": "competent", "evidence": ["one job row per recipient, retried (api/src/messages/fanout.js:9-77)"]}],
 "subsystems": [{"name": "Tenant isolation", "class": "right_sized", "evidence": ["school_isolation.sql:1-40"]}, {"name": "Grade weighting", "class": "under_engineered", "evidence": ["weighting.js:212 floats; rounding only in the portal"]}, {"name": "Message fan-out", "class": "right_sized", "evidence": ["fanout.js:9-77"]}, {"name": "Platform (infra)", "class": "right_sized", "evidence": ["charts, policies and alerts for two apps"]}],
 "debt": [{"item": "Unfinished move to TypeScript", "interest": "two conventions in every change; 143 type errors", "fix_size": "L"}, {"item": "Float grade averages", "interest": "rounding disputes per school", "fix_size": "M"}, {"item": "joi and yup side by side", "interest": "two schemas for one form", "fix_size": "M"}],
 "scores": {"solution_design": {"score": 5, "rationale": "Isolation and roster import are solid; grade weighting, the hardest domain problem, is not"}, "api_contract_discipline": {"score": 5, "rationale": "joi at most API routes; no shared types with the portal; no versioning"}, "type_safety": {"score": 4, "rationale": "The TypeScript move is unfinished; 14.2 `: any` per 1,000 TypeScript lines [script]"}, "structure_and_boundaries": {"score": 5, "rationale": "Routes, services and data layers in api; portal pages call fetch helpers directly"}, "implementation_quality": {"score": 5, "rationale": "Retries and upserts where they matter; float rounding and swallowed errors elsewhere"}, "engineering_proportionality": {"score": 6, "rationale": "Platform depth matches a multi-tenant product holding many schools' records"}, "tech_debt": {"score": 4, "rationale": "Two languages, two validation libraries and an unfinished migration"}, "problem_solving_novelty": {"score": 5, "rationale": "Standard patterns; RLS is used well, not invented"}},
 "single_best": "Tenant isolation in the database, set from the verified identity (api/db/policies/school_isolation.sql:1-40)",
 "single_worst": "Grade weighting computed in floats in the API and rounded only in the portal (api/src/grades/weighting.js:212, portal/components/Gradebook.jsx:88)"}
```
