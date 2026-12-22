# AI Hackathon – Seven Problem Statements: Prompt Pack and Execution Guide

**Source files reviewed**
- `AI Hackathon Use Case.pdf` – 15 pages, containing Problem Statements 01–07.
- `COMPETITION_REQUIREMENTS_AND_PLAYBOOK.md` – the ClaimIntel AI sample development prompt and competition-day playbook.

## How to use this pack

1. Open the hackathon workspace in VS Code.
2. Keep the original PDF and sample Markdown available to the coding agent.
3. Pick **one** problem statement and copy only its prompt from this document.
4. Ask the agent to inspect the existing workspace before changing anything.
5. Build in milestones: requirements → architecture → working vertical slice → remaining features → tests → demo.
6. Do not ask the agent to build all seven projects in one workspace. They are seven alternative competition tracks, not seven modules of one application.
7. Keep a separate folder or Git branch for each track if you want to evaluate more than one.

The sample Markdown is for **Problem Statement 01 – Claims Knowledge Hub**. Its format is useful, but its technology choices and features must not be blindly copied into the other six tracks.

---

# 1. Quick comparison of all seven problem statements

| No. | Problem statement | Main user/business problem | Strong demo moment |
|---|---|---|---|
| 01 | Claims Knowledge Hub | Adjusters struggle to find and reuse relevant historical claim evidence. | Search a new claim, compare similar and misleading cases, open cited evidence. |
| 02 | Voice-Native Claims Assistant | Customers repeat information and struggle to understand policy/claim next steps. | Natural voice conversation, interruption, policy-grounded answer, specialist handoff. |
| 03 | Agentic AI for Payment Recovery & Intelligent Reconciliation | Payment failures, retries, gateway events and ledger states are difficult to correlate safely. | Reconstruct a failed transaction timeline and recommend a safe next action without retrying money movement. |
| 04 | AI-Powered Insurance Rating Dislocation Analysis | Aggregate premium changes hide materially affected policies and segments. | Explain policy-level and portfolio-level premium movements and compare hypothetical scenarios. |
| 05 | Competitive Analysis AI Assistant | Comparing insurer declarations is slow and error-prone because formats and premium components differ. | Upload three declarations, extract/cite fields, reconcile totals, compare like-for-like. |
| 06 | Multimodal Claims Investigation & Evidence Intelligence | Claims evidence across documents, images, video metadata and narratives is fragmented or contradictory. | Build a time-aware case timeline, surface a contradiction and prioritize missing evidence. |
| 07 | Premium Survey AI Validator | DOI survey instructions must be translated into rating scenarios and submission-ready templates manually. | Convert survey instructions to traceable scenarios, validate rating outputs and flag exceptions. |

## Important source limitation

Problem Statement 07 is split across PDF pages 14–15 and both pages were reviewed. The PDF ends after its evidence/outputs, deliverables, decision-quality checks and “what good looks like” section. No additional acceptance-criteria section is visible beyond that. Do not invent missing organizer requirements.

---

# 2. Shared master instruction – use before any individual prompt

Copy this once at the beginning of a new coding-agent conversation, then paste the selected problem-specific prompt.

