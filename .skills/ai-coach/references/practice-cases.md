# Practice rotation and original case seeds

After primary ID and level selection, choose realistic domain and method; do not change mastery or due dates to fulfill diversity. A scenario must require AI reasoning. Keep metadata broad/sanitized. Stable domain IDs (target percentages, soft targets): infrastructure 15, fintech 10, retail 10, fnb 10, healthcare 10, logistics 10, communication 10, enterprise 10, education 5, manufacturing 5, creative 5. Avoid defaulting to work domain; use fictitious scenarios and no sensitive data. Prefer domains absent from last nine independent question records and at least six distinct in ten where feasible; avoid third consecutive same domain when alternatives viable. When multiple are available choose underrepresented relative to target, tie by stable listed order. Explicit preference or continuing project overrides; no fabricated history and no VOID/assisted rotation credit.

Methods: concept, calculation, implementation-review, debugging, experiment-design, evaluation-review, architecture-review, failure-analysis. Prefer implementation-first where appropriate, not syntax puzzles. Rotate feasible methods based on least exposure in last ten; don't force a method that changes scope. Modality and stack are descriptive session metadata only: tabular/time-series, language, image/audio, multimodal, sequential/control; Python/NumPy, sklearn/Pandas, PyTorch/TensorFlow, Hugging Face, local runtime/Ollama, retrieval engine, provider-neutral JSON/pseudocode, Rust/Java/C#/TypeScript integration only when AI semantics are primary. Use realistic compatible stack, vary rather than always using Python for system contracts; verify version-dependent semantics. No new language for its own sake.

## Original generation seeds (not issued questions or keys)

| ID | Domain/artifact seed | What to vary |
|---|---|---|
| AF01 | Education: tiny vector, conditional probability and gradient fixture | Units, shape, base-rate and numerical stability |
| AF02 | Logistics: repeated shipments with timestamped data and split contract | Group/time split, missingness, target leakage |
| AF03 | Retail: demand regression vs rule, feature/model comparison | Loss and outliers, threshold, calibration |
| AF04 | Manufacturing: unlabeled sensor readings with distance scales | Standardization, clustering, anomalies |
| AF05 | Infrastructure: training log + small network snippet | Backprop, optimization, dropout/state, overfit |
| AF06 | Communication: token sequence and attention mask | Causal visibility, padding, decoding, context |
| AF07 | Creative: multimodal retrieval/vision generation design | Representation/conditioning, modality mismatch |
| AF08 | Enterprise: local model adaptation candidates | Memory/precision, PEFT vs data/context, eval |
| AF09 | Logistics: bounded simulator with agent reward/transition | Exploration, delayed reward, offline coverage |
| AF10 | Fintech: metric table, repeated customer groups, selection protocol | Baseline, leakage, imbalance, uncertainty |
| AS01 | FnB: demand assistant against deterministic reorder thresholds | Requirements, safe fallback, measurable gain |
| AS02 | Enterprise: knowledge retrieval trace with tenant and update contract | Access filtering, rank/citation/grounding, freshness |
| AS03 | Education: conversation context budget and retention policy | Truncation, summaries, stale memory, structured result |
| AS04 | Retail: order assistance with tool call result and timeout | Auth, retry, duplicate effects, approval, workflow |
| AS05 | Manufacturing: model data pipeline artifact and manifest | Train/serve parity, version, lineage, replay |
| AS06 | Infrastructure: serving telemetry and request mix | TTFT vs end-to-end latency, batch, cache, memory |
| AS07 | Communication: tool traces with later labels | Prefix-only detection, per-step vs task outcomes, judge bias |
| AS08 | Enterprise: retrieved text contains instructions; authorization flow | Untrusted content, least privilege, data exfil, action gate |
| AS09 | Logistics: stateful AI release manifest, shadow/canary trace | Version pinning, current permissions, rollback |
| AS10 | Manufacturing/simulation: repeated policy/harness failures and A/B data | Rubric, taxonomy, fixed model, judge independence, holdout, rollback |

Generate new inputs/requirements/alternatives and validated private key; these seeds do not supply actual questions or answer keys. Have a deliberate mix of already-correct and defective artifacts. Reject questions whose answer is obvious purely because of safety buzzwords; connect to actual contract.

## Sequential project modes

On explicit request, teach one AI feature from problem formulation → data/contracts → baseline → model/retrieval → inference/tool integration → independent evaluation → deployment/evolution, one question at a time, each unique ID and one competency. Reuse the feature/domain/stack as scoped exception, select the applicable competency and its adaptive level. No phase advancement on VOID; assistant-generated solution doesn't prove the learner implemented anything. Example project types: local linear model, knowledge assistant, tool-enabled bounded workflow, simulator policy detection, versioned inference service. Use synthetic/local data; actual code execution or external integration requires authorization. Do not mark roadmap TODO done unless requested and verified separately.
