# Problem–Solution Alignment Gate

Mandatory for every Architecture Coach exercise, replacement and full-stack phase, across DB, BE, FE, API, E2E and infrastructure. This is an additional semantic gate inside the [Production-Grade Quality Gate](production-grade-question-design.md), after [repository-driven research](repository-driven-practice.md). It does not modify the existing eight production rules, eight research rules, competency IDs, scoring, format or rotation. Not applicable to CPSA-F.

## Eight mandatory rules

1. **Baseline Correctness.** Analyze the exact baseline as written (including supplied constraints, implicit guarantees, configuration, callers and omitted contracts). Establish what works and what does not before proposing changes. Do not treat a missing best-practice pattern as evidence of a defect.
2. **Problem Existence.** Demonstrate a reachable failure, unmet requirement or measurable trade-off with a concrete trace, input, interleaving, test or documented semantics. If the baseline already meets the requirement, retain it; never manufacture failures. For greenfield work, establish an explicit unmet requirement and compare feasible minimal designs rather than inventing existing code.
3. **Framework Implicit Behavior.** Account for framework/runtime/database guarantees, default transaction boundaries, optimistic locking, cancellation, caching, retries, reconciliation and error propagation where relevant. Verify stack/version/provider/configuration using inspected code/tests and authoritative documentation or explicitly scoped stable assumptions; do not generalize guarantees beyond their actual boundary.
4. **Requirement–Answer Alignment.** Map every keyed answer or rubric expectation to a stated functional or measurable quality requirement. Distinguish existence, prevention, detection, recovery and reporting of a failure. A change that only improves a different quality is not a necessary fix for the stated requirement.
5. **No-change Alternative.** When a supplied baseline already satisfies the stated goal, include a defensible keep-as-is option (or accept it in open answers); alternatively rewrite the question around a real, stated unmet requirement. Do not force a change merely to make a quiz. For multiple choice, preserve the required count and format by revising scope or alternatives, not by inventing additional correct options.
6. **Minimal Necessary Change.** Prefer the smallest sufficient change under the actual constraints, including no change. Additional mechanisms may be worthwhile for explicit goals but must not be graded as mandatory by default. Compare idiomatic alternatives, costs and prerequisites; if multiple changes are equally sufficient, make the selection criteria explicit or accept alternatives.
7. **Counterfactual Validation.** Remove the alleged required fix, leave everything else as specified, and replay the same normal/failure traces. If the requirement still holds, the fix is not necessary. Add the fix and test whether the failure truly disappears without violating another requirement. Validate each option independently (and required combinations for multiple choice); distinguish sufficient from necessary and reject ambiguous keys.
8. **Responsibility Separation.** Identify who owns invariants, atomicity, side effects, domain decisions, conflict mapping, UI presentation and operational recovery. Do not substitute exception handling, HTTP error mapping, logging, client validation or monitoring for actual correctness guarantees; conversely do not demand persistence changes just to improve API or UI behavior.

## Private Counterfactual Validation worksheet

Fill this for the actual drafted exercise; do not publish it or the source/key before the answer.

| Check | Evidence required |
|---|---|
| Explicit requirement | Actor, condition, expected observable result, relevant constraints; distinguish must-have from optional |
| Baseline | Exact relevant code/config/schema/contracts and implicit defaults, versions/assumptions, actual guarantees and scope |
| Concrete trace | Initial state → action/interleaving/failure → final state and observation; identify which requirement fails, or record PASS |
| Proposed change | Mechanism, layer/responsibility, prerequisites, evidence; map to the exact failing requirement |
| Without change | Repeat trace with candidate removed; does the requirement still hold? |
| With change | Repeat trace; is the change sufficient, does it introduce another failure? |
| Alternatives | Repeat against every distractor, no-change and plausible alternatives; state why each fails or is less suitable given the actual criteria |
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