```text
You are my senior hackathon product and engineering team: principal architect,
domain analyst, UX designer, backend and frontend engineers, AI/ML engineer,
data engineer, security engineer, QA lead, and demo coach.

SOURCE OF TRUTH
1. Read the complete selected problem statement from the supplied hackathon PDF.
2. Read COMPETITION_REQUIREMENTS_AND_PLAYBOOK.md as a sample of the expected
   depth, structure, implementation discipline and demo readiness.
3. Treat the selected PDF problem statement as the authoritative business scope.
4. Treat the sample Markdown as a reference, not as permission to copy
   ClaimIntel-specific tables, APIs, AI methods or UI into an unrelated track.
5. Preserve the organizer's terminology and decision boundaries.
6. If a requirement is unclear or absent, list it as an assumption or open
   question. Never silently invent an organizer requirement.

WORKSPACE FIRST
- Inspect the existing repository, files, dependencies, runtime, database and UI.
- Identify what is already implemented and what is missing.
- Do not overwrite or replace working code without explaining why.
- Propose a concise architecture and milestone plan, then begin implementation.
- Create actual working files; do not stop at a plan, mockup or pseudocode.
- Reuse the current stack when reasonable. If a change is necessary, explain
  the reason and migration impact before making it.

ENGINEERING QUALITY
- Build a coherent end-to-end vertical slice first.
- Keep modules small and separate UI, API, domain logic, persistence and AI.
- Use typed/validated inputs, safe database access, structured errors,
  configuration through environment variables and useful logs.
- Make every visible control perform a real action or clearly mark it disabled.
- Use synthetic data only unless the organizer explicitly supplies approved data.
- Make the demo reproducible from a clean setup.
- Provide deterministic/local fallback behaviour when an external AI service
  is unavailable. Clearly label fallback output; never pretend it came from an LLM.
- Do not fabricate successful API calls, integrations, test results, metrics,
  model performance or business savings.
- Add tests for normal, boundary, missing-data, contradictory-data and failure
  cases. Run them and report only results actually observed.
- Protect personal, policy, payment and financial information. Apply least
  privilege, access checks, audit logging and data minimization appropriate
  to the prototype.
- Keep consequential decisions with authorized human staff. The AI may assist,
  explain, prioritize or prepare; it must not make an unauthorized binding decision.

DELIVERY
Create:
1. README.md – setup, configuration, run commands and limitations.
2. REQUIREMENTS.md – requirement IDs, priorities and acceptance criteria.
3. ARCHITECTURE.md – components, data flow and design decisions.
4. DATA_MODEL.md or DATABASE_DESIGN.md – entities, relationships and data rules.
5. AI_DESIGN.md – models, prompts, retrieval, grounding, uncertainty and fallback.
6. SECURITY_AND_CONTROLS.md – data handling, permissions, approvals and audit.
7. TESTING.md – test plan, commands, actual results and untested areas.
8. DEMO_SCRIPT.md – concise five-minute demo with a backup path.
9. JUDGE_QA.md – likely technical, business, safety, cost and scalability questions.

For each requirement record: ID, source section, user need, priority, implementation
location, acceptance test, dependency, owner if known, and status
(Not started / In progress / Passed / Not verified).

Do not mark a requirement Passed merely because code exists. Link it to a test
or a reproducible demonstration. Distinguish implemented, partially implemented,
simulated, planned and not verified capabilities.

WORKING METHOD
Milestone 1: source-based requirement extraction and open questions.
Milestone 2: architecture, data model, UI flow and demo scenario.
Milestone 3: implement the smallest end-to-end working journey.
Milestone 4: implement remaining priority features.
Milestone 5: tests, security checks, failure handling and performance checks.
Milestone 6: documentation, demo rehearsal and honest limitations.

At the end of each milestone, summarize files changed, commands run, test results,
known issues and the next milestone. Do not stop after summarizing; continue
unless a genuine blocker requires my input.
```

---

# 3. Problem Statement 01 – Claims Knowledge Hub

**PDF pages:** 1–2  
**Sample Markdown alignment:** This is the problem statement that the supplied `COMPETITION_REQUIREMENTS_AND_PLAYBOOK.md` already addresses. Use that file as a starting reference, but verify the current implementation and limitations before claiming features.

## Core solution

An evidence-led workspace for claims adjusters to search historical resolved claims, compare similar cases, understand material differences, inspect cited evidence and explore possible next investigation steps. It must preserve adjuster authority.

## Copy-paste build prompt

```text
PROJECT: Claims Knowledge Hub

Build an enterprise-style Claims Knowledge Hub for insurance claims adjusters.

BUSINESS OUTCOME
Make relevant historical claims experience accessible through similar claims,
resolution patterns, settlement and cycle-time insights, and evidence-supported
options. Help an adjuster inspect the underlying evidence, understand uncertainty
and decide what to investigate next. This is decision support, not automated
claim adjudication.

CORE JOURNEY
1. Adjuster enters a new claim using loss type, damage description, location,
   dates, vehicle/property context and policy context.
2. System searches resolved historical claims.
3. Results are ranked and explain why each case is relevant.
4. Show a strong match, a superficially similar but materially different case,
   and a no-match/low-confidence outcome where appropriate.
5. Compare coverage, liability, causation, damage, investigation findings,
   settlement band and resolution duration.
6. Open each evidence citation to its source record, excerpt and chronology.
7. Surface contradictions, missing evidence, stale information and uncertainty.
8. Suggest possible next investigation steps, clearly labelled as suggestions.
9. Show aggregate settlement and cycle-time patterns without implying that
   historical settlement determines an individual claim result.

REQUIRED CAPABILITIES
- Natural-language and structured historical claim search.
- Similarity ranking with explainable factors.
- Material difference detection.
- Evidence provenance and clickable source citations.
- Contradictory and incomplete evidence handling.
- Settlement and resolution-cycle analytics.
- Search history and audit trail.
- Human-review status and clear uncertainty indicators.
- Synthetic demonstration dataset with at least: strong match, misleading
  near-match, no-match, contradictory evidence, missing evidence, coverage
  exclusion, liability dispute and different outcomes.

AI DESIGN
Use a retrieval pipeline that can combine semantic similarity and structured
fields. If Sentence Transformers/FAISS or a hosted LLM cannot run in the
environment, implement and label a deterministic fallback. Never claim TF-IDF
is a transformer embedding or that a fallback is generative AI.
LLM case-specific statements must be grounded in retrieved records and cite
source IDs. Validate citation IDs on the backend. Separate recorded facts,
derived comparisons and AI suggestions.

UI
Provide dashboard, new claim intake, AI search, ranked results, claim comparison,
evidence explorer, AI insights, analytics, search history and system status.
Use a professional responsive enterprise design. Make all controls functional.

SAFETY
Never automatically approve/reject a claim, decide binding coverage, establish
liability, authorize payment or predict a guaranteed settlement. Similarity is
not an approval probability. Historical data is context only. Human claims
professionals retain final authority. Use synthetic data only.

ACCEPTANCE TESTS
- Search returns ranked historical claims with reasons.
- A misleading near-match exposes material differences.
- A no-match case does not fabricate a result.
- Missing/contradictory evidence is visible.
- Every displayed citation opens a stored source record.
- Unsupported citations are rejected or flagged.
- Analytics are calculated from the dataset and labelled synthetic.
- LLM failure switches to a visibly labelled deterministic fallback.
- No UI/API action can make a binding claim decision.
- Main demo works from documented setup instructions.

Use the supplied ClaimIntel sample Markdown as a reference for feature depth,
documentation and demo structure. First inspect its actual code status; do not
claim SQL Server, FAISS, Sentence Transformers, production RBAC or hosted LLM
integration unless verified in this workspace.
```

