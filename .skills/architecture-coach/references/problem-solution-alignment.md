# Problem–Solution Alignment Gate

Mandatory for every Architecture Coach exercise, replacement and full-stack phase, across DB, BE, FE, API, E2E and infrastructure. This is an additional semantic gate inside the [Production-Grade Quality Gate](production-grade-question-design.md), after [repository-driven research](repository-driven-practice.md). It does not modify the existing eight production rules, eight research rules, competency IDs, scoring, format or rotation. Not applicable to CPSA-F.

## Eight mandatory rules

1. **Baseline Correctness.** Analyze the exact baseline as written (including supplied constraints, implicit guarantees, configuration, callers and omitted contracts). Establish what works and what does not before proposing changes. Do not treat a missing best-practice pattern as evidence of a defect.
2. **Problem Existence.** Demonstrate a reachable failure, unmet requirement or measurable trade-off with a concrete trace, input, interleaving, test or documented semantics. If the baseline already meets the requirement, retain it; never manufacture failures. For greenfield work, establish an explicit unmet requirement and compare feasible minimal designs rather than inventing existing code.
3. **Framework Implicit Behavior.** Account for framework/runtime/database guarantees, default transaction boundaries, optimistic locking, cancellation, caching, retries, reconciliation and error propagation where relevant. Verify stack/version/provider/configuration using inspected code/tests and authoritative documentation or explicitly scoped stable assumptions; do not generalize guarantees beyond their actual boundary.
4. **Requirement–Answer Alignment.** Map every keyed answer or rubric expectation to a stated functional or measurable quality requirement. Distinguish existence, prevention, detection, recovery and reporting of a failure. A change that only improves a different quality is not a necessary fix for the stated requirement.
5. **No-change Alternative.** When a supplied baseline already satisfies the stated goal, include a defensible keep-as-is option (or accept it in open answers); alternatively rewrite the question around a real, stated unmet requirement. Do not force a change merely to make a quiz. For multiple choice, validate the private key and revise ambiguous scope or alternatives without exposing its size.
6. **Minimal Necessary Change.** Prefer the smallest sufficient change under the actual constraints, including no change. Additional mechanisms may be worthwhile for explicit goals but must not be graded as mandatory by default. Compare idiomatic alternatives, costs and prerequisites; if multiple changes are equally sufficient, make the selection criteria explicit or accept alternatives.
7. **Counterfactual Validation.** Remove the alleged required fix, leave everything else as specified, and replay the same normal/failure traces. If the requirement still holds, the fix is not necessary. Add the fix and test whether the failure truly disappears without violating another requirement. Validate each option independently (and required combinations for multiple choice); distinguish sufficient from necessary and reject ambiguous keys.
8. **Responsibility Separation.** Identify who owns invariants, atomicity, side effects, domain decisions, conflict mapping, UI presentation and operational recovery. Do not substitute exception handling, HTTP error mapping, logging, client validation or monitoring for actual correctness guarantees; conversely do not demand persistence changes just to improve API or UI behavior.

## Execution context alignment

Apply [Technology Lifecycle Gate](technology-lifecycle.md) to version-sensitive assumptions in every new exercise. Verify relevant behavior in the declared compatible version tuple, not merely the latest docs or a historical source. A version upgrade alone is not a necessary fix for version-independent design behavior; revalidate every option under the same contract. Preserve originally issued semantics and existing VOID/replay policy.

