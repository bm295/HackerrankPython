# Database Engineering Practice

## Scope and navigation

This is the practical DB specialization of [fullstack-practice.md](fullstack-practice.md), not a certification or new competency track. Read it for every primary db-layer question, DB phase of a vertical feature, or DB progress request. For another layer with incidental SQL, keep that layer and use relevant DB reasoning without counting it twice. Preserve the existing 15 IDs and the adaptive difficulty/format/review rules in [adaptive-learning.md](adaptive-learning.md).

| Command (natural language also accepted) | Scope |
|---|---|
| architecture db | All database topics; rotate compatible topics and engines |
| architecture db migration | Schema/data migration and deployment compatibility |
| architecture db tuning | Workload diagnosis and performance tuning |
| architecture db execution-plan | Execution plan interpretation and evidence |
| architecture db indexing | Index design and trade-offs |
| architecture db statistics | Cardinality estimates, statistics and plan stability |
| architecture db concurrency | Isolation, blocking, MVCC, locks and invariants |
| architecture db deadlock | Deadlock analysis and correction |
| architecture db infrastructure | Partitioning, sharding, HA, recovery, monitoring |
| architecture db schema | Data modeling and schema constraints |
| architecture db query | SQL correctness and query rewriting |
| architecture db sqlserver | SQL Server / T-SQL |
| architecture db postgresql | PostgreSQL / SQL |
| architecture db progress | DB subtopic/engine coverage and independent evidence; no question |

Combine scopes in either order, e.g. `architecture db postgresql execution-plan`, `architecture db migration sqlserver`; `architecture coding db sqlserver`, `architecture debugging db deadlock` and `architecture refactoring db query` remain valid methods. Use the existing dedicated format and scoring rules. `architecture infrastructure` still means the original infrastructure layer; `architecture db infrastructure` is primary layer db with topic infrastructure. Resolve an active question before starting a different drill; read-only progress never replaces it. Respect sustained scope, explicit level and question format.

## Topics and target weights

Select exactly one primary DB subtopic for a primary db-layer question. The coverage targets are inside the DB layer only, not percentages of all architecture questions. Candidate IDs below are examples; an exercise must genuinely assess its declared competency and level.

| ID | Target % | Evidence and concerns | Existing IDs |
|---|---:|---|---|
| migration | 15 | Expand/contract, online schema change, resumable batched backfill, compatibility matrix, dual-write risks, versioning, cutoff gates, rollback vs roll-forward, data reconciliation | AR4 AR2 LD4 SD2 SD5 |
| tuning | 15 | Workload/latency baseline, CPU/I/O/waits, throughput, memory/temp spill, connection pools, long transactions, safe experiments and workload regression | SD4 SD1 SD5 AR5 |
| execution-plan | 15 | Plan tree and operator inputs, estimated vs actual rows, loops/repeated work, access paths, join choice, sort/hash spill, reads and timings; evidence-based hypotheses | SD4 SD1 AR5 |
| indexing | 10 | Key order/selectivity, composite/covering/filtered or partial indexes, SARGability, expression indexes, unique enforcement, storage/write amplification, maintenance | SD4 SD2 LD2 AR5 |
| statistics | 10 | Cardinality, skew, histograms, stale samples/correlation, parameter-sensitive plan vs generic/custom planning, verify estimate and plan changes | SD4 AR5 AR4 |
| concurrency | 10 | Atomic conditional updates, isolation anomalies, MVCC/row versioning, locks, optimistic/pessimistic control, escalation where applicable, blocking, bounded retries | SD2 LD2 SD3 SD5 |
| deadlock | 5 | Wait graph/cycle, held/requested resource, transaction order/scope, index effects, victim handling, replay safety, reproduce and measure | SD2 SD5 LD2 LD4 |
| infrastructure | 10 | Partition pruning vs routing/sharding, replication/lag, failover and fencing, backups/PITR/restore drills, RPO/RTO, capacity, alarms, maintenance | SD1 SD4 SD5 SD6 AR1 AR2 AR4 AR5 |
| schema | 5 | Keys, normalization/denormalization, constraints, data ownership, nullable data, access patterns, business invariant | SD2 LD1 LD2 SD6 |
| query | 5 | Correct joins/aggregation/window/pagination, NULL and duplicate semantics, parameterization, SARGability and equivalence test | SD2 SD4 LD2 LD4 SD6 |

