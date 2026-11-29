# classmoor: facts

| Row | Value | Tag | Source |
|---|---|---|---|
| App code (lines) | 71,940 | [script] | metrics.json totals.<product>.loc.app |
| Test lines per app line | 0.38 | [script] | metrics.json totals.<product>.loc.test / loc.app |
| Assertions per test case | 1.6 | [script] | metrics.json totals.<product>.tests |
| `console.log`, `.debug`, `.info` per 1,000 app lines | 3.82 | [script] | metrics.json signals_per_1000.console_log |
| Commented-out code lines per 1,000 app lines | 4.61 | [script] | metrics.json signals_per_1000.commented_code |
| App files of 500 lines or more, per 100 app files | 1.2 (6 / 500) | [script] | metrics.json files_over_500 / files_app |
| `eslint-disable` per 1,000 app lines | 2.94 | [script] | metrics.json signals_per_1000.lint_disable |
| Empty `catch {}` per 1,000 app lines | 0.68 | [script] | metrics.json signals_per_1000.empty_catch |
| TypeScript share of JS and TS lines | 58.4 | [script] | metrics.json app_languages |
| `as any` per 1,000 TypeScript lines | 6.84 | [script] | typesafety.json per_1000.as_any |
| `: any`, `<any>`, `any[]` per 1,000 TypeScript lines | 14.20 | [script] | typesafety.json per_1000.any_annotation |
| `as unknown as` per 1,000 TypeScript lines | 1.94 | [script] | typesafety.json per_1000.as_unknown_as |
| `as never` per 1,000 TypeScript lines | 0.31 | [script] | typesafety.json per_1000.as_never |
| Non-null assertion `!` per 1,000 TypeScript lines | 9.62 | [script] | typesafety.json per_1000.non_null |
| `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines | 3.18 | [script] | typesafety.json per_1000.ts_ignore |
| Runtime validation libraries | joi, yup | [script] | typesafety.json validation_libraries |
| Typed contract shared by frontend and backend | 0: none (portal/lib/api.js hand-written fetch calls) | [read] | read |
| Repos with no test code, percent of repos | 33.3 (1 of 3: infra) | [script] | metrics.json tests.test_files |
| Unit runs that did not finish, percent of unit runs | 0.0 (0 of 2) | [ran] | runs |
| Repos with a failing test, percent of repos with a reported run | 50.0 (1 of 2: portal, 3 tests) | [ran] | runs |
| Tests passed, failed, skipped | 1,208 / 3 / 41 | [ran] | runs |
| Typecheck | 0: fails (portal: 143 errors) | [ran] | runs |
| Lint errors per 1,000 app and test lines | 2.14 (212 / 99,280) | [ran] | runs |
| Files failing the format check, per 100 app and test files | 9.6 (64 / 668) | [ran] | runs |
| Test files the runner does not collect, per 100 test files | 5.4 (9 / 168) | [ran] | runs |
| Literal or missing assertions per 100 test cases read | 4.1 (17 / 410 cases in 40 files read) | [read] | read |
| Line coverage, weighted by lines | 41.2 | [ran] | runs |
| Time and setup to run the suites | 19 min; Postgres with the policy migrations and a seed script, both documented | [ran] | runs |
| Repos with a CI workflow on the branch read | 66.7 (2 of 3: no CI in infra) | [script] | metrics.json ci |
| Required checks and reviews before merge | 1: one review required, no checks | [read] | gh api |
| Recent CI runs on the branch read | 75 of last 100 passed (api, portal) | [script] | metrics.json ci.runs |
| Caller identity checked by the server in every service | 2: every service | [read] | read |
| Where the frontend keeps the access token | 2: http-only cookie (api/src/auth/session.js:22) | [read] | read |
| Source of the tenant or account ID | 2: verified identity | [read] | read |
| Data isolation enforced below the application | 2: row-level security per school (api/db/policies/) | [read] | read |
| Routes that change or expose data without authentication | 0 | [read] | read |
| Production env file copied into the image | 0 | [read] | read |
| Committed env file | 1 (portal/.env.development) | [read] | read |
| Key material or secret in source or frontend bundle | 0 | [read] | read |
| Secrets mounted from a secret store | 2: yes | [read] | read |
| Credentials or identifiers written to logs | 1 (request headers on 401) | [read] | read |
| Rate limiting | 2: all public entry points | [read] | read |
| Network policy in the repos | 2: default-deny with allow rules | [read] | read |
| Deployment manifests that run as non-root with a read-only root filesystem | 2: both | [read] | read |
| Liveness and readiness probes | 2: both | [read] | read |
| Dependency install without a lockfile in Dockerfiles | 0 | [read] | read |
| Metrics, tracing, alerts | 2: all three | [read] | read |
