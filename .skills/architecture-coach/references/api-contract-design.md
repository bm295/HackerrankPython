# API contract design practice

Source reviewed: [API Contract Design, System Design Space](https://system-design.space/en/chapter/api-contract-design/), updated 2026-12-19 (accessed 2026-12-23). This reference adapts the chapter into original learning tasks, not a reproduction of its example. For normative HTTP semantics consult [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html); for structured HTTP error representations consult [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html). Distinguish standard semantics from explicitly negotiated API conventions. No AI-specific content is required.

## Design decisions and evidence

Use [repository-driven practice](repository-driven-practice.md) to inspect a real handler/validator, payload and error contract, and consumer-facing tests. Distinguish observed framework conventions from universal HTTP rules, and keep issue/PR evidence and solution links for feedback.

Apply the mandatory [production-grade question design](production-grade-question-design.md) gate to each generated API exercise. Keep resource grain, route and payload naming, types, units, observable outcomes, and backend assumptions consistent; distinguish intended faulty artifacts from accidental defects.

| Concern | Evidence to elicit | Existing competency |
|---|---|---|
| Resource and operation modeling | Derive operations from actor intent, ownership and invariant; define authorization scope, pre/postconditions, request and response | LD2 |
| Collection traversal | Compare offset, keyset and opaque continuation; specify stable total ordering, tie-breaker, filter/tenant binding, page cap and token expiry; distinguish live traversal from snapshot guarantees | SD2 SD4 |
| Write replay | Scope key to tenant/operation/intent; define payload mismatch, in-flight replay, retention and final vs retryable failures; atomically record effect and replay outcome or design recoverable external side effects | SD3 LD2 |
| Concurrent updates | Distinguish duplicates from independent conflicting writes; version check and update atomically; for HTTP consider strong ETag and If-Match, failed precondition 412, reread/reconcile | SD2 LD2 |
| Long-running work | Define acceptance versus completion (HTTP 202 is not success of the business operation), operation ID, polling/backoff, terminal result, expiration, cancellation semantics if supported | SD3 LD2 |
| Batches | Compare atomic all-or-nothing against per-item results; bound size, identify items, retry only failed/retryable work or replay safely | SD3 SD4 |
| Errors and load | Stable machine-readable codes and retryability; structured problem responses where useful; define quotas, overload policy and limits, not parsing human text | LD2 SD4 |
| Evolution | Compare additive changes, versioning and staged migration; test behavior (ordering, defaults, enum values, status and error codes), consumer compatibility, deprecation and rollback | LD4 AR3 AR4 |

HTTP method idempotence describes intended effects, not necessarily identical responses or exactly-once delivery. Key handling must cover concurrent retries, crash windows and expiry. Conditional writes do not replace replay protection. Keyset pagination is not a universal point-in-time snapshot; concurrent inserts, mutable sort keys, delayed commits and authorization/filter changes require explicit traversal semantics. Opaque tokens are not authorization credentials. Do not prescribe specific status codes for application-level key conflicts or partial batch outcomes unless the scenario defines that contract.

## Difficulty calibration (apply only to the chosen competency)

| Difficulty | Exercise focus |
|---|---|
| 1–2 | Identify resource/operation semantics or a single observable contract requirement. |
| 3–4 | Design one operation with an explicit error or replay case; compare offset and keyset under simple growth constraints. |
| 5–6 | Competing client updates, token expiry, partial batch failure or old client compatibility; quantify one bound. |
| 7–8 | Multiple independent clients/services, retries during partial failure, crash recovery, consumer contract tests and a staged rollout. |
| 9–10 | Conflicting availability, latency, ownership and compatibility constraints, migration with rollback and measurable evidence under compound failure. |

## Practice and submission

Select an existing competency, domain and format using the normal protocol. Treat API as one primary layer when observable contract behavior is the focus; in [fullstack-practice.md](fullstack-practice.md) sequences carry DB invariants and backend transaction outcomes into the API contract and consumer-visible frontend states. Do not score the same evidence twice. For example, exercise replay in fintech, concurrent allocation in education or healthcare, and batch failures in logistics. For review prompts supply a small synthetic contract with specific requirements and plausible defects, not the answer. For case/essay prompts request only relevant deliverables: operation/actor, inputs and observable outcomes, failure semantics, alternatives/trade-offs, and verification. A full API contract is not required for a short drill.

After the attempt, probe one consequential failure: lost response after commit, concurrent key reuse, stale version, cursor traversal under writes, partial batch retry, expired operation, or an old consumer encountering a changed enum. Require measurable verification (fault injection, concurrent writes, contract testing, representative load, rollout signal). Assess using existing assessment.md anchors and declared IDs only. Never use this reference as a pre-answer hint or award points for a named pattern without evidence.
