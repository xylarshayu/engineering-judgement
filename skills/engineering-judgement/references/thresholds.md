# Default bars

These bars are used only in solo mode, when one or two products are scored. Each used row scores 1 if the value meets the bar, 0.5 if it reaches the partial bar, and 0 otherwise. With three or more products the bars are not used; products are ranked against each other instead.

A run may override any bar in `rows.json` by giving the row its own `threshold` with a reason. Every share is a percent from 0 to 100, so values in `rows.json` for share rows must use that scale. Text-valued rows are graded to a number first, using the grade scale in the reason column.

| Chapter | Row | Dir | Meets | Partial | Reason |
|---|---|---|---|---|---|
| Code size and habits | Test lines per app line | up | 0.5 | 0.2 | At least one test line for every two app lines meets; one for five is partial. |
| Code size and habits | `console.log`, `.debug`, `.info` per 1,000 app lines | down | 1 | 5 | Stray debug output should be rare. |
| Code size and habits | Commented-out code lines per 1,000 app lines | down | 1 | 5 | Dead code belongs in history, not in the file. |
| Code size and habits | App files of 500 lines or more, per 100 app files | down | 2 | 5 | A few large files are normal; many suggest missing structure. |
| Code size and habits | `eslint-disable` per 1,000 app lines | down | 1 | 3 | Each one is a rule switched off. |
| Code size and habits | Empty `catch {}` per 1,000 app lines | down | 0 | 1 | Swallowed errors hide failures. |
| Type safety | TypeScript share of JS and TS lines | up | 95 | 70 | Percent (0 to 100). Almost all code should be typed. |
| Type safety | `as any` per 1,000 TypeScript lines | down | 1 | 5 | Each one turns off checking at that point. |
| Type safety | `: any`, `<any>`, `any[]` per 1,000 TypeScript lines | down | 2 | 10 | Same cost as `as any`, written as an annotation. |
| Type safety | `as unknown as` per 1,000 TypeScript lines | down | 0.5 | 2 | A double cast forces a type the compiler rejects. |
| Type safety | `as never` per 1,000 TypeScript lines | down | 0 | 1 | Used to silence the compiler. |
| Type safety | Non-null assertion `!` per 1,000 TypeScript lines | down | 2 | 10 | Claims a value exists without checking. |
| Type safety | `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error` per 1,000 TypeScript lines | down | 0.5 | 2 | Each one hides a compiler error. |
| Type safety | Typed contract shared by frontend and backend | up | 2 | 1 | Grade scale: none=0, partly shared=1, one shared source of types=2. |
| Tests run | Repos with no test code, percent of repos | down | 0 | 0 | Percent (0 to 100). Any repo with no tests misses the bar. |
| Tests run | Unit runs that did not finish, percent of unit runs | down | 0 | 0 | Percent (0 to 100). A run that cannot finish gives no evidence. |
| Tests run | Repos with a failing test, percent of repos with a reported run | down | 0 | 0 | Percent (0 to 100). A failing test on the branch read is a miss. |
| Tests run | Typecheck | up | 2 | 1 | Grade scale: fails=0, passes with errors suppressed=1, passes=2. |
| Tests run | Lint errors per 1,000 app and test lines | down | 0 | 1 | A clean lint run meets the bar. |
| Tests run | Files failing the format check, per 100 app and test files | down | 0 | 2 | A formatted codebase should pass its own check. |
| Tests run | Test files the runner does not collect, per 100 test files | down | 0 | 2 | Tests that never run protect nothing. |
| Tests run | Literal or missing assertions per 100 test cases read | down | 0 | 3 | A test that asserts nothing real proves nothing. |
| Tests run | Line coverage, weighted by lines | up | 70 | 50 | Percent (0 to 100). Seventy meets; fifty is partial. |
| CI and gating | Repos with a CI workflow on the branch read | up | 100 | 50 | Percent of repos (0 to 100); every repo should have CI. |
| CI and gating | Required checks and reviews before merge | up | 2 | 1 | Grade scale: none=0, checks or reviews=1, both=2. |
| Security and platform | Caller identity checked by the server in every service | up | 2 | 1 | Grade scale: no=0, some services=1, every service=2. |
| Security and platform | Where the frontend keeps the access token | up | 2 | 1 | Grade scale: script-readable storage=0, mixed=1, http-only cookie or memory=2. |
| Security and platform | Source of the tenant or account ID | up | 2 | 1 | Grade scale: client-supplied=0, mixed=1, taken from the verified identity=2. |
| Security and platform | Data isolation enforced below the application | up | 2 | 1 | Grade scale: application filters only=0, partly=1, enforced in the database or storage layer=2. |
| Security and platform | Routes that change or expose data without authentication | down | 0 | 1 | Any open route is a miss. |
| Security and platform | Production env file copied into the image | down | 0 | 0 | Secrets should never be baked into an image. |
| Security and platform | Committed env file | down | 0 | 0 | Secrets should never be in the repo. |
| Security and platform | Key material or secret in source or frontend bundle | down | 0 | 0 | Any hit is a miss. |
| Security and platform | Secrets mounted from a secret store | up | 2 | 1 | Grade scale: no=0, partly=1, yes=2. |
| Security and platform | Credentials or identifiers written to logs | down | 0 | 1 | Logs should not carry credentials. |
| Security and platform | Rate limiting | up | 2 | 1 | Grade scale: none=0, some entry points=1, all public entry points=2. |
| Security and platform | Network policy in the repos | up | 2 | 1 | Grade scale: none=0, partial=1, default-deny with allow rules=2. |
| Security and platform | Deployment manifests that run as non-root with a read-only root filesystem | up | 2 | 1 | Grade scale: neither=0, one of the two=1, both=2. |
| Security and platform | Liveness and readiness probes | up | 2 | 1 | Grade scale: none=0, one kind=1, both=2. |
| Security and platform | Dependency install without a lockfile in Dockerfiles | down | 0 | 1 | Installs should be reproducible. |
| Security and platform | Metrics, tracing, alerts | up | 2 | 1 | Grade scale: none=0, one or two of the three=1, all three=2. |
