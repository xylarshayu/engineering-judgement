# Project-C: architecture and code quality

## Mission (inferred)

Notes that work offline and sync between a user's devices [inferred: app/README.md:1-8, app/src/sync/, Project-C repo 2/README.md:1-5].

## Core flows read end to end

1. **Edit offline, sync later** (app/src/sync/outbox.ts:10-96) [read]. Every edit becomes an operation with a unique id, stored in IndexedDB (app/src/store/idb.ts) and sent when a connection exists. The server acknowledges by id, so a resend is a no-op (Project-C repo 2/internal/ws/handler.go:88).
2. **Merge concurrent edits** (app/src/sync/crdt/merge.ts:1-240, rga.ts:1-620) [read]. A sequence CRDT orders inserts by id and tombstones deletes, so any two devices that saw the same operations show the same text.
3. **Export a document** (Project-C repo 2/internal/http/export.go:22-61) [read]. Returns the document as Markdown by id.

## Boundaries and shared contracts

- `Project-C repo 2/proto/sync.proto` is the one source of the protocol; app types are generated from it (app/src/sync/proto/, app/buf.gen.yaml) [read].

## Architecture against the mission

- A CRDT is the right tool for offline multi-device editing; nothing simpler gives the same guarantee [inferred].
- Document bodies are stored per user in object storage (Project-C repo 2/internal/store/blob.go:30); shared metadata is in Postgres, filtered in code [read].
- Deployment is a compose file only (Project-C repo 2/compose.yaml) [read].

## Runtime robustness and security posture

- Strength: the access token lives in memory and is refreshed through an http-only cookie (app/src/auth/token.ts:9) [read].
- Weakness: `GET /v1/export/{docId}` does not check the caller (Project-C repo 2/internal/http/export.go:22) [read].
- Weakness: only the login route is rate limited (Project-C repo 2/internal/http/login.go:15) [read].
- `Project-C repo 2/.env` is committed with a local database URL and a development password [read].

## Naive implementations and slop

- None found in the flows above [read].

## Where metrics.json misleads

- `eslint-disable` at 1.37 per 1,000 lines is concentrated in the CRDT's hot loops (app/src/sync/crdt/rga.ts), each with a reason comment [read].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| codebase_maturity | 6 | Settled conventions in app; Project-C repo 2 is younger and thinner |
| organization_coherence | 7 | One protobuf file drives both sides of the sync protocol |
| code_cleanliness | 8 | Low debug and dead-code rates, 0.23 and 0.86 per 1,000 app lines [script]; small focused modules |
| architecture_fit | 7 | Offline-first with a CRDT is the right shape for multi-device notes |
| runtime_robustness | 7 | Outbox with retry, idempotent ops by id, reconnect with backoff |
| modernity | 7 | Current TypeScript, Vite and Go toolchains |
| security_posture | 6 | Token in memory, identity from the token; one export route with no auth check |
| operability_observability | 3 | Logs only; no metrics, tracing or alerts |
| docs_onboarding | 7 | A protocol document and a contributing guide; setup in two commands |

Single best: a CRDT merge engine whose convergence is tested on random interleavings.
Single worst: the Project-C repo 2 runs with no CI, metrics or alerts, and merges need neither checks nor review.

```json
{"product": "Project-C",
 "mission": "An offline-first notes app that syncs documents between devices",
 "architecture_summary": "A TypeScript web app with a CRDT document engine and IndexedDB storage, and a Go Project-C repo 2 over websockets, sharing a protobuf protocol",
 "scores": {"codebase_maturity": {"score": 6, "rationale": "Settled conventions in app; Project-C repo 2 is younger and thinner"}, "organization_coherence": {"score": 7, "rationale": "One protobuf file drives both sides of the sync protocol"}, "code_cleanliness": {"score": 8, "rationale": "Low debug and dead-code rates, 0.23 and 0.86 per 1,000 app lines [script]; small focused modules"}, "architecture_fit": {"score": 7, "rationale": "Offline-first with a CRDT is the right shape for multi-device notes"}, "runtime_robustness": {"score": 7, "rationale": "Outbox with retry, idempotent ops by id, reconnect with backoff"}, "modernity": {"score": 7, "rationale": "Current TypeScript, Vite and Go toolchains"}, "security_posture": {"score": 6, "rationale": "Token in memory, identity from the token; one export route with no auth check"}, "operability_observability": {"score": 3, "rationale": "Logs only; no metrics, tracing or alerts"}, "docs_onboarding": {"score": 7, "rationale": "A protocol document and a contributing guide; setup in two commands"}},
 "single_best": "A CRDT merge engine whose convergence is tested on random interleavings (app/src/sync/crdt/merge.prop.test.ts)",
 "single_worst": "The Project-C repo 2 has no CI, no metrics and no alerts, and merges need neither checks nor review"}
```