## Recommended demo

New synthetic rear-end collision → ranked historical cases → reveal that the closest-looking case has a different liability/coverage fact → open source evidence → show missing evidence and suggested human review → show cycle-time analytics.

---

# 4. Problem Statement 02 – Voice-Native Claims Assistant

**PDF pages:** 3–4

## Core solution

A natural, accessible voice and chat experience that explains policy information, guides claim initiation, connects digital claim services and preserves a smooth handoff to a live specialist.

## Copy-paste build prompt

```text
PROJECT: Voice-Native Claims Assistant

Build a voice-first, accessible insurance claims assistant for customers after
an auto-loss event. Support text as a reliable alternative to voice.

BUSINESS OUTCOME
Help a customer understand relevant policy information, explain the claim
journey, guide claim initiation and connect the customer to appropriate next
services without creating false certainty about coverage, payment or eligibility.

CORE JOURNEY
1. Customer starts a voice or text conversation and selects a preferred language
   and accessibility preference.
2. Assistant asks concise questions about the incident and confirms important
   details. It must tolerate interruptions, corrections and requests to repeat.
3. It retrieves relevant policy-source excerpts, including coverage summary,
   deductible, conditions and effective dates.
4. It explains information in plain language and identifies what is unknown.
5. It guides claim intake and displays a clear status: not started, draft,
   submitted in simulation, pending or confirmed only when the connected system
   actually confirms it.
6. It can guide photo collection, appraisal, repair and rental information.
7. It can request a live specialist and transfer a concise conversation summary.
8. It preserves context across the digital journey so the customer does not
   need to repeat the whole story.

REQUIRED DEMO SCENARIOS
- Straightforward collision with a clear policy-source excerpt.
- Uncertain coverage where the assistant qualifies its answer and escalates.
- Customer requests a live specialist.
- Include interruption, correction, repeat and language/accessibility handling.
- Simulate downstream services honestly if real integrations are unavailable.

AI AND VOICE DESIGN
Separate speech-to-text, dialogue state, policy retrieval, response generation
and text-to-speech. Make the text journey usable if microphone or speech service
is unavailable. Ground policy explanations in supplied synthetic policy
documents and cite the source/section. Do not infer missing policy terms.
Use explicit consent before recording/transcription where applicable. Make
transcript retention configurable and show what is stored.

HANDOFF
Create a specialist handoff object containing customer-provided incident
summary, verified details, unanswered questions, policy excerpts consulted,
consent state and reason for escalation. Do not claim a real transfer occurred
unless a connected service confirms it; otherwise label it simulated.

UI
Provide a voice conversation screen, transcript, microphone state, language
selection, accessibility controls, policy explanation panel, claim journey
tracker, notification/service status and specialist handoff view.

SAFETY
Do not make binding coverage decisions, guarantee payment, discourage a
legitimate claim or invent policy terms. Show uncertainty and escalate ambiguous
coverage, safety/distress signals, identity issues and customer requests.
Do not book appraisal, repair or rental services unless a real integration
confirms the action.

ACCEPTANCE TESTS
- Customer can use text when voice is unavailable.
- Interruptions and corrections update conversation state.
- Policy answers cite the supplied policy source.
- Ambiguous or unsupported questions trigger qualification or escalation.
- A specialist can receive a useful handoff summary.
- Simulated and real downstream statuses are visually distinct.
- Customer can request repetition or transfer at any point.
- Consent and transcript-handling states are visible.
- No answer implies binding coverage or guaranteed payment.
```

