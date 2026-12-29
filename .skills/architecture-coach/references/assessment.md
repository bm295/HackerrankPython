# Assessment and progression

## Score the submission, not the technology choice

Before a longer case, select 3–5 applicable competency IDs (one primary); for a short essay or choice question select one primary competency ID; for an architecture review select 1–5 relevant IDs including one primary from competency-map.md. Use each as an equally weighted dimension. Specify the expected artifact or reasoning (not the solution) for each. Do not change assessed dimensions after seeing the learner's answer. Additional strengths and gaps are qualitative. If the case is already underway without a declared rubric, make feedback provisional and agree dimensions before the next attempt.

Each open-ended dimension (short essay or longer case) uses an integer score (apply relevant criteria scaled to the requested depth):

| Score | Anchor |
|---|---|
| 0 | Missing, contradicts the stated requirement or demonstrably incorrect; when the exercise is finished and the required evidence was omitted |
| 1 | Recognizes a relevant concern or pattern but reasoning/design is vague, unsupported, or has a consequential defect |
| 2 | Plausible, handles the primary flow and key stated facts; major trade-off, failure or validation gap remains |
| 3 | Sound, context-specific design with trade-offs, relevant edge/failure cases and a plausible validation mechanism |
| 4 | Defensible under the stated constraints, explicitly evaluates alternatives and consequences, addresses relevant adverse cases and defines convincing measurable verification or evolution path |

Use N/A only if a planned dimension is genuinely invalidated by a clarified scenario, explain why and agree with the learner; don't hide poor results under N/A. If the submission is still in progress, report missing evidence as pending, not zero, and do not publish a final score. Credit valid designs other than the reference solution. Score a critical invariant violation under affected dimensions and flag the blocking issue; do not deduct arbitrary extra points. For finalized attempts, score = 100 × sum of dimension scores / (4 × count of scored dimensions); round to one decimal for display, retain raw scores for comparisons. Example: 3,2,4,1 on four axes = 62.5%. Grade choice questions by the dedicated rules in adaptive-learning.md (raw score may be fractional). Use the same 0–4 score scale for competency mastery. For open-ended dimensions, 3–4 = correct, 2 = partially correct, 0–1 = incorrect. For an overall open-ended verdict, all scored dimensions correct = correct, all incorrect = incorrect, otherwise partially correct. A critical invariant failure sets the affected dimension to 0–1 with evidence. Difficulty changes use each dimension's verdict independently, not the overall case verdict.

## Assess implementation review under the existing rubric

For an AI-agent-style simulated submission, grade the learner's own review evidence, not the supplied code. Choice scoring remains unchanged; in open questions use the already declared competency dimensions and 0–4 anchors. Accept reasoning, precise review comments, approval/request-changes decisions, annotated artifacts, acceptance criteria and verification plans without requiring boilerplate or syntax when manual coding is not explicitly requested. Require correct approval when the implementation meets the requirements; penalize unjustified blockers only when they undermine the assessed competency. Trace findings to mandatory requirements, classify blockers versus optional improvements, and evaluate the smallest sufficient correction and relevant regression checks. A different valid pattern or implementation is not a defect. No new review score, AI competency or automatic credit for an AI-generated answer.

Before final grading, verify that the applicable Execution Context Completeness Gate was satisfied in the issued task, not supplied only in the answer key. Review evidence may identify an underdetermined caller, call sequence, lifecycle, DI scope, transaction boundary, integration code or failure flow. Clarify neutrally if semantics were already established; if a missing decision-critical fact changes the possible verdict or undermines the evidence, VOID and replay via adaptive-learning.md without penalizing the learner. Do not retroactively require an unshown call path or implementation. No additional scoring dimension.

After a finalized attempt, explain why the decision is justified, identify actual failed/fulfilled requirements, and include the complete corrected scoped implementation (or equivalent technical artifact) when necessary, with relevant tests or test plan and explicit execution limits. Preserve working code when no change is needed. Withhold the correction and answer key until the attempt or an explicitly requested walkthrough. Calibrate the same existing rubric to the selected difficulty: deeper failure reasoning and evidence, not more code to type.

## Assess Review Decision + Reasoning Selection

For the explicitly issued structured variant in the existing focused single-competency review format, score the learner's two finalized selections together; this is not a new competency or independent reasoning score. Keep the ordinary choice formulas and open 0–4 anchors unchanged for all other formats. The learner need not write prose or code to earn full credit in this variant.

Let D = 1 for the correct decision (Approve or Request Changes), otherwise 0. Let K be the private number of correct reasoning options (at least one correct and one distractor among 6–10); TP is selected correct options, FP is selected distractors. Deduplicate case-insensitively.

