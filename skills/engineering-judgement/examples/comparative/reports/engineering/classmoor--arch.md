# classmoor: architecture and code quality

## Mission (inferred)

A portal for schools: timetables, gradebooks, attendance and messages to families. Each school is a tenant [inferred: api/src/routes/ (timetable, grades, attendance, messages), api/db/policies/school_isolation.sql].

## Core flows read end to end

1. **Record and average grades** (api/src/grades/weighting.js:1-310) [read]. Each school's weighting rules come from a JSON config. Averages are computed in floating point and rounded at display (portal/components/Gradebook.jsx:88).
2. **Import a roster** (api/src/roster/import.js:14-120) [read]. A CSV is streamed and upserted by student number, so a re-import changes nothing.
3. **Message families** (api/src/messages/fanout.js:9-77) [read]. A message becomes one job row per recipient; a worker sends and retries with backoff.

## Boundaries and shared contracts

- Every query runs inside `withSchool` (api/src/db/withSchool.js:12), which sets `app.school_id` from the verified token. Postgres policies use it on every table (api/db/policies/school_isolation.sql:1-40) [read].
- The portal calls the API through hand-written fetch helpers with local types (portal/lib/api.js) [read].

## Architecture against the mission

- Isolation in the database fits a product that holds many schools' records [read].
- The portal mixes `.jsx` and `.tsx` pages; 58.4 percent of JS and TS lines are TypeScript [script].
- infra holds Helm charts for both apps, a default-deny network policy, external secrets and Prometheus alert rules (infra/charts/classmoor/templates/, infra/alerts/) [read].

## Runtime robustness and security posture

- Strength: tenant isolation below the application, http-only session cookies (api/src/auth/session.js:22), rate limits at the ingress and in the API (api/src/middleware/rateLimit.js) [read].
- Weakness: on a 401 the auth middleware logs every request header, including `Authorization` (api/src/middleware/auth.js:38) [read].
- Weakness: grade averages in floating point; a school's rounding rule is applied only in the portal (portal/components/Gradebook.jsx:88) [read].

## Naive implementations and slop

- 3.82 `console.log` calls per 1,000 app lines and 4.61 commented-out lines per 1,000 [script].
- `portal/.env.development` is committed. It holds a local API URL and a public analytics id, no secret [read].

## Where metrics.json misleads

- "Repos with no test code = 1" is infra, which holds charts and rules only [script].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| codebase_maturity | 5 | Two conventions side by side in api and portal while the TypeScript move is unfinished |
| organization_coherence | 6 | infra serves both apps well; portal and api share no contract |
| code_cleanliness | 4 | High debug-output and commented-out code rates [script]; 212 lint errors [ran] |
| architecture_fit | 6 | Multi-tenant shape is right for schools; jobs table for message fan-out fits |
| runtime_robustness | 6 | Idempotent roster import and retried fan-out; grade averages rounded in floats |
| modernity | 4 | Express 4, Next.js pages router, Node 18 base image in api |
| security_posture | 8 | RLS per school, http-only cookies, rate limits, default-deny network policy; headers logged on 401 |
| operability_observability | 7 | Metrics, traces and alert rules in the repos; no runbooks |
| docs_onboarding | 6 | Clear setup with a seed script; the migration plan to TypeScript is not written down |

Single best: tenant isolation enforced by row-level security keyed to the verified school id.
Single worst: the half-finished move to TypeScript, with a portal typecheck that fails.

```json
{"product": "classmoor",
 "mission": "A school portal: timetables, grades, attendance and messages to families, one tenant per school",
 "architecture_summary": "An Express API over Postgres with row-level security per school, a Next.js portal midway through a move to TypeScript, and an infra repo of Helm charts, network policies and alert rules",
 "scores": {"codebase_maturity": {"score": 5, "rationale": "Two conventions side by side in api and portal while the TypeScript move is unfinished"}, "organization_coherence": {"score": 6, "rationale": "infra serves both apps well; portal and api share no contract"}, "code_cleanliness": {"score": 4, "rationale": "High debug-output and commented-out code rates [script]; 212 lint errors [ran]"}, "architecture_fit": {"score": 6, "rationale": "Multi-tenant shape is right for schools; jobs table for message fan-out fits"}, "runtime_robustness": {"score": 6, "rationale": "Idempotent roster import and retried fan-out; grade averages rounded in floats"}, "modernity": {"score": 4, "rationale": "Express 4, Next.js pages router, Node 18 base image in api"}, "security_posture": {"score": 8, "rationale": "RLS per school, http-only cookies, rate limits, default-deny network policy; headers logged on 401"}, "operability_observability": {"score": 7, "rationale": "Metrics, traces and alert rules in the repos; no runbooks"}, "docs_onboarding": {"score": 6, "rationale": "Clear setup with a seed script; the migration plan to TypeScript is not written down"}},
 "single_best": "Tenant isolation enforced in Postgres by row-level security keyed to the verified school id (api/db/policies/school_isolation.sql:1-40)",
 "single_worst": "A half-finished JavaScript to TypeScript move: 58.4 percent TypeScript, and the portal typecheck fails with 143 errors"}
```