## Selection and adaptation

1. Scope filters constrain only genuinely compatible competencies/formats, engines and topics. Select competency, current difficulty, due/remediation priority, format, domain and layer using the existing protocols first. An explicit DB topic or engine restricts feasible scope before selecting the competency; it does not override due dates or change stored levels. Within fullstack phase keep the feature/stack fixed.
2. If primary layer is db, choose a feasible topic among those supporting the selected competency/format/domain and any fixed stack/engine. Prefer greatest weighted deficit `weight * (known DB topic count + 1)/100 - prior topic count`, tie lexicographically by stable ID; exclude immediately preceding known DB topic when another feasible topic exists. For remediation/due review prefer an unseen mechanism addressing the actual misconception (pass topic as scoped override if necessary, tag /db-remediation, not /dbtopic-explicit). Never choose a different competency to satisfy a soft quota. Repeated explicit topic requests count in the later totals.
3. Choose a compatible engine from SQL Server (`sqlserver`) and PostgreSQL (`postgresql`), targeting 50/50 of known concrete-engine DB issues. Use the same weighted deficit and tie-break; avoid immediate concrete-engine repetition when both are feasible. Engine-neutral (`neutral`) is acceptable when no engine-specific behavior is assessed (e.g., abstract relational modeling); exclude neutral from concrete engine denominator. Unknown historical engine is not neutral. Topic/exercise requiring vendor behavior must name the engine and applicable version/edition/configuration. Fixed fullstack profile or explicit engine wins; then use existing feasible language/stack selection within engine. SQL Server → dotnet-angular, PostgreSQL → java-react/python-react/node-angular are default profiles, not required coupling; a user-requested compatible variant may use custom. Do not change fullstack profile mid-feature. If only neutral is feasible, use neutral. If scope cannot be reconciled, clarify rather than invent.
4. Generate a distinct question, one at a time. Choose a seed from the case bank or construct one; don't copy prior answers. Apply the same mixed format cycle and ordinary scoring, including commands with explicit method/format. DB topic and engine are coverage metadata only, never levels or additional score dimensions. Adaptive difficulty still belongs to the 15 IDs: independent correct +1, partial unchanged, incorrect -1, bounded 1–10; same review dates and dedup rules. After a mistake use one unseen remediation with reduced scope, then resume normal priority. Explain after assessment why the next topic targets a gap.

## Difficulty ladder and artifacts

Apply [repository-driven practice](repository-driven-practice.md) to DB drills, inspecting real migrations, queries, concurrency boundaries and engine-specific tests when feasible. Apply the [Technology Lifecycle Gate](technology-lifecycle.md) to the already-selected engine and relevant provider/driver/edition. Separately verify ORM semantics and provider/version; for inventory compare conditional updates, tracked optimistic writes, and row locking based on business invariants, contention and transaction scope. Never require raw SQL for a backend-focused question just because its underlying invariant is enforced by the database.

Apply the mandatory [production-grade question design](production-grade-question-design.md) gate for each primary DB question. Verify entity grain, names and types, key/relationship/constraint completeness, dialect and scenario consistency; declare omitted reference tables. For a faulty baseline in a diagnosis/review/refactoring exercise, ensure its constraints and configuration actually permit the stated failure.

| Level | Evidence to request (scale to question type, not every item) |
|---|---|
| 1–2 | Interpret one constraint, predicate, simple index, one plan node or lock wait; recognize what measurement is missing. |
| 3–4 | Small schema/query or before/after plan with explicit row counts; choose a migration ordering, diagnose one blocker or review one supplied transaction and test. |
| 5–6 | Skew, selective/nonselective parameters, estimated-vs-observed discrepancy, conflicting read/write objectives, mixed-version migration or two concurrent sessions; quantify and verify. |
| 7–8 | Multi-tenant workload, spill/long lock chain, live backfill under write load, replication lag/failover with recovery gates; compare alternatives and validate regressions. |
| 9–10 | Compound incident or migration across rolling deployments with SLO, RPO/RTO, cost/team limits, failure injection/reconciliation and rollback/roll-forward; solve in milestones. |