- Reasoning fraction R = max(0, (TP − FP) / K). Omitted reasons earn nothing; wrong choices subtract equally; no negative reasoning score.
- Overall fraction S = (D + 3 × R) / 4; display 100 × S as score and retain 4 × S as exact raw competency evidence (/4). Decision is worth 25%, reasoning 75%. Full score only if decision correct and selected set exactly equals key.
- Verdict: exact decision and reasoning set = correct; otherwise positive S = partially correct; S = 0 = incorrect. Use the exact-match choice-style verdict, not rounded points or the open essay integer anchors. In particular even 75% with wrong decision cannot increase difficulty. Apply the existing per-ID transition and due-date rule once.
- No announced K, selection limit or target count; a finalized empty selection gets R=0, whereas an absent selection or missing decision stays pending and earns no score/transition. Clarify unknown labels, ambiguous or unfinalized submissions. If the learner explicitly skips, use existing skip policy. Collect both parts without any feedback or clues before final submission.
- After submission disclose expected decision, every reason's validity and rationale, selected/omitted/wrong options, exact composite score and appropriate minimal implementation/verification. If baseline valid, retain it. For a defective review, provide the corrected scoped artifact. Do not count AI-provided reasons as learner-written evidence; selection is the assessed behavior.
- Keep earlier attempts governed by the format originally issued. AC-20261226-011 follow-up reasoning after the key was revealed is a retry, never a retroactive regrade or second independent transition. Use the existing VOID/correction and consent rules when genuinely applicable.

## API contract evidence (when relevant)

Use [api-contract-design.md](api-contract-design.md) to identify evidence under the already declared competency dimensions. LD2: behavior, resource semantics, invariants and explicit error/conflict cases; SD2/SD3: concurrency, atomic replay, partial/async failure and recovery; SD4: bounded work, access pattern and measurable cost; LD4: consumer/provider compatibility and negative tests; AR3/AR4: alternatives, observable compatibility, staged changes and rollback. Reward justified alternatives, not a checklist of technologies. An unhandled duplicate side effect or lost update is a critical invariant failure only when the stated requirement makes it one. Apply the existing 0–4 anchors and choice scoring unchanged; never add a domain or API-specific score. For domain rotation, report breadth separately; no penalty for an unfamiliar domain beyond the actual answer quality.

## Full-stack and implementation evidence

Read [fullstack-practice.md](fullstack-practice.md). Grade the existing declared competency with these same anchors for code, debugging and refactoring: observable correctness/invariants, relevant errors/concurrency, responsibilities and dependencies, trade-offs, regression tests and measurable verification as appropriate. Accept SQL, backend and frontend code or design evidence within scope. No separate layer/language/method score, new competency or difficulty transition. Identify compile/test failures only when observed or demonstrable; distinguish proposed tests from executed tests. A sequence phase is a separate question and must supply new evidence; dependent answers that repeat the coach’s disclosed solution are assisted, not independent.

## Database engineering evidence

Use [database-engineering.md](database-engineering.md) for DB topic-specific evidence and version-appropriate artifacts. Score the declared existing competency only: diagnosis supported by plan/metrics, invariant and transaction correctness, migration compatibility/recovery, read/write trade-offs and measurable verification as relevant. Numerical estimates and simulated plans are not measured performance; distinguish actual tests from proposed ones. Topic/engine descriptive progress must not affect difficulty or independence.

## Evidence and attempt handling

- Independent: first completed submission without a solution, substantive hint, copied answer, or AI-generated design; qualifying evidence only. Neutral clarifications and restatement of requirements are fine.
- Assisted: completed with substantive hints or collaborative implementation; give same rubric but exclude from independent mastery.
- Retry: revised after feedback or solution; score separately with parent attempt ID; preserve first attempt and exclude from independent mastery. A later unseen variant may be independent.
- Walkthrough: no learner attempt; teach, no numeric mastery score.
- Unresolved: unclear answer or incomplete artifact; ask for missing evidence or provide provisional feedback only.
- A mistaken evaluation can be corrected with explanatory note and original attempt ID; do not add a new independent attempt.
- VOID: a defective/misaligned question or unrequested wrong difficulty is not learner evidence. No score, independent count, due date reset or coverage credit. If already graded, correct the same attempt with consent where persisted and replay all valid evidence per adaptive-learning.md. Do not mark a valid no-change answer wrong merely because it differs from the intended fix.

## Progress view

For each of 15 competency IDs, show number of eligible independent case attempts; rolling score (mean of most recent five distinct eligible raw scores (including fractional choice and structured review scores) × 25); difficulty range; band and evidence. A single case may assess several competencies, but count at most once per competency per independent case. Never average missing data as zero. Use chronological session/attempt order; exclude retries, assistance, walkthroughs and duplicate IDs.

Bands are coaching heuristics, not pass probabilities:

- Fewer than 3 independent cases or fewer than 2 distinct scenarios: Insufficient evidence (show raw evidence).
- Otherwise: below 50% Needs foundation; 50–69.9% Developing; 70–84.9% Practitioner; 85–100% Strong, subject to the following guard.
- Report Strong at difficulty 6+ only when at least 3 recent independent cases assess that competency at 6+ across at least 2 scenarios and their mean is at least 85%; otherwise qualify Strong as limited to the demonstrated difficulty range. Do not call it architect readiness.
- Flag low evidence confidence below 5 cases; even with 5+, avoid generalizing narrow case coverage. Show tracks separately, weakest high-priority dimension, current limits and concrete next step. No overall readiness percentage.