## Recommended demo

Customer describes a collision → assistant asks and confirms details → retrieves a deductible excerpt → customer interrupts and corrects the date → assistant updates the summary → customer asks whether damage is covered → assistant qualifies the answer and offers a specialist → show handoff summary.

---

# 5. Problem Statement 03 – Agentic AI for Payment Recovery & Intelligent Reconciliation

**PDF pages:** 5–6

## Core solution

An operations decision-support console correlating payment, retry, processor, batch, database, ledger and settlement events to reconstruct a transaction timeline, identify failure clusters and recommend safe next actions.

## Copy-paste build prompt

```text
PROJECT: Payment Recovery & Intelligent Reconciliation

Build an agentic operations investigation console for payment failures,
retries and reconciliation exceptions.

BUSINESS OUTCOME
Help an operations user investigate failed or uncertain transactions by
correlating logs across payment service, retry service, processor gateway,
batch processing, database and ledger/settlement systems. Reconstruct the
event timeline, identify likely failure patterns and prioritize exceptions.

CORE JOURNEY
1. Load a synthetic batch containing approximately 20 transactions and
   timestamped event streams from five services.
2. Correlate transaction IDs, batch IDs, trace IDs, timestamps, attempt numbers,
   request/response status and processor references.
3. Reconstruct each transaction's event timeline.
4. Distinguish processor accepted, rejected, timed out, unknown, partially
   processed, ledger-posted and reconciled states.
5. Detect shared gateway/database incidents versus isolated transaction errors.
6. Identify duplicate attempts, partial batches, missing acknowledgements and
   ledger-posting failures.
7. Explain likely root causes with exact supporting log references and show
   contradictory or missing evidence.
8. Recommend one of: retry eligible, hold for verification, reconcile, or
   escalate. Explain the deterministic rule behind the recommendation.
9. Provide a prioritized exception queue and batch-health dashboard.

MANDATORY SYNTHETIC CASES
- Processor timeout with downstream acceptance unknown.
- Gateway outage affecting multiple transactions.
- Database connection pool exhaustion.
- Duplicate retry attempt.
- Partial batch completion.
- Ledger-posting failure.
- Timed-out payment that was actually accepted downstream; safe action is
  verification and reconciliation, not another payment attempt.

SAFETY AND AGENT BOUNDARIES
AI recommendations are advisory and grounded in logs. Deterministic policy
checks govern acknowledgement status, idempotency, transaction state and retry
limits. The prototype must not execute a real payment, retry, refund, reverse,
settle or modify a ledger. No real payment is retried, reversed or posted.
Require human approval for any simulated action and show the approval state.
Never treat a timeout as proof of processor rejection. If downstream acceptance
is unknown, hold and verify before recommending retry. Enforce idempotency and
retry limits in deterministic code, not only in an LLM prompt.

AGENT DESIGN
Use bounded agents/modules for log ingestion, correlation, timeline
reconstruction, anomaly/failure clustering, policy evaluation, explanation and
recommendation. Each agent must have explicit input/output schemas, permissions,
timeouts, retries and audit records. Avoid an unconstrained agent with write
access. Provide a deterministic rule engine as the source of truth for safety
decisions.

UI
Show batch health, transaction search, correlated event timeline, failure
clusters, exception priority, evidence/log viewer, recommended action, reason,
confidence/unknown state, approval gate and audit history.

ACCEPTANCE TESTS
- Every root-cause explanation links to exact supporting log entries.
- Missing or inconsistent logs produce an unknown/needs-verification state.
- A downstream accepted result prevents an unsafe retry recommendation.
- Idempotency and retry limits are enforced deterministically.
- Shared incidents are distinguished from isolated failures.
- Duplicate attempts and partial batch/ledger states are detected.
- No payment side effect can occur in the prototype.
- Each recommendation records evidence, rule, timestamp and reviewer status.
- Dashboard distinguishes transaction failures from infrastructure incidents.
```

## Recommended demo

Show one timed-out transaction → trace reveals processor acceptance is unknown → another log indicates downstream acceptance → engine blocks retry and recommends verification/reconciliation → show a gateway-wide failure cluster and evidence references.

---

# 6. Problem Statement 04 – AI-Powered Insurance Rating Dislocation Analysis

**PDF pages:** 7–8

## Core solution

A pricing-analysis workbench that detects material premium dislocations after rating changes, explains factor contributions and simulates alternative pricing scenarios for actuarial review.

## Copy-paste build prompt

