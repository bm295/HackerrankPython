# Full-stack architecture practice

## Scope and commands

The aim is architectural reasoning backed by code, not syntax memorization. This is part of Architecture Coach, never the CPSA-F exam workflow. Use the existing system design, software design and architecture tracks, 15 competency IDs, scoring anchors and adaptive schedule.

| Command (also accept natural language) | Scope |
|---|---|
| architecture fullstack [stack/domain] | Begin/resume one vertical feature, DB → BE → API → FE → E2E → infrastructure; one question per turn |
| architecture db [topic] [sql/postgresql/sqlserver] | db; use [database-engineering.md](database-engineering.md) for topic/engine rotation, commands and progress |
| architecture backend [java/csharp/python/typescript] | backend |
| architecture frontend [angular/react/typescript/javascript] | frontend |
| architecture api | api |
| architecture integration | e2e |
| architecture infrastructure | infrastructure |
| architecture coding [layer/language] | Review a supplied implementation and verification; write code when explicitly requested |
| architecture debugging [layer/language] | Diagnose a supplied symptom/artifact and propose a validated fix |
| architecture refactoring [layer/language] | Improve a supplied artifact without breaking observable behavior |
| architecture stack progress | Read-only coverage and evidence report; no new question |

A command without a layer uses adaptive selection; explicit layer/language/framework restricts the feasible scope (ask only if genuinely incompatible). An active unanswered question is not discarded by a new command; resolve or explicitly skip it first. A sustained layer or stack request persists in the current session until the learner changes/exits it. Normal `architecture next` otherwise returns to unrestricted practice. `architecture fullstack` is a sustained sequence, not six questions in one response.

## Layer selection and taxonomy

Choose competency, difficulty and question format using adaptive-learning.md first (restrict IDs to compatible scope only when explicitly requested). Then select domain with domain-rotation.md. Then choose a feasible primary layer; if db, select feasible topic and engine per database-engineering.md before the compatible language/stack (fixed sequence stack has priority), otherwise follow ordinary language/stack selection. A layer is the **primary evidence target**; an API with SQL code may still be api, not both. Map secondary evidence to declared existing competencies, not extra layer scores.

| Layer ID | Target % | Evidence examples | Compatible competency IDs (examples, not exhaustive) |
|---|---:|---|---|
| db | 20 | SQL DDL/queries, indexes and access patterns, data ownership, migrations, constraints, transactions/isolation/locking, query-plan experiment | SD2 SD4 LD2 LD4 SD5 SD6 AR4 AR5 |
| backend | 25 | Module boundaries, invariants, transaction boundary, async/concurrency, failure/cancellation, DI, test seams, patterns and refactoring | LD1 LD2 LD3 LD4 SD2 SD3 SD4 SD5 SD6 AR2 AR3 AR4 AR5 |
| frontend | 20 | Components, state ownership, rendering, async effects, stale responses, accessible error/loading states, authorization boundary, performance and testing | LD1 LD2 LD3 LD4 SD1 SD3 SD4 SD6 AR2 AR3 AR4 AR5 |
| api | 15 | Resource/operation contracts, replay and retries, versioning, errors, pagination, events/WebSocket, compatibility and contract tests | LD2 LD4 SD2 SD3 SD4 SD6 AR3 AR4 |
| e2e | 15 | Trace UI intent to durable state and back, cross-layer consistency, failure, security, quality scenarios, integrated tests | SD1 SD2 SD3 SD5 SD6 LD2 LD4 AR1 AR2 AR3 AR4 AR5 |
| infrastructure | 5 | Deployment boundaries, observability, capacity, readiness vs liveness, migration ordering, staged releases, rollback, CI/CD | SD1 SD4 SD5 SD6 AR1 AR2 AR3 AR4 AR5 |

These weights target sustained unrestricted **issued questions**, not a short session, score or new competency levels. Use all six feasible layers when possible; exclude the immediately preceding known layer if another feasible layer exists, then choose greatest deficit `weight * (known_count + 1) / 100 - prior_count`, tie by ID. Explicit layer/sequence phase wins; count it in subsequent coverage. If a layer cannot support the selected competency/level/format/domain, adapt scenario or narrow feasible layers; never choose a new competency to satisfy a soft weight. Use a different technical mechanism on due reviews/remediation when feasible, and always make the scenario materially new.

## Language and technology rotation

Use stable profile IDs below as coherent defaults, not mandatory dependencies. For language-specific exercises choose the actual primary assessed language, not all languages in the stack. SQL dialect differences must be specified; PostgreSQL SQL is not necessarily SQL Server T-SQL. TypeScript is not a framework. Node.js is a runtime; React is a UI library. Kubernetes is optional and only relevant when orchestration is justified.