Use case-level normalized grades for the session and descriptive layer/language/stack recent-five summaries only, not an overall mean across overlapping dimensions or layer mastery. Coverage is separate from competency evidence. Never claim that completing this roadmap grants a credential.

## Adaptive progression and retention

Use [adaptive-learning.md](adaptive-learning.md) as the single source of truth. Apply transitions immediately and independently for each assessed competency, after each finalized independent question; never wait for two consecutive attempts or use a global track score to change a level. For assisted attempts, retries, walkthroughs, skipped, void and unresolved items, no independent level change or review-date reset. Keep score and difficulty separate; mastery bands describe demonstrated evidence, not the current challenge level.

## Expected history row (only when allowed)

Use the ledger schema in adaptive-learning.md and the root ARCHITECTURE_STUDY_HISTORY.md. Never store raw question text or learner submissions, or infer evidence from unrelated exercises. The original independent attempt remains intact on a retry. Record grading corrections explicitly and replay transitions; don't append a second independent result.

## Contract-aware scoring and correction

For API exercises apply [contract-aware HTTP and error-code assessment](api-contract-design.md#contract-aware-http-and-error-code-assessment-mandatory). Separate explicit requirements and protocol obligations from preferred conventions; credit a stable numeric/string/hybrid mapping when allowed. A generic 400 with distinct codes can be a functionally acceptable mapping for real client-side business rejections in a flexible contract, although 404/409 are more precise. Do not treat 400 as successful merely because a body contains a result code when the scenario requires a successful HTTP response. Grade idempotency effects and the promised replay response separately. Explain exactly which requirements remain unmet, not how many answers differ from a model solution. Apply the existing integer anchors, including consequential/critical defects, without converting a row tally into a new rubric. A one-competency compact mapping task is normally a short essay, not a 3–5 dimension design case; declare the correct format before issuance, never add dimensions after submission. If a defective issued format or missing rubric prevents valid scoring, use provisional feedback or VOID per the existing rules.

On a grading challenge, re-read the original prompt, answer and declared rubric without adding constraints; mark each differing convention as accepted, recommended, or a specific requirement violation with rationale. Re-evaluate the original raw dimension score and verdict, explain changes (or why unchanged), preserve the original question/attempt ID and completion date, and replay the reconciled valid evidence including later attempts. Distinguish correction of a valid grade from VOID of an invalid question and a post-feedback learner retry. Do not infer a score from a synthetic example. Disclose provisional vs final status; persisted history corrections still require existing consent, a fresh version, and conflict reconciliation.

## Testability and production intrusion assessment

When the chosen competency/format assesses testability or deterministic behavior, re-read the original precision, real-time independence, architecture and API compatibility requirements and apply [Testability & Production Code Intrusion Gate](testability-practice.md). Separate a production defect from a verification gap. Accept keeping production code when test-only changes prove the actual contract; do not penalize a different supported seam in open answers or force a refactor merely for mocking. For exact deterministic boundaries do not credit a real-clock test solely because it usually passes. In feedback, label test assertions versus executed tests, compare production/caller/DI costs and identify optional improvements. If options are equivalent or a missing precision/compatibility assumption undermines the issued key, use existing VOID/replay; no retroactive constraint or new scoring dimension. Preserve AC-20261227-020's original valid grade and history consent rules.

### Existing Architecture & DI Convention Check

For dependency/refactoring review, enforce [Existing Architecture & DI Convention Check](testability-practice.md#existing-architecture--di-convention-check): apply only the architecture and contract that the issued question established; distinguish verified mandatory convention from preference and unknown context. No-change can satisfy representative tests yet fail a stated architectural contract; local reuse of an existing compatible clock can be the smallest sufficient overall change. Do not award correctness for a new global abstraction solely because the learner prefers DI. If the omitted architecture makes the best-review key underdetermined, VOID/replay the original attempt (AC-20261227-021) rather than regrading against a fabricated rule; valid original AC-20261227-020 stays unchanged. No new scoring dimensions or history changes without consent.

## Exception handling placement assessment

When applicable, apply [Exception Handling Placement Gate](modern-persistence-practice.md#exception-handling-placement-gate) before key validation, grading and corrected code. Grade the issued observable contract: precise duplicate/conflict/technical outcome, atomicity, commit/ack timing and actual handler wiring. Accept a functioning existing Repository/UoW, override/interceptor, application pipeline, boundary handler or local catch when equivalent under the stated requirements. Absence of a local catch is not a defect by itself; catch-all success is not equivalent to exact duplicate acknowledgment. Do not require an additional manual transaction for an already atomic single save. On challenge, re-read the original scope and apply the existing correction/VOID/replay process, not a new scoring scheme. AC-20261229-002 remains partial (33.3%, SD3=4/3) under its recovered contract; no second independent transition. State verification limitations.
