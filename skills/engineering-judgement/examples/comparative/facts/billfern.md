# billfern: facts

| Row | Value | Tag | Source |
|---|---|---|---|
| App code (lines) | 48,210 | [script] | metrics.json totals.<product>.loc.app |
| Test lines per app line | 0.92 | [script] | metrics.json totals.<product>.loc.test / loc.app |
| Assertions per test case | 2.4 | [script] | metrics.json totals.<product>.tests |
| `console.log`, `.debug`, `.info` per 1,000 app lines | 0.41 | [script] | metrics.json signals_per_1000.console_log |
| Commented-out code lines per 1,000 app lines | 1.20 | [script] | metrics.json signals_per_1000.commented_code |
| App files of 500 lines or more, per 100 app files | 1.8 (6 / 334) | [script] | metrics.json files_over_500 / files_app |
| `eslint-disable` per 1,000 app lines | 1.48 | [script] | metrics.json signals_per_1000.lint_disable |
| Empty `catch {}` per 1,000 app lines | 0.10 | [script] | metrics.json signals_per_1000.empty_catch |
| TypeScript share of JS and TS lines | 99.2 | [script] | metrics.json app_languages |
| `as any` per 1,000 TypeScript lines | 0.31 | [script] | typesafety.json per_1000.as_any |
| `: any`, `<any>`, `any[]` per 1,000 TypeScript lines | 1.12 | [script] | typesafety.json per_1000.any_annotation |
| `as unknown as` per 1,000 TypeScript lines | 0.22 | [script] | typesafety.json per_1000.as_unknown_as |
| `as never` per 1,000 TypeScript lines | 0.00 | [script] | typesafety.json per_1000.as_never |
| Non-null assertion `!` per 1,000 TypeScript lines | 2.84 | [script] | typesafety.json per_1000.non_null |
| `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines | 0.09 | [script] | typesafety.json per_1000.ts_ignore |
| Runtime validation libraries | zod | [script] | typesafety.json validation_libraries |
| Typed contract shared by frontend and backend | 2: one shared source (web/src/api/generated/ from api/openapi.yaml) | [read] | read |
| Repos with no test code, percent of repos | 0.0 (0 of 3) | [script] | metrics.json tests.test_files |
| Unit runs that did not finish, percent of unit runs | 0.0 (0 of 3) | [ran] | runs |
| Repos with a failing test, percent of repos with a reported run | 33.3 (1 of 3: pdf-render, 4 snapshot tests) | [ran] | runs |
| Tests passed, failed, skipped | 2,914 / 4 / 12 | [ran] | runs |
| Typecheck | 2: passes | [ran] | runs |
| Lint errors per 1,000 app and test lines | 0.00 (0 / 92,560) | [ran] | runs |
| Files failing the format check, per 100 app and test files | 0.0 (0 / 546) | [ran] | runs |
| Test files the runner does not collect, per 100 test files | 1.4 (3 / 212: web/e2e/) | [ran] | runs |
| Literal or missing assertions per 100 test cases read | 2.7 (12 / 440 cases in 40 files read) | [read] | read |
| Line coverage, weighted by lines | 74.6 | [ran] | runs |
| Time and setup to run the suites | 11 min; Postgres from the repo's compose file; pdf-render needs fonts the repo does not ship | [ran] | runs |
| Repos with a CI workflow on the branch read | 66.7 (2 of 3: no CI in pdf-render) | [script] | metrics.json ci |
| Required checks and reviews before merge | 1: checks required, no review | [read] | gh api |
| Recent CI runs on the branch read | 98 of last 100 passed (api, web) | [script] | metrics.json ci.runs |
| Caller identity checked by the server in every service | 2: every service | [read] | read |
| Where the frontend keeps the access token | 0: localStorage (web/src/auth/session.ts:14) | [read] | read |
| Source of the tenant or account ID | 2: verified identity | [read] | read |
| Data isolation enforced below the application | 0: application filters only | [read] | read |
| Routes that change or expose data without authentication | 1 (public invoice PDF by id) | [read] | read |
| Production env file copied into the image | 0 | [read] | read |
| Committed env file | 0 | [read] | read |
| Key material or secret in source or frontend bundle | 0 | [read] | read |
| Secrets mounted from a secret store | 1: partly (api yes, pdf-render reads a mounted env file) | [read] | read |
| Credentials or identifiers written to logs | 0 | [read] | read |
| Rate limiting | 0: none | [read] | read |
| Network policy in the repos | 0: none | [read] | read |
| Deployment manifests that run as non-root with a read-only root filesystem | 1: non-root only | [read] | read |
| Liveness and readiness probes | 1: liveness only | [read] | read |
| Dependency install without a lockfile in Dockerfiles | 0 | [read] | read |
| Metrics, tracing, alerts | 1: metrics only | [read] | read |