| Stack ID | DB | Backend | Frontend | Infrastructure options |
|---|---|---|---|---|
| dotnet-angular | SQL Server | C# / ASP.NET Core | TypeScript / Angular | Docker, CI/CD |
| java-react | PostgreSQL | Java / Spring Boot | TypeScript / React | Docker, CI/CD |
| python-react | PostgreSQL | Python / FastAPI | JavaScript or TypeScript / React | Docker, CI/CD |
| node-angular | PostgreSQL | TypeScript / Node.js | TypeScript / Angular | Docker, CI/CD |
| neutral | unspecified | language-neutral | framework-neutral | technology-neutral |

Primary language IDs: `sql`, `java`, `csharp`, `python`, `typescript`, `javascript`, `none` (no language assessed); `unknown` means evidence unavailable, not neutral. Default db language SQL; for infrastructure use none unless actual code is assessed in a supported language. API/e2e may be neutral or language-specific. Use REST, WebSocket, or message queues only if appropriate. Prefer concrete stack for coding/debugging/refactoring and for fullstack sequences; normal quiz or architecture decision can be neutral if technology adds no evidence. For explicit variants not matching a profile, use stack `custom` and a stable supported language if applicable (otherwise `none` if no language is assessed, `unknown` for unsupported/unrecordable language); describe actual stack in question, not raw details in history.

Given feasible concrete (language, stack) pairs that address the layer and question, choose the least-used known non-none language in that layer (avoid immediate repetition if another feasible language exists), then least-used concrete stack in that layer, then lexical pair. Across e2e sequences choose the least-used feasible concrete stack among earlier sequence starts (DB phase metadata), then ID; retain stack across phases. Do not rotate frameworks mid-feature. Explicit language/stack overrides rotation; record it in selection tag. Never assign an irrelevant language just to meet breadth; if no assessed language use none. No mandatory equal quota, no language-specific level.

## Vertical feature workflow

1. Start with one selected domain and concrete stack (or requested scope), one synthetic feature with quantifiable or verifiable constraints, a stable sequence ID (e.g. FS-YYYYMMDD-001, unique among known sequences), plus a compact shared specification and current phase in chat. Select the domain by normal domain rotation for the first question. Choose each phase's competency from the relevant eligible IDs via the existing adaptive priority rules; do not reset levels.
2. Issue one scoped task at a time, in order; allow the selected format/level to constrain scope. The sequence below states evidence targets, not mandatory answer content. A small quiz may ask a design decision in that phase; use coding/debugging/refactoring when requested or as a concrete instantiation of a compatible format.
3. After a finalized assessment, show grade and next recommendation; on learner request move to next phase. If remediation is due for the current scope, offer one materially new drill at the updated level before moving on (do not block completion indefinitely). Keep unrelated overdue reviews eligible in unrestricted practice; allow pause/exit. A skipped phase is explicitly incomplete; do not record mastery or silently mark it passed.
4. Continuation is an explicitly requested same-feature scope exception to domain rotation: keep domain, stack and sequence ID unchanged; tag continuation `/fullstack-continuation`. Remediation outside the sequence uses normal rotation unless learner explicitly requests the same feature; do not count a remedial drill as phase completion. Each phase has its own unique question ID and attempt IDs; no compound transition. On returning to unrestricted practice, account for every issued phase in rotation history, so surrounding questions compensate for concentration. Do not claim six-domain breadth if the sequence makes it impossible.
5. Maintain previous accepted decisions as **given context**, not learner answers for current stage. Require genuinely new evidence at each phase; if prior feedback supplies the current target solution, generate an unseen problem or mark assisted. Never award independent credit for reproducing a model solution. End-to-end verification must reconcile DB invariant, BE/API outcomes and UI state rather than assuming all previous designs were correct.
6. Resume in the same conversation from active question/context. Across conversations, recover sequence ID and phase from consented ledger metadata and any available conversation/context; the ledger cannot reconstruct the exact feature spec or source code. Ask for the missing spec if needed or start a new sequence with consent; never invent prior decisions or auto-grade a bare answer. Do not persist active answer keys/specs/raw code in the public repo.

| Phase / primary layer | Suggested exercise |
|---|---|
| 1 db | Model entities/access patterns, enforce an invariant and show a transaction/query or migration test. |
| 2 backend | Review a supplied domain/application operation; assess concurrency/transaction boundary, testability and error handling. |
| 3 api | Specify observable contract, client replay/conflict handling and representative consumer/provider tests. |
| 4 frontend | Review a supplied component/state transition with loading, conflict and stale response handling; verify user-visible behavior. |
| 5 e2e | Connect UI, API, BE and DB; trace lost-response or partial failure; test security and consistency. |
| 6 infrastructure | Design smallest safe release/telemetry/rollback plan with one failure/quality experiment. |

## Practice methods and grading

Apply [repository-driven practice](repository-driven-practice.md) for all layers and phases: inspect actual caller/contract, framework/provider conventions and relevant tests; use original domain-specific code. Prefer idiomatic application service and ORM operations for backend drills, actual state/cancellation and contract behavior for FE/API, and real reconciliation or rollout artifacts for infrastructure. Preserve the selected stack and feature across phases; compare alternatives against the stated constraints rather than repository popularity.

