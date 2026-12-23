# Practice cases and submission patterns

Use these seeds to generate original, internally consistent cases. State any invented numbers as scenario assumptions; do not treat them as real-world metrics. Don't expose the mentor-only prompts or a solution before the learner attempts the exercise.

| Seed | Track | Scenario | Requested output / candidate competencies |
|---|---|---|---|
| CAT-01 | Software design | Bookstore stock adjustment: concurrent adjustments, negative stock forbidden, auditable reasons, duplicate request | Module/class responsibilities, contract, invariant, test cases; LD1 LD2 LD4 |
| CAT-02 | System design | URL redirection service: read-heavy demand, expiry, hot links, latency objective, limited retention | Context, HLD, data model, peak estimate, reliability; SD1 SD2 SD4 SD5 |
| CAT-03 | Architecture | Restaurant order system: kitchen/payment/inventory need independent change; small team, transactional constraints, staged rollout | Quality scenarios, competing styles, ADR, migration; AR1 AR2 AR3 AR4 |
| CAT-04 | System design | External payment callback service: may receive duplicate or reordered events, provider can time out, user expects one purchase | Critical flow, contract and invariant, recovery/observability; SD2 SD3 SD5 |
| CAT-05 | Software design | Promotions engine supporting combinable rules, new channels and explainable discounts without duplicating logic | Interface/variation design, dependency graph, tests; LD1 LD2 LD3 LD4 |
| CAT-06 | Architecture | Shared customer schema must evolve without breaking legacy consumers with independent release schedules | Compatibility, two alternatives, change/rollback plan; AR1 AR3 AR4 AR5 |
| CAT-07 | System design | Notification delivery across channels: burst load, preference privacy, limited retries, quotas and provider failure | Data & contracts, queue behavior, capacity and security; SD1 SD3 SD5 SD6 |
| CAT-08 | Architecture | Document QA system: auditability, source freshness, unpredictable model latency, isolated tenant data, budget ceiling | Quality scenarios, boundaries, alternatives and verification; AR1 AR2 AR3 AR5 |
| CAT-09 | Software design | Refactor tightly coupled reporting module while preserving output and keeping releases safe | Dependency sketch, seams, incremental refactor, characterization test; LD1 LD3 LD4 AR4 |
| CAT-10 | Integrated | Multi-branch commerce inventory/order platform must tolerate disconnected sites and reconcile conflicting operations | HLD, critical LLD, data ownership, ADR, recovery/test plan; SD2 SD3 LD2 AR3 AR4 |
| CAT-11 | System design | File processing service with large files, strict retention, throughput and user isolation | Capacity, trust boundaries, workflow, SLO; SD1 SD3 SD5 SD6 |
| CAT-12 | Architecture | Decompose a legacy application under budget and deploy constraints while preserving API compatibility | As-is/to-be views, options, migration and fitness criteria; AR2 AR3 AR4 AR5 |

Add a unique case ID (e.g. AC-YYYYMMDD-001) and increment if already used. Assign difficulty independently of user answer. Select 3–5 relevant competencies for design cases; for a quiz or short essay, select exactly one primary competency. Use the adaptive-learning.md question format and selection rules. Change the specifics of a later variant, not just nouns. Keep exercises original instead of reproducing existing exams. In interview mode, progressively release facts only when asked or at a stated twist.

## Cross-domain scenario bank

Select the competency and level first, then use the rotation policy in [domain-rotation.md](domain-rotation.md). Older seeds above remain available; assign their domain from the actual generated scenario, not merely the seed name. These additional seeds cover all ten domains and can be adapted to any suitable competency and format. Numbers in generated questions are assumptions.