Use **synthetic** schema, query, data distribution/row count, indexes, relevant engine version/settings, plan snippet or timeline and workload metrics when needed. State which numbers are assumptions vs measured artifacts. Ask for evidence adapted to the exercise: diagnosis/hypothesis, scoped SQL/design/change plan, correctness/invariant and trade-off, safe verification and rollback. An execution plan question should give enough inputs (plan nodes with hierarchy, estimates, actual rows/loops where observed, predicates, parameter values and reads/time as applicable); never imply the highest displayed estimated cost or scan is proof of root cause. Explain missing data or uncertainty after grading. A deadlock question should show at least two sessions with held/requested resources and ordering; distinguish blocking without a cycle. Migration questions should state old/new readers/writers, data size, deploy order and downtime/data-loss constraints; require compatibility, resumption, validation and irreversible-change handling. Tuning questions compare a baseline and proposed experiment under representative parameter distributions and concurrent read/write load; don't promise speedups without measurement.

Prefer reviewing a supplied SQL statement, schema/migration proposal, execution plan, transaction or operational change and its relevant test artifacts. Ask for a requirement-linked approve/request-changes decision, minimal correction and verification; do not require routine DDL/SQL boilerplate unless manual coding was explicitly requested. The artifact may already be correct. After assessment supply corrected scoped SQL/configuration and relevant tests if needed, without claiming execution. Preserve DB engine/topic rotation and all existing competency evidence.

## Engine-specific evidence (verify feature availability against version/edition)

| Area | SQL Server | PostgreSQL |
|---|---|---|
| Plans & measurements | Estimated vs actual plan, logical reads/CPU/elapsed time, Seek/Scan, Key Lookup, join operators, grants/spills, Query Store, waits/DMVs | EXPLAIN / EXPLAIN (ANALYZE, BUFFERS), Seq/Index/Bitmap/Index Only Scan, actual rows and loops, join methods, temp I/O, pg_stat_statements and pg_stat_activity |
| Indexes & predicates | Clustered/nonclustered, key vs INCLUDE, filtered, computed-column options, implicit conversion/SARGability, write overhead | B-tree and appropriate alternatives, partial/expression/INCLUDE indexes, visibility and heap fetches, index maintenance/write cost |
| Stats & stability | Histogram/selectivity, CE model/compatibility, cached plans and parameter sniffing, PSP where available; plan forcing/recompile only after evidence | ANALYZE, statistics targets/extended stats when applicable, skew/correlation, prepared statements generic vs custom plan; don't call these SQL Server PSP |
| Concurrency | Lock modes/escalation, READ COMMITTED vs RCSI/SNAPSHOT configuration, deadlock XML/Extended Events, transaction retry boundaries | MVCC/snapshots, explicit row/table locks, pg_locks and pg_blocking_pids, serialization retry vs deadlock, long transactions and vacuum; do not assume SQL Server lock escalation |
| Migration | Expand/backfill/contract, online/resumable index options where supported, short schema locks and log growth | Expand/backfill/contract, CREATE INDEX CONCURRENTLY constraints and invalid-index cleanup, DDL locks, validation, WAL/vacuum impact |
| Infrastructure | Partitioning, recovery model and log backups, availability groups/failover where available, replica lag, restore rehearsal and pool limits | Declarative partitioning, WAL/replication slots, physical vs logical replication, base backup/WAL archive/PITR, standby lag, vacuum and pool limits |

Do not equate SQL Server estimated costs with milliseconds or PostgreSQL plan costs with elapsed time; compare actual evidence; clearly distinguish per-loop rows from total work. A seek can be expensive with repeated lookups; a scan may be cheapest for low selectivity. An index can harm write throughput and storage. A stats refresh alone does not prove improvement. Online or concurrent index operations are not lock-free, and migration rollback may require application compatibility or forward repair. Treat replication as distinct from backup and prove recoverability by restore tests. Do not prescribe global settings or destructive operations blindly.

## Operational safety and assessment

Only execute authorized SQL against isolated disposable data/environment; default to analysis of provided artifacts. Actual execution plans and EXPLAIN ANALYZE can execute the statement, including writes; never run them against production or unknown connections. Avoid destructive DDL, failover, backup deletion, or config changes without authorization and a rollback plan. Redact SQL parameters, tenant identifiers and sensitive payloads from logs and public history. A simulated measurement is never a real benchmark. Distinguish static answers, proposed tests, and actually executed tests.