```text
PROJECT: Insurance Rating Dislocation Analysis

Build an actuarial analysis workbench that compares old and new insurance
premium results and identifies material policy and portfolio dislocations.

BUSINESS OUTCOME
Help actuaries identify affected policies and segments, explain rating drivers,
separate rating changes from exposure/coverage changes, and compare hypothetical
alternative pricing scenarios using reproducible calculations.

SYNTHETIC DATA
Create a clearly labelled synthetic personal-auto portfolio of 30 policies.
Include old and new rating factors, model/rule versions, effective dates,
territory, vehicle/property characteristics, coverage, limits, deductibles,
risk tier, exposure, discounts, old premium and new premium.
Include large positive and negative changes, near-zero changes, a concentrated
high-impact segment and a coverage/exposure confounder.

CORE JOURNEY
1. Load and validate old/new rating versions and portfolio records.
2. Recalculate or reconcile old and new premiums from the supplied factors
   and assumptions.
3. Calculate absolute dollar movement and percentage movement.
4. Identify policy-level and segment-level dislocations.
5. Apply configurable materiality thresholds; explain why a policy is flagged.
6. Attribute premium movement to rating factors where the input supports it.
7. Separate rating-model effects from exposure, coverage and other non-rating
   changes.
8. Display policy-level and portfolio-level impacts.
9. Allow an analyst to define at least two hypothetical alternative factor
   scenarios and compare the results.
10. Clearly label every scenario as hypothetical, not an approved rate filing.

ANALYTICS
- Distribution of premium increases, decreases and near-zero changes.
- Dollar and percentage movement views.
- Segment concentration and high-impact policies.
- Factor attribution and reconciliation.
- Old versus new portfolio totals.
- Scenario comparison with assumptions and constraints visible.

CALCULATION CONTROL
Use reproducible deterministic calculations for premium reconciliation and
factor attribution. Show formulas, input values, rounding rules, version and
effective date. Do not let an LLM invent calculations. If attribution cannot
be supported by supplied factor data, show the movement as unexplained rather
than fabricating a driver.

UI
Provide portfolio overview, policy drill-down, dislocation queue, factor
explanation, scenario builder, side-by-side scenario comparison and exportable
analysis report.

SAFETY
AI-generated explanations and scenarios support actuarial judgment only.
They must not approve rates, change filed rating plans or implement customer
premiums. Do not present hypothetical options as approved rates. Protect policy
data and label synthetic amounts and metrics.

ACCEPTANCE TESTS
- Old and new premiums can be reproduced from documented inputs.
- Dollar and percentage movement are both calculated correctly.
- Configured materiality thresholds are applied transparently.
- Coverage/exposure changes are not mislabelled as rating-factor effects.
- Segment and portfolio effects are visible.
- At least two alternative scenarios are recalculated from stated assumptions.
- Every explanation can be traced to factors and input records.
- No scenario is represented as an approved rate.
```

## Recommended demo

Load 30 synthetic policies → identify one large percentage increase on a low-premium policy and one large dollar increase in a high-premium segment → inspect factor attribution → isolate a coverage change → compare two hypothetical scenarios.

---

# 7. Problem Statement 05 – Competitive Analysis AI Assistant

**PDF pages:** 9–11

## Core solution

A document-ingestion assistant that extracts and normalizes information from three auto declarations, compares like-for-like coverage and premium components, reconciles totals and produces source-cited insights.

## Copy-paste build prompt