| Seed | Domain ID | Scenario and genuine technical tension | Candidate competencies |
|---|---|---|---|
| CAT-13 | infrastructure | Deployment-control API: concurrent config changes, rollout status, stale workers and rollback | SD2 SD3 LD2 AR4 |
| CAT-14 | fintech | Transfer requests: lost responses, concurrent balance changes and audit reconciliation | SD2 SD3 LD2 SD5 |
| CAT-15 | ecommerce | Product search with changing catalog, sorting, bounded queries and cursor expiry | SD1 SD4 LD2 LD4 |
| CAT-16 | fnb | Kitchen ticket routing across disconnected stations with local availability and deduplication | SD3 SD5 AR1 LD2 |
| CAT-17 | healthcare | Appointment allocation: concurrent booking, access isolation and sensitive-data lifecycle | SD2 SD6 LD2 LD4 |
| CAT-18 | logistics | Shipment scan ingestion: reordered events, item-level batch outcomes and offline retry | SD3 SD5 LD2 AR3 |
| CAT-19 | social | Message history: stable pagination, reconnect and changing visibility permissions | SD2 SD4 SD6 LD2 |
| CAT-20 | enterprise | Tenant billing export: asynchronous operation, quota, cancellation and expiry | SD3 SD4 LD2 AR3 |
| CAT-21 | education | Enrollment API evolution: independently deployed clients, waitlist and backward compatibility | LD2 LD4 AR3 AR4 |
| CAT-22 | iot | Factory telemetry/configuration: slow devices, stale version updates, backpressure and safe rollout | SD4 SD5 AR2 AR4 |
| CAT-23 | infrastructure | Artifact retention API: page tokens scoped to tenant and filters, deletion during traversal | SD2 SD4 SD6 LD4 |
| CAT-24 | healthcare | Appointment interface migration: changed defaults, old consumer behavior, controlled deprecation | LD2 LD4 AR3 AR4 |
| CAT-25 | logistics | Multi-carrier integration: adapter responsibilities, fault isolation and retry contract | LD1 LD3 SD3 AR2 |
| CAT-26 | enterprise | Reporting system modernization: isolate modules and replace implementation without changing consumers | LD1 LD4 AR2 AR5 |
| CAT-27 | education | Exam submission at a deadline: latency budget, durable acknowledgement, fair overload behavior | SD1 SD5 AR1 AR5 |
| CAT-28 | iot | Device access credentials: boundary authorization, staged credential rotation and conformance | SD6 AR4 AR5 LD4 |

For API cases, use the scoped deliverables and failure probes in [api-contract-design.md](api-contract-design.md). Do not reveal this bank or the checklist as a hint before a question is answered.

## Quiz and short essay variation

Turn any seed into one focused question on a single competency. Use four labeled options for single-choice; use 4–6 for multiple-choice and state the exact selection count. Create original plausible distractors tied to the facts and ensure a unique defensible key before showing the question. In a short essay, ask for one specific decision and supporting reasoning. Make the scenario materially different when revisiting a misconception; don't just shuffle choices. Do not expose the seed's suggested approach or answer prior to the attempt.

## Case structure

- Case ID, track, difficulty, timebox.
- Scenario and target business outcome.
- Functional needs, quality constraints, assumptions/unknowns.
- A deliverable with a scoped submission contract and assessed dimensions.
- Invite the learner to ask clarifying questions. No solution, technology recommendation or hint by default.

## Mentor-only stress probes (after an attempt)

Choose one probe at a time based on the actual submission. Examples: what happens if the database commit succeeds but event publication fails? Can a retry make a duplicate side effect? What if the largest tenant causes a hotspot? What breaks if a second rule variation is introduced? How does the proposed interface evolve with a previous-version consumer? What is the smallest experiment to disprove the key quality assumption? What changes if cost or team size is cut in half?

These aren't required solutions. Don't penalize a small single-process design for not solving irrelevant multi-region issues. Prefer realistic failure scenarios tied to case facts.

## Learner submission template (adapt to scope)

1. Requirements and assumptions: clarify highest priority and non-goals.
2. Proposed design: HLD context/containers or LLD module/class sketch; label boundaries, data ownership and calls/events.
3. Main behavior and edge case: sequence of interactions and expected failure behavior.
4. Key decision: alternatives, why chosen, downsides, trigger to revisit.
5. Verification: concrete test, quality metric, expected outcome; capacity calculation where appropriate.

For ADRs use: decision title, status, context/drivers, constraints, alternatives (including doing nothing when plausible), decision, positive and negative consequences, validation plan, revisit triggers. For reviews use: finding, observed evidence, requirement/quality impacted, severity, candidate fix, validation.

Do not provide every possible artifact for a 20-minute drill. Scale scope rather than lowering correctness expectations.

## Full-stack feature and drill bank

Use [fullstack-practice.md](fullstack-practice.md) for phase, layer, stack and method selection. These are mentor-only seeds, not questions or answer keys. The sequence shares a specification; each stage tests new evidence one question at a time. Adapt to level and explicitly requested language; the suggested stacks are not compulsory. All constraints are fictional exercise inputs.