For grading use [assessment.md](assessment.md) anchors and the declared existing competency IDs: e.g. SD4 measures bottleneck evidence and verification, SD2 correctness under concurrency, LD2 explicit invariants, LD4 regression tests, SD5 recoverability, AR4 compatible incremental migration, AR5 trade-off/fitness evidence. Don't reward named features without reasoning; don't penalize a defensible alternative. Correctness/regression and measurable validation matter, not a new DB score. For plans, ask what evidence supports the suspected cause and what would disprove it. For migration, evaluate old/new version coexistence including failure mid-backfill, consistency checks and abort criteria. For outages, evaluate RPO/RTO against recovery tests, not just topology diagrams.

## Metadata and progress

Keep the existing 17-column ledger unchanged. Starting now, for primary db rows append controlled `dbtopic=<topic>; dbengine=<engine>;` after method and before optional seq/phase, e.g.
`domain=fintech; layer=db; lang=sql; stack=java-react; method=debugging; dbtopic=execution-plan; dbengine=postgresql; seq=FS-20261224-001; phase=1; query regression`.
Use `unknown` if unclassifiable, `neutral` only for actually engine-neutral DB questions. For non-db rows omit both fields (not counted). Keep original metadata on retries/regrades; selection tags /dbtopic-explicit and /dbengine-explicit only for user overrides, /db-remediation for targeted remediation. Existing untagged, domain-only, and layer-tagged legacy rows stay valid; never backfill from guesses. Save only with existing permission and reconcile latest ledger; no raw plans, SQL, logs, data, or new columns.

For rotation and DB progress count distinct non-void issued questions, including skip/assisted, excluding retries/walkthrough duplicates. Preserve original issue order and use only known tags; unavailable or unsaved issuance must be disclosed. Report known DB vs unknown-layer counts separately. Report all ten topics: issued count, percentage of known DB topics vs target, independent graded question count, recent five normalized mean and observed difficulty range (not a separate level). Report engine totals, concrete engine share vs 50/50, neutral/unknown, per-topic engine coverage/evidence, and gaps; do not infer engine from stack for historical rows. Only independent scored original cases contribute to descriptive score summaries; no missing data as zero. Show existing competency levels, due dates and domain/stack context with the usual evidence limitations; recommend next DB topic based on normal adaptive priorities and rotation. A read-only progress command must not change state or issue a new question.

Use [db_rotation.py](../scripts/db_rotation.py) with Python if available; provide chronological history records with id, layer, dbtopic, dbengine, status, optional score (normalized /100), difficulty, excluding void/retry/walkthrough before selection. It accepts action select-topic with feasible topics and optional explicit_topic (or scoped remediation); select-engine with feasible engines and optional explicit_engine; progress with history. Legacy missing attributes stay unknown. The optional parse action extracts controlled metadata from a single scenario cell; never infer missing tags. Helper is read-only, uses the existing stack evidence summary functions, does not select competency/domain or grade/write history. If Python unavailable, apply same rules manually. Run --self-test for synthetic tests.

## Primary references checked 2026-12-24

Use applicable version's official documentation before asserting feature availability or exact syntax; these links are references, not question-bank text.
- Microsoft Learn: [Cardinality Estimation](https://learn.microsoft.com/en-us/sql/relational-databases/performance/cardinality-estimation-sql-server), [Deadlocks Guide](https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-deadlocks-guide), [PSP optimization](https://learn.microsoft.com/en-us/sql/relational-databases/performance/parameter-sensitive-plan-optimization), [Online Index Operations](https://learn.microsoft.com/en-us/sql/relational-databases/indexes/guidelines-for-online-index-operations).
- PostgreSQL 18 docs: [Using EXPLAIN](https://www.postgresql.org/docs/18/using-explain.html), [Explicit Locking](https://www.postgresql.org/docs/18/explicit-locking.html), [Transaction Isolation](https://www.postgresql.org/docs/18/transaction-iso.html), [CREATE INDEX](https://www.postgresql.org/docs/18/sql-createindex.html), [Routine Vacuuming](https://www.postgresql.org/docs/18/routine-vacuuming.html). Consult matching-version documentation for extended statistics and pg_stat_statements; [current CREATE STATISTICS](https://www.postgresql.org/docs/current/sql-createstatistics.html), [current pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html) were consulted for orientation only.
