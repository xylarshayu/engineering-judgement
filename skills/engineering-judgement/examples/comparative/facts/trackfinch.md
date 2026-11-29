# trackfinch: facts

| Row | Value | Tag | Source |
|---|---|---|---|
| App code (lines) | 96,380 | [script] | metrics.json totals.<product>.loc.app |
| Test lines per app line | 0.64 | [script] | metrics.json totals.<product>.loc.test / loc.app |
| Assertions per test case | 2.0 | [script] | metrics.json totals.<product>.tests |
| `console.log`, `.debug`, `.info` per 1,000 app lines | 1.12 | [script] | metrics.json signals_per_1000.console_log |
| Commented-out code lines per 1,000 app lines | 2.30 | [script] | metrics.json signals_per_1000.commented_code |
| App files of 500 lines or more, per 100 app files | 3.5 (19 / 543) | [script] | metrics.json files_over_500 / files_app |
| `eslint-disable` per 1,000 app lines | 0.83 | [script] | metrics.json signals_per_1000.lint_disable |
| Empty `catch {}` per 1,000 app lines | 0.21 | [script] | metrics.json signals_per_1000.empty_catch |
| TypeScript share of JS and TS lines | 94.1 | [script] | metrics.json app_languages |
| `as any` per 1,000 TypeScript lines | 1.73 | [script] | typesafety.json per_1000.as_any |
| `: any`, `<any>`, `any[]` per 1,000 TypeScript lines | 3.86 | [script] | typesafety.json per_1000.any_annotation |
| `as unknown as` per 1,000 TypeScript lines | 0.38 | [script] | typesafety.json per_1000.as_unknown_as |
| `as never` per 1,000 TypeScript lines | 0.12 | [script] | typesafety.json per_1000.as_never |
| Non-null assertion `!` per 1,000 TypeScript lines | 1.91 | [script] | typesafety.json per_1000.non_null |
| `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines | 0.52 | [script] | typesafety.json per_1000.ts_ignore |
| Runtime validation libraries | zod, class-validator | [script] | typesafety.json validation_libraries |
| Typed contract shared by frontend and backend | 1: partly (ops-dashboard/src/types/tracking.ts copied, not imported) | [read] | read |
| Repos with no test code, percent of repos | 25.0 (1 of 4: platform-deploy) | [script] | metrics.json tests.test_files |
| Unit runs that did not finish, percent of unit runs | 33.3 (1 of 3: scan-ingest timed out at 1,200 s waiting for a Kafka broker) | [ran] | runs |
| Repos with a failing test, percent of repos with a reported run | 50.0 (1 of 2: tracking-api, 2 tests; scan-ingest did not report) | [ran] | runs |
| Tests passed, failed, skipped | 2,431 / 2 / 66 (scan-ingest not counted) | [ran] | runs |
| Typecheck | 1: passes with errors suppressed (ops-dashboard: `strict` off) | [ran] | runs |
| Lint errors per 1,000 app and test lines | 0.11 (18 / 158,060) | [ran] | runs |
| Files failing the format check, per 100 app and test files | 0.9 (7 / 779) | [ran] | runs |
| Test files the runner does not collect, per 100 test files | 1.7 (4 / 236) | [ran] | runs |
| Literal or missing assertions per 100 test cases read | 2.6 (11 / 420 cases in 40 files read) | [read] | read |
| Line coverage, weighted by lines | 63.5 (scan-ingest unmeasured) | [ran] | runs |
| Time and setup to run the suites | 27 min, plus 20 min timed out; scan-ingest needs a Kafka broker the repo does not provision | [ran] | runs |
| Repos with a CI workflow on the branch read | 100.0 (4 of 4) | [script] | metrics.json ci |
| Required checks and reviews before merge | 2: checks and one review | [read] | gh api |
| Recent CI runs on the branch read | 182 of last 200 passed (4 repos) | [script] | metrics.json ci.runs |
| Caller identity checked by the server in every service | 1: some (carrier webhook skips it) | [read] | read |
| Where the frontend keeps the access token | 1: mixed (ops-dashboard keeps a refresh token in sessionStorage) | [read] | read |
| Source of the tenant or account ID | 1: mixed (two routes trust an `X-Account-Id` header) | [read] | read |
| Data isolation enforced below the application | 0: application filters only | [read] | read |
| Routes that change or expose data without authentication | 2 (carrier webhook, replay route) | [read] | read |
| Production env file copied into the image | 1 (scan-ingest/Dockerfile:14) | [read] | read |
| Committed env file | 0 | [read] | read |
| Key material or secret in source or frontend bundle | 0 | [read] | read |
| Secrets mounted from a secret store | 2: yes | [read] | read |
| Credentials or identifiers written to logs | 2 (carrier key on retry, customer email on lookup) | [read] | read |
| Rate limiting | 2: all public entry points | [read] | read |
| Network policy in the repos | 1: partial (ingest only) | [read] | read |
| Deployment manifests that run as non-root with a read-only root filesystem | 2: both | [read] | read |
| Liveness and readiness probes | 2: both | [read] | read |
| Dependency install without a lockfile in Dockerfiles | 0 | [read] | read |
| Metrics, tracing, alerts | 2: all three | [read] | read |