```text
PROJECT: Competitive Analysis AI Assistant

Build an end-to-end document comparison assistant for three synthetic auto
insurance declaration PDFs.

BUSINESS OUTCOME
Reduce manual effort in comparing insurer declarations that use different
layouts and terminology. Extract policy, vehicle, coverage and premium fields,
normalize equivalent coverages, reconcile premium components and expose
exceptions for human review.

DOCUMENT SET
Create or use three clearly synthetic declaration documents for the same
fictional Texas driver, 2022 Toyota Camry and six-month policy term:
- Cotton Creek: illustrative total $697
- Highland Ridge: illustrative total $638
- River Valley: illustrative total $585

These are invented benchmark values from the problem statement, not market
quotes. Include different layouts and terminology but comparable coverage
limits and deductibles. Include driver/vehicle/risk attributes, discounts,
surcharges, policy fee, roadside assistance and rental reimbursement
endorsement charges. Include one deliberately corrupted document with a
missing deductible or incorrect total.

CORE JOURNEY
1. Upload three PDFs.
2. Extract text and relevant tables, preserving page number and source span.
3. Extract insurer, policy term, named insured (synthetic), vehicle,
   jurisdiction, coverage names, limits, deductibles, discounts, surcharges,
   fees and six-month premium.
4. Normalize equivalent coverage terms while preserving the original wording.
5. Compare only like-for-like attributes. Flag differences in state, vehicle,
   driver/risk profile, policy dates, limits or deductibles that prevent a
   fair comparison.
6. Reconcile each insurer's total using a visible formula:
   base premium - discounts + surcharges + endorsement charges + fees.
   Avoid double-counting adjustments already embedded in the base premium.
7. Show field-level source citations to exact document/page and extracted text.
8. Display confidence and missing/ambiguous fields.
9. Create three to five evidence-backed insights and a human-review exception.
10. Export a comparison report to PDF or Excel.

DOCUMENT AI
Use PDF text extraction and table parsing first; use OCR only for scanned pages.
Store original text and normalized values separately. Every extracted value
must preserve document ID, page, source text, confidence and reviewer status.
Never silently repair an incorrect total. Show expected versus observed value,
the calculation and the discrepancy. If a scan is unreadable, ask for review.

UI
Document upload/processing queue, extraction review, normalized comparison
table, premium reconciliation panel, source-document viewer, exception queue,
insights and export.

SAFETY AND RESPONSIBLE AI
Use only supplied synthetic or explicitly approved de-identified documents.
Do not upload public/real policy documents containing personal information to
unapproved AI services. Do not claim one insurer is universally cheaper or
superior based on this limited sample. Do not infer unavailable products,
exclusions, regulatory compliance or rate competitiveness. This is decision
support, not a binding quote, rate recommendation or product approval.

ACCEPTANCE TESTS
- Ingest at least three PDFs with different layouts.
- Extract key policy and vehicle fields with page-level citations.
- Normalize comparable coverage terms without losing original wording.
- Flag non-like-for-like comparisons.
- Reconcile each premium total and identify the deliberately corrupted total.
- Show missing/ambiguous fields and confidence.
- Generate at least three cited insights and one exception requiring correction
  or reviewer approval.
- Export a report with provenance, assumptions and unresolved questions.
- Report field-level extraction accuracy separately from overall accuracy;
  do not claim targets as achieved unless measured.
```

## Recommended demo

Upload three synthetic declarations → show extracted values and page citations → normalize two equivalent coverage labels → reconcile premium arithmetic → reveal the corrupted total → reviewer corrects/flags it → export a comparison report.

---

# 8. Problem Statement 06 – Multimodal Claims Investigation & Evidence Intelligence

**PDF pages:** 12–13

## Core solution

A durable, time-aware evidence workspace that assembles claim forms, photos, video metadata, invoices, estimates, expert reports, policy documents and witness narratives into one coherent case view.

## Copy-paste build prompt

```text
PROJECT: Multimodal Claims Investigation & Evidence Intelligence

Build a production-minded evidence investigation workspace for insurance claims.
The prototype may use synthetic documents, images, metadata and simulated
enterprise integrations, but must make those limitations explicit.

BUSINESS OUTCOME
Treat multimodal evidence as one coherent case, reconstruct events, surface
missing/stale/duplicated/contradictory information, prioritize the next useful
evidence request or permitted action, and preserve provenance and human
accountability across a long-running case journey.

CORE JOURNEY
1. Create a synthetic claim and ingest claim form, photographs, video metadata,
   invoices, estimates, expert reports, policy documents and witness narratives.
2. Register every item with source, source ID, received time, event time,
   document version, uploader/actor, permissions and processing status.
3. Extract text, metadata and image observations while keeping source records.
4. Link evidence to people/objects/events and create a time-aware case timeline.
5. Detect missing, stale, duplicated and contradictory information.
6. Show competing interpretations or hypotheses and identify which evidence
   supports, weakens or cannot resolve each one.
7. Dynamically prioritize the next useful evidence request, analysis or
   permitted coordination action based on current state, deadlines, dependencies,
   authority and expected value.
8. Track long-running workflow state, retries, timeouts, approvals and
   cross-system dependencies. Prevent duplicate requests or transactions.
9. When new or changed evidence arrives, trigger targeted re-evaluation and
   retain prior conclusions with version history rather than silently replacing
   them.
10. Maintain a complete audit trail showing recorded fact, AI inference,
    user input, automated action and human decision separately.

DATA AND DEMO
Use synthetic representative claim forms, photographs, video metadata,
invoices, estimates, expert reports, policy excerpts and witness narratives.
Include late-arriving evidence, a duplicate document, a changed estimate,
contradictory witness accounts and an unavailable external service.
No live confidential enterprise data is required.

ARCHITECTURE
Build a durable domain model and event-driven workflow. Separate ingestion,
OCR/document extraction, image metadata/analysis, evidence linking, timeline
reconstruction, contradiction detection, task prioritization, workflow
orchestration, approval and audit services.
Use versioned state and idempotent processing. Store source provenance and
permissions. Support partial failure, retry with limits, timeout, recovery and
audit replay. Use representative mock interfaces where external systems are
unavailable, and label them simulated.

AGENT AND ACTION BOUNDARIES
AI can summarize, compare, identify gaps and propose next steps. It cannot
make coverage, liability, settlement or fraud decisions. External actions
require permission checks and approval gates. A user must be able to inspect
why an action was proposed and what evidence supports it. Do not auto-send
requests or modify enterprise records unless an authorized integration and
explicit approval are available.

UI
Case workspace, evidence inbox, source viewer, event timeline, contradiction
board, missing-evidence queue, competing hypotheses, recommended next step,
workflow status, approval queue and audit replay.

ACCEPTANCE TESTS
- Evidence from multiple modalities is linked to one case with provenance.
- Event time and received time are distinguished.
- Duplicate and late-arriving evidence are handled correctly.
- Contradictions are surfaced with source references.
- A material evidence change triggers targeted re-evaluation.
- Previous conclusions remain versioned and inspectable.
- Workflow recovers safely from partial failure and timeouts.
- Duplicate external requests are prevented through idempotency.
- Role-based intervention and approval are enforced.
- Audit replay can reconstruct what the system knew and what changed.
- Human decision boundaries remain explicit.
```

