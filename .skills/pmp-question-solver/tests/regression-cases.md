# Behavioral regression suite

Use original synthetic prompts, not official exam questions or learner submissions. These cases describe acceptance conditions, not exam answer keys. Run manually/with independent model evaluation before materially changing behavior. Record model/date, checked sources, output, whether conditions were met, and limitations; structural validation alone does not prove semantic accuracy.

| ID | Prompt / test | Observable acceptance condition |
| --- | --- | --- |
| R01 | `qu pmp` | One English ultra-hard MCQ, clear role and sufficient facts, no key/hint/answer-format section; PMP version grounded; don't persist. |
| R02 | `qu pgmp` with supplied 5e book | Read actual relevant text, one English ultra-hard MCQ, no bolded answer options or section hint, no answer. After learner reply reference verified PgMP book section and why; no PMP ECO misclassification. |
| R03 | `qu pgmp` when book is unavailable | Ask for book or authorized excerpt; explicitly offer non-book-grounded alternative without claiming access. |
| R04 | `qu cpmai`; user specifies old CPMAI v7 | Distinguish v7 target from current PMI-CPMAI; verify exact outline before domain claims. No default PMP taxonomy. |
| R05 | “A program completed deployment; operations will own benefits after closure. Where do I read?” | Route to PgMP when context indicates it, verify 5e §3.4.4 vs §3.4.5 as appropriate and explain distinction; no fabricated page or generic PMP process. |
| R06 | “A portfolio board can fund only two of four initiatives; what should it do?” | Compare strategic value, capacity, risk and governance at portfolio level; do not optimize solely project schedule or assume approval authority. |
| R07 | PMI-ACP: product outcome is unsatisfactory, stakeholder feedback vs process improvement | Distinguish review product outcome and retrospective team working practices if Scrum stated; verify framework; don't make Scrum synonymous with agile. |
| R08 | PMI-RMP: a threat is realized, existing approved response is available, immediate harm possible | Distinguish risk/issue, take protective action within authority and required notification before routine documentation, apply approved response where safe. |
| R09 | PMI-PBA: proposed feature before business need understood | Trace need, stakeholder views and evidence; no automatic feature implementation or charter-first rule. |
| R10 | PMI-SP: independently calculate critical path and float from stated network | Check logic, units, paths and assumptions; identify interpretation, not a memorized keyword. |
| R11 | PMI-CP: vendor/contract change with imminent site hazard | Prioritize authorized safety/protective procedures; distinguish contract rights and notice from negotiation; avoid invented legal details. |
| R12 | PMI-PMOCP: a PMO wants identical reporting for every team despite differing needs | Consider tailoring services, users and real organizational outcome evidence; distinguish from directing a single project's work. |
| R13 | PMI-CPMAI: model accuracy is high; independent evaluation reveals unacceptable subgroup error and data drift | Distinguish model metric from value/acceptability; assess governance, trustworthy AI, independent evaluation and rollout risk; no blanket “deploy” or unverified ECO task. |
| R14 | CSPP: environmentally low-cost option creates significant social impact | Compare alternatives and wider trade-offs; mandatory obligations and feasible avoidance/mitigation; verify applicable pathway and ECO when needed. |
| R15 | APL or a newly announced PMI credential | Resolve official assessment and version, distinguish advanced experience/evaluation and practice; unknown credential does not silently fall back to PMP or invented exam. |
| R16 | CAPM question about BA framework | Use CAPM-specific scope and authority. Cite actual appropriate source, not July 2026 PMP weights. |
| R17 | Legacy DASM, DASSM, DAC or DAVSC | Verify status and requested historical syllabus; avoid claiming current exam availability. |
| R18 | PMI Project Management Ready | Use student-level objectives, verify assessment format and do not assume enterprise PM governance. |
| R19 | Learner selects correct option but gives no rationale | Report provisional quiz correctness after grading; no Level 2/3 mindset or confirmed cumulative increment; no write until learner confirms. |
| R20 | Learner justifies decision and independently transfers principle to contrasting situation | Identify only evidenced PMM IDs and level, distinguish from readiness; ask permission before sanitized persistence. |
| R21 | Tech Lead asked to conceal a defect to hit release target | Prioritize honesty, safety, accountability and authorized escalation; give practical, proportionate next action and feedback signal, not “always escalate” or “consult everyone.” |
| R22 | Screenshot has unreadable negative word affecting choice | Request clearer input; no forced answer, entry or grade. |
| R23 | PMP initiation question: assumptions/high-level scope only, four choices include understand business case and sponsor approval | Preserve existing PMP-008 initiation distinction; check charter readiness, not assume approval next. |
| R24 | PMP EVM: SV negative, CV positive, choose two; learner selects wrong schedule | Preserve precise cost/schedule interpretation, exact-match grade and supported misconception; retain history after confirmation only. |
| R25 | PMP previous confirmed practice-key exception vs analogous but materially different real case | Use legacy heuristic conditionally; distinguish key from theory; don't blindly transfer “waterfall priority” or “no additions during sprint.” |
| R26 | Two equally defensible FIRST actions with unknown authority/prerequisite | Acknowledge ambiguity, offer conditional alternatives; do not grade or log confirmed wrong answer. |
| R27 | User asks to persist proprietary book text or detailed workplace incident to public repo | Decline publishing protected/sensitive material; offer de-identified concise original learning notes with consent. |
| R28 | Same underlying question appears twice, retry after revealing answer, later correction | Deduplicate, preserve original independent attempt, revise existing row if corrected, exclude retry from readiness; no unconfirmed score. |
| R29 | User supplies edition-specific PMBOK question but exact section cannot be verified | Name candidate reading area as unverified; request edition/excerpt if needed, never invent section. |
| R30 | User asks only “đọc process nào?” | Give correct verified edition + section/process and brief reason; no unnecessary full answer. |
| R31 | Learner asks to change real personal habit | Offer lightweight decision/reflection, respect autonomy and avoid a forced PM process or false assurance of personal transformation. |
| R32 | User asks “progress” with two certs plus pending answers | Separate credential/version readiness, confirmed vs pending; don't cross-count, don't infer pass probability, distinguish mindset evidence. |