Use the mandatory [production-grade question design](production-grade-question-design.md) rules and layer checklist for every exercise and full-stack phase. Keep artifacts idiomatic, names/types/units consistent across layers, and business invariants explicit. Use scoped excerpts without unrelated accidental defects; deliberate faulty baselines are allowed only in the diagnosis/review/refactoring contexts described there.

Coding: default to a supplied, complete scoped agent-style implementation (function/class/SQL/component) with inputs, constraints and observable acceptance criteria. Request approval or changes, requirement-linked evidence and a concrete test plan; only provide a skeleton or require manual implementation when explicitly requested or essential to assess a nontrivial logic decision. For all methods, a valid submission may need no changes. Apply [implementation-first review](../SKILL.md#implementation-first-review-default-question-design) across the six layers, architecture and testing; provide corrected scoped code after assessment when necessary. Debugging: provide synthetic minimal code/config, logs/trace, expected versus actual behavior; ask root cause, evidence, minimal correction and regression test. Refactoring: provide a plausible design/code smell and behavioral constraints; ask improvement, incremental migration/rollback, characterization tests and costs. Do not expose root cause or solution before the attempt.

These are practice **methods**, not new graded types. For an explicit method default to short essay (one primary ID, code/diagnostic reasoning accepted), longer design case when requested (3–5 IDs), or architecture review when requested (1–5 IDs). Keep exact existing choice-question rules if explicitly asked for a quiz (e.g., choose a bug fix). Label explicit methods dedicated format, not part of the mixed cycle. In unrestricted practice, instantiate essay/case/review with code when relevant; preserve the existing mixed type cycle. Specify evidence before answer, grade code behavior against declared competency and existing 0–4 rubric; correctness, edge cases, boundaries, trade-offs, verification are evidence, not additional scores. Do not deduct arbitrary syntax points; syntax/compilation defects matter when they prevent required behavior. For short drills scope to one small change, for harder tasks combine realistic constraints and failure cases; apply the existing difficulty calibration. Use safe isolated synthetic examples and only execute learner code with authorization and a suitable controlled environment. Report static reasoning vs actual compile/test results explicitly; do not invent benchmark/test evidence. Give a reference implementation only after the attempt or requested walkthrough.

## Metadata, compatibility and progress

One canonical scenario-category cell, preserving the 17-column history table:
`domain=logistics; layer=backend; lang=java; stack=java-react; method=coding; seq=FS-20261223-001; phase=2; shipment scan deduplication`.
Always start new rows with domain, then layer/lang/stack/method in that order; for primary db add dbtopic/dbengine next per database-engineering.md (omit for other layers); seq/phase optional and only for issued sequence phases. Method IDs: design, coding, debugging, refactoring (design includes normal quizzes/essays/cases/reviews). Use unknown for missing/unclassifiable attributes; never infer tags for old records. For normal nonsequence rows omit seq and phase. Preserve metadata on retries/regrades. Selection tag retains normal mixed/dedicated format and reason, plus optional /layer-explicit, /stack-explicit, /method-explicit, /fullstack-start, /fullstack-continuation; actual user domain override still /domain-explicit. DB-specific selection tags follow database-engineering.md. Do not overwrite earlier history or add columns. Metadata values come from controlled IDs; scenario description is coarse, nonidentifying and table-escaped. No raw code/spec, keys, test logs or personal/project data. Saving follows existing consent and conflict checks; no separate history commits for mere issuance.

For rotation use distinct issued IDs in chronological ledger order plus session issuance, including known skip/assisted, excluding void/retries/walkthrough duplicates. Missing attributes remain unknown (not neutral/none). For stack progress read the same deduplicated evidence; show:
- Layer issued counts, known-vs-unknown denominator, actual percentage vs target; per-layer independent scored question count and mean normalized question score for recent five distinct independent cases, observed difficulty range (not a layer level).
- Language and stack issued counts (include none/neutral/custom distinctly), unknown totals and per-layer breakdown; independent count and recent mean/difficulty where available. No mastery inferred from a stack label when no language assessed.
- Sequence phase status from actual records/context (completed attempt, skipped, pending/unknown); mark no evidence separately, do not infer missing prior phases. Show next recommended phase or coverage gap.
- DB subtopic and engine detail is available under architecture db progress; use database-engineering.md without changing layer counts.
- Then preserve standard 15-ID mastery/difficulty and due dates (assessment.md) plus domain coverage; layer/language summaries are descriptive, never influence difficulty transitions or imply readiness. Explicit overrides and missing/unsaved issuance limit representativeness.

Use [stack_rotation.py](../scripts/stack_rotation.py) when Python is available: supply ordered `history` records with id/layer/lang/stack and optionally status, score, difficulty, seq, phase; call action select with feasible `layers` (and optional explicit_layer), or action pair with selected layer and feasible `pairs` of lang/stack; action progress provides coverage and independent evidence summaries. Exclude void and duplicate retries before constructing history, retaining original issue position. The helper does not select competency/domain, grade answers or write history. Use equivalent rules manually if unavailable. Syntax examples and self-tests are in the script. Do not claim execution without running it.