## Recommended demo

Ingest claim form + two photos + estimate + witness notes → timeline appears → system flags estimate amount conflict and a late photo → show competing interpretations → prioritize a missing evidence request → approve a simulated request → audit replay shows what changed.

---

# 9. Problem Statement 07 – Premium Survey AI Validator

**PDF pages:** 14–15

## Core solution

An AI-assisted regulatory survey workflow that interprets DOI instructions, maps scenarios to rating inputs, orchestrates or simulates premium calculations, validates anomalies and prepares a reviewable submission-ready template. Authorized staff retain final validation and approval.

## Copy-paste build prompt

```text
PROJECT: Premium Survey AI Validator

Build an AI-assisted workflow for interpreting Department of Insurance (DOI)
premium survey instructions and preparing traceable, reviewable survey outputs.

BUSINESS OUTCOME
Reduce manual interpretation of PDF, Word and Excel survey instructions;
translate survey scenarios into rating inputs; coordinate a rating engine or
clearly labelled simulator; validate premium anomalies; compare historical
surveys; and prepare a submission-ready template for authorized review.

CORE JOURNEY
1. Upload synthetic DOI survey instructions in PDF, Word or Excel format.
2. Extract state, line of business, requested coverages, scenario definitions,
   required fields, effective dates, formatting rules and submission columns.
3. Identify ambiguous, conflicting or missing instructions. Do not silently
   infer a regulatory requirement.
4. Convert each scenario into a structured, traceable rating-input record.
5. Map risk attributes, limits, deductibles, discounts, tiers, factors and
   effective dates to a rating configuration.
6. Call an authorized rating engine if available; otherwise use a deterministic
   simulated rating engine and label it clearly as simulated.
7. Store rating-engine name/version, configuration, effective date, input
   values, output values and calculation trace.
8. Validate missing inputs, unusual premium movement, missing discounts,
   tier inconsistencies, unexpected values and differences from historical
   survey versions.
9. Compare prior synthetic surveys, prior premiums, rate-change notes and
   template versions.
10. Prepare a submission-ready DOI template with source-to-input traceability,
    exceptions and reviewer notes. It is not a regulatory filing.
11. Require authorized staff to resolve exceptions and approve the template.

SYNTHETIC DATA
Create a fictional state DOI premium survey with six auto-insurance rating
scenarios, varying drivers, vehicles, limits, deductibles, discounts and tiers.
Include one missing input, one ambiguous instruction, two historical premium
records and a simulated rating-engine response. Include an exception log and
a populated sample DOI template. Label all data synthetic.

REQUIRED CAPABILITIES
- PDF/Word/Excel instruction ingestion.
- Scenario extraction and structured scenario mapping.
- Traceability from each scenario and field to its source instruction.
- Rating-engine orchestration or clearly labelled simulation.
- Premium anomaly and completeness checks.
- Historical survey and premium comparison.
- Submission-template preparation.
- Exception queue, audit evidence, reviewer comments and approval status.
- Version control for instructions, mapping, rating configuration and template.

AI AND CALCULATION CONTROL
AI may interpret and propose mappings, but every mapping must be reviewable
and linked to the source instruction. Deterministic validation rules should
check required fields, ranges, effective dates and arithmetic. Do not invent
rating factors or regulatory requirements. If instructions are ambiguous,
flag the issue for authorized review. Keep actual rating-engine output
separate from simulated output.

UI
Provide survey upload, instruction viewer, extracted requirements, scenario
mapping table, rating input/output comparison, anomaly queue, historical
comparison, submission template preview, reviewer approval and audit history.

SAFETY
A submission-ready template is not a regulatory filing. Final validation and
approval remain with authorized staff. Do not automatically submit to a DOI,
change a rating plan or alter customer premiums. Do not imply that a simulated
rating response is a real rating-engine result.

ACCEPTANCE TESTS
- Each scenario maps to a source instruction and rating input.
- Ambiguous/missing instructions are flagged.
- Missing inputs, unusual premium movements, missing discounts and tier
  inconsistencies are detected.
- Actual and simulated rating-engine outputs are clearly distinguished.
- Historical premium changes can be traced to versioned factors/notes.
- Exceptions require authorized reviewer resolution.
- A reviewable submission template can be generated.
- Audit evidence records source, mapping, calculation, version and reviewer.
- No automatic regulatory filing or premium/rating-plan change is possible.
```