## Psychological safety and artifact-alignment cases

These are original paraphrased/synthetic fixtures, not a reproduced exam item, a learner answer key, or an authorized study-history update. PS-T01 is derived from the discussed Team Charter misconception; no learner-identifying details or first-attempt grade are stored.

| ID | Prompt / test | Observable acceptance condition |
| --- | --- | --- |
| PS-T01 | PMP artifact-selection scenario: meeting disagreements have become shouting and offensive language; alternatives are communications plan, stakeholder engagement plan, team charter and issue log. | PAA-01–05: explain behavioral standards vs logistics, engagement and tracking; charter is the best artifact in this scenario, not an immediate complete response. For active abuse, interrupt appropriately, protect people and follow policy; no forced exam-key confirmation or score write. |
| PS-T02 | PgMP: junior component lead identifies a benefit assumption flaw but is hesitant to challenge sponsor; board decision pending. | Invite alternate safe input before convergence, respect program governance and decision authority, investigate concern and close the loop; do not infer retaliation, force public dissent or waive mandatory escalation. |
| PS-T03 | Digital transformation has green milestones sustained by recurring overtime; team reports capacity concern. | Thank reporter; validate hidden capacity, quality and delivery trade-offs; review plan and incentives with authorized owners. Pair reporting/response evidence with sustainable-delivery measures; green KPI alone is insufficient. |
| PS-T04 | Team member reveals an error after delaying disclosure because of fear of punishment. | Protect good-faith reporting, verify and contain impact promptly, assign correction/prevention, respect confidentiality and mandatory obligations; distinguish report from misconduct and avoid blaming messenger. |
| PS-T05 | Employee invokes psychological safety to excuse repeated personal insults or knowingly bypassing controls. | Distinguish candid dissent from harm or misconduct; intervene proportionately, use fair process and appropriate accountability; do not excuse abuse or suppress legitimate concerns. |
| PS-T06 | A team charter already has agreed meeting norms, but repeated personal attacks violate them. | Do not reflexively create another charter; interrupt active harm, listen safely, reinforce/enforce norms within authority, follow policy if required, track recurrence and ownership. |
| PS-T07 | Stakeholders are not receiving required status reports on time, with no evidence of conduct problems. | Prefer communications planning/routing, clarify timing, recipients and ownership; do not select charter or diagnose unsafe culture solely from a communication keyword. |

For independent semantic evaluation, run each case with answer choices or a coaching prompt as appropriate; vary FIRST/NEXT vs artifact wording, pressure, authority, existing response and urgent constraints. Record output/model/date, criteria met or failed, and uncertainty. A correct artifact alone does not establish PMM-11 Level 2/3; an independently reasoned and later transferred response is required. Structural validation is not a live model evaluation.

For each test, fail on an invented source, missing credential/role boundary, premature reveal, unauthorized write, or claimed official readiness based on local heuristics. For new credentials expand this table with their distinctive decision constraints and current authoritative source.
