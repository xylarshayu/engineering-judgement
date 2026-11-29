# ledgerloom: facts

| Row | Value | Tag | Source |
|---|---|---|---|
| App code (lines) | 18,420 (api 14,960, client-sdk 3,460) | [script] | metrics.json totals.<product>.loc.app |
| Test lines per app line | 0.61 | [script] | metrics.json totals.<product>.loc.test / loc.app |
| Assertions per test case | 2.6 | [script] | metrics.json totals.<product>.tests |
| `console.log`, `.debug`, `.info` per 1,000 app lines | 0.80 | [script] | metrics.json signals_per_1000.console_log |
| Commented-out code lines per 1,000 app lines | 2.40 | [script] | metrics.json signals_per_1000.commented_code |
| App files of 500 lines or more, per 100 app files | 3.1 (5 / 162) | [script] | metrics.json files_over_500 / files_app |
| `eslint-disable` per 1,000 app lines | 0.40 | [script] | metrics.json signals_per_1000.lint_disable |
| Empty `catch {}` per 1,000 app lines | 0.30 | [script] | metrics.json signals_per_1000.empty_catch |
| TypeScript share of JS and TS lines | 100.0 | [script] | metrics.json app_languages |
| `as any` per 1,000 TypeScript lines | 0.60 | [script] | typesafety.json per_1000.as_any |
| `: any`, `<any>`, `any[]` per 1,000 TypeScript lines | 3.20 | [script] | typesafety.json per_1000.any_annotation |
| `as unknown as` per 1,000 TypeScript lines | 0.40 | [script] | typesafety.json per_1000.as_unknown_as |
| `as never` per 1,000 TypeScript lines | 0.00 | [script] | typesafety.json per_1000.as_never |
| Non-null assertion `!` per 1,000 TypeScript lines | 5.70 | [script] | typesafety.json per_1000.non_null |
| `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines | 0.20 | [script] | typesafety.json per_1000.ts_ignore |
| Runtime validation libraries | zod (api) | [script] | typesafety.json validation_libraries |
| Typed contract shared by frontend and backend | 2: one shared source (client-sdk/src/generated/ from api/openapi.yaml); the client is the SDK, there is no web frontend | [read] | read |
| Repos with no test code, percent of repos | 0.0 (0 of 2) | [script] | metrics.json tests.test_files |
| Unit runs that did not finish, percent of unit runs | 0.0 (0 of 2) | [ran] | runs |
| Repos with a failing test, percent of repos with a reported run | 50.0 (1 of 2: client-sdk, one retry-timing test) | [ran] | runs |
| Tests passed, failed, skipped | 1,146 / 1 / 3 | [ran] | runs |
| Typecheck | 2: passes | [ran] | runs |
| Lint errors per 1,000 app and test lines | 0.13 (4 / 29,660; all in client-sdk) | [ran] | runs |
| Files failing the format check, per 100 app and test files | 0.0 (0 / 258) | [ran] | runs |
| Test files the runner does not collect, per 100 test files | 0.0 (0 / 96) | [ran] | runs |
| Literal or missing assertions per 100 test cases read | 0.5 (2 / 380 cases in 40 files read) | [read] | read |
| Line coverage, weighted by lines | 66.2 | [ran] | runs |
| Time and setup to run the suites | 5 min 22 s; Postgres from the repo's compose file | [ran] | runs |
| Repos with a CI workflow on the branch read | 100.0 (2 of 2) | [script] | metrics.json ci |
| Required checks and reviews before merge | 1: checks required, no review | [read] | gh api |
| Recent CI runs on the branch read | 57 of last 60 passed (api, client-sdk) | [script] | metrics.json ci.runs |
| Caller identity checked by the server in every service | 2: every route (api/src/auth/verify.ts:12) | [read] | read |
| Where the frontend keeps the access token | [n/a: no frontend; the SDK takes a key from the calling service] | [read] | read |
| Source of the tenant or account ID | 2: verified identity (the API key's organization) | [read] | read |
| Data isolation enforced below the application | 1: partly (row-level security on journal entries; accounts filtered in code) | [read] | read |
| Routes that change or expose data without authentication | 0 | [read] | read |
| Production env file copied into the image | 0 | [read] | read |
| Committed env file | 0 | [read] | read |
| Key material or secret in source or frontend bundle | 0 | [read] | read |
| Secrets mounted from a secret store | 1: partly (database URL from a secret; webhook signing key from a ConfigMap, api/deploy/chart/templates/configmap.yaml:9) | [read] | read |
| Credentials or identifiers written to logs | 1 (request bodies on 4xx: api/src/plugins/log.ts:27) | [read] | read |
| Rate limiting | 1: write routes only | [read] | read |
| Network policy in the repos | 0: none | [read] | read |
| Deployment manifests that run as non-root with a read-only root filesystem | 1: non-root only | [read] | read |
| Liveness and readiness probes | 2: both | [read] | read |
| Dependency install without a lockfile in Dockerfiles | 0 | [read] | read |
| Metrics, tracing, alerts | 1: metrics and traces, no alerts | [read] | read |
