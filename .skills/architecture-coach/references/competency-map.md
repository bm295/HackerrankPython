# Competency map and adaptive curriculum

Use this map to diagnose and select exercises. Track a separate difficulty and next review date for each ID; initialize unseen IDs at 3/10. Follow adaptive-learning.md for transitions and question selection. Three tracks overlap intentionally: distinguish scope of decisions, not competing definitions. Assess observable design reasoning instead of recognition of pattern names.

| ID | Track / competency | What evidence looks like |
|---|---|---|
| SD1 | System design — requirements, capacity and latency | Quantified demand, clear assumptions, peak/headroom, storage estimate, latency budget |
| SD2 | System design — data and consistency | Access patterns, schema/ownership, invariants, transactions, consistency justified against requirements; atomic conditional writes and traversal consistency |
| SD3 | System design — integration and distributed workflows | API/event contracts, idempotency key scope and lifecycle, ordering, retry semantics, async operation state, failure isolation and repair |
| SD4 | System design — performance and scaling | Bottleneck hypothesis, caching/partitioning/load balancing where appropriate, pagination/index cost, bounded batch/quotas, benchmark plan |
| SD5 | System design — reliability and operations | SLO, failure domains, degradation, RTO/RPO, observability and recovery validation |
| SD6 | System design — security and privacy | Trust boundaries, authn/authz, sensitive data lifecycle, threat mitigations, verification |
| LD1 | Software design — responsibilities and decomposition | Cohesive modules, explicit boundaries, reason to change, dependency map |
| LD2 | Software design — interface and behavior | Resource/operation modeling, contracts, invariants, machine-readable errors, transaction/concurrency boundary |
| LD3 | Software design — patterns and extensibility | Concrete variation axis, comparison to simpler solution, coupling and evolution effects |
| LD4 | Software design — testability and refactoring | Seams, characterization tests, incremental changes, regression and consumer/provider contract tests |
| AR1 | Architecture — drivers and quality attributes | Prioritized business drivers, measurable quality scenarios, constraints and risk |
| AR2 | Architecture — structural and deployment decisions | Compare architecture styles, bounded contexts, dependency direction, rollout and team ownership |
| AR3 | Architecture — decision reasoning and documentation | ADR with alternatives, evidence, consequences and revisiting conditions (including API trade-offs); consistent context/container/runtime views |
| AR4 | Architecture — evolution and technical leadership | Migration steps, wire and behavioral compatibility, rollback, deprecation, stakeholder alignment, validation |
| AR5 | Architecture — assessment and governance | Trade-off analysis, risk prioritization, conformance/fitness criteria, cost/operability and feedback loop |

## Suggested 12-week plan

The schedule is a proposal; adapt to available time and evidence. Default to three sessions/week: an adaptive quiz/short essay drill, one 20–30 minute design case, and one defense/revision. Do not mark a week complete merely because time elapsed.

| Weeks | Focus | Deliverables |
|---|---|---|
| 1–2 | Baseline, requirements, quality scenarios, modularity | Three-track diagnostic; context diagram, module boundaries, quality scenarios |
| 3–4 | Interfaces, persistence, invariants, testability | LLD, API/behavior contract, data model, contract test plan |
| 5–6 | Scaling, capacity, caching, data architecture | HLD, capacity model, bottleneck experiment |
| 7–8 | Distributed integration, reliability, security | Sequence diagram including failure, SLO, recovery & threat sketch |
| 9–10 | Trade-offs, architectural styles, ADRs and migration | Two-option comparison, ADR, evolutionary migration plan |
| 11–12 | Integrated capstone and independent architecture defense | HLD + critical LLD + ADR + acceptance/fitness tests; unseen variation |

## Difficulty calibration

- 1–2: bounded scope, one key decision, no unstated failure mode; teach foundations.
- 3–4: a small realistic system with two distinct constraints, manageable alternatives and a clear primary flow.
- 5–6: quantitative or compatibility constraints, competing quality goals, cross-module behavior and one adverse scenario.
- 7–8: multi-component system, partial failure, evolving requirements, data ownership and credible rollout plan; require quantitative or verifiable evidence where relevant.
- 9–10: ambiguous stakeholder priorities, conflicting qualities, tight cost/team/compatibility limits, compound failures and migration/evaluation; solve in milestones, not by adding gratuitous complexity.

Increase difficulty by adding one meaningful constraint or failure, more plausible distractors, or a more demanding reasoning step, not by changing the rubric after the answer. Decrease difficulty by narrowing scope or exposing a missing prerequisite; avoid trivializing the topic.

## Cross-domain application

Use [fullstack-practice.md](fullstack-practice.md) to connect the same IDs to DB, backend, frontend, API, end-to-end and infrastructure evidence, language rotation, code and production failure cases. No new competency IDs or tracks. For primary DB layer use [database-engineering.md](database-engineering.md) to specialize topics and engine-specific evidence within the same IDs. In the 12-week roadmap, turn weeks 3–4 into a small DB/BE/API/FE vertical slice when useful and weeks 11–12 into a tested fullstack capstone. Use [domain-rotation.md](domain-rotation.md) to exercise each existing competency in unfamiliar business contexts. The domain is a scenario property, not an additional competency or level. Use [api-contract-design.md](api-contract-design.md) for API difficulty calibration by competency, not as a new track.

## Concept and design sources

Use stable fundamentals and reasoning for routine practice. If needed, consult original references such as the CPSA-F curriculum supplied by the user (for foundation concepts, not for this coach's score), C4 model for communicating architecture, ADR conventions, SEI quality attribute scenarios and architecture evaluation, distributed-system design texts, and primary documentation for concrete technologies. Cite actual inspected source or file; do not invent learning-goal identifiers, quotes or vendor capabilities. Keep study facts and evidence separate. This is independent practical coaching, not an official syllabus or certification claim.
