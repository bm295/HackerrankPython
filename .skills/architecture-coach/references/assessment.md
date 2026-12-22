# Assessment and progression

## Score the submission, not the technology choice

Before the attempt, select 3–5 applicable competency IDs from competency-map.md. Use each as an equally weighted dimension. Specify the expected artifact or reasoning (not the solution) for each. Do not change assessed dimensions after seeing the learner's answer. Additional strengths and gaps are qualitative. If the case is already underway without a declared rubric, make feedback provisional and agree dimensions before the next attempt.

Each dimension uses an integer score:

| Score | Anchor |
|---|---|
| 0 | Missing, contradicts the stated requirement or demonstrably incorrect; when the exercise is finished and the required evidence was omitted |
| 1 | Recognizes a relevant concern or pattern but reasoning/design is vague, unsupported, or has a consequential defect |
| 2 | Plausible, handles the primary flow and key stated facts; major trade-off, failure or validation gap remains |
| 3 | Sound, context-specific design with trade-offs, relevant edge/failure cases and a plausible validation mechanism |
| 4 | Defensible under the stated constraints, explicitly evaluates alternatives and consequences, addresses relevant adverse cases and defines convincing measurable verification or evolution path |

Use N/A only if a planned dimension is genuinely invalidated by a clarified scenario, explain why and agree with the learner; don't hide poor results under N/A. If the submission is still in progress, report missing evidence as pending, not zero, and do not publish a final score. Credit valid designs other than the reference solution. Score a critical invariant violation under affected dimensions and flag the blocking issue; do not deduct arbitrary extra points. For finalized attempts, score = 100 × sum of dimension scores / (4 × count of scored dimensions); round to one decimal for display, retain raw scores for comparisons. Example: 3,2,4,1 on four axes = 62.5%.

## Evidence and attempt handling

- Independent: first completed submission without a solution, substantive hint, copied answer, or AI-generated design; qualifying evidence only. Neutral clarifications and restatement of requirements are fine.
- Assisted: completed with substantive hints or collaborative implementation; give same rubric but exclude from independent mastery.
- Retry: revised after feedback or solution; score separately with parent attempt ID; preserve first attempt and exclude from independent mastery. A later unseen variant may be independent.
- Walkthrough: no learner attempt; teach, no numeric mastery score.
- Unresolved: unclear answer or incomplete artifact; ask for missing evidence or provide provisional feedback only.
- A mistaken evaluation can be corrected with explanatory note and original attempt ID; do not add a new independent attempt.

## Progress view

For each of 15 competency IDs, show number of eligible independent case attempts; rolling score (mean of most recent five distinct eligible raw scores × 25); difficulty range; band and evidence. A single case may assess several competencies, but count at most once per competency per independent case. Never average missing data as zero. Use chronological session/attempt order; exclude retries, assistance, walkthroughs and duplicate IDs.

Bands are coaching heuristics, not pass probabilities:

- Fewer than 3 independent cases or fewer than 2 distinct scenarios: Insufficient evidence (show raw evidence).
- Otherwise: below 50% Needs foundation; 50–69.9% Developing; 70–84.9% Practitioner; 85–100% Strong, subject to the following guard.
- Report Strong at difficulty 6+ only when at least 3 recent independent cases assess that competency at 6+ across at least 2 scenarios and their mean is at least 85%; otherwise qualify Strong as limited to the demonstrated difficulty range. Do not call it architect readiness.
- Flag low evidence confidence below 5 cases; even with 5+, avoid generalizing narrow case coverage. Show tracks separately, weakest high-priority dimension, current limits and concrete next step. No overall readiness percentage.

Use case-level normalized grades only for the session, not an overall mean across overlapping dimensions. Never claim that completing this roadmap grants a credential.

## Adaptive progression and retention

- Start at difficulty 3 with no evidence. For the same track: after two independent finalized cases scoring at least 75%, with no assessed dimension below 2 and no critical blocking issue, move up one difficulty within 1–10. After two independent cases below 50% or repeated critical failures, narrow scope and move down one. Otherwise keep level.
- Schedule a suggested follow-up after 1 day for scores 0–1, 3 days for 2, 7 days for 3, 14 days for 4; each is a suggested review date, not an automated reminder. Explicitly state if dates were not saved. Use the user's local date.
- Choose the earliest due weak competency first, then alternate tracks with insufficient evidence. For a review, vary domain or constraints. If a learner solves the same recalled case immediately, classify it retry, not new evidence.
- For each gap, give one small actionable drill and one transfer case later; avoid generic reading lists. If time is limited, give the critical drill first.

## Expected history row (only when allowed)

Use a concise table row: case ID; attempt ID including retry parent if applicable; local date; track; broad scenario category; difficulty; status; rubric raw scores as ID=integer pairs; normalized score or N/A; brief abstract misconception/validated strength; next practice and next review date. No original question text, private context, code, or raw submission. If cases share an ID by mistake, reconcile before recording. Never include personal judgments unsupported by the submission.

Example (synthetic only; never put it in real history): a learner scored SD2=3 SD3=1 SD5=2 on an independent D5 case: 50.0%; prioritize SD3; revisit in 1 day. Two higher-scoring retries improve learning but not the independent mastery count.
