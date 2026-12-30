# AI competency map

20 stable IDs, tracked independently. First exposure defaults to level 3. Assess one primary competency per question; secondary concepts are context, not extra grades. Track Foundations = P28-01 (model internals), Systems = P28-02 (AI system design); P28-03/04 apply to both. No skill-specific scores carry over from Architecture Coach or strategy evidence.

| ID | Track | Competency | What to assess |
|---|---|---|---|
| AF01 | Foundations | Mathematics and probability | Linear algebra, gradients, probability/Bayes, statistics, uncertainty, sampling and numerical stability |
| AF02 | Foundations | Data engineering for learning | Data contracts, missingness, feature transformations, label quality, leakage, temporal/group splits, imbalance |
| AF03 | Foundations | Classical supervised ML | Regression/classification, trees/ensembles, regularization, feature trade-offs, calibration, prediction errors |
| AF04 | Foundations | Unsupervised and representation learning | Clustering, dimensionality reduction, similarity, anomaly detection, contrastive/self-supervised learning |
| AF05 | Foundations | Neural networks and optimization | Forward/backprop, activations, loss, initialization, normalization, optimizers, generalization, convergence |
| AF06 | Foundations | NLP and language model internals | Tokenization, embeddings, attention, Transformers, pretraining objectives, context and decoding |
| AF07 | Foundations | Generative, multimodal and vision models | CNN/ViT, image/audio/text representations, diffusion/autoregression, modality alignment, generative trade-offs |
| AF08 | Foundations | Model adaptation and efficiency | Fine-tuning, transfer, PEFT/LoRA, preference optimization, quantization, distillation, compute/memory effects |
| AF09 | Foundations | Reinforcement learning and planning | MDP, rewards, exploration, policy/value, bandits, offline RL, search, simulation and reward hacking |
| AF10 | Foundations | Experimental design and model evaluation | Metrics/thresholds, confidence intervals, baselines, slices, ablations, causality limits, shift, holdout |
| AS01 | Systems | AI requirements and architecture | AI vs rules, workflows vs agents, measurable outcomes, data/model boundaries, system constraints, fallbacks |
| AS02 | Systems | Retrieval and RAG | Ingestion, chunking, sparse/dense/hybrid retrieval, reranking, citations, freshness, tenant filtering, retrieval/generation evaluation |
| AS03 | Systems | Prompt, context and memory engineering | Prompt contract, structured output, budget, grounding, short/long-term memory, provenance, retention and invalidation |
| AS04 | Systems | Agent and tool orchestration | Tool schemas and validation, MCP concepts, planning/loops, workflow/state, multi-agent trade-offs, retries, idempotency, approvals |
| AS05 | Systems | Training and data/model pipelines | Reproducibility, feature/training parity, manifests, lineage, preprocessing fit, validation, pipeline failures |
| AS06 | Systems | Inference and AI infrastructure | Local/cloud inference, serving, batching/cache, token/latency budgets, resource constraints, routing/fallback |
| AS07 | Systems | AI evaluation and observability | Task/trajectory eval, contract tests, independent judges, trace replay, runtime anomaly detection, delayed labels |
| AS08 | Systems | AI security, privacy and safety | Injection, tool privilege, data exposure, adversarial inputs, sandboxing, consent, human review, redaction |
| AS09 | Systems | MLOps and continuous AI evolution | Model/prompt/index/tool versions, compatibility, drift, shadow/canary, checkpoints, rollback, release gates |
| AS10 | Systems | Evidence-driven harness evolution | Failure taxonomy, behavioral rubrics, bounded candidate changes, model vs harness experiments, independent holdout, human approval |

## Difficulty calibration (same principle for every ID)

| Level | Evidence demanded |
|---|---|
| 1–2 | Identify a mechanism in a concrete tiny example; simple prediction or trace; one explicit constraint. |
| 3–4 | Apply a mechanism to a realistic example; calculate/inspect output or detect one interacting error; compare an explicit baseline. |
| 5–6 | Review minimal runnable-style code/trace/config or experiment with interacting constraints and failure cases; choose sufficient fixes and validation. |
| 7–8 | Combine multiple mechanisms; analyze failure paths and misleading measurement, cost or distribution shifts; reason from evidence and constraints. |
| 9–10 | Senior AI engineering/research judgment: distinguish competing causal explanations, design controlled experiments and evaluate cross-layer risks, uncertainty and rollout/rollback. |

Do not increase difficulty through needless boilerplate, obscure API names, unsupported trick facts or answer-count manipulation. For math exercises expose notation, dimensions and numbers required to solve. Conceptual and coding questions can exist at any level; complexity of reasoning differs.

## Learning and strategy alignment

Use this map to generate unseen questions, not a rigid syllabus. Start from actual AI Coach history; strategy's prior baseline/verified exercises can inform selection context on explicit request but cannot be converted into scores. Suggested progression: data/loss/split and baseline → model training/evaluation → deep learning/Transformer and inference → retrieval/context and tools → safe end-to-end evaluation and deployment → controlled evolution, including Bát Giới-style small local experiments when requested. Revisit foundations even when system design is advanced.

For unrestricted new practice, aim at roughly equal Foundations/Systems exposure over time, subject to remediation and due reviews. Actual study time remains the strategy's 50/50 measure: use only measured learner-reported minutes; question counts are a separate proxy and must be labeled. Show delayed retrieval (14–28 days) and transfer to a fresh scenario as separate qualitative evidence, not extra automatic difficulty credits. A quiz cannot evidence implementation or execution unless the user actually performs it.