Apply the [Execution Context Completeness Gate](production-grade-question-design.md#execution-context-completeness-gate) within baseline correctness, problem existence, implicit behavior, counterfactual validation and responsibility separation. Derive the effective baseline from the supplied caller, call sequence, lifecycle, DI scope, transaction boundary, integration code and failure flow when relevant, not isolated method bodies. Map each requirement to a reachable runtime trace from the entry point through the observable outcome; distinguish independent scheduling from synchronous calls. Verify scope, commit visibility, acknowledgement and recovery at their actual boundaries.

For each decision-critical omitted fact, test at least two plausible alternatives privately. If the same shown code could pass or fail depending on that fact, the question is not ready: expose the relevant neutral wiring/contract or narrow the requirement, then revalidate the key. Do not infer a missing implementation from an omitted excerpt or assume an unshown caller, transaction, retry, lifetime or ordering. Compare the baseline and candidate change under the same explicitly declared execution context. Include a valid no-change control when appropriate. If discovered after issuance and it undermines assessment, VOID with state restoration; if the existing question already establishes the semantics, neutral clarification is allowed without changing independence or the key. Never introduce a new decision-critical assumption retroactively to justify a grade.

## Affected Rows Semantic Validation

Mandatory whenever SQL, ORM bulk DML, a repository, or a stored procedure uses an affected-row count (including a returned-row/empty-result equivalent) to infer an operation outcome. Apply within the existing eight rules, especially Baseline Correctness, Framework Implicit Behavior, Requirement–Answer Alignment, Counterfactual Validation and Responsibility Separation. No new competency, score, or rotation.

1. **Establish the count contract.** Inspect the exact statement, all predicates, unique identity/cardinality, provider/driver/version, triggers, visibility/authorization filters, and transaction boundary. Verify whether the count denotes matched or changed rows, whether triggers can suppress changes, and how errors are reported. For PostgreSQL UPDATE the command count includes matched rows whose values remain unchanged, but a BEFORE UPDATE trigger can suppress an update; zero is not itself an exception. Other providers may differ. A successful statement is not a successful commit; unexpected counts for a unique target need an integrity/error path.
2. **Enumerate zero-row causes.** Zero is an observation, not a diagnosis. For a unique target and a guard, separate missing or invisible identity (NotFound or the contract's safe authorization response), stale expected version (Conflict or documented precondition failure), business predicate failure (e.g. insufficient stock or invalid status), concurrent deletion, and provider-specific suppression/no-op semantics. Multiple predicates may fail simultaneously. Do not infer one cause unless the question explicitly excludes the others, or the contract deliberately uses an indistinguishable rejection.
3. **Specify observable outcomes.** Require exact distinctions only when the business/API contract mandates them; define precedence if several predicates fail and define what concurrent deletion means (NotFound, Conflict/precondition failure or a documented generic rejection). Never reveal existence across tenant/authorization boundaries. Do not prescribe an HTTP status or error-code representation independently of the API contract. Never report Success for an unapplied mutation unless an explicitly defined idempotent success contract justifies it.
4. **Validate follow-up reads and TOCTOU.** A SELECT after UPDATE returns evidence about its own observation time, not necessarily the cause of the earlier zero. Under PostgreSQL READ COMMITTED, successive statements can see different committed states even in one transaction. A failed guarded UPDATE is not proof of a retained lock on an extant target. Test delete, recreate (including identity reuse if allowed), and a changed version/business predicate between statements. A pre-read without coordination has the analogous gap. A later SELECT can be sufficient for a contract defined by current observed state; do not present it as an atomic diagnosis.
5. **Choose the minimal sufficient mechanism.** When precise classification is mandatory, define its observation/linearization point. Compare a generic rejection if the contract permits it, a scoped follow-up read with documented current-state semantics, or a coordinated read/validate/write (e.g. SELECT FOR UPDATE on an existing row, then check version and predicates and write in the same transaction, with all relevant writers participating). Handle absence/insert or recreation explicitly; an existing-row lock is not a lock on a nonexistent row. For broader invariants consider appropriate database constraints or serializable transactions with whole-transaction retry and re-evaluation, verifying provider semantics. Do not claim that stronger isolation alone supplies a business diagnosis or that any one technique is universally mandatory.
6. **Separate scoped correctness from production readiness.** State decision-critical assumptions in the question before the attempt; e.g. a target is guaranteed to remain present and visible for the statement, only one guard can fail, and no trigger suppresses the write. Grade against those facts, not extra hypothetical requirements. In feedback label the minimal fix as scenario-correct and identify production gaps/assumptions. When offering a broader implementation, state its outcome contract, writer/transaction guarantees, failure and retry behavior, and verification limits. Do not call untested code production-ready or silently retrofit stricter requirements to change a historical grade.

| Observation (unique target, verified count semantics) | Possible interpretation |
| --- | --- |
| One row, commit succeeds | Applied mutation; success if other required effects also commit |
| Zero; identity absent at the defined observation | NotFound, or contract-defined safe rejection |
| Zero; visible identity exists, expected version stale | Conflict/precondition failure |
| Zero; version matches but business guard fails | Business rejection (not automatically Conflict) |
| Zero; concurrent deletion or recreation | Contract-defined outcome at the specified observation point; count alone cannot distinguish |
| Zero; subsequent read differs from statement-time state | Later observation, not proof of original cause |
| Unexpected count, exception, or failed commit | Integrity/technical failure or unknown commit outcome under the applicable contract, not ordinary zero-row rejection |

Private pre-issue and feedback check: enumerate all predicates and count semantics; list feasible zero-row traces (including deletion and follow-up races) or explicitly exclude them in the question; align each result with the required contract; replay baseline and minimal fix under the same assumptions; differentiate state correctness from result reporting; disclose the scope and execution limits. Use the AC-20261227-006 fixture below for regression. See [PostgreSQL UPDATE](https://www.postgresql.org/docs/current/sql-update.html), [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html), and [EF Core bulk updates](https://learn.microsoft.com/ef/core/saving/execute-insert-update-delete); verify applicable version and provider during live question generation.

## EF Core Idiomatic Concurrency Gate

For any relevant EF Core exercise apply [the full contextual gate in Modern Persistence Practice](modern-persistence-practice.md#ef-core-idiomatic-concurrency-gate), alongside Affected Rows Semantic Validation and Execution Context Completeness. Within the existing alignment rules:

- Establish the actual business reason for any strict classification/linearization, coordination or retry limitation before supplying the exercise. Do not manufacture a contract just to make SELECT FOR UPDATE/UPDLOCK the keyed answer. Test the narrower ordinary optimistic contract as a question-design control, not as an alternative grading contract for an issued question.
- Compare the baseline, native tracked token/SaveChanges at the existing Repository/UoW boundary, existing override/interceptor policies, guarded set-based updates, and provider-specific locking/isolation when relevant. Account for no-op writes, client expected-version propagation, hook bypass, count semantics, transaction scope and writers. If a simpler mechanism meets the original requirements, it is a valid solution; when the baseline meets them, no-change is correct.
- Require an actual failure trace or justified measurable trade-off that the proposed escalation resolves. A pre-read or post-read without coordination is not equivalent to a locked observation under READ COMMITTED; a lock does not cover nonexistent rows or establish exactly-once side effects. Apply existing absence/deletion/recreation and commit checks. If the strict requirement genuinely exists, grade against it even if a different production contract would be more idiomatic.
- In assessment distinguish scenario-correct from production-ready and compare ordinary application alternatives with explicitly different contracts. Do not regrade a valid historical response for later design preferences. Preserve the existing VOID/replay policy for genuinely invalid questions. Use the regression below privately; no new scoring, history entry or rotation.

## EF Core Idiomatic Concurrency regression: AC-20261227-008 (mentor only)

Historical question-design fixture (not a new learner attempt). SD2, single choice, difficulty 2/10; EF Core 8/PostgreSQL READ COMMITTED, unique authorized product ID, no identity reuse, concurrent deletion allowed. Baseline: explicit local transaction, conditional ExecuteUpdateAsync by ID and expected version, then AnyAsync on zero; success only after commit. The issued contract required NotFound if absent at the update check, Conflict if version stale at that check, and no stale overwrite. It is stronger than an ordinary edit contract. Preserve the issued key B, selected C, incorrect 0/100, independent transition 2→1 and next review 2026-12-28; do not replay it a second time or write this fixture to learner history.

| Choice | Reason under the original scoped contract |
|---|---|
| A: Approve because both statements use one transaction | Reject: READ COMMITTED observations can differ. A stale row can be deleted between the failed guarded update and lookup. |
| B: Lock existing row by ID, evaluate expected version and update within the same transaction, using the coordinated read as the check point | Scenario-correct under explicit original scope: absent at that chosen check → NotFound; existing stale row → Conflict, other writers/deleters coordinate via database row locks; retain the lock through the write/commit. No identity reuse; do not claim absent-row locking or portable EF native locking API. |
| C: Pre-read with AnyAsync without lock, retain READ COMMITTED | Reject: deletion or update between the pre-read and guarded write leaves the same classification gap. |
| D: Always return Conflict on zero | Reject: missing identity is explicitly NotFound under the issued contract. |

Counterfactual: row exists at check with version 6, caller expects 5. Guarded update affects zero; a competing deletion commits before lookup; later AnyAsync=false cannot diagnose the earlier stale version. In C, row exists at pre-read, then is deleted before guarded update; the pre-read cannot establish presence at the update check. B moves the declared check into the coordinated read and prevents a competing change of the observed existing row until the transaction releases it. It does not report a counterfactual statement-time state from the original algorithm. Grade remains unchanged within the stated execution context.

**Future-design controls (not a regrade):**
- Ordinary authorized edit: missing at initial tracked read → NotFound; stale supplied token or concurrent deletion/modification at save → Conflict; success after commit. A configured native tracked concurrency token with correct expected-version handling and SaveChanges at the existing UoW is sufficient; accept no-change if already implemented. For the equivalent guarded set-based path, a generic unapplied result or a follow-up current-state classification is valid only if explicitly allowed by that contract. Do not force a locked read.
- Strict classification: generate such a question only when a credible consumer/domain reason mandates a coordinated observation and the question states it. Show provider, transaction, relevant writer, key lifecycle and observation point. A narrowly scoped lock is one possible solution; compare any other sufficient mechanism under the same requirements. Do not simply change isolation or add a pre-read and assume classification.
- Existing hook control: ABP-like configured stamp + verified propagation and rotation already protect tracked saves. Do not require duplicate token setup, direct DbContext bypass or raw SQL. If a bulk write bypasses that hook, explicitly ensure the equivalent policy and predicates, or choose a tracked path.
- Verification: synthetic ordered observations can falsify unlocked classification and exercise adaptive score preservation. Real provider integration would need two independent PostgreSQL connections/contexts, controlled overlaps, fresh reads, lock blocking and rollback tests; the fixture itself is not that execution evidence.

## Concurrency Token Ownership & Propagation Gate

Apply [the contextual gate](modern-persistence-practice.md#concurrency-token-ownership--propagation-gate) alongside EF Core Idiomatic Concurrency, Affected Rows Semantic Validation and Execution Context Completeness. Establish whether the requirement concerns the current command's tracked observation or a prior client representation. Distinguish token generation, propagation, original comparison, next-token generation and commit. Verify DTO/ETag transport and actual Repository/UoW or override/interceptor behavior; no mandatory client-generated value or universal version field. In a disconnected edit, test a stale client against a newly loaded tracked token; in a connected command, test competing writes after load without a client token. An existing correct check followed by native token-guarded persistence is equivalent to directly binding the expected original value in its stated scope. Never change the original grade due to later preference for another equivalent solution that was not offered.

## Concurrency token regression: AC-20261227-009 (mentor only)

Historical single-choice SD2, difficulty 1/10, EF Core 8 + SQL Server, configured database-generated RowVersion, tracked repository and same scoped DbContext/UoW, no concurrency override/interceptor, actual changed price, no outer transaction. Original requirements: reject overwrite based on stale client version; NotFound at initial lookup, Conflict for invalid version. Request includes RowVersion received from the prior server observation; the question did not require the client to generate a database token. Baseline loads fresh product, changes price, calls SaveChangesAsync, handles DbUpdateConcurrencyException, but never uses supplied RowVersion. Historical key D, selected A, incorrect 0/100, independent 1→1, next review 2026-12-28. Keep original score and state; do not replay twice or add a synthetic learner ledger entry.

| Option | Verdict under original execution context |
|---|---|
| A: Approve; EF automatically checks RowVersion | Reject: freshly tracked V2 is checked even if the client observed V1. |
| B: Require SELECT FOR UPDATE before changing price | Reject: locking the currently observed row does not by itself enforce the prior client version. Not a necessary escalation. |
| C: Generate a new RowVersion in Application Service | Reject: SQL Server owns rowversion generation, and creating a token does not establish the expected original. |
| D: Bind request RowVersion as OriginalValue of configured concurrency token in persistence | Correct: the write compares against the supplied expected V1; stale version rejects, fresh version may succeed subject to concurrent changes and commit. |

Counterfactual: client sees V1/price 100, another request commits V2/price 120, handler freshly loads V2 and sets 130; A writes against V2 and succeeds. D binds V1, write fails and leaves 120. Alternative valid implementation (not offered as an option): compare client V1 against the freshly loaded, tracked version using binary value equality, return Conflict if unequal, and keep native token-guarded save for races after load if equal. SQL Server generates the next rowversion; do not mark the database-generated property as client-mutated. The existing UoW owns commit and exception mapping. Provide minimal corrected slice only after answer.

Future question-design controls (not a regrade):
- **Connected control:** operation reads tracked version V2 in its own request, derives a domain change from current state, and does not require a prior user observation. Properly configured native SaveChanges protects against changes before save; no request RowVersion needed. If the baseline is sufficient, approve. Without configured token/other sufficient guard, a stale write after load can still fail the invariant.
- **Disconnected control:** client prior V1, current V2; DTO token, strong If-Match or equivalent authoritative server-retained expected state can convey the requirement. Reject stale input before mutation or enforce it in write predicate; a header-only pre-read without atomic guard is insufficient. For ordinary Conflict contract concurrent deletion after initial load may map to Conflict. Do not impose exact statement-time classification without business motivation.
- **Application-managed control:** same stale V1/V2 case with configured server GUID stamp. Correct ABP-like propagation plus rotation and OriginalValue policy is enough; no duplicate interceptor or manual database RowVersion needed. Omitting the expected value or overwriting it with the new stamp defeats the contract; bulk bypass needs explicit equivalent handling.
- **Business predicate control:** atomic quantity increment or eligible-state conditional transition can enforce its stated invariant without client version; do not equate this with protection against stale absolute edits. Apply affected-row semantics and current-state/replay contract.
- **HTTP control:** a strong If-Match validator for the selected representation can express expected state without a DTO RowVersion field; stale precondition maps to 412 under HTTP semantics when applicable, with appropriate normal-check ordering. Wildcard tests existence, not the exact earlier version. A fresh header comparison must still be coupled to an atomic guard. No-op and commit semantics must be explicit where required.

Tests: ordered SQLite predicate fixtures can demonstrate stale-at-load and after-load races, generation/propagation separation and grading invariance. They do not execute SQL Server rowversion, EF tracking, ABP hooks, HTTP conditional requests or real concurrent provider integration. For production evidence propose independent real connections/contexts, response-to-request round-trip, mapping/authorization, no-op policy, bulk bypass and HTTP precondition tests.

## Testability & Production Code Intrusion Gate

For testability/refactoring and other nondeterministic dependencies apply [the contextual gate](testability-practice.md) to baseline correctness, problem existence, requirement alignment, no-change, minimal necessary change and counterfactual validation. First prove whether production behavior is wrong or whether only verification of a declared property is unavailable. Replay the required cases with test-only changes or existing seams; distinguish real-clock representative cases from exact deterministic tests. Assess production API/DI cost and allow context-appropriate equivalent alternatives. Do not insert a production-only test bypass, demand a redundant abstraction, or change the testing requirement after grading. If an issued key is underdetermined, follow existing VOID and replay rules.

## Exception Handling Placement Gate

Apply [EH-01–EH-08](modern-persistence-practice.md#exception-handling-placement-gate) within the existing eight alignment rules, not a separate scoring gate. In the same supplied execution context, trace save, owning commit/rollback, failure classification and observable HTTP/message outcome. Removing a local catch while retaining an actually wired equivalent outer handler is not a counterexample to correctness; removing the unique guard or atomic transaction can be. Reject a catch-all success path even if it hides an exception. Check cancellation, relevant provider error identity, rollback/disposal and uncertain commit as applicable. Require exact outcomes only when the issued contract demands them; distinguish a mandatory behavior from an optional placement preference. If the baseline already meets the contract, no-change is valid. Do not infer unshown exception mapping; apply Execution Context Completeness and existing regrade/VOID rules.

## Exception handling placement regression: AC-20261229-002 (mentor only)

Historical SD3, multiple choice, difficulty 4/10, payment-provider webhook with stable EventId, separate request DbContexts, read-before-write check, order payment update and processed marker saved together; originally no database uniqueness guarantee for EventId. A completed handler yields 200, an unhandled technical failure yields 500. The scoped problem is concurrent deliveries of the same event, not all concurrent events against the same order.

- B (unique event identity constraint): mandatory atomic duplicate guard for the shown design; a precheck alone allows both requests to pass.
- D (identify the duplicate EventId violation and acknowledge it as success): valid observable replay behavior under the issued scope, with the winning committed marker/effect. No requirement that the catch be textually next to SaveChangesAsync.
- E (order change and processed marker in a single atomic transaction): valid required invariant, not a mandate to introduce an unnecessary manual transaction. The single relational save already supplies it under stated defaults.
- F (convert any DbUpdateException into HTTP 200): invalid; unrelated data/constraint/technical failures can leave the event unapplied. A failure response is necessary under the original contract.

Historical partial result 33.3%, exact raw SD3=4/3; independent 4→4, review 2027-01-01. Key remains B,D,E because the grading distinction is precise duplicate handling versus blanket success and omission of atomicity, not placement. The retrospective design preference supplies no reason to rescore or VOID. This fixture is not another learner attempt; do not award an additional transition or write synthetic rows.

**Counterfactual controls for future questions:**
- A local filtered catch at the save boundary and a scoped central mapping after rollback can both implement the same contract when actually wired, classified by the correct unique constraint/event and the winner is durably applied. Existing mapping is not inferred from middleware presence alone. A general error handler may correctly produce 500 for all unhandled errors but does not satisfy an explicit duplicate-200 race contract without the specific mapping.
- A failed marker insertion rolls back the losing order update in the same transaction. Removing the local catch alone does not affect database rollback; removing uniqueness or separating transactions can break the invariant. Catching all DbUpdateException does not repair either problem.
- Same-event replay identity and transaction outcome must be established before acknowledging. Different event IDs updating the same order, payload mismatches, uncertain commit, precheck staleness, deferred UoW and provider-specific error/constraint classification need explicit contracts when in scope; do not declare the snippet production-complete or change the historical score for unstated requirements.
- Synthetic Python/SQLite fixtures exercise the ordered states and equivalent placement, not EF Core/SQL Server/PostgreSQL runtime semantics, real concurrent delivery, or an actual HTTP pipeline. Real verification requires a configured provider, separate DbContexts/connections, a deterministic overlapping delivery, a named constraint, an unrelated failure, commit/rollback state and HTTP acknowledgments.

## Private Counterfactual Validation worksheet

Fill this for the actual drafted exercise; do not publish it or the source/key before the answer.

| Check | Evidence required |
|---|---|
| Explicit requirement | Actor, condition, expected observable result, relevant constraints; distinguish must-have from optional |
| Baseline | Exact relevant code/config/schema/contracts and implicit defaults, versions/assumptions, actual guarantees and scope |
| Execution context | Visible applicable caller, call sequence, lifecycle, DI scope, transaction boundary, integration code and failure flow; irrelevant dimensions scoped; alternative hidden contexts cannot change the key |
| Concrete trace | Initial state → action/interleaving/failure → final state and observation; identify which requirement fails, or record PASS |
| Proposed change | Mechanism, layer/responsibility, prerequisites, evidence; map to the exact failing requirement |
| Without change | Repeat trace with candidate removed; does the requirement still hold? |
| With change | Repeat trace; is the change sufficient, does it introduce another failure? |
| Alternatives | Repeat against every distractor, no-change and plausible alternatives; state why each fails or is less suitable given the actual criteria |
| Testability (when applicable) | Actual verification contract, dependency owner, test-only/no-change or existing seam compared with refactoring; precise boundary and independence checked, production intrusion justified |
| Key/rubric | Exactly one defensible single-choice key or exact declared multiple-choice count; open rubric accepts all justified designs; if underdetermined, revise and repeat |

Keep separate columns for business state, durability/atomicity, protocol outcomes, user-visible outcomes and observability where relevant. For architecture trade-offs a concrete workload or acceptance scenario substitutes for an executable failure; do not claim synthetic traces are measured or tested. For a baseline that passes, ask whether it is sufficient or introduce a genuine additional requirement; preserve the selected competency, difficulty, format, domain, stack and rotation. For issues/PRs, reproduce the relevant conditions, not just the proposed patch; keep evidence provenance and fallback as required by repository-driven practice. Do not fabricate a failure or assume a missing snippet implies absent implementation.

## Mentor-only regression cases

These are synthetic validation fixtures, not live questions or learner records. Reject the invalid question/key, accept the corrected goal/key relationship. Do not recycle them verbatim or expose the answer before an attempt.

### BE — AC-20261225-003: EF Core RowVersion / SaveChangesAsync / exception handling

Scope: SQL Server relational EF Core provider, default automatic transaction behavior enabled, tracked stock row with correctly mapped store-generated `[Timestamp] byte[] RowVersion` concurrency token, two independent contexts, each loads the same last unit, updates that stock row and adds its reservation using the **same** `SaveChangesAsync()` call. No separate commit, external side effect, disabled transaction or retry that bypasses the invariant. A stale update throws `DbUpdateConcurrencyException`; the failed save's changes are rolled back. The requirement is database atomicity/no oversell; HTTP 409 is allowed, not mandatory.

- **Reject:** key D (add only a catch for `DbUpdateConcurrencyException` and return HTTP 409) as a *necessary fix* for preventing overselling/orphan reservations. Counterfactual: without the catch, first save commits its decrement and reservation; the second detects the stale token and fails its atomic save, leaving only the winning reservation. With the catch, the same database state results; only error reporting differs. The baseline already protects the scoped invariant. Do not equate a propagated exception with a partially committed save.
- **Accept (consistency goal):** keep the baseline; explain the concurrency token and single transactional save. Do not require reload/retry/extra transaction or catch solely for this goal.
- **Accept (different API goal):** explicitly require a stale-token conflict to return HTTP 409 with a documented error body instead of the otherwise unhandled server error; assume no existing conflict mapper. A targeted exception mapper/catch is now necessary at the relevant boundary (not necessarily inside the domain service). Do not retry blindly or report success. If the API uses HTTP conditional requests, verify whether 412 is the required contract instead.
- Verification to propose: use actual SQL Server integration tests with two contexts, assert one success, one conflict, final inventory zero and exactly one reservation, then separately an API contract test for status/body. No claim that this guide executed provider tests. Recheck official EF Core documentation on [transactions](https://learn.microsoft.com/en-us/ef/core/saving/transactions) and [concurrency](https://learn.microsoft.com/ef/core/saving/concurrency) and repository evidence for the selected version during live generation. This fixture identifies a void question, not a grade or historical ledger entry.

### DB — atomic conditional update

- **Reject:** require a pessimistic pre-read lock to prevent a negative stock count when the PostgreSQL baseline already uses a single `UPDATE inventory SET available_quantity = available_quantity - 1 WHERE id = :id AND available_quantity > 0 RETURNING available_quantity` at READ COMMITTED, checks whether the row was returned, and the only required effect is that decrement. Assume all writers use this rule and the row exists. Two competing updates on one remaining unit cannot both decrement; adding a lock is unnecessary for that invariant.
- **Accept:** keep the atomic predicate under these assumptions. Or scope the exercise to a new requirement (decrement plus reservation insert committed together) and show why two separately committed statements can leave an orphan effect; use one transaction with affected-row checks. Do not conflate single-row atomicity and multi-operation atomicity.

### FE — stale response and request cancellation

- **Reject:** require AbortController solely to prevent stale results replacing current search results when every resolve/reject already checks a monotonically increasing request ID, including loading/error state, and unmount invalidates it. Old response arrives after latest: guard drops it with or without abort.
- **Accept:** retain the guard for UI correctness; if actual requirement is to stop unnecessary in-flight client fetch/response consumption, scope cancellation support explicitly and compare abort + guard. Aborting is not a server-side cancellation guarantee. Test out-of-order success/error and loading state; separately test the cancellation signal.

### API — idempotency vs response semantics

- **Reject:** require returning HTTP 200 rather than 201 to prevent a second payment when the baseline atomically enforces a scoped idempotency key, matching payload and one payment effect, and replays the stored response. Repeated request cannot create another payment merely because of status code.
- **Accept:** keep atomic deduplication. If the contract explicitly requires a distinct replay status, implement and test that observable response separately; if the baseline instead only caches a response after a separately committed payment, show crash/retry duplication and require atomic coordination or an idempotent downstream effect. Status code alone cannot repair it.

### Infrastructure — readiness vs rollout availability

- **Reject:** require an additional readiness probe as the sole fix for rollout availability when readiness already tests serving ability and the observed outage is due to both old replicas being removed before replacements are ready. With the extra probe the rollout policy still permits zero ready replicas.
- **Accept:** for a Kubernetes Deployment with two replicas, adequate surge capacity, existing correct readiness checks and no unrelated failure, use a rolling policy with `maxUnavailable: 0`, `maxSurge: 1` to preserve available replicas during a rollout, subject to readiness/availability semantics and graceful termination. Alternatively retain the existing configuration if it already meets the stated availability requirement. Verify rollout events/ready endpoints and request success; do not claim this guarantees availability under node failure or insufficient capacity.

## After issuance: invalidate and restore

If the key rests on a nonexistent problem, misaligned requirement, false implicit behavior or wrong unrequested adaptive difficulty, acknowledge the defect and mark the question VOID; no points, mastery count, due reset, progression or rotation credit. Do not use the learner's response as a new wrong attempt. If an incorrect grade was already applied, follow [adaptive-learning.md](adaptive-learning.md) to correct that logical attempt and replay from authoritative history plus unsaved valid attempts; do not merely invert one delta. Replace with an unseen validated question (on request/normal next flow), retaining the selected scope and corrected actual difficulty; a void replacement must not consume an extra rotation slot. Never silently change a displayed question's difficulty or treat it as an explicit override. Persist corrections only with existing consent; keep synthetic regression cases out of learner history.

## Affected rows regression: AC-20261227-006 (mentor only)

Synthetic reconstruction, not a learner ledger entry. Original SD2 single-choice exercise, difficulty 2/10: PostgreSQL READ COMMITTED; two requests update an existing product from version 5 using `UPDATE products SET price = :new_price, version = version + 1 WHERE id = :product_id AND version = :version`. All writers use the token; the exercise states that the product exists and inputs are valid. The assessed interleaving has no deletion, visibility change or other predicate; ordinary UPDATE count semantics apply. Requirements: no lost update, return Conflict for stale version, success only after a successful update and commit. The proposed handler ignores the affected row count and returns Success.

- **Original key preserved:** one update applies, the other matches zero because version is now 6. Option C (check zero and return Conflict) is sufficient in the announced scope; option B (add SELECT FOR UPDATE while retaining the existing result handling) still reports Success when no row was updated. Preserve the original incorrect verdict for B, 0/100 and original SD2 2→1 transition; do not append, regrade, or VOID the exercise solely because a broader contract has additional cases. If a future question omits decision-critical facts, apply existing clarification/VOID policy instead of assuming them after the attempt.
- **Broader contract — absent ID:** zero for an unknown ID even with a valid version input. If NotFound is required, unconditional Conflict is not sufficient.
- **Broader contract — business guard:** add a stock/status predicate; the visible row can have the expected version but fail the business predicate. Classify against documented precedence if both fail. Count alone does not identify the predicate.
- **Broader contract — deletion and follow-up race:** an UPDATE misses a stale-version row, then another transaction deletes it before SELECT. The follow-up sees absence although a version mismatch existed at the statement. Conversely, UPDATE misses an absent row, another transaction inserts/recreates the ID, and SELECT sees a row. Even a same-transaction follow-up at READ COMMITTED need not establish the original mismatch cause. If the contract describes the later observed state, the follow-up may suffice; if it requires an atomic diagnosis, use a correctly coordinated operation and define absence semantics. No requirement to expose hidden resources.
- **Approve control:** under the original scoped assumptions, checking zero and returning Conflict, with Success only after commit, is scenario-correct without extra locking. Under a broader contract that deliberately merges all guarded rejections, a generic failure can also be correct. Never label these controls universally production-ready.
- **Verification:** run `python3 scripts/test_affected_rows_semantics.py` from the skill directory for synthetic SQL/count and ordered-state regression fixtures (SQLite, not PostgreSQL concurrency evidence) and the historical grading control using the existing adaptive helper. For a real production claim propose provider-backed concurrent tests for stale versions, unknown IDs, failed business guards, deletion/recreation, follow-up reads, commit failure and authorization filtering where applicable; never claim such tests have run from these fixtures.

## Contextual persistence regression gate

When applicable, run MP-01–MP-12 from [modern-persistence-practice.md](modern-persistence-practice.md#synthetic-question-quality-regression-cases) through the existing counterfactual validation. A guarded relative write with the required transaction can already be correct without an extra token or stored procedure; a tracked token-based aggregate can also satisfy the same contract. Compare alternatives under identical requirements and reject ambiguous single-choice questions. Preserve the existing VOID restoration, independent adaptive levels and consented history rules.

## API contract regression: AC-20261226-004 (mentor only)

Synthetic reconstruction of the stated shipment cancellation requirements, not a learner ledger entry. POST /api/shipments/{id}/cancel; valid authorized ID format, application service already implements the state transition and concurrent/idempotent behavior correctly. Pending → Cancelled, already Cancelled returns success without additional side effects, Shipped/Delivered cannot be cancelled, absent shipment is a rejection. Consumer distinguishes missing and state conflicts without parsing text. No exact error status, numeric/string wire schema or response body format was mandated. Compare under this scope and [contract-aware HTTP assessment](api-contract-design.md#contract-aware-http-and-error-code-assessment-mandatory).

| Case | Accepted alternatives under this flexible contract | Reject / caveat |
|---|---|---|
| Missing shipment | 404 + stable 101 (recommended); generic 400 + distinct 101 is functionally acceptable if the contract maps business rejections to 400 | Do not insist on 404 as the only answer absent a requirement; 400 is less precise |
| Pending, cancelled successfully | 200 with result code 102 or 204 without content | 400 + 102 misreports completed success |
| Already Cancelled | 200 with result code 103 (or 102) or 204 without content; no additional durable side effect | 400 + 103 violates required replay-success response; 409 likewise |
| Shipped | 409 + 104 (recommended); generic 400 + distinct 104 under flexible rejection mapping | Do not force 409 without a requirement; no cancellation side effect |
| Delivered | 409 + 105 (recommended); generic 400 + distinct 105 under flexible rejection mapping | Same; code may also be shared for both state conflicts if consumer only needs to distinguish missing from state conflict |
| Code type | Numeric, string or hybrid, with stable documented meanings | Unstable or ambiguous identifiers, message parsing, incompatible type change; 204 with a body is invalid |
| Changed constraint | Explicit client contract requires 404/409, or HTTP If-Match precondition fails and applicable semantics require 412 | Generic 400 no longer satisfies that specific contract |
| Lost response after commit | Repeat is success with no second cancellation side effect; if exact replay required, return stored/defined outcome | No duplicate side effect does not alone satisfy an explicit success-response contract; changing 400 to 200 alone cannot fix duplicate effects in a different baseline |

Counterfactual: hold application behavior constant and compare generic 400 plus distinct codes against 404/409 plus codes for actual rejections. Both satisfy the original consumer distinction, but have different protocol precision; require exact statuses only when contract/standards do. Removing the success response for Pending or already Cancelled violates the explicit success contract even when database state is correct. Changing numeric codes to symbolic strings does not solve either failure. Do not invent a persistence defect to justify mapping changes.

Grading regression: an all-400 submission with distinct numeric codes has three acceptable rejection mappings and two invalid success mappings under this scope. Credit the valid rejection mappings; do not infer that 3/5 is an automatic 60%, nor prescribe 2/4 solely from the count. Apply the declared rubric and critical-failure anchors; where a multi-competency case was mislabeled or dimensions were not properly declared, use provisional feedback or VOID as appropriate under the existing assessment/issuance policy, not a retroactive format change. For a valid finalized attempt mistakenly graded, correct that same attempt and replay. Example for state replay only: LD2 starts 3, an original incorrect verdict gives 2 and next-day review; a justified correction to partially correct restores 3 and a three-day review from the original date, count remains one. This example does not automatically determine the actual learner's grade. Test replay with subsequent valid attempts and unaffected IDs; do not write synthetic entries to study history.

## Implementation review regression: AC-20261226-008 (mentor only)

Synthetic regression fixture for question design, not a learner grade or ledger entry. The original three-dimension notification-channel case required writing routine C# interfaces/classes. Preserve LD3 primary at its selected level, LD1 and LD4 secondary, design-case format, domain and stack; the same exercise should assess human review, not manual boilerplate. An unanswered historical exercise is not automatically wrong or VOID merely because the learner prefers review; any replacement/regrade follows existing consent, attempt and rotation rules.

Scope: in-process notification dispatch, channels must be extensible without changing NotificationService, each channel must use its own validation and retry policy, no microservice split required. Assume each sender is registered once, the registry rejects unknown channels explicitly, validation executes before retry, and supplied provider/policy contracts handle transient failures only. Delivery idempotency and other production concerns are out of scope unless required. Supply relevant implementation, DI registration and contracts; omit unrelated provider internals explicitly.

- **Reject question design:** ask to write routine interface, implementations, factory and DI registration from scratch where reviewing these would test the same LD3/LD1/LD4 evidence.
- **Accept question design:** show a simulated PR with polymorphic sender selection, per-channel validation, and one shared retry policy; ask the learner to review requirements, responsibilities, minimal corrections and three regression/acceptance tests. No solution in prompt.
- **Request changes fixture:** shared retry policy applies the same settings across all channels, despite the separate-policy requirement. Existing registry/dispatch already satisfies extension; demanding Factory, microservices or unrelated layers is not a valid blocker. Correct the scoped implementation by resolving the policy for the selected channel (or delegating it to the channel implementation); preserve existing valid selection and validation. Verify new channel registration requires no NotificationService change, each channel uses its configured validation/retry, and unknown channel behavior stays defined. Provide the complete corrected slice and configuration after grading, not before.
- **Approve control:** same proposal with correctly selected channel-specific policies and validation and all stated contracts satisfied. Accept approve/no change, even without a Factory or microservices. Optional improvements cannot be required for full credit.
- **Counterfactual:** swapping only the shared retry policy for the correct per-channel resolution removes the stated violation. Removing a hypothetical extra Factory or new microservices does not reintroduce it. A no-change answer fails only in the shared-policy case, not the valid control.
- **Assessment:** use existing LD3/LD1/LD4 rubric and transitions, no independent credit for supplied code, no penalty for declining to type boilerplate. Grade review decision, reasoning and verification evidence. Explicitly requested manual coding remains supported. Keep this synthetic fixture out of study history.

Illustrative mentor-only C# slice for the two controls (interface implementations/provider internals supplied by contract; cancellation propagation explicit). Assume a registry constructed from DI registrations rejects duplicates at startup; lookup rejects an unknown channel. A sender validates before its asynchronous send, and retry settings differ for Email and Sms. In the defective proposal the coordinator calls a single shared policy instead of the selected registration's policy; the valid control is:

```csharp
public sealed record ChannelRegistration(
    INotificationSender Sender, IRetryPolicy Retry);

public sealed class NotificationService(IChannelRegistry registry)
{
    public async Task SendAsync(Notification notification, CancellationToken ct)
    {
        ChannelRegistration channel = registry.Resolve(notification.Channel);
        channel.Sender.Validate(notification);
        await channel.Retry.ExecuteAsync(
            token => channel.Sender.SendAsync(notification, token), ct);
    }
}
```

The registry is an existing abstraction that resolves channel registrations, not a mandatory new pattern. In this fixture the sender exposes synchronous validation and asynchronous send, the policy accepts a cancellation-aware callback, and each DI registration pairs one sender with that channel's configured retry policy. The faulty variant has the same registry, validation, interfaces, and behavior except for the shared policy invocation. Assert the review decisions against these two variants, not the presence of a pattern name.


## Execution context regression: AC-20261226-010 (mentor only)

Synthetic reconstruction of the SD3 IoT/C# outbox review at difficulty 4/10, not a learner record or live question. Preserve the selected format, layer, domain and adaptive metadata. The original two-method excerpt showed `DeviceService.RegisterAsync` writing a device and outbox record in one `SaveChangesAsync`, and `OutboxWorker.ProcessAsync` selecting pending rows, publishing with a message ID, then setting `ProcessedAt` and saving. The learner needed to know how the two methods were invoked and in what order.

- **Reject question design:** isolated method bodies with insufficient caller, invocation ordering, lifetime and failure semantics to establish the required delivery behavior. Do not assume one calls the other, a poller exists, or a context is safely scoped. An answer depending on such omitted facts is not a valid key. If issued and underdetermined, VOID rather than penalize the learner.
- **Accept question design:** present both methods, their minimal integration wiring below (or a semantically equivalent explicit sequence/contract), the requirements and assumptions. Ask for approval/request changes with evidence, without identifying the intended defect. Scope: registered device and event persist atomically (R1); committed events are eventually delivered at least once after recoverable failures (R2), with stable ID and idempotent downstream effect. No exactly-once broker delivery, immediate notification, multi-worker coordination or request idempotency requirement in this fixture.

Illustrative mentor-only integration excerpt (method bodies described above; entities, provider, publisher implementation and HTTP error mapping supplied by contract, not compiled):

```csharp
// In app startup (relational provider configured, tracked queries):
builder.Services.AddDbContext<AppDbContext>(ConfigureDatabase);
builder.Services.AddScoped<DeviceService>();
builder.Services.AddScoped<OutboxWorker>();
builder.Services.AddHostedService<OutboxPoller>();

app.MapPost("/devices", async (RegisterDeviceRequest request,
    DeviceService service, CancellationToken ct) =>
{
    await service.RegisterAsync(request, ct);
    return Results.NoContent();
});

public sealed class OutboxPoller(IServiceScopeFactory scopeFactory)
    : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        using var timer = new PeriodicTimer(TimeSpan.FromSeconds(5));
        while (await timer.WaitForNextTickAsync(stoppingToken))
        {
            await using var scope = scopeFactory.CreateAsyncScope();
            var worker = scope.ServiceProvider.GetRequiredService<OutboxWorker>();
            try
            {
                await worker.ProcessAsync(stoppingToken);
            }
            catch (TransientDispatchException)
            {
                // Retry pending records on a later tick, with a fresh scope.
            }
        }
    }
}
```

Contract for this synthetic slice: the endpoint awaits registration in a request scope; HTTP success follows the transactional save. The worker is triggered independently by the hosted poller, not called by the endpoint. The single poller awaits each batch and uses/disposes a fresh DI scope and DbContext each tick, not the request context. Assume read-committed visibility, EF relational automatic transactions enabled, tracked pending rows, bounded fair batches, stable persisted event ID, atomic registration write, durable broker acknowledgement before marking processed, and a consumer with durable atomic deduplication of the effect by event ID. Publish and processed-state save are not in the registration transaction. Publisher and transient DB failures surface as TransientDispatchException in this scoped example (except cancellation); assume eventual dependency recovery, restart after termination, and no permanent poison messages. Unhandled failures stop the loop and are recovered by the stated restart policy; cancellation stops it. The omitted publisher registration is compatible with the scoped worker and its contract. Do not imply the code alone enforces these external assumptions.

Normal trace: endpoint → RegisterAsync → atomic device/outbox commit → HTTP success; a worker tick may begin before or after commit (even before HTTP success). A pre-commit poll cannot see the uncommitted row; a later poll retrieves it → durable publish acknowledgement → mark processed → worker save. There is no mandatory ordering between HTTP return and polling. Failure flow: registration failure rolls back both writes; publish failure before durable acknowledgement leaves the row pending; crash after acknowledgement but before processed-state commit leaves it pending and a later tick retries with the same event ID; the consumer suppresses duplicate effects. If the processed save succeeds, later polls skip that row.

- **Approve control:** with the stated wiring, guarantees and assumptions, R1 and R2 pass; do not require another transaction, synchronous call from the endpoint, or exactly-once delivery. The worker's repeated publication is allowed by R2.
- **Request changes control:** same scope and wiring, except the worker persists ProcessedAt before a confirmed durable publish. Crash between that commit and publication leaves a permanently skipped, undelivered event. Move the marker save after acknowledgement; do not change the already correct registration transaction. Show the complete corrected scoped worker and its wiring after grading; proposed integration checks should cover rollback, poll before/after commit, publish failure and crash after acknowledgement.
- **Counterfactual:** same original method bodies but no scheduled caller or a one-shot cold-start worker that never polls again: committed events may never be delivered. Or a singleton captures a request-scoped context: lifetime assumption invalid. The omitted wiring can change the review decision. Once the context is explicit, changing only marker order distinguishes the valid and defective controls; removing extra synchronous invocation does not break R2.
- **Adaptive regression:** a synthetic prior valid SD3 correct attempt on 2026-12-26 yields 4/10 and due 2027-01-02. A provisional incorrect AC-20261226-010 would reduce it to 3/10; replacing that same attempt with VOID and replaying restores 4/10, prior due date and evidence count. No rotation credit, new score, or history write; keep synthetic fixtures out of study history. An incidental clarification that does not change a defensible key is not automatically VOID.


## Structured review regression: AC-20261226-011 (mentor only)

Synthetic webhook review of the issued SD3, C#/EF Core, 4/10 exercise. This regression tests question design and scoring, not a new learner attempt. Original open review required reasoning; a bare approval correctly identified the decision but did not demonstrate the reasoning. Do not replace that historical grade with a retroactive multiple-choice score. Follow-up selections made after the explanation was disclosed are retry only. A new independent structured review must use an unseen artifact and key.

Context: each ASP.NET Core request invokes and awaits `PaymentWebhookService.HandleAsync` in its own scoped DbContext. The handler checks `ProcessedEvents.AnyAsync(EventId)`, sets an existing Payment to Paid, adds PaymentHistory and ProcessedEvent, and calls one relational EF Core `SaveChangesAsync` with automatic transaction enabled. ProcessedEvent.EventId is a primary key, history has generated identity, Read Committed, no concurrency token. Provider retries non-2xx after recoverable failures with the same EventId. Endpoint returns 200 only after handler success, otherwise 500; authentication handled, payment exists for the valid event, other mutations/external effects excluded. No requirement that all duplicate requests succeed on their first attempt. R1 = set Paid, R2 = at most one history per event even concurrently, R3 = retry can recover processing.

- **Approve control:** both requests can observe no processed event. At most one transaction can commit the same primary key; loser rolls back payment/history/processed-event writes together. On retry after winner commits, handler observes existing EventId and returns success. A failed transaction before commit leaves no marker blocking recovery.
- **Request changes control:** change only the ProcessedEvent model to use a generated surrogate PK with no unique constraint on EventId. Both requests may pass the pre-check and each commit history. The minimum required correction is atomic uniqueness on EventId within the existing transaction (or an equivalent serialization mechanism); adding a catch alone cannot prevent duplicate histories. Use a separate validated decision/reason key for this variant, not the approval key.
- **Counterfactual:** removing optional RowVersion, stronger isolation or immediate duplicate-key-to-200 mapping from the original control leaves stated requirements satisfied. Removing EventId uniqueness permits duplicate histories in the supplied interleaving. No additional code is necessary for the valid control.

Private reason fixture for the approval control (never publish the key or its count with a live question):

| Option | Statement | Key |
| --- | --- | --- |
| A | AnyAsync prevents two simultaneous requests from both passing the check. | False |
| B | The ProcessedEvent.EventId primary key prevents two transactions committing the same event ID. | True |
| C | Failure to insert the duplicate marker rolls back PaymentHistory in the same save transaction. | True |
| D | Payment must have RowVersion to satisfy R2. | False |
| E | A provider retry after successful commit sees the marker and returns success without another history. | True |
| F | Returning HTTP 200 for duplicate-key failures is mandatory to satisfy R3. | False |
| G | Failure before commit leaves no marker from that transaction; later retry can recover or observe the winning transaction. | True |
| H | Serializable isolation is mandatory to satisfy R2. | False |

For a fresh structured review, show only the two decisions and 6–10 reason statements without truth labels, with no required count, selection cap or intermediate feedback. In this synthetic key Approve + B,C,E,G earns 100/100; Approve + B,C,E earns 81.25% (display 81.2 with Python rounding), partially correct; Approve + B,C,E,G,A earns the same score, partially correct; Request Changes + exact reasons earns 75%, partially correct; Approve + explicitly none earns 25%, partially correct; incorrect decision + only distractors earns 0, incorrect. No score when either part is missing. All labels may be selected, not restricted to key size. One finalized independent result changes SD3 at most once; a retry of this disclosed fixture does not change difficulty, evidence count or due date. Other scoring and rotation rules remain unchanged. Proposed integration verification: two simultaneous requests with a real relational provider, assert single history and durable marker; inject failure before commit and retry; verify successful replay. No claim of executed EF Core integration tests. Keep synthetic fixtures out of study history.

## Testability regression: AC-20261227-020 (mentor only)

Original scope: .NET 8 + DI, `ClaimPolicy.CanSubmit(DateTimeOffset incidentAt)` compares the real UTC clock with `incidentAt.AddDays(30)` using an inclusive `<=`. Required unit tests are exactly one second before, exactly at, and exactly one second after the deadline, without real-time dependence; the method signature and business rule must remain unchanged. Treat days as the existing method's arithmetic, not a new timezone/calendar business requirement. The original options were A constructor-injected `TimeProvider`, B optional method parameter, C real `Task.Delay`, D mutable static clock.

- **Baseline:** ordinary business behavior is not inherently incorrect. With uncontrolled real time, a test computing an input from a separate clock reading cannot ensure equality at evaluation, nor exact +/- one second.
- **A:** correct under those stated constraints: use `TimeProvider.System` in production (DI registration and affected construction sites), a fresh `FakeTimeProvider` per test, and verify true/true/false before/at/after by explicit clock setting or advancement. No new test-only branch, no rule or method-signature change. Use compatible packages in the test project; code/registration examples are not claims of executed .NET tests.
- **B:** changes the specified method signature; an explicit evaluation instant can be a legitimate domain design when the signature and trusted caller contract permit it, but that is not the original requirement.
- **C:** real sleep depends on wall time and scheduling, violating explicit determinism and exactness; D's mutable static clock is unnecessary and unsafe for independently running parallel tests. Neither is a required workaround.
- **Preserve original scenario grade:** learner chose C, 0/100 (LD4 3 → 2, next review 2026-12-28 as reported in the session). This is an original-constraints mentor-only fixture, not a new history row, duplicate attempt, or permission to save. The concern about unnecessary production modification is valuable qualitative feedback. If a genuinely missing context or invalid key is later found, use the normal correction/VOID rules rather than inventing a new requirement.
- **Counterfactual A (no production change):** change the requirement to representative before/after dates only, with the existing system clock allowed under normal bounded elapsed-time assumptions. Choose incident dates far from deadline; keep the production method. Describe residual wall-clock/scheduling limitations. Do not claim exact equality or deterministic independence. A reviewer cannot block solely due to direct `UtcNow`.
- **Counterfactual B (existing seam):** application already exposes an appropriate injected clock and exact time control is mandatory. Reuse it and substitute a fixed value in tests; adding another wrapper/clock is unnecessary. If baseline already uses that seam, tests alone suffice.
- **Counterfactual C (pure domain policy):** trusted application caller supplies a business evaluation instant and the contract allows the corresponding method signature; a pure predicate with explicit time is equally testable. Preserve the actual call path, no client authority over "now", and do not duplicate the predicate in test code.
- **Counterfactual D (authoritative external clock):** expiration decided by the database; fake application time alone is not evidence. Use a verified provider test mechanism or explicitly scoped design with server-owned time, not a fake that changes only an unrelated layer.

Future questions must explicitly motivate precision and deterministic acceptance, identify existing seams/wiring or absence, permit no-change when it meets requirements, and avoid treating production refactoring for mockability as universal best practice. Preserve difficulty/format and one adaptive transition per independent attempt.

## Architecture and DI regression: AC-20261227-021 (mentor only)

LD4, single-choice, level 2/10, retail voucher expiry. Original implementation compares DateTime.UtcNow >= voucher.ExpiresAt. Required representative expired-yesterday and future-tomorrow tests, no exact boundary requirement or changed behavior. Original keyed C (test-only +/- one day), learner selected D (create IClock, SystemClock and FakeClock and mandate all services adopt it); initially 0/100, 2→1. No project-specific clock availability, DI registration or mandatory convention was stated; the PR proposal mentioned TimeProvider but did not establish its current registration/use.

- Context A: no mandated clock and direct UTC permitted; tests with ample margin (assuming bounded clock movement and UTC values) meet the stated representative verification goal. Scoped C is appropriate, D is an unjustified project-wide migration.
- Context B: an existing compatible clock is mandated for relevant business decisions; direct UTC violates documented architecture even if the representative test passes. A scoped reuse through current DI/factory is necessary; it is not offered. D still imposes a new/global abstraction, A falsely claims direct UTC cannot be unit-tested, B introduces test-only behavior. The original forced-choice key can change from C to no valid option.
- Context C: DI is present but clock injection is just a recommendation; C can remain defensible. Existence of DI or a native TimeProvider type alone does not mandate either local injection or architecture-wide refactoring. If already registered and suitable, reuse can be beneficial without forcing it as a universal rule.

**Resolution:** because this is a practical best-review question and the missing decision-critical architecture/consistency context changes whether C is sufficient, mark the original AC-20261227-021 attempt VOID (N/A, not D correct; no score). Do not add a convention retroactively or penalize the learner for ambiguity. Correct the original logical attempt in session state; replay valid evidence. In the known session, prior valid AC-20261227-020 LD4 incorrect remains 3→2, due 2026-12-28; VOID restores LD4 2/10 and that due date, no evidence/rotation credit for 021, no duplicate transition. If other valid attempts exist, reconcile and replay instead of subtracting/adding a delta. The current ledger does not contain 020/021 at inspection; preserve it unchanged, do not publish synthetic rows or infer save consent. Offer an unseen replacement at restored level with the same selected scope per existing adaptive rules.

Use [Existing Architecture & DI Convention Check](testability-practice.md#existing-architecture--di-convention-check) within baseline correctness, execution context, counterfactual alignment and minimal necessary change. Future fixed variants must state actual convention/registration and semantics before issuing, include the scoped reuse option when appropriate, and not manufacture a mandatory rule solely to force injection. Retain AC-20261227-020 and all earlier gates.

