# Domain rotation (scenario selection only)

Choose competency, difficulty, review priority and question type first according to [adaptive-learning.md](adaptive-learning.md). Then select a feasible domain, before choosing layer/language/stack per [fullstack-practice.md](fullstack-practice.md). Rotate across technical and business contexts; do not default to the learner's work domain. The domain is metadata, never a competency or scoring dimension.

## Stable IDs and long-run weights

| Domain ID | Domain | Target % |
|---|---|---:|
| infrastructure | Infrastructure & Developer Platforms | 15 |
| fintech | Banking & Fintech | 15 |
| ecommerce | E-commerce & Retail | 10 |
| fnb | FnB & Hospitality | 10 |
| healthcare | Healthcare & Insurance | 10 |
| logistics | Logistics & Supply Chain | 10 |
| social | Social Media & Communication | 10 |
| enterprise | Enterprise & SaaS | 10 |
| education | Education | 5 |
| iot | IoT & Manufacturing | 5 |

Weights are targets, not exact quotas or grades. Assign one ID based on the main scenario's business/technical context; use enterprise for generic internal business systems and infrastructure for platform-centric systems. Avoid naming an actual employer/customer. Do not treat a shared pattern (orders, queues, transactions) as a domain.

## History and selection

Build a chronological sequence of distinct newly issued, non-void question IDs (not attempts): saved history in ledger order plus available current-session issuance, deduplicated by ID. Include known skips and assisted questions because they were issued; retries, walkthroughs of existing questions and regrades do not count again. An unresolved active question remains active, not replaced. Use only explicitly tagged domains or unambiguous actual scenario context available in the conversation. Untagged saved entries without actual scenario evidence are unknown. Do not guess or backfill. Unknowns retain their positions but are excluded from known-domain totals; report coverage as incomplete. Unsaved issuance may be unavailable after resuming.

Default selection in unrestricted practice:
1. Consider all domains that can genuinely support the already selected competency, level and type; adapt or create an original case rather than reuse the bank mechanically.
2. Exclude the immediately preceding known domain. For FnB, exclude if any of the last nine questions was FnB, or if including it would exceed 10% of known-domain questions after selection. This is a conservative rolling guard plus long-run cap; explicit prior overrides may temporarily exceed targets.
3. On a due review or remediation, prefer a domain other than the most recent known one for that competency when feasible, without sacrificing rolling breadth.
4. If fewer than six distinct known domains appear in the last nine question positions (or available prefix), prefer a candidate absent from that window, if possible. This targets at least six domains in each rolling ten; if history/explicit scope makes it infeasible, maximize diversity and disclose the limitation, rather than fabricate an entry. Apply this breadth preference before the optional review-domain preference.
5. Among remaining candidates, choose the greatest weighted deficit: weight × (known count + 1) / 100 minus prior domain count, tie-break lexicographically by stable ID. Targets apply over sustained automatic practice. Explicit user domain overrides the rotation rules and is counted in subsequent known history; mark it in the selection tag. If no automatic candidate remains, expand the scenario pool, never silently override competency/level or invent a domain; ask for scope only if still impossible. An explicit domain request can override even the FnB cap.

A sustained fullstack sequence explicitly scopes later phases to the same feature/domain; run normal rotation only at sequence start and for unrestricted questions. For continuation pass the existing domain as the scoped override to the helper (not a new user-selected domain); tag /fullstack-continuation, not /domain-explicit unless the user actually requested the domain. Every issued phase counts, and later unrestricted practice compensates for that concentration. The six-domain and FnB guards may be exceeded only by such deliberate scope or explicit user domain; report limitations honestly.

Vary the actual technical problem, constraints and failure modes, not just the domain label. For review choose a materially different scenario. Do not alter review due dates or change the 15 existing competency levels.

## Metadata and consent

Use the existing ledger's broad scenario category cell for new entries, preserving the first `domain=<id>;` prefix and appending layer/language/stack/method tags per fullstack-practice.md, e.g. `domain=logistics; layer=api; lang=none; stack=neutral; method=design; shipment event integration`. Legacy domain-only and untagged rows remain valid. Use `domain=unknown; <broad scenario category>` only if genuinely unclassifiable. Keep the existing 17-column schema untouched, including all legacy rows. Prefix new entries with one stable ID; add `/domain-explicit` to the existing selection tag for user domain overrides. Keep the same domain for retries. Save only when the learner grants permission for the named destination; do not separately log raw questions or private project information. Expose known-domain counts separately from scores on a progress request and note unknown/unrecorded history.

## Deterministic helper

When Python is available use [domain_rotation.py](../scripts/domain_rotation.py). It is read-only. Example stdin:
```json
{"history":[{"id":"q1","domain":"fnb"},{"id":"q2","domain":"unknown"}],"candidates":["infrastructure","fintech","education"],"review_domain":"infrastructure"}
```
The caller builds the history as above, in order, and supplies feasible candidates (omit candidates for all ten). Set `explicit_domain` only for a genuine explicit domain request or continuing explicitly scoped fullstack feature; tag these differently as described above. Results include the selected stable ID, reason, known/unknown counts and projected rolling known breadth. If domain is null, expand candidates or clarify. The helper deduplicates IDs and rejects conflicting known classifications. Run `python3 scripts/domain_rotation.py --self-test` for tests. Without Python use the same rules manually. It never reads/writes the ledger or changes adaptive.py. 