| Seed | Domain | Feature and stack suggestion | DB → BE → API → FE → E2E → infrastructure evidence opportunities |
|---|---|---|---|
| FS-01 | logistics | Shipment scan and reconciliation; java-react | Scan identity & order → Java ingestion operation → batch retry outcome → React offline/pending UI → reconnect test → replay metrics & rollout |
| FS-02 | healthcare | Clinic appointment allocation, no patient data in examples; dotnet-angular | Slot constraint → C# booking service → stale cancellation conflict → Angular refresh/state → simultaneous reservation test → privacy-safe telemetry |
| FS-03 | fintech | Synthetic internal transfer and reconciliation; java-react | Balanced ledger entries → Java transaction boundary → replay contract → React pending/confirmed status → lost response after commit → recovery checks |
| FS-04 | ecommerce | Limited stock reservation; node-angular | Inventory index & constraint → TS inventory service → conditional update → Angular cart state → multi-client conflict → safe schema migration |
| FS-05 | education | Course enrollment/waitlist, old clients supported; python-react | Unique enrollment → Python queue promotion → contract evolution → React loading/status → timeout/race tests → staged rollout |
| FS-06 | social | Message list with changed visibility; python-react | Access-scoped query → Python authorization boundary → cursor semantics → JavaScript stale fetch handling → revoke access while scrolling → capacity/observability |
| FS-07 | enterprise | Tenant export and cancellation; dotnet-angular | Job state & tenant index → C# worker → async operation contract → Angular polling/cancellation → crash/restart test → worker rollout |
| FS-08 | infrastructure | Deployment control with stale workers; node-angular | Versioned desired state → TS controller → conditional config update → Angular status → stale worker/rollback test → readiness & pipeline gates |
| FS-09 | iot | Equipment telemetry with reconnect; python-react | Query retention → Python bounded ingest → WebSocket/event semantics → React rendering/backpressure → device duplicate/reconnect test → resource limit experiment |
| FS-10 | fnb | Ticket lifecycle across disconnected stations; dotnet-angular | Order identity → C# domain transition → replay/ordering contract → Angular local pending UI → reconcile outage → staged release/metrics |

Adapt travel/transport cases (e.g. airline seat reservation) to logistics using PostgreSQL + Spring Boot + React; if an explicit domain differs, classify the actual business context. Distinguish latency/load goals from measured results. For all cases choose IDs using the competency map, not the seed label.

| Method drill | Primary layer / candidate IDs | Artifact supplied and evidence requested (mentor only) |
|---|---|---|
| SQL concurrency coding | db / SD2 LD2 | Minimal schema and conflicting seat/slot updates; write invariant-preserving SQL and concurrent test; compare isolation assumptions. |
| SQL slow search debugging | db / SD4 | Synthetic execution plan and query; isolate cost, propose index/query change and verify result equivalence under representative load. |
| Java service coding | backend / LD1 LD2 SD2 | Service skeleton and conflicting requests; implement bounded operation with transaction ownership and tests. |
| C# async debugging | backend / SD5 LD4 | Timeout/cancellation trace plus service snippet; diagnose lifecycle and show regression test. |
| Python refactoring | backend / LD1 LD3 LD4 | Coupled export/reporting function with observed outputs; introduce seam, keep behavior and characterize edge cases. |
| Node.js TypeScript coding | backend / LD2 SD3 | Request replay and in-flight failure scenario; implement scoped handler and tests. |
| Angular refactoring | frontend / LD1 LD4 | Coupled component with duplicate subscriptions and behavior requirements; separate concerns safely and test. |
| React TS debugging | frontend / LD2 SD3 LD4 | Out-of-order requests and stale UI trace; diagnose, propose changed state/effect handling and test. |
| JavaScript coding | frontend / LD2 SD6 | Message visibility changes during async fetch; implement observable update/error behavior without trusting UI authorization. |
| API compatibility debugging | api / LD2 LD4 AR4 | Old consumer response captures; identify behavioral mismatch and prove compatible evolution. |
| End-to-end debugging | e2e / SD2 SD3 SD5 | DB commit and client timeout synthetic trace; reconstruct inconsistency, fix and fault-test across layers. |
| Safe deployment refactoring | infrastructure / SD5 AR4 AR5 | Sample Docker/CI configuration, migration order and rollout signals; propose minimal safe change and rollback test. |

Use the declared format's timebox and existing rubric, with one primary layer and no new score type. Do not expose mentor-only suggestions before submission.
