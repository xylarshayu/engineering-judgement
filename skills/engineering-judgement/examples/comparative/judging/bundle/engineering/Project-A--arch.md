# Project-A: architecture and code quality

## Mission (inferred)

Track parcels across carriers: take scan events from carriers, answer "where is my parcel" for shops, and give an operations team a live view [inferred: Project-A repo 3/src/carriers/, Project-A repo 4/src/tracking/, Project-A repo 1/README.md:1-10].

## Core flows read end to end

1. **Ingest a carrier event** (Project-A repo 3/src/http/webhook.ts:12-58, Project-A repo 3/src/carriers/*.ts) [read]. Six carrier formats are normalized into one event type, deduplicated by carrier and event id (Project-A repo 3/src/dedup.ts:18) and appended to a Kafka topic. A projection framework builds each parcel's timeline (Project-A repo 3/src/projections/).
2. **Look up a parcel** (Project-A repo 4/src/tracking/lookup.service.ts:20-90) [read]. Reads the projected timeline from Postgres and computes an ETA (Project-A repo 4/src/tracking/eta.ts).
3. **Replay events** (Project-A repo 4/src/internal/replay.controller.ts:9-44) [read]. Rebuilds a parcel's timeline from the topic.

## Boundaries and shared contracts

- The dashboard keeps a copy of the API's response types (Project-A repo 1/src/types/tracking.ts) rather than importing them [read].
- Two shop routes take the account from an `X-Account-Id` header (Project-A repo 4/src/shops/shops.controller.ts:23, :61) [read].

## Architecture against the mission

- The service split fits the mission [read].
- `Project-A repo 3/src/projections/framework/` is a 2,900-line general projection framework with snapshots and upcasters. It serves one projection, the parcel timeline [read].
- Project-A repo 2 holds charts for every service, Terraform for the cluster, and alert rules with runbooks (Project-A repo 2/charts/, Project-A repo 2/terraform/, Project-A repo 2/alerts/) [read].

## Runtime robustness and security posture

- Strength: dedup by carrier event id, retries with backoff and a dead-letter topic (Project-A repo 3/src/consumer.ts:40-88) [read].
- Strength: secrets from the cluster's secret store, rate limits at the gateway, probes on every deployment [read].
- Weakness: the carrier webhook checks no signature (Project-A repo 3/src/http/webhook.ts:12) [read].
- Weakness: the replay route has no auth guard (Project-A repo 4/src/internal/replay.controller.ts:9) [read].
- Weakness: the carrier API key is logged on retry (Project-A repo 3/src/carriers/client.ts:77) and the customer email on lookup (Project-A repo 4/src/tracking/lookup.service.ts:51) [read].
- `Project-A repo 3/Dockerfile:14` copies `.env.production` into the image [read].

## Naive implementations and slop

- None in the flows. The projection framework is over-built, not naive [read].

## Where metrics.json misleads

- App code is 96,380 lines, inflated by the projection framework and six carrier adapters [script, read].

## Scores

| Dimension | Score | Rationale |
|---|---|---|
| codebase_maturity | 7 | Consistent NestJS conventions; migrations complete; four years of settled layout |
| organization_coherence | 7 | Project-A repo 2 serves every service; the dashboard copies the API's types instead of importing them |
| code_cleanliness | 5 | 19 files of 500 lines or more [script]; a custom projection framework in ingest |
| architecture_fit | 7 | Ingest, API and dashboard split fits; event sourcing in ingest is heavier than the timeline needs |
| runtime_robustness | 7 | Dedup by carrier event id, retries with backoff, dead-letter topic |
| modernity | 8 | Node 22, NestJS 11, React 19, current Terraform providers |
| security_posture | 5 | Secret store, rate limits and probes; unsigned webhook, open replay route, carrier key in logs |
| operability_observability | 9 | Metrics, traces, SLO alerts and runbooks for every service |
| docs_onboarding | 6 | Service READMEs and an architecture page; the Kafka need of ingest tests is not documented |

Single best: end-to-end tracing from carrier event to API response, with alert rules tied to service-level objectives.
Single worst: the carrier webhook accepts events without a signature check.

```json
{"product": "Project-A",
 "mission": "Track parcels across carriers: ingest carrier scan events, serve tracking to shops, and give an operations team a live view",
 "architecture_summary": "A TypeScript ingest service that normalizes six carrier formats into an event-sourced parcel timeline, a NestJS Project-A repo 4, a React operations dashboard, and a Project-A repo 2 repo of Helm charts, Terraform and alert rules",
 "scores": {"codebase_maturity": {"score": 7, "rationale": "Consistent NestJS conventions; migrations complete; four years of settled layout"}, "organization_coherence": {"score": 7, "rationale": "Project-A repo 2 serves every service; the dashboard copies the API's types instead of importing them"}, "code_cleanliness": {"score": 5, "rationale": "19 files of 500 lines or more [script]; a custom projection framework in ingest"}, "architecture_fit": {"score": 7, "rationale": "Ingest, API and dashboard split fits; event sourcing in ingest is heavier than the timeline needs"}, "runtime_robustness": {"score": 7, "rationale": "Dedup by carrier event id, retries with backoff, dead-letter topic"}, "modernity": {"score": 8, "rationale": "Node 22, NestJS 11, React 19, current Terraform providers"}, "security_posture": {"score": 5, "rationale": "Secret store, rate limits and probes; unsigned webhook, open replay route, carrier key in logs"}, "operability_observability": {"score": 9, "rationale": "Metrics, traces, SLO alerts and runbooks for every service"}, "docs_onboarding": {"score": 6, "rationale": "Service READMEs and an architecture page; the Kafka need of ingest tests is not documented"}},
 "single_best": "End-to-end tracing from carrier event to API response, with alert rules tied to service-level objectives (Project-A repo 2/alerts/slo.yaml)",
 "single_worst": "The carrier webhook accepts events without checking a signature (Project-A repo 3/src/http/webhook.ts:12)"}
```
