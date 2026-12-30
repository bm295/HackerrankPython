# Production-grade question design

Use this mandatory quality gate for every newly generated Architecture Coach exercise (quiz, essay, design case, review, coding, debugging, refactoring, remediation, and each full-stack phase). It applies to DB, backend (BE), frontend (FE), API, end-to-end, and infrastructure. It is not a new competency, score, difficulty modifier, or rotation rule. It does not apply to the separate CPSA-F workflow.

Use [repository-driven practice](repository-driven-practice.md) as the preceding evidence workflow: inspect implementation, tests, applicable issue/PR and context where accessible; use its explicit fallback if necessary. Apply its additional research checks privately alongside this existing checklist. Neither workflow changes adaptive selection or scoring. The mandatory [Problem–Solution Alignment Gate](problem-solution-alignment.md) adds eight semantic checks and counterfactual validation after research; it complements (does not replace) the eight rules below.

## Eight mandatory rules

1. **Naming convention.** Follow the selected stack's idiomatic conventions or an explicitly supplied repository convention. Use business-meaningful, consistent names for entities, tables, columns, classes, methods, parameters, endpoints, events, UI state and configuration. Match name, type, units, and cardinality: a Boolean flag may be `is_available`; a count is `available_seat_count`, not `available`. Do not impose one casing convention across every technology (e.g. SQL snake_case, C# PascalCase for public members, Java/TypeScript camelCase for methods). Follow the actual project when known.
2. **Domain modeling.** State what each record/entity represents, its identity and ownership, business lifecycle and invariants. Distinguish individual resources from aggregate inventory, status from quantities, and commands from facts. Make relationships, cardinality, units, and example data agree with the scenario; do not hide a modeling problem inside an unrelated concurrency or performance question.
3. **Data integrity.** Include applicable PK, FK, UNIQUE, NOT NULL, CHECK, transaction boundaries and consistency guarantees. Explicitly state omitted reference tables or constraints in a scoped excerpt. Do not add a constraint that silently makes the intended failure impossible, conflict with legitimate business states, or itself gives away the answer. Explain the initial baseline if an invariant is deliberately unenforced as the focus of the question.
4. **Production-grade code.** Use a minimal but realistic, internally coherent artifact, idiomatic interfaces, explicit ownership of data/state, necessary error/async/cancellation behavior, and appropriate security boundaries. Avoid placeholder logic that changes observable semantics. Mark pseudocode and excerpts as such; supply contracts for omitted dependencies. Do not require a complete application, enterprise scaffolding, or unnecessary complexity. Do not claim compilation, execution, or performance validation without evidence.
5. **Technology best practices.** Prefer ordinary supported patterns appropriate to the stated problem, engine/framework/runtime version, configuration and scale. Check relevant official documentation for version-dependent APIs, syntax, isolation, runtime semantics, or feature availability; if verification is unavailable, narrow to stable facts or state assumptions rather than guessing. Avoid presenting a context-specific pattern as universal, or a rare workaround as the only standard solution.
6. **Context completeness.** Declare relevant actors, workload, business constraints, success/failure conditions, deployment topology, data grain, transaction/isolation settings, versions, units, and initial state as appropriate to the target level. Align names and values across prose, code, schema, logs, API examples and answer options. Distinguish synthetic assumptions from measured facts. Include enough information to make the task answerable without hidden assumptions; omit unrelated implementation details explicitly. Apply the Execution Context Completeness Gate below as part of this rule and rules 4 and 7.
7. **Pre-generation validation.** Privately run the checklist below against the actual question, not just its source seed, before showing it. Walk through normal and relevant failure paths. Check the key by trying plausible counterexamples and verify each distractor or expected deliverable. Fix and recheck defects before issuance. If the assumptions cannot be reconciled, narrow scope or ask the necessary clarification instead of issuing an ambiguous question. Do not show the key, checklist results, hints, or mentor-only material to the learner.
8. **Intentional defects.** Only deliberately introduce defective code/schema/configuration when it is the explicit subject of debugging, review, or refactoring (including diagnosis of a faulty baseline in those exercise modes); scope it to the intended evidence, provide reproducible symptoms/constraints, and keep unrelated parts sound. A normal design or choice question may compare hypothetical flawed alternatives or describe an existing failure in prose without teaching a defective baseline as a recommendation. A supplied incomplete coding skeleton may have a clearly marked TODO, not accidental defects. Do not identify the intended flaw or reveal the solution before an attempt. In real repository reviews report actual observed defects rather than manufacturing them.

