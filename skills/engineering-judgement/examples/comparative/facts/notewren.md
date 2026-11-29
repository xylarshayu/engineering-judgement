# notewren: facts

| Row | Value | Tag | Source |
|---|---|---|---|
| App code (lines) | 22,630 (Go 5,150) | [script] | metrics.json totals.<product>.loc.app |
| Test lines per app line | 0.71 | [script] | metrics.json totals.<product>.loc.test / loc.app |
| Assertions per test case | 3.1 (app only: no case counter for Go) | [script] | metrics.json totals.<product>.tests |
| `console.log`, `.debug`, `.info` per 1,000 app lines | 0.23 | [script] | metrics.json signals_per_1000.console_log |
| Commented-out code lines per 1,000 app lines | 0.86 | [script] | metrics.json signals_per_1000.commented_code |
| App files of 500 lines or more, per 100 app files | 2.9 (4 / 138) | [script] | metrics.json files_over_500 / files_app |
| `eslint-disable` per 1,000 app lines | 1.37 | [script] | metrics.json signals_per_1000.lint_disable |
| Empty `catch {}` per 1,000 app lines | 0.00 | [script] | metrics.json signals_per_1000.empty_catch |
| TypeScript share of JS and TS lines | 97.6 | [script] | metrics.json app_languages |
| `as any` per 1,000 TypeScript lines | 0.92 | [script] | typesafety.json per_1000.as_any |
| `: any`, `<any>`, `any[]` per 1,000 TypeScript lines | 2.41 | [script] | typesafety.json per_1000.any_annotation |
| `as unknown as` per 1,000 TypeScript lines | 0.61 | [script] | typesafety.json per_1000.as_unknown_as |
| `as never` per 1,000 TypeScript lines | 0.00 | [script] | typesafety.json per_1000.as_never |
| Non-null assertion `!` per 1,000 TypeScript lines | 4.13 | [script] | typesafety.json per_1000.non_null |
| `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines | 0.40 | [script] | typesafety.json per_1000.ts_ignore |
| Runtime validation libraries | zod | [script] | typesafety.json validation_libraries |
| Typed contract shared by frontend and backend | 2: one shared source (app/src/sync/proto/ from sync-server/proto/sync.proto) | [read] | read |
| Repos with no test code, percent of repos | 0.0 (0 of 2) | [script] | metrics.json tests.test_files |
| Unit runs that did not finish, percent of unit runs | 0.0 (0 of 2) | [ran] | runs |
| Repos with a failing test, percent of repos with a reported run | 0.0 (0 of 2) | [ran] | runs |
| Tests passed, failed, skipped | 1,377 / 0 / 4 | [ran] | runs |
| Typecheck | 2: passes | [ran] | runs |
| Lint errors per 1,000 app and test lines | 0.08 (3 / 38,700) | [ran] | runs |
| Files failing the format check, per 100 app and test files | 0.0 (0 / 235) | [ran] | runs |
| Test files the runner does not collect, per 100 test files | 0.0 (0 / 71, app only) [n/a: sync-server, Go lists packages] | [ran] | runs |
| Literal or missing assertions per 100 test cases read | 0.2 (1 / 450 cases in 40 files read) | [read] | read |
| Line coverage, weighted by lines | 77.3 | [ran] | runs |
| Time and setup to run the suites | 6 min; no services | [ran] | runs |
| Repos with a CI workflow on the branch read | 50.0 (1 of 2: no CI in sync-server) | [script] | metrics.json ci |
| Required checks and reviews before merge | 0: none | [read] | gh api |
| Recent CI runs on the branch read | 47 of last 50 passed (app) | [script] | metrics.json ci.runs |
| Caller identity checked by the server in every service | 1: some (export route skips it) | [read] | read |
| Where the frontend keeps the access token | 2: memory, refreshed by http-only cookie (app/src/auth/token.ts:9) | [read] | read |
| Source of the tenant or account ID | 2: verified identity | [read] | read |
| Data isolation enforced below the application | 1: partly (per-user document store; shared metadata tables) | [read] | read |
| Routes that change or expose data without authentication | 1 (document export) | [read] | read |
| Production env file copied into the image | 0 | [read] | read |
| Committed env file | 1 (sync-server/.env) | [read] | read |
| Key material or secret in source or frontend bundle | 0 | [read] | read |
| Secrets mounted from a secret store | 0: no | [read] | read |
| Credentials or identifiers written to logs | 0 | [read] | read |
| Rate limiting | 1: login only | [read] | read |
| Network policy in the repos | 0: none | [read] | read |
| Deployment manifests that run as non-root with a read-only root filesystem | [n/a: no deployment manifests in the repos; a compose file only] | [read] | read |
| Liveness and readiness probes | [n/a: no deployment manifests in the repos; a compose file only] | [read] | read |
| Dependency install without a lockfile in Dockerfiles | 1 (sync-server copies go.mod without go.sum) | [read] | read |
| Metrics, tracing, alerts | 0: none | [read] | read |
