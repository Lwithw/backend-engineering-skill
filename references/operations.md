# Reliability, performance and operations

## Outside services

For each one, decide: timeout, which errors to retry, backoff and maximum attempts, what happens on duplicates, rate limits, alerting, and how to recover by hand. Do not blindly retry operations that are not idempotent. Add circuit breaking only where justified.

## Webhooks

Verify the signature, check the timestamp if provided, store the event ID, process idempotently, acknowledge only once safely stored, and expect duplicates and wrong order.

## Background jobs

- Limit concurrency and queue size.
- Make jobs safe to retry after a crash.
- Messages can arrive twice or out of order. Deduplicate, and check current state before applying one.
- Track state, attempts and failure reason.
- Send repeatedly failing jobs to a dead-letter queue.
- Shut down gracefully.
- Version event formats and avoid unnecessary personal data.

## Performance

- Measure before optimising.
- Set targets for important requests.
- Fix the measured bottleneck: often queries and missing indexes.
- Cache only with a clear rule for expiry, and never leak across users or tenants.

## Logs and monitoring

- Structured logs with a request ID. No passwords or tokens.
- Track request rate, errors, latency, saturation and queue age.
- Provide liveness (is it running) and readiness (can it serve) checks.
- When work crosses services, queues or workers, pass a trace context along (e.g. OpenTelemetry) and link logs to it.
- Do not use user or request IDs as metric labels.
- For important services, set a target (SLO), such as the share of requests that succeed, and act when you are missing it.
- Alert only on things someone can act on. Write a runbook for each critical alert.

## Deployment

- Settings come from the environment and are validated at startup.
- Separate credentials for each environment.
- Lock dependency versions.
- CI runs formatting, linting, tests, security checks and build.
- Build once, promote the same artifact, smoke test after deploy.
- Know how to roll back or roll forward.
- Back up, and test restoring. Decide how much data you can lose and how long you can be down.

## Local setup

- One documented command each to install, run and test.
- Commit `.env.example` with names and fake values; never commit `.env`.
- Provide synthetic seed data.
- Use Docker or Compose for databases and other services when it makes setup easier.

## Scaling basics

- Measure first. Fix queries before adding servers.
- Keep app servers stateless: put sessions, files and job state in shared storage, so you can run several copies.
- Count database connections across all copies.
- Read replicas take read load but can be behind. Do not read from one right after a write the user must see.

## Feature flags and reconciliation

- A feature flag turns a feature off without redeploying. Remove old flags.
- For payments and other external records, regularly compare your data with the provider's and investigate differences.

## Language notes

- Go: handle errors, pass `context`, bound goroutines, run the race detector.
- TypeScript/Node: strict types, validate at runtime, handle every promise.
- Python: type hints, pinned dependencies, care with blocking calls in async code.
- Java/.NET: watch transaction boundaries, cancellation and resource cleanup.