## Implementation-first review gate

Apply the seven [implementation-first review rules](../SKILL.md#implementation-first-review-default-question-design) as part of the existing eight-rule gate (not an additional scoring dimension). A normal mixed-format question can be a simulated PR review, including a choice question, when explicitly framed as review; this is the review exception in rule 8, not permission to inject accidental defects. Use a coherent reviewable artifact with necessary contracts, configuration and relevant test evidence; make assumptions and omitted boundaries explicit. Do not present a deliberately defective implementation as endorsed production guidance.

| Scope | Reviewable artifact |
| --- | --- |
| DB | SQL, DDL, migration/backfill, execution plan or lock trace, engine/version and workload |
| Backend | Application/service, Repository/UoW, transaction/concurrency, DI and tests |
| Frontend | Component, state/effects, UI lifecycle and contract tests |
| API | Handler, DTO/contract, validation, status/replay behavior and consumer tests |
| E2E | Coherent artifacts across service, persistence, API/UI, failure and recovery |
| Infrastructure | Deployment/IaC/configuration, rollout/recovery and verification |
| Architecture | ADR, dependency or runtime views, proposal and constraints |
| Testing | Proposed test suite, fixtures, assertions, failure paths and coverage limits |

- [ ] **Code-first Review:** artifact and relevant contracts are supplied; the task evaluates review decisions rather than boilerplate (unless explicitly requested).
- [ ] **Requirement Traceability:** mandatory requirements, recommendations and non-goals distinguish blockers from preferences.
- [ ] **Valid Implementation:** validate the whole scoped artifact, including approval/no-change when sufficient; targeted intentional faults are only in explicit review/diagnosis.
- [ ] **Minimal Change:** counterfactual and equivalent alternatives checked; no invented defect or needless architecture.
- [ ] **Repository Evidence:** inspected evidence or explicitly limited fallback; synthetic artifact and execution status clearly labeled.
- [ ] **Solution Code:** a complete corrected scoped artifact and verification are prepared for feedback if warranted, never shown as the answer key before submission.
- [ ] **Adaptive Complexity:** review complexity fits the existing selected level and format; no new dimension or requirement to type boilerplate.

## Historical structured review response check

When assessing a previously issued architecture review that uses [Review Decision + Reasoning Selection](assessment.md#assess-review-decision--reasoning-selection), extend the current implementation-first checklist privately:

- [ ] Both parts refer to the same complete artifact and requirements; the decision key follows from the baseline and counterfactual, not a stylistic preference.
- [ ] Offer 6–10 separately testable reasoning statements, with at least one correct and one incorrect option. A correct reason is true, relevant and supports the expected review; avoid mixing a valid fact with an unqualified or unnecessary change. A Request Changes key identifies actual unmet mandatory requirements and a justified minimal correction where relevant; an Approve key explains why no required change is needed. Validate every reason using the same execution context, and vary the hidden number/position of valid reasons between questions.
- [ ] The learner sees no required correct count, selection cap, preselection, answer key, hint or intermediate correctness. Accept any subset, including explicitly empty, and collect both parts before feedback or final scoring. A missing part is pending, not an incorrect submission.
- [ ] Use the single existing competency and one attempt/transition/rotation slot. Use its original scoring. All applicable Execution Context Completeness and Problem–Solution Alignment checks still pass.

## Execution Context Completeness Gate

Mandatory within the existing Production-Grade Quality Gate and [Problem–Solution Alignment Gate](problem-solution-alignment.md#execution-context-alignment). For every artifact, privately determine which execution facts affect the review decision, and publish those facts **in the question** before the learner answers. Use the smallest reviewable slice: concrete integration code/configuration when wiring or ordering determines behavior; a precise contract, sequence diagram or runtime/deployment view is enough when it establishes the same semantics. Do not require unrelated boilerplate, force DI on stacks without DI, or disclose the intended defect/key.

| Dimension | Include when decision-critical |
| --- | --- |
| Caller | Who invokes each relevant method, query, handler, test or job; entry point, trigger, and ownership. |
| Call sequence | Actual ordering, await/return/commit/acknowledgement points; independent triggers, concurrent paths, allowed interleavings, not a fictitious linear call chain. |
| Lifecycle | Request, component, job, deployment or test lifetime; startup, scheduling, teardown, cancellation, restart and re-entry where relevant. |
| DI scope | Registration/lifetime and instance ownership, especially scoped dependencies used by singleton/background callers; shared versus fresh state/context, disposal. If DI is absent, describe equivalent ownership. |
| Transaction boundary | Who starts/commits/rolls back, which operations share an atomic boundary, visibility/isolation, and what remains outside it. |
| Integration code | Minimal caller/handler, registration, scheduler, pipeline ordering, schema/configuration, or executable test setup needed to connect the supplied snippets; explicit contracts for omitted dependencies. |
| Failure flow | Relevant exception, timeout, partial commit, cancellation, retry, crash/restart and duplicate paths; which actor observes failure and which durable/visible state remains. |

Apply across layers: DB migration runner and transaction/old-new application order; BE request and worker invocation/DI; FE event/effect lifecycle and stale or cancelled responses; API routing/middleware ordering and downstream calls; infrastructure deployment/controller/health/rollback order; architecture runtime interactions and ownership; testing fixture setup, dependency substitution, execution and cleanup; E2E cross-boundary commit/ack and recovery. Include only relevant facts at the selected difficulty. A standalone pure function with explicit inputs and outputs does not need fabricated transactions, DI or callers. Scope irrelevant omissions explicitly where confusion is plausible. No new competency, rubric, scoring or rotation.

Private completeness check: for each of the seven dimensions mark applicable (with visible artifact/contract evidence) or not applicable (with reason); reconstruct a normal path and each failure/interleaving that could change the answer. If two plausible hidden execution contexts yield different review decisions, block issuance and supply the missing fact or narrow the task; do not grade an assumed context. Keep this worksheet private. After issuance distinguish neutral clarification of already established semantics from a missing decision-critical fact: if the latter makes the exercise underdetermined, VOID and replay using existing policy, not a learner mistake. See AC-20261226-010 regression in the alignment guide.

## Layer-specific checks

| Primary layer | Required checks where relevant |
|---|---|
| DB | Table grain; typed names/units; keys, relationships and constraints; correct schema/query/aliases/dialect; representative sample rows and cardinality; concurrency/transaction boundaries and engine settings. Plans and metrics must match query and index inventory. |
| Backend | Idiomatic class/method names and signatures; explicit dependencies and service/transaction boundaries; input/output/error types; coherent async, cancellation and retry behavior; authorization and business invariants; testable contracts. |
| Frontend | Stack-appropriate component and state names; types matching API DTOs; clear state ownership and lifecycle; loading, empty, error, stale and concurrent response behavior as relevant; keyboard/accessibility and no reliance on client authorization alone. |
| API | Resource identity, HTTP method/URI and payload naming; field types, units and status/error semantics; retry/idempotency, concurrency/conditional request, pagination and compatibility contracts as relevant; examples agree with backend behavior. |
| End-to-end | Trace the same entity and business invariant through DB, BE, API, UI and failure/recovery; distinguish acknowledged, pending and committed state; check all touched layers instead of adding separate scores. |
| Infrastructure | Coherent service/resource names, ports, protocol, environment variables, secrets references, permissions and deployment topology; health/readiness, resource and failure assumptions, rollout/rollback order and observability as relevant; never expose real secrets. |

Apply only relevant checks; a neutral architectural question need not invent a technology stack or force code. At difficulty 1–4 keep scope small but maintain semantic correctness. At higher difficulty add genuine competing constraints, failure scenarios or integration complexity, not broken naming or missing context.

## Mandatory private pre-issue checklist

- [ ] [Technology Lifecycle Gate (TLG-01–TLG-08)](technology-lifecycle.md) resolved after rotation and revalidated after repository evidence: current official support/GA and compatible relevant versions/patches established, actual repository ref/version distinguished from synthetic target, justified legacy or neutral/fallback scope disclosed, and no unnecessary version-specific change or historical/pending regrade.

- [ ] Selected competency, difficulty, type, domain, layer and metadata are unchanged by the quality gate; scope fits the timebox.
- [ ] Naming, types, units, entity grain, ownership and lifecycle are coherent and consistent across the entire artifact.
- [ ] Schema/contracts express relevant invariants and constraints; dependencies or omissions are explicitly scoped; no contradictions between stated requirements and supplied examples.
- [ ] Code/config/query/pseudocode is realistic and consistent with declared stack, relevant version and settings; no unrelated accidental defects; no unsupported claims about execution or performance.
- [ ] Execution Context Completeness Gate passed: applicable caller, call sequence, lifecycle, DI scope, transaction boundary, integration code and failure flow are visible; no competing plausible hidden context changes the answer.
- [ ] Walk through expected normal and adverse paths with concrete sample inputs; verify transaction/state transitions, results and failure behavior. For concurrency, check a feasible interleaving; for migration, check old/new compatibility if relevant.
- [ ] Every newly issued question uses Multiple Choice and has a privately validated key with plausible but distinguishable distractors. The public stem, instructions, options and controls give no correct-answer count, target, cap, preselection or correctness hints. The submission accepts any explicitly finalized subset.
- [ ] [Answer Pattern Diversity Gate (APD-01–APD-08)](answer-pattern-diversity.md) passed after semantic validation: 4–6 real options, 2 through N−1 correct, no third consecutive known same K, rolling 10 unique issued MC exposures and positional diversity checked privately. Revalidate after any reshaping; never leak or persist real answer patterns.
- [ ] No misleading baseline, hidden necessary assumption, leaked key, grading anchors or hints; intentional defects follow rule 8 and are appropriate for the requested mode.
- [ ] Where applicable, [Affected Rows Semantic Validation](problem-solution-alignment.md#affected-rows-semantic-validation) passed: verified count semantics and all feasible zero-row causes, explicit outcome/observation contract, deletion and follow-up read race considered, and scenario-correct vs production-ready claims separated.
- [ ] For EF Core concurrency, the [Idiomatic Concurrency Gate](modern-persistence-practice.md#ef-core-idiomatic-concurrency-gate) passed: real contract, existing architecture, native and guarded alternatives, justified escalation, no contrived locking requirement, and scoped assessment.
- [ ] Where applicable, Concurrency Token Ownership & Propagation Gate passed: expected revision provenance/transport, actual write guard, generation owner, lifecycle, API semantics and no unnecessary version contract.
- [ ] For relevant persistence/exception/idempotency, [Exception Handling Placement Gate](modern-persistence-practice.md#exception-handling-placement-gate) passed: actual save/commit/ack boundary, precise classification, local/central/no-change equivalence, rollback and failure propagation, no catch-all success or mandatory local catch without justification.

- [ ] For testability/refactoring or nondeterministic dependencies, [Testability & Production Code Intrusion Gate](testability-practice.md) passed: exact verification contract, test-only/no-change control, existing seams, production impact, independence and boundary precision, and fair key.
- [ ] When dependency/DI context matters, Existing Architecture & DI Convention Check passed: actual composition, existing compatible abstraction or absence, lifecycle and mandatory versus optional architectural rules; compare scoped reuse and no-change before issuing.
- [ ] Problem–Solution Alignment Gate passed: actual baseline guarantees and failure trace established; necessity/sufficiency and no-change alternative checked; each option/rubric mapped to the stated requirements; responsibilities separated.
- [ ] If using the structured review response, its private response checks passed; the decision and reason keys are consistent and the number of correct reasons is not disclosed.
- [ ] Primary ID exists in the canonical competency map; primary difficulty matches reconstructed valid adaptive state or a documented explicit learner override; displayed level and actual calibrated scope agree.
- [ ] All applicable layer checks pass. If any item fails, revise and repeat; issue only after passing.

For a defect discovered after issuance, acknowledge it. If it makes the question ambiguous, changes the expected answer, introduces a nonexistent problem, or undermines the assessed evidence (including an unrequested wrong difficulty), void it without scoring or difficulty/review/coverage transition and provide a validated replacement per [adaptive-learning.md](adaptive-learning.md). If only an incidental name needs clarification and the question remains unambiguous, clarify neutrally before collecting a final answer; if feedback reveals the key, do not count a subsequent answer as independent. Do not retroactively alter saved history without the existing correction/consent process.

## Mentor-only examples (not a question bank)

### DB naming and domain grain

**Reject:** `seats(id BIGINT PRIMARY KEY, available INT NOT NULL)` when the scenario says a row is a specific seat but subtracts a quantity from it. The name and type obscure the data grain; it admits negative counts.

**Accept:** for fungible seat inventory by trip and class, a minimal PostgreSQL excerpt:
```sql
-- trips and seat_classes are existing reference tables with BIGINT PKs.
CREATE TABLE trip_seat_inventory (
    trip_id BIGINT NOT NULL REFERENCES trips(id),
    seat_class_id BIGINT NOT NULL REFERENCES seat_classes(id),
    total_seat_count INTEGER NOT NULL CHECK (total_seat_count >= 0),
    available_seat_count INTEGER NOT NULL,
    PRIMARY KEY (trip_id, seat_class_id),
    CHECK (available_seat_count BETWEEN 0 AND total_seat_count)
);
```
One row represents inventory for one trip/class, not a physical seat. The quantity invariant is explicit; reservation identity and booking lifecycle are separate omitted scope. This excerpt alone does not implement a reservation workflow. A normal question should use sound artifacts and ask about alternative reservation operations rather than silently supplying a broken update. If testing a particular missing invariant in a review/debugging exercise, adapt constraints deliberately so the described failure is possible.

**Accept:** for assigned seating, a different grain:
```sql
-- trips is an existing reference table with a BIGINT PK.
CREATE TABLE trip_seats (
    trip_id BIGINT NOT NULL REFERENCES trips(id),
    seat_number VARCHAR(16) NOT NULL,
    status VARCHAR(16) NOT NULL
        CHECK (status IN ('AVAILABLE', 'RESERVED', 'BOOKED')),
    PRIMARY KEY (trip_id, seat_number)
);
```
Assume seat numbers are unique within a trip (otherwise include coach identity). One row represents one physical seat for that trip. If the domain genuinely has only two states, a Boolean such as `is_available` may be suitable; do not force a Boolean when reservation lifecycle matters. Status constraints limit allowed values, not all legal transitions.

### Cross-layer naming and modeling counterexamples

| Reject | Prefer (illustrative, not mandatory) |
|---|---|
| C# `DoStuff(int x)` for a reservation | `ReserveSeatsAsync(ReserveSeatsRequest request, CancellationToken cancellationToken)`, with defined return and failure contract. |
| React `data` / `flag` used for inventory and network state interchangeably | `availableSeatCount` and a separate typed `reservationStatus`/request state. |
| API `available: 1` interpreted as both Boolean and count | `availableSeatCount: 1` for count; `isAvailable: true` only for a Boolean property. Use one documented wire convention consistently. |
| Deployment config `TIMEOUT=30` with unspecified units | `REQUEST_TIMEOUT_SECONDS=30` (or the actual framework's documented convention), with caller/dependency timeout context. |

Do not reproduce these examples mechanically or leak their corrections into a live question. Adapt them to the selected domain and layer; this guide governs quality, not the selection algorithm or scoring.

## Contextual .NET persistence quality check

For relevant EF Core persistence scenarios, apply [modern-persistence-practice.md](modern-persistence-practice.md) within this gate: specify business preconditions, authoritative concurrency mechanism, affected-row contract, transaction ownership, bypass/retry semantics and test evidence as needed by the selected difficulty. Do not require unnecessary abstraction, raw SQL, a stored procedure or an extra token where the baseline already meets the invariant; do not equate mocked/sequential testing with provider concurrency proof. This does not change the existing eight rules, question style, rotation or adaptive scoring.

The [EF Core Idiomatic Concurrency Gate](modern-persistence-practice.md#ef-core-idiomatic-concurrency-gate) is mandatory for applicable concurrency exercises: record the independently motivated business contract, compare native ORM/hook/UoW and guarded writes before escalating to provider-specific locking, and reject artificial classification requirements designed to force a particular answer. Use the AC-20261227-008 regression in the alignment reference; retain the original grade.

For relevant concurrency-token or conditional API exercises enforce [Concurrency Token Ownership & Propagation Gate](modern-persistence-practice.md#concurrency-token-ownership--propagation-gate) and its alignment regression AC-20261227-009. Validate ownership, single-request versus disconnected observation, transport and atomic comparison; no artificial client-generated token or required version DTO. Preserve the earlier idiomatic and affected-row checks.

For applicable failure-handling, transaction and replay exercises, apply [EH-01–EH-08](modern-persistence-practice.md#exception-handling-placement-gate) with [the alignment regression](problem-solution-alignment.md#exception-handling-placement-regression-ac-20261229-002-mentor-only). Show relevant caller and registered handling boundary; compare local catch, existing architecture and no-change. Verify actual transaction and success/ack after commit independently of exception mapping. Do not force a try/catch merely to wrap SaveChangesAsync or treat a generic database failure as successful replay.

## Contextual API contract grading check

For API exercises, specify whether exact status codes, HTTP/REST semantics, result/error representation, and replay response identity are required or flexible. Verify the observable success/failure contract independently of side effects, and allow numeric/string/hybrid codes when the schema does not constrain the type. Use [contract-aware HTTP assessment](api-contract-design.md#contract-aware-http-and-error-code-assessment-mandatory) and the AC-20261226-004 regression in [problem-solution-alignment.md](problem-solution-alignment.md). A recommendation alone cannot exclude a valid alternative; if exact status semantics matter, state the requirement before issuance. Validate the selected question format and declared assessed dimensions as well as the key. This check does not modify the eight rules, competency IDs, scoring, or adaptive selection.

## Contextual testability quality check

Apply [Testability & Production Code Intrusion Gate](testability-practice.md) within rules 4–7 and the implementation-first gate. When tests are the artifact, supply the applicable caller/lifecycle, authoritative dependency and test precision/independence contract. Distinguish a production defect from a verification limitation. Prefer a test-only/no-change solution when all requirements hold, and justify any extra production seam through the actual acceptance tests and existing architectural convention. Include compatible production and test wiring when necessary. Preserve the original eight rules, adaptive selection and scoring.

### Existing Architecture & DI Convention Check

For applicable dependency and testability exercises, explicitly apply [Existing Architecture & DI Convention Check](testability-practice.md#existing-architecture--di-convention-check) in the private pre-issue checklist. State actual composition/registration, relevant existing abstraction or absence, lifetime, contract semantics and mandatory vs optional architectural convention; verify context against repository evidence where applicable. Compare no-change/test-only, existing-seam reuse and justified new dependency under the same requirements. If missing context changes the key or leaves no valid option, revise before issuance; existing VOID/replay rules apply after issuance. This supplements, never replaces, the existing quality gates.

