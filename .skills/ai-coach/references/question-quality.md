# AI Question Quality Gate

Mandatory private checks for all new questions and replacements, after selection/rotation and evidence gathering. Apply again before grading and corrected-code feedback. These are quality checks, not new scores, tracks or competencies.

## Production-grade and execution context (QG-01–08)

1. **AI-specific objective:** Name exact primary ID and level. Test a real AI mechanism or system decision, not an architecture-only or vendor-trivia question. Calibrate reasoning difficulty against replay; require meaningful distractors.
2. **Coherent artifact:** Idiomatic language, meaningful variable names, units, tensor shape/dtype when decisive; show code/config/dataset excerpt/trace/metrics with consistent inputs and outputs. Mark synthetic/pseudocode and assumptions. For runnable-style code show actual relevant imports, boundaries, configuration and invocation or explicitly state omitted contracts. No made-up results presented as measured.
3. **Data and evaluation context:** Specify task, label/split unit, timestamp/group where relevant, preprocessing fit scope, train/development/holdout isolation, objective/metric/threshold and baseline. For evaluation or deployment give cohort, sample size, allowed data and measurement window. Never leak holdout, assume a tiny gain is robust, or use future information in online detection. Include seed/version limits where relevant.
4. **Execution Context Completeness:** Trace caller → feature/input/context → model inference/training → postprocessing/output validation → tool/side effect/storage → failure/recovery as relevant. Make model and runtime semantics, state/memory lifetimes, retries, cancellation, tool authorization, idempotency, approval and version compatibility explicit. Missing decisive caller, configuration or hidden wiring invalidates question; omit irrelevant details only by scoped equivalent contracts.
5. **Numerical and stochastic correctness:** Check equations, dimensions, logits vs probabilities, metric denominator, split, timing and sampling; use hand calculations or deterministic tests when feasible. Distinguish illustrative fixture, expected assertion, observed run and reported study; avoid deterministic claims about stochastic output unless scoped. Distinguish uncertainty, calibration, randomness and unknown evidence.
6. **Realistic alternatives:** Include minimal, idiomatic, no-change/rule-based/workflow baseline when sufficient. Compare model, data, retrieval, context, tool, harness, infra and evaluator responsibilities only when relevant. Model choice popularity or a framework's existence never makes an option mandatory.
7. **Verification and safety:** Define independent expected behavior and evidence, counterexamples, failure paths, permission/privacy constraints, and acceptance conditions. Use deterministic checks for critical controls; model-based judge needs calibration and independent examples. Never assume prompt policy alone ensures tool permissions or model correctness. Do not run unapproved production actions.
8. **Evidence and answer integrity:** Verify primary sources and applicable implementation/tests if available; distinguish simulated prompt/code from real repo. Freeze defensible answer key and option rationale privately, validate each under exact stated facts; no revealing number, source hints, labels or scaffolding. Use APD last, revalidate after shuffling. If source missing use explicit fallback, no fabricated source citations.

## Problem–Solution Alignment Gate (PSA-01–08)

1. Establish the actual baseline behavior and existing guarantees, including model/framework config. A missing popular pattern is not a defect.
2. Demonstrate reachable failure/unmet requirement via concrete input, trace, computation, test or verified contract; don't infer cause just from an aggregate metric or one trace.
3. Distinguish layers of causation: data/label, model training/inference, retrieval, prompt/context/memory, tool/action/harness, infrastructure, evaluator or unknown. Keep observation, hypothesis and evidence separate.
4. Map each correct option to a stated requirement or precisely framed conclusion; distinguish prevention, detection, repair, reporting and optional improvement. A fix for a different failure is not obligatory.
5. Allow no-change if baseline satisfies the stated target. For already sound proposals, include correct approval/retain findings; otherwise ask about an actual verified gap.
6. Choose the smallest sufficient correction. Compare credible approaches under identical constraints. Do not assume RAG, agents, fine-tuning, vector databases, orchestration or distributed serving are always needed.
7. Counterfactual: replay without the allegedly necessary change; then with it; include normal and adverse cases and remaining issues. If both satisfy requirements, rewrite options/criteria or accept both. Do not let a distractor introduce an unrelated defect solely to make the key unique.
8. Clarify scope: a scenario-correct fix with stated assumptions may not be production-ready. If question is underdetermined, revise prior to issuing. If discovered after, VOID/replay, retain audit; never penalize a defensible answer under original facts.

## Answer Pattern Diversity Gate (APD-01–08)

- APD-01: choose 4, 5 or 6 independently meaningful options; no filler or fixed N.
- APD-02: private correct set size 2..N−1; vary independently of difficulty; do not always choose three.
- APD-03: vary positions and combinations; compare exposures at each letter (E/F conditional on N). Shuffle only semantically independent choices; then revalidate cross-references, key and all gates.
- APD-04: hard block third consecutive known identical correct count; regenerate in same selected scope/level.
- APD-05: private rolling window of latest nine issued distinct MC questions + candidate, including abandoned/replaced exposures; inspect N/K frequencies, position exposure/correct counts, repeated masks. Unknown entries remain unknown; don't claim recovered streak through gaps. If recent shapes unavailable avoid repeating known neighbors where feasible without inventing counts. Diversities are preferences except hard shape/streak rules.
- APD-06: no count/range/key/mask/streak/pattern clues before answer. Never store live keys, shapes, diagnostics, raw answers, private scratch or command logs in public repo or user-visible pre-answer outputs.
- APD-07: semantics first: regenerate real alternatives if blocked, never falsify an answer or change difficulty/topic/domain to satisfy pattern.
- APD-08: after semantic and formatting changes rerun checks; commit only synthetic test fixtures. Post-answer explain correct choices normally; keep historical pattern checkpoints private. If a gate cannot be verified disclose only the gap, not key/count.

## Private release checklist

Identify source/version + provenance, primary ID + correct displayed level, domain/method, baseline + actual issue (or valid no-change), explicit contract and execution boundary, every option's independent truth, counterfactual, measurement/safety checks, APD and final neutral wording. If any decisive check fails, revise and repeat. If not resolvable, withhold the question and ask a focused question. Keep source details until after grading if revealing them would give away the answer.
