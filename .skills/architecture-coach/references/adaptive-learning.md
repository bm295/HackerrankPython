# Adaptive learning protocol

## Question generation and response

Ask one original question at a time. Maintain active question ID, type, primary competency, assessed competency IDs, difficulty, scenario fingerprint/category, domain ID (see domain-rotation.md), key or scoring criteria and response status in conversation. Never expose the key before a final attempt. If the question cannot be recovered (e.g. a new chat with only the progress ledger), do not grade a bare answer; ask for the question or start a new one. Do not persist active question keys or raw text in the public repo.

| Type | Format | Grading |
|---|---|---|
| Single choice | Exactly four options A–D, exactly one correct, empty checkboxes | Exact selection: 100 if correct, otherwise 0 |
| Multiple choice | 4–6 options A–F, 2 or more correct and at least one distractor; state required count K | Rule below |
| Short essay | One focused reasoning task, one competency | Open-ended 0–4 rubric |
| Design case | Realistic scenario, 3–5 competencies including primary | Open-ended 0–4 per dimension |
| Architecture review | One concrete design-review question, 1–5 competencies declared before attempt | Open-ended 0–4 per dimension |

For multiple choice, deduplicate selected labels; parse case insensitive and allow commas/spaces. For a finalized answer let TP = number of chosen correct options and FP = number of chosen distractors, K = required number of correct choices. Score fraction = max(0, (TP − FP) / K); score /100 = fraction × 100; competency raw /4 = fraction × 4. Exact set match = correct; non-exact and fraction > 0 = partially correct; fraction = 0 = incorrect. No negative score. If count is wrong but the learner clearly submits a final set, grade it as submitted and explain count mismatch; if unclear, ask once before grading. Reject unrecognized labels and ambiguous answers, not valid wrong choices. Single choice with multiple labels is ambiguous/invalid; clarify, don't score. A deliberate skip is not evidence. When a question is ambiguous/defective, void the attempt, explain and replace without progression. For essays/cases use assessment.md; score raw and normalized without using rounded display values to determine verdict.

After answer show verdict, score (/100, one decimal if necessary), correct option(s) or rubric, brief explanation including why other options fail or what is missing, and actual competency level change(s). Give a compact takeaway. Do not treat a partial multiple-choice guess as a fully correct answer even if its percentage exceeds an essay threshold.

## Per-competency state and transition

For each of the 15 IDs in competency-map.md, maintain current difficulty D (integer 1–10, default 3), number of independent finalized attempts, last result, raw rolling evidence, last attempt date, and due review date. The level is the difficulty for the next question targeting that ID, not a percentage or official readiness rating.

On an independent finalized answer, for each scored competency individually:
- Correct: D_next = min(10, D_before + 1)
- Incorrect: D_next = max(1, D_before − 1)
- Partially correct: D_next = D_before
- N/A, unfinished, skipped, assisted, retry, walkthrough, void: no change to D, independent count or scheduled review.
- Set due review to answer date + 7 calendar days (correct), +3 (partially correct), +1 (incorrect), using learner local date. Dates are suggestions for future sessions, not scheduled reminders.

For choice questions apply the question verdict to its single primary ID. For short essays and cases apply each raw dimension's verdict (3–4 correct, 2 partial, 0–1 incorrect); keep unaffected competency levels intact. For longer cases use primary competency's current level for the case; secondary IDs still transition from their own stored level. If explicitly requested difficulty overrides the primary's stored level, use the actual requested level as D_before for primary on that independent attempt only, record the override; secondary IDs use their existing levels. Explicit overrides never silently reset all competencies.

A finalized independent question transitions exactly once, even if the user repeats the same answer, logs it later or reopens the conversation. Correct a mistaken grade in the same logical attempt (retain correction note), replay all subsequent independent transitions in ledger order using the original overrides, not a second delta or a new attempt. A revised solution after seeing feedback is a retry; a genuinely unseen variant can qualify as independent. On scoring, show the resulting next level for every assessed competency.

## Choose the next question

Use the latest consented saved ledger and unsaved current-session evidence, deduplicated by question/case ID + attempt ID. If read fails, disclose the limitation; never present an unknown prior level as confirmed. The selection is deterministic given the available evidence and overrides:

1. Respect requested topic/track/type/difficulty; restrict the candidate IDs to that scope. If the last independent question was incorrect or partially correct, target its weakest affected competency for one unseen remediation question at its updated level (incorrect before partial; lower raw score then ID as tie-break); after one immediate remediation, proceed to the normal due/breadth order even if it is missed again. Tag the question selection as remediation and store that tag in the ledger so a resumed session does not repeat this immediate-remediation step. If a due review exists in another competency, resume it after this one remediation. A "next" with no explicit scope keeps the current scope only when the user requested a sustained track/topic session; otherwise consider all IDs.
2. Prefer due reviews (due date on/before today), earliest due first, then incorrect before partial before correct, then fewer independent attempts, then ID. Use a materially new scenario and test retrieval rather than recognizing an old answer.
3. If no due reviews, prefer unseen competencies, rotating the three tracks when unrestricted (system design, software design, architecture); within eligible track use competency ID order. After breadth coverage, prioritize lower mean of the last five independent raw competency scores, then fewer attempts, then oldest last attempt, then ID. Insufficient data is not zero mastery.
4. Use selected ID's current level (default 3). Do not make review questions inherently easier unless the level or an explicit request says so. Correct answers increase the future difficulty in that competency even if another competency is chosen next.
5. Honor explicitly chosen format; for quiz-only mode alternate single and multiple choice, beginning with single, using the same competency selection; otherwise for mixed practice use a repeating ten-question cycle: single, multiple, essay, single, case, multiple, essay, single, review, case. This targets 30% single, 20% multiple, 20% essay, 20% case, 10% review. Count previously issued mixed-mode *new* questions (exclude retries, void replacements, and explicit-format drills; use available saved finalized evidence plus active conversation if issuance history is unavailable). Remediation may use a shorter format if that helps isolate the error; an explicit type always wins. No need to meet percentages in a small session.
6. After steps 1–5 choose a domain using [domain-rotation.md](domain-rotation.md), subject to explicit learner scope. The domain selector never alters the selected competency, level, review date, or type. Then generate a new ID and sufficiently distinct scenario. If the last answer was correct and the user explicitly wants to continue on the same competency, apply its higher level immediately. Explain selection briefly after grading or when asked, not with hints embedded in a question.

## Persist and resume

Ask for one-time or ongoing permission to save anonymized study data, naming the repository/branch and noting it is public if known. With approval to save, read the latest ARCHITECTURE_STUDY_HISTORY.md version before each write and append exactly one finalized attempt if absent. Ongoing consent authorizes routine study-history entries only until withdrawn; never assume it across conversations without evidence. Keep domain metadata in the existing scenario-category cell; do not store unanswered questions solely for rotation or backfill unknown historical domains. Store session state in chat when no write is authorized/available; report accurately, no false saved claim. Never log raw answers, questions, secrets, private code or personal/project identifiers.

The canonical history is an append-only-in-normal-use ledger, not a manually maintained aggregate. Each row follows the root table columns: question/case ID, attempt ID (retry parent if relevant), local date, track, broad non-identifying scenario category (prefix new rows with `domain=<stable-id>; ` per domain-rotation.md; legacy untagged rows remain valid), type, selection tag (mixed/dedicated format plus remediation/due/breadth/explicit reason), primary ID, question difficulty, status, raw competency scores (/4), overall verdict, normalized score (/100), per-ID transitions including before→after and verdict (mark explicit overrides), per-ID next review dates, next recommendation, concise lesson/correction. Status = independent / assisted / retry / walkthrough / skipped / void / unresolved; only finalized, scored independent rows count. Keep original independent score on retries. On regrade, correct the original record with an explicit correction note and recompute later derived transitions; preserve unrelated rows and don't write if latest file version conflicts without reconciliation. Blank/N/A for ungraded fields. Escape table pipes. Retain raw fractions for multiple choice (e.g. SD3=4/3); raw evidence and exact outcome are authoritative, rounded percentages are display only.

Resume by processing rows in saved order (+ current session unsaved rows) once per independent question and dimension, calculating initial D=3, honoring any recorded override, then the transition and due date. Compare persisted transitions to the calculation; if incompatible, investigate/correct transparently with consent. Assisted/retry rows do not advance or reset the independent state. Show all 15 IDs with difficulty, count, rolling score (assessment.md), evidence band, last result and due date. When no independent data exists, show 3/10 as an initial level and insufficient evidence. Distinguish unsaved session state from persisted state. Never infer previous answers or scores from unrelated files.

## Deterministic scoring helper

When a Python executor is available, use the bundled `../scripts/adaptive.py` for objective choice grading and each independent competency transition: supply a JSON object on stdin and read the JSON result. Run from the skill directory, e.g. `python3 scripts/adaptive.py` (the script is read-only with respect to the ledger). Example input for grading: `{"action":"choice","type":"multiple","options":["A","B","C","D"],"key":["A","C"],"selected":["A","B"]}`. Example transition: `{"action":"transition","difficulty":3,"verdict":"incorrect","status":"independent","date":"2026-12-22"}`. Use the current local date rather than the example. Use `--self-test` to run checks. Invalid requests must be clarified, not logged as wrong answers. For open-ended responses use the rubric and pass the resulting per-dimension verdict to transition (the script cannot judge prose). If Python is not available, use the identical formulas above; never claim the tool ran when it did not. The coach remains responsible for question quality, deduplication, history writes, and selection.

## Worked checks (synthetic, never save as learner evidence)

- SD3 at 3: correct single → 4, wrong next independent → 3, partial multiple → 3; LD2 remains at 3 until assessed.
- Multiple key A,C,D: select A,C,B → TP=2 FP=1, 33.3%, raw 4/3, partial; select B only → 0%, incorrect; select A,C,D → 100%, correct.
- SD5 at 10 correct → 10; LD1 at 1 incorrect → 1. Repeating an already graded attempt or revising after feedback has no effect.
- Case primary AR1=5, secondary AR3=7; scores AR1=3, AR3=1 → AR1 next 6, AR3 next 6; overall partial with 50%, independent level changes separate.
- A wrong SD3 answer today triggers lower-level unseen SD3 remediation; if SD1 review is overdue, select it after one remediation. Dates update from completion, not question creation.