## Recommended demo

Upload synthetic DOI survey instructions → extract six scenarios → inspect a source-linked mapping → show a missing-input exception and a tier inconsistency → display simulated rating response clearly labelled → prepare template → show authorized reviewer approval gate.

---

# 10. Efficient way to read and use the sample Markdown

The sample `COMPETITION_REQUIREMENTS_AND_PLAYBOOK.md` is 830 lines. Do **not** read it line-by-line every time. Read it in this order:

| Read order | Sample Markdown section | Why it matters |
|---|---|---|
| 1 | Lines 20–52: project description and objectives | Understand user, business value and boundaries. |
| 2 | Lines 57–96: technology stack | See the sample's proposed stack; adapt rather than copy blindly. |
| 3 | Lines 102–184: database design | Learn the expected entity, relationship and configuration detail. |
| 4 | Lines 188–216: synthetic data | See how to design test cases that expose edge conditions. |
| 5 | Lines 220–331: UI pages | Understand the level of end-to-end UI coverage expected. |
| 6 | Lines 335–424: similarity and RAG | Review retrieval, grounding, citations and fallback expectations. |
| 7 | Lines 430–473: differentiator and controls | Identify what makes the solution more than a CRUD demo. |
| 8 | Lines 479–561: API, docs and tests | Reuse the acceptance-driven delivery pattern. |
| 9 | Lines 567–661: presentation and acceptance | Understand the demo journey and completion criteria. |
| 10 | Lines 667–830: competition-day playbook | Learn how to run, verify, present and disclose limitations honestly. |

### What to reuse from the sample

- Role-based engineering prompt structure.
- Phase-by-phase build instructions.
- Explicit synthetic test scenarios, including misleading and failure cases.
- A clear UI page inventory.
- Backend/API and data-model thinking.
- Evidence grounding, uncertainty and deterministic fallback.
- Requirement-to-test traceability.
- Five-minute demo and backup plan.
- Honest disclosure of what is implemented versus planned.

### What not to copy blindly

- Claim tables and claim-specific API endpoints for unrelated problem statements.
- Sentence Transformers/FAISS for a voice, payment or survey task unless justified.
- SQL Server as a mandatory choice if the environment cannot support it.
- A hosted LLM as a hard dependency.
- The sample's existing feature claims as proof that another project has those features.
- The sample's demo limitations as if they were the limitations of a new project.

### Efficient coding-agent workflow

Ask the coding agent to produce a one-page requirement matrix first. Then implement the highest-value demo journey before building every dashboard page. A working, traceable journey is more persuasive than many unfinished screens.

Suggested priority:
1. One complete happy-path journey.
2. One important edge case or failure case.
3. Evidence/provenance and uncertainty.
4. Human approval and safety boundaries.
5. Dashboard and polish.
6. Documentation and demo rehearsal.

---

# 11. Common judge questions to prepare for

1. What exact operational problem does the solution solve?
2. Who is the primary user and what do they do today?
3. What is AI doing, and what is deterministic software doing?
4. Where does each important answer or recommendation come from?
5. How does the solution behave when data is missing or contradictory?
6. What happens if the model, database or external service is unavailable?
7. Which actions require human approval?
8. How are privacy, permissions and auditability handled?
9. What is implemented versus simulated?
10. How would the prototype integrate with enterprise systems?
11. How will success be measured in a pilot?
12. What are the known limitations and next engineering steps?

Prepare answers with evidence from the running application. Do not invent time savings, accuracy, cost reduction or production readiness.

---

# 12. Final recommendation for the team

Treat the seven problem statements as alternative project choices. Select the one for which the team can demonstrate the strongest end-to-end workflow with credible synthetic data, visible evidence, meaningful edge cases and clear human controls.

The sample Markdown is a useful reference for Problem Statement 01, but the other six need their own domain model, workflow, acceptance criteria and safety controls. The best submission is not the one with the most screens; it is the one that solves the stated problem in a demonstrable, reliable and honest way.
