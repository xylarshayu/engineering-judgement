# Facts score (comparative)

| Chapter | billfern | classmoor | notewren | trackfinch |
|---|---|---|---|---|
| Code size and habits | 6.7 | 1.7 | 7.8 | 3.9 |
| Type safety | 9.2 | 0.0 | 6.2 | 4.6 |
| Tests run | 7.3 | 1.0 | 8.5 | 3.1 |
| CI and gating | 5.0 | 5.0 | 0.0 | 10.0 |
| Security and platform | 4.6 | 7.4 | 3.8 | 4.1 |
| **Overall** | **6.5** | **3.0** | **5.3** | **5.1** |

## Rows not scored

| Row | Reason |
|---|---|
| Test files the runner does not collect, per 100 test files | the Go test runner lists packages, not files, so the row cannot use one rule for notewren's sync-server |
| Key material or secret in source or frontend bundle | all tie |
| Deployment manifests that run as non-root with a read-only root filesystem | n/a for notewren |
| Liveness and readiness probes | n/a for notewren |
