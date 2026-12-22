# Premium Survey AI Validator

## 1. Document purpose

This document is the working requirements and implementation playbook for the
**Premium Survey AI Validator** hackathon project.

Use it as the engineering source of truth together with the supplied problem
statement. It adapts the style of the competition sample playbook to Problem
Statement 07. It does not replace missing organizer requirements or invent
factual DOI rules.

## 2. Executive summary

Premium Survey AI Validator is an AI-assisted regulatory survey workflow that
helps authorized insurance staff turn synthetic DOI premium-survey instructions
into traceable, reviewable survey outputs.

The target application should:

- ingest PDF, Word and Excel instructions;
- extract requirements and rating scenarios;
- link every proposed mapping to source evidence;
- distinguish actual rating-engine output from deterministic simulated output;
- detect completeness and premium anomalies;
- compare historical surveys and premiums;
- prepare a reviewable DOI-template-style preview (not a certified or
  filing-ready form);
- require authorized staff to resolve exceptions and approve the result;
- preserve versions and an auditable evidence trail.

This prototype is **not** a real regulatory filing system and must never submit
anything to a DOI or alter a rating plan or customer premium.

## Verified implementation snapshot

This playbook contains both the intended product requirements and the current
hackathon prototype. Treat this section and the status column in §21 as the
verified implementation baseline; requirements elsewhere describe the target
unless explicitly marked implemented.

| Capability | Current prototype status |
|---|---|
| Upload | PDF, DOCX and XLSX uploads are supported. PDF text is extracted; scanned-image OCR is not. |
| Scenario extraction | Deterministic extraction is the dependable baseline. Optional Ollama output is accepted only when source text and field values can be verified; broad arbitrary-instruction accuracy is not established. |
| Evidence | Scenario fields link to source document/page or paragraph/table-row/worksheet-row evidence. Evidence is reviewable; it is not a character-level quote locator. |
| Synthetic examples | The seed creates a combined six-scenario PDF packet, DOCX and XLSX samples, six separate plain report-style scenario PDFs, and four fictional insurer-style premium reports. Each upload creates its own survey packet; S06 preserves both conflicting limit statements. |
| Validation | Synthetic checks cover required inputs, vehicle-year range, S06 ambiguity/conflict, S04 tier inconsistency, S03 missing-discount signal and premium movement. |
| Rating | The deterministic local simulator is the default. A local mocked mode is also available. Neither mode connects to BRM, Earnix or another live engine. |
| Premium analysis | The dashboard selects a current uploaded packet and a versioned prior-year synthetic reference, totals only matched completed ratings, and shows percentage movement. Factor attribution and drill-down use stored 2026 inputs/factors plus the current simulated calculation trace; unrated cases are excluded. A CSV export contains rated comparisons only. |
| Decision quality | The dashboard reports rating coverage, factor-math reconciliation, source-linked fields, open exceptions and approval state. These are live checks, not extraction-accuracy or explanation-accuracy scores. |
| History and template | Versioned synthetic historical comparisons and a reviewable template preview are implemented. The preview is not a certified DOI form or filing-ready regulatory artifact. |
| Review and audit | Role checks, reviewer comments, approval gates and a consolidated evidence replay are implemented. Audit events are application-recorded, not cryptographically immutable. |
| Filing and mutation safety | No DOI submission, live rating-plan mutation or customer-premium change action is provided. |
| Productivity | No time saving, production accuracy or productivity benefit has been measured. |
| Local database configuration | Relative SQLite URLs resolve from the project directory; local schema setup is performed by the seed script. |

### Not implemented or still pending

- Reliable Ollama extraction on this machine; use deterministic extraction for
  the dependable demo path.
- Any authorized actual BRM/Earnix rating adapter.
- Attaching multiple separately uploaded PDF files to one existing survey
  packet; each current upload creates a packet.
- An authoritative DOI form/schema, real filing, OCR, production database
  migrations, enterprise identity, CSRF hardening or tamper-evident audit.
- Measured productivity, time savings, or production extraction accuracy.
- Upload-to-upload comparison of two independently uploaded year packets; the
  prior-year selector currently uses seeded historical reference records.
- Full factor attribution for historical versions without structured input and
  factor snapshots; those movements are explicitly shown as unattributed.

The current dashboard calculation compares only scenarios with completed
current simulated ratings to the selected prior-year reference. The synthetic
2026 reference includes structured input/factor snapshots; the 2025 reference
does not, so its movements cannot be attributed by the dashboard. Prior-year
values are seeded synthetic records, not values extracted from a second
uploaded document.

The latest validation for this dashboard change: `python -m pytest -q` —
**24 passed**; `ruff check app tests seed_data.py` passed; `npm run build`
passed. These are prototype checks, not evidence of regulatory compliance or
production readiness.

## 3. Primary users and stakeholder impact

### Insurance survey analyst

**Current pain:** manually reads PDF/Word/Excel survey instructions, hand-maps
each scenario into a spreadsheet, and re-enters data into a rating system —
estimated 4–6 hours per survey cycle with 15–25% field-rework rate (assumption).

- uploads survey instructions;
- reviews extracted requirements;
- confirms scenario mappings;
- resolves data-quality exceptions;
- prepares the submission template.

### Authorized reviewer / approver

**Current pain:** receives a spreadsheet with no source citations; must re-read
original documents to verify every mapping — no traceable audit trail exists.

- verifies mappings and source citations;
- reviews anomalies and calculation traces;
- adds comments;
- approves or rejects the template.

### System administrator

**Current pain:** no version-controlled history of instructions, mappings or
rating configuration; rollback requires locating email attachments.

- manages users and roles;
- manages instruction, mapping and rating configuration versions;
- reviews audit history;

These are target responsibilities. In the current prototype, demo users and
roles are created by the seed script; there is no user- or configuration-
management screen.

### Stakeholder impact summary

| Stakeholder | Current impact | Expected improvement (prototype) |
|---|---|---|
| Survey analyst | ~4–6 h manual work per cycle; rework from ambiguous instructions | Automated extraction; source-linked mapping; exception queue |
| Reviewer / approver | No traceable audit; re-reads full documents to verify | Source citations on every field; one-screen approval workspace |
| DOI / regulator (indirect) | Risk of misinterpretation reaching filing stage | Anomaly and completeness checks catch errors before template submission |
| System administrator | No version history; audit relies on emails | Recorded audit replay and version evidence; production tamper resistance remains open |

## 4. Product objectives

1. Reduce manual interpretation of PDF, Word and Excel survey instructions.
2. Convert each survey scenario into a structured, traceable rating-input record.
3. Clearly separate AI interpretation, deterministic validation and rating
   calculations.
4. Surface missing, ambiguous or conflicting instructions rather than guessing.
5. Compare current and historical surveys with field-level explanation.
6. Produce a populated template that is reviewable before approval.
7. Keep every automated recommendation under human control.

## 5. Current-state problem baseline

These are the specific operational pain points the prototype addresses. All
figures are illustrative assumptions for the synthetic prototype; they must be
validated before claiming production impact.

| Pain point | Current-state assumption | Root cause hypothesis | Evidence type |
|---|---|---|---|
| Manual PDF/Word/Excel interpretation | Analyst spends ~4–6 hours per survey cycle reading and mapping instructions | No machine-readable format; instructions spread across 3+ document types | Assumption — to validate in pilot |
| Transcription errors in scenario mapping | Estimated 15–25% of fields require rework per survey cycle | Ambiguous instructions interpreted differently by different analysts | Assumption — to validate in pilot |
| Missing discount / tier errors | 1–2 anomalies per survey cycle go undetected until DOI review | No automated cross-check between inputs and rating configuration | Assumption — to validate in pilot |
| No traceable audit trail | Approval decisions not linked to source instructions | Manual email/spreadsheet workflow; no version-controlled evidence chain | Assumption — to validate in pilot |
| Survey cycle delay | 2–3 days for a single survey cycle end-to-end | Sequential manual hand-offs; no parallel exception tracking | Assumption — to validate in pilot |

**Prototype success target:** demonstrate that all six synthetic scenarios
can be extracted and reviewed in one traceable workflow. Deliberate blocking
cases (notably S05 and S06) must remain blocked until an authorized reviewer
resolves them; do not claim that every sample scenario is immediately ratable
or approvable.

**Root causes (hypothesised, not production-measured):**
1. Survey instructions may use inconsistent layouts → normalize source text and
   use deterministic extraction, with optional AI suggestions and human review.
2. No shared exception queue → anomalies surface late → approval is delayed.
3. No version-controlled evidence trail → approval decisions are not reproducible.

## 5a. Success measures

Measures must be demonstrated with synthetic data. Do not claim production
accuracy or measured time savings unless the prototype evidence supports them.

| Measure | Baseline | Demonstrated target | Measurement method |
|---|---|---|---|
| Scenario coverage | Not measured for a real/manual process | All six synthetic scenarios appear in the combined-sample extraction | Integration test checks extracted scenario codes |
| Source traceability | Not measured | Every scenario field has a source reference or explicit unverified state | Inspect mapping source and verification status |
| Missing-input detection | Not measured | One missing input produces a blocking exception | S05 produces a required-field exception; rating/approval is gated |
| Ambiguity detection | Not measured | Ambiguous instruction produces a blocking review exception | S06 produces an ambiguity exception; preserve the conflicting excerpts |
| Anomaly detection | Not measured | Premium movement, missing discount and tier inconsistency are detected | S02/S03/S04 synthetic tests and review findings |
| Historical traceability | Not measured | Synthetic premium changes link to prior version/factor notes | Historical comparison and consolidated replay |
| Approval enforcement | Not measured | Approval is blocked while required actions remain incomplete | Approval endpoint returns 422 for blockers |
| Filing safety | Not measured | No filing, submission or premium/rating-plan mutation action exists | Route/UI inspection and safety tests |

## 6. Scope

### In scope

- synthetic DOI instruction upload;
- PDF, DOCX and XLSX ingestion;
- requirement extraction;
- scenario mapping;
- missing/ambiguous/conflicting instruction review;
- deterministic simulated rating engine;
- a future authorized actual rating-engine adapter (not implemented in the
  current prototype);
- anomaly and completeness checks;
- historical survey comparison;
- template generation and preview;
- reviewer comments and approval;
- versioning and audit history;

### Out of scope

- real DOI filing;
- real customer premium quotation;
- changing real rating plans;
- collecting or processing real customer information;
- automatic submission to any external authority;
- production rating-engine certification;
- unsupported regulatory interpretation;

## 7. Core workflow

This is the target workflow, not a claim that every optional integration exists.
The current app runs a local deterministic simulator or local mocked mode; it
has no actual rating-engine connector.

1. An analyst uploads synthetic DOI survey instructions.
2. The system identifies the source state, line of business, effective dates,
   coverages, scenarios, required fields and submission columns.
3. Extracted requirements are reviewed in an instruction viewer.
4. The system proposes scenario-to-rating-input mappings.
5. Missing, ambiguous or conflicting instructions become review exceptions.
6. An analyst resolves or documents each mapping.
7. The system validates inputs against deterministic completeness and range rules.
8. The system calls an authorized rating engine if configured, or runs a
   deterministic simulated engine clearly labelled **SIMULATED**.
9. The system checks for premium movement, missing discounts, tier problems,
   arithmetic issues and historical differences.
10. A template is generated with traceability and reviewer notes.
11. An authorized reviewer approves or rejects the template.
12. The audit history preserves the instructions, mappings, inputs, outputs,
    calculation trace, exceptions and approval decision.

## 8. Synthetic demo dataset

Create all records as synthetic and visually label them **SYNTHETIC DATA**.

### Fictional state

- State: Miranova
- Line of business: Private passenger auto
- Survey version: MIR-DOI-Survey-2027.01
- Policy year/effective date: 01/01/2027

### Six required scenarios

| Scenario | Driver | Vehicle | Limits / deductible | Discounts / tier | Edge condition |
|---|---|---|---|---|---|
| S01 | Clean | 2025 sedan | Standard / 500 | None / T1 | Baseline |
| S02 | Young | 2024 SUV | Higher / 1000 | None / T2 | Unusual simulated premium movement |
| S03 | Experienced | 2023 sedan | Standard / 500 | Home discount expected but omitted / T1 | Missing-discount signal |
| S04 | Clean | 2022 sedan | Standard / 500 | None / T3 | Intentional tier inconsistency |
| S05 | Clean | 2021 sedan | Standard / deductible omitted | None / T1 | Blocking missing-input exception |
| S06 | Experienced | 2020 sedan | Ambiguous: 100/300 or 250/500 / 500 | None / T1 | Blocking ambiguity and two contradictory source statements |

### Synthetic instruction and evidence packet

The demo packet must include:

- a synthetic DOI survey with multiple driver, vehicle, coverage and rating
  combinations;
- one ambiguous instruction and a separate contradictory pair of source
  statements; preserve both excerpts and require review rather than choosing
  one silently;
- a synthetic rating-input mapping for every scenario and rating responses for
  multiple eligible scenarios; the missing-input case must be rejected or
  blocked before rating, not given a success-shaped premium;
- at least two prior synthetic premium records with documented factor or rate
  changes that explain the current-versus-prior movement;
- an exception log and a populated sample template, both visibly labelled
  **SYNTHETIC DATA** and **SIMULATED** where applicable.

The contradictory pair is invented only for this synthetic exercise. It must
not be presented as an actual DOI rule or requirement.

The seed stores two historical versions, premiums, factor-version labels and
general synthetic notes. It does not contain a detailed actuarial explanation
for every premium change; that reconciliation remains a target enhancement.
Do not state that the current historical notes prove why a real premium changed.

The seed also produces six independent, plain report-style PDF files named
`miranova_synthetic_survey_2027_S01.pdf` through
`miranova_synthetic_survey_2027_S06.pdf`. Each contains one scenario; S06 is
two pages so the contradictory limit statements remain source evidence.
Uploading each PDF creates a separate survey packet. Use the combined PDF,
DOCX or XLSX sample to demonstrate all six scenarios in one packet. The older
combined PDF remains a designed eight-page packet; the six individual PDFs use
the requested standard report layout.

The seed also creates four three-page premium-summary reports with fictional
insurer names: Miranova Mutual Assurance (MMA), Greenhaven Assurance & Risk
(GAR), Cedarvale Indemnity Company (CIC), and Granite Isle Coverage (GIC).
They use a simple printable table layout and include the six synthetic scenario
results, blocked statuses, and a clear no-bill/non-affiliation notice. The
names are fictional and do not represent USAA or any other real insurer; the
reports contain no logos or payment instructions.

### Historical records

The seed contains two prior synthetic versions. Premiums are fictional and
should be used only to test comparisons:

| Scenario | 2025 premium | 2026 premium | Factor version pattern |
|---|---:|---:|---|
| S01 | 880 | 940 | `MIR-Factors-2025.01` / `MIR-Factors-2026.01` |
| S02 | 1050 | 1200 | `MIR-Factors-2025.01` / `MIR-Factors-2026.01` |
| S03 | 930 | 970 | `MIR-Factors-2025.01` / `MIR-Factors-2026.01` |
| S04 | 1120 | 1180 | `MIR-Factors-2025.01` / `MIR-Factors-2026.01` |
| S05 | 900 | 960 | `MIR-Factors-2025.01` / `MIR-Factors-2026.01` |
| S06 | 920 | 980 | `MIR-Factors-2025.01` / `MIR-Factors-2026.01` |

Each prior survey also stores:

- prior scenario premium;
- prior factor or note version;
- effective date;
- template version;
- a synthetic change note. The current notes are general documentation, not a
  detailed actuarial reconciliation of each premium delta.

### Rating simulation

The simulated engine must be deterministic. Store:

- engine name: `Miranova Deterministic Survey Simulator`;
- engine version;
- configuration version;
- input values;
- intermediate factors;
- output premium;
- calculation trace;
- timestamp;
- a prominent `SIMULATED` label.

The engine must not claim to use real insurer or DOI rates.

The current simulator uses a fictional base premium of 1,000 and sample
multipliers for young/experienced drivers, SUVs, higher limits and a home
discount. It does not currently use vehicle year, deductible or tier as rating
factors. These omissions are intentional prototype limits, not recommended
production rating behavior. Do not compare its values with real premiums.

The seeded configuration is version `1.0`, effective 2027-01-01, with factors:
young driver `1.45`, experienced driver `0.90`, SUV `1.15`, higher limits
`1.20`, and home discount `0.95`. Missing required inputs and blocking review
exceptions prevent rating; the simulator does not fill them with a premium.

## 9. Domain model

Use a relational database or equivalent typed entities.

The entities below describe the target domain model, not a claim that every
listed entity is already a separate table in the prototype. The current
SQLAlchemy schema implements the main upload, document, source instruction,
requirement, scenario, mapping, rating, history, exception, template, approval,
user/role and audit records. Production-grade migration and version-management
work remains future scope.

### Core entities

- `SurveyUpload`
- `Document`
- `SourceInstruction`
- `ExtractedRequirement`
- `Scenario`
- `ScenarioMapping`
- `RatingInput`
- `RatingConfigurationVersion`
- `RatingRun`
- `RatingInputValue`
- `RatingOutputValue`
- `CalculationTrace`
- `HistoricalSurvey`
- `HistoricalPremium`
- `AnomalyException`
- `ReviewerResolution`
- `SubmissionTemplate`
- `TemplateColumn`
- `TemplateValue`
- `Approval`
- `AuditEvent`
- `User`
- `Role`

### Key relationships

- one survey upload contains one or more documents;
- one document has many source instructions;
- one source instruction can support many requirements;
- one scenario has many scenario mappings;
- one mapping links to a rating input and source instruction;
- one rating run belongs to one scenario and one configuration version;
- one scenario can have many historical comparisons;
- one template contains many template values;
- one exception has one resolution state;
- one approval belongs to one template version;
- audit events reference the relevant entity and user.

### Audit fields

Every major record should include:

- immutable ID;
- created/updated timestamps;
- created/updated by;
- document or configuration version;
- status;
- change reason where relevant.

In the current prototype, IDs and timestamps support traceability, but the
database does not enforce immutable records or cryptographic tamper evidence.
Describe audit events as application-recorded and replayable, not tamper-proof.

## 10. AI grounding and evidence rules

AI may propose mappings and extract requirements, but it must never silently
create a regulatory requirement or rating factor.

For each extracted item, store:

- exact or near-exact source text;
- source document name and version;
- page or worksheet and row/column reference;
- extraction method;
- confidence;
- verification status;
- reviewer comment.

If confidence is low or instructions conflict, create an exception and mark the
mapping `Needs Review`.

No mapping may use an answer that has no source or an explicit synthetic
configuration reference.

## 11. Deterministic validation rules

Validation remains separate from AI interpretation. The synthetic prototype
currently implements these checks:

| Check | Current behavior |
|---|---|
| Required rating input | Missing required scenario field creates a blocking exception (VR01). |
| Vehicle year | Values outside configured synthetic bounds create a blocking exception (VR07). |
| Ambiguous limits | S06 creates a blocking ambiguity exception (VR02). |
| Conflicting instructions | The two synthetic limit statements are preserved and create a blocking conflict exception (VR06). |
| Tier inconsistency | S04 creates a blocking tier exception (VR03) using the sample driver's tier map. |
| Missing discount signal | S03 creates a non-blocking discount exception (VR04). |
| Premium movement | A completed rating is compared with synthetic prior premium; movement above the configured threshold creates a non-blocking anomaly (AN01). |

These are deterministic demo rules, not factual DOI rules. The tier mapping and
sample thresholds are synthetic configuration. Each finding records a rule ID,
severity, affected field, observed value and expected behavior. Unresolved
blocking exceptions prevent rating and approval.

The following are target enhancements and are not implemented as general
validation rules yet: cross-document effective-date consistency, independent
arithmetic reconciliation, generic template-column mismatch detection,
historical-version compatibility checks, and user-managed rule configuration.
Do not present the current checks as a complete production validation engine.

## 12. Rating-engine provenance: actual, mocked and simulated

The source and provenance of every rating response must be recorded and shown
separately from its result. Do not treat a mocked response as either an actual
rating or the prototype's simulated calculation.

Use these explicit modes:

- `ACTUAL_RATING_ENGINE` only when a configured and authorized engine is
  available and a response is returned by that live connection;
- `MOCKED_RATING_ENGINE` only for a test fixture or adapter that imitates an
  external engine's interface; the current local mocked mode uses the
  prototype's synthetic calculation and does not connect to BRM, Earnix or
  another live engine and must not imply a real premium calculation;
- `SIMULATED_RATING_ENGINE` for the application's own deterministic prototype
  calculation.

The current prototype has no configured BRM or Earnix connection. The app
supports `SIMULATED_RATING_ENGINE` and `MOCKED_RATING_ENGINE`; both use local
fictional factors. The mocked mode is not a realistic external-engine
integration. `ACTUAL_RATING_ENGINE` is not supported. Never present mocked or
simulated output as actual.

The actual-engine mode described above is a target contract only. Do not
configure a URL or label any current response `ACTUAL`.
The template and calculation trace must show the mode, provider/engine name,
version, configuration/effective date where available, and whether the result
came from a live connection, fixture, or local simulation on every scenario.

## 13. Role-based authorization

### Analyst

Can upload, extract, map, run checks and prepare drafts.

### Reviewer

Can resolve exceptions, add comments and approve or reject templates.

### Administrator

Has broad workflow permissions in the prototype. User/role and rating-
configuration management interfaces are not implemented; demo accounts are
created by the seed script.

### Approval requirement

No template may change from `Ready for Review` to `Approved` unless:

- all blocking exceptions are resolved;
- every required mapping has source evidence and is explicitly verified;
- reviewer identity is recorded;
- comments are recorded;
- the template version and calculation version are captured in the approval
  record. Database-level immutability is a production requirement, not currently
  enforced.

An undecided `Ready for Review` template can be returned to `Stale` for
corrections with an audited reason. Update and verify the mappings, generate a
new template version, then submit that version for review. Approved templates
cannot be returned.

## 14. API design

The following routes are implemented in the current Flask API. Add typed
request/response schemas and an OpenAPI contract in a future hardening pass;
Pydantic is not currently a project dependency.

Implemented endpoint summary:

```text
GET/POST /api/uploads
GET      /api/uploads/{id}
POST     /api/uploads/{id}/extract
GET      /api/uploads/{id}/requirements
GET/PATCH /api/mappings/{id}
GET      /api/scenarios[?upload_id={id}]
GET      /api/scenarios/{id}
POST     /api/scenarios/{id}/validate
POST     /api/scenarios/{id}/rate
GET      /api/scenarios/{id}/calculation-trace
POST     /api/scenarios/{id}/exceptions/{exception_id}/resolve
GET      /api/historical/comparisons
POST     /api/templates/{survey_id}/generate
GET      /api/templates/{template_id}
POST     /api/templates/{template_id}/submit-for-review
POST     /api/templates/{template_id}/approve
POST     /api/templates/{template_id}/reject
GET      /api/audit?upload_id={id}     (consolidated replay)
GET      /api/audit/{entity_id}        (event list)
GET      /api/health
POST     /api/auth/login
POST     /api/auth/logout
GET      /api/auth/me
```

Use the following response patterns:

- 400 for invalid or incomplete request data;
- 403 for unauthorized actions;
- 409 for stale versions or conflicting approval states;
- 422 for validation findings that are not server errors;
- 500 for unexpected failures with a safe, non-sensitive error response. A
  trace-ID convention is a future enhancement.

Do not expose internal prompts, credentials or unreviewed sensitive evidence in
API responses.

## 15. UI pages

### 1. Survey dashboard

- choose the current uploaded survey packet and a prior-year synthetic
  reference version;
- compare previous/current totals and percentage change for matched rated
  scenarios only;
- review factor-category impacts, scenario percentages and a clickable
  calculation/evidence drill-down;
- inspect live source-link, rating-coverage, factor-reconciliation, exception
  and approval checks;
- export rated comparison rows as CSV.

The dashboard does not present unrated or blocked scenarios as zero premiums.
It does not claim a measured extraction or explanation accuracy percentage.
Prior-year reference values are seeded history, not premiums extracted from a
separately uploaded prior-year document.

### 2. Upload

- PDF/Word/Excel upload;
- synthetic-data banner;
- file status;
- document metadata.

### 3. Instruction viewer

- source text;
- page/worksheet location;
- extracted requirements;
- confidence;
- ambiguity/conflict indicators.

### 4. Scenario mapping

- scenario table;
- field-level mapping;
- source citation;
- manual correction and reviewer status.

### 5. Rating comparison

- rating inputs;
- simulated/actual mode badge;
- engine/configuration version;
- output;
- calculation trace.

### 6. Anomaly queue

- missing input;
- premium movement;
- missing discount;
- tier inconsistency;
- resolution status;
- reviewer comments.

### 7. Historical comparison

- prior survey;
- prior premium;
- current premium;
- change amount/percentage;
- factor or note version;
- source evidence.

### 8. Template preview

- submission columns;
- populated values;
- unmapped fields;
- exception summary;
- notes;
- final approval state.

### 9. Approval workspace

- reviewer identity;
- blocking/non-blocking exceptions;
- approval checkbox;
- rejection reason;
- versioned snapshot.

### 10. Audit history

- source extraction;
- mapping edits;
- validation runs;
- rating runs;
- template changes;
- reviewer decisions.

## 16. Implementation stack and future options

The current project uses a **Python/Flask** backend with a React frontend.
Distinguish installed/current dependencies from optional production choices:

| Layer | Technology |
|---|---|
| Backend framework | Flask; tested with the project Python environment |
| Frontend | React 18 + Vite + TypeScript |
| Database | SQLite for this prototype |
| ORM | Flask-SQLAlchemy |
| Migrations | No Alembic migrations; the seed script creates/updates the local schema |
| PDF parsing | PyMuPDF (fitz), selectable text only |
| DOCX parsing | python-docx; paragraphs and tables |
| XLSX parsing | openpyxl; worksheet rows and headers |
| Optional local AI | Ollama configured through `AI_PROVIDER`, URL and model settings |
| Baseline extraction | Deterministic parser and source-grounded mapping |
| Testing / lint | pytest and Ruff |
| Auth | Flask-Login and role decorators |
| Audit | SQLAlchemy audit events and consolidated replay; not tamper-proof |
| Configuration | python-dotenv and environment variables |

PostgreSQL, Alembic, Pydantic, vector search, OCR and certified template export
are possible future choices, not dependencies or implemented features.

Sentence embeddings or vector search are optional. Use them only if document
retrieval quality and source citations improve measurably. A deterministic
fallback must remain available.

## 17. Environment configuration

Copy `.env.example` to `.env` before running. Ollama itself needs no external
API key, but Flask still uses `SECRET_KEY` for session signing; replace the
development placeholder in any shared or deployed environment.

```env
# Flask
FLASK_ENV=development
SECRET_KEY=change-me-in-production
DATABASE_URL=sqlite:///survey_validator.db

# Dependable baseline; Ollama is optional and must be tested with an installed model
AI_PROVIDER=deterministic
# AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://127.0.0.1:11434

# Model name must exactly match `ollama list`; availability does not guarantee
# that the model will return valid, source-grounded structured output.
OLLAMA_MODEL=mistral:7b

AI_TIMEOUT_SECONDS=60

# Upload
UPLOAD_FOLDER=uploads
MAX_UPLOAD_MB=20
ALLOWED_EXTENSIONS=pdf,docx,xlsx

# Rating engine (only the local synthetic modes are supported)
RATING_ENGINE_MODE=SIMULATED_RATING_ENGINE

# Survey
SURVEY_PREMIUM_MOVEMENT_THRESHOLD=0.15
```

`Config` defaults to deterministic extraction if `AI_PROVIDER` is unset. The
checked-in `.env.example` currently selects Ollama, so users who copy it should
confirm the model is installed and switch to `AI_PROVIDER=deterministic` if
Ollama is unavailable or fails source/schema checks. The reasoning-model
setting is not used by the current extractor.

## 18. Setup and run

### Prerequisites

- Python 3.11+
- Node.js 20+ (for frontend)
- Ollama installed (optional — deterministic fallback works without it)

### Backend

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python seed_data.py
flask --app app:create_app run --debug
```

There is no `flask db upgrade` command in this prototype. `python seed_data.py`
creates the SQLite schema, applies the local compatibility update, generates
synthetic samples and prompts for local demo-account passwords when creating
accounts.

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

### Optional Ollama extraction

```powershell
ollama serve
ollama list
Invoke-RestMethod http://127.0.0.1:11434/api/tags
```

Use the exact model tag shown by `ollama list` in `OLLAMA_MODEL`. Do not assume
that a model listed in an earlier setup is installed on another machine.
Startup checks that Ollama is reachable and the configured tag exists; if not,
the app changes to deterministic extraction. If generation returns invalid or
unsupported content, source/schema checks reject it and deterministic
extraction remains in use.

In the previous check on this development machine, `mistral:7b` required about
5.9 GiB while about 4.6 GiB was available, so it could not load. A `gemma:2b`
trial generated output that did not pass the application's strict source/schema
checks. These are environment-specific observations, not a general model
benchmark. Ollama extraction is therefore optional and not a demonstrated
success criterion for the current demo.

### Run tests

```powershell
.venv\Scripts\python.exe -m pytest -q
```

## 19. Failure behavior

The bullets in this section are target behavior. The current prototype has
specific upload, health-check and extraction fallbacks, but does not claim
production-grade fault tolerance across every database or network failure.

### Missing or unreadable document

- show document status;
- identify unsupported or unreadable sections;
- do not claim successful extraction.

### AI unavailable

- keep upload, manual mapping and deterministic validation available;
- clearly mark AI-derived values as unavailable rather than inferred;
- keep the user in a reviewable draft state.

### Database unavailable

- show a service-unavailable state;
- never display success or approval;
- do not claim a persisted upload, approval or audit event when the database
  write fails; verify each path before calling this behavior complete.

### Contradictory instructions

- preserve both interpretations;
- create a conflict exception;
- require authorized resolution.

### Engine unavailable

- do not silently substitute simulated output for an actual engine;
- label the unavailable state and reason;
- optionally allow a separate explicitly selected simulation.

## 20. POC priority

Build these in order:

1. upload and synthetic instruction extraction;
2. six scenarios and source-linked mapping;
3. missing-input and tier-inconsistency exceptions;
4. deterministic simulated rating response;
5. historical comparison;
6. template preview;
7. reviewer approval gate;
8. audit history;
9. dashboard polish and additional pages.

The first working milestone must demonstrate this journey:

```text
Upload synthetic instructions
→ extract six scenarios
→ inspect source-linked mappings
→ identify missing input and tier inconsistency
→ show simulated rating response
→ compare prior premiums
→ generate template
→ require authorized approval
→ replay audit evidence
```

## 21. Requirement matrix

Each row: ID | Source section | User need | Priority | Implementation location | Acceptance test | Status

| ID | Source | Need | Priority | Location | Acceptance test | Status |
|---|---|---|---|---|---|---|
| R01 | §6, §7 | Upload PDF/DOCX/XLSX survey instructions | High | `app/api/uploads.py` | Upload, storage and metadata tests pass | Implemented |
| R02 | §7, §10 | Extract scenarios and requirements with source links | High | `app/extraction/` | Six scenarios and field-level evidence tested | Implemented |
| R03 | §11 | Detect missing inputs as blocking exceptions | High | `app/validation/` | S05 blocking-input test passes | Implemented |
| R04 | §11 | Detect ambiguous instructions as review exceptions | High | `app/validation/` | S06 ambiguity test passes | Implemented |
| R05 | §12 | Run deterministic simulated rating engine (labelled SIMULATED) | High | `app/rating/` | Simulated output and provenance tests pass | Implemented |
| R06 | §11 | Detect unusual premium movement | High | `app/anomaly/` | S02 movement test passes | Implemented |
| R07 | §11 | Detect missing discount signal | High | `app/anomaly/` | S03 missing-discount test passes | Implemented |
| R08 | §11 | Detect tier inconsistency | High | `app/anomaly/` | S04 tier test passes | Implemented |
| R09 | §7, §15.7 | Compare historical survey versions and premiums | Medium | `app/api/historical.py` | Versioned premium comparison tested | Implemented |
| R10 | §7, §15.8 | Generate a reviewable template-style preview | High | `app/api/templates_api.py` | Template preview contains scenario values and rating provenance | Implemented — not a certified DOI template |
| R11 | §13 | Enforce reviewer approval gate | High | `app/api/templates_api.py` | Exception and missing-input approval gates tested | Implemented |
| R12 | §9, §20 | Record audit events and replay supporting evidence | High | `app/api/audit.py`, Activity UI | Integration test verifies source pages, requirements, mappings, rating inputs/outputs/traces, history, exceptions, templates, and approval in the consolidated replay | Implemented — application-recorded, not tamper-proof |
| R13 | §13 | Role-based access control (Analyst/Reviewer/Admin) | High | `app/auth/` | Unauthorized access returns 401/403 in tests | Implemented |
| R14 | §10 | Store AI confidence and verification status per extraction | Medium | `app/extraction/` | Field confidence, source and review status tested | Implemented |
| R15 | §12 | Keep actual, mocked and simulated rating provenance distinct | High | `app/rating/` | Simulated and local mocked modes have distinct names, versions, outputs, and UI labels; actual mode is rejected | Partial — simulator and local mock are distinct; actual BRM/Earnix adapter is unavailable |
| R16 | §6 | Support DOCX ingestion | Medium | `app/extraction/parsers.py` | DOCX ingestion test passes | Implemented |
| R17 | §6 | Support XLSX ingestion | Medium | `app/extraction/parsers.py` | XLSX ingestion test passes | Implemented |
| R18 | §17 | No DOI filing or rating-plan mutation action exposed | High | API + UI | Route-safety test confirms no filing/mutation route | Implemented |
| R19 | §8 | Label all synthetic data visibly | High | UI + seed | Synthetic labels are present in seeded records and sample documents; visually verify each view | Implemented for the demo; exhaustive export checks are not present |
| R20 | §16 | Deterministic fallback when AI unavailable | High | `app/__init__.py`, `app/extraction/` | Startup fallback and health reporting tested | Implemented |
| R21 | §5, D2 | Provide evidence, controls, and value brief | Medium | `EVIDENCE_AND_VALUE_BRIEF.md` | Brief documents tested evidence, provenance, limitations, and a measurement plan | Implemented — productivity impact remains unmeasured |
| R22 | §8 | Generate six standalone, plain report-style scenario PDFs | Medium | `seed_data.py`, `uploads/` | Each PDF extracts exactly one expected scenario; S06 preserves both conflict statements | Implemented |
| R23 | §8 | Generate fictional company-style premium summary reports | Medium | `seed_data.py`, `uploads/` | Four plain-format PDFs retain all six scenarios and are explicitly marked synthetic/not a bill | Implemented |
| R24 | §5a, §15 | Compare selected prior-year synthetic history with current simulated results and drill into reasons | High | `frontend/src/App.tsx`, `app/api/historical.py`, `HistoricalPremium` | Matched rated totals and factor impacts reconcile; blocked cases stay excluded; source trace and prior-snapshot limitations are visible | Implemented — seeded history only; 2025 factor attribution and uploaded-prior-document comparison are unavailable |

Statuses describe this local prototype and its automated tests; they are not a
claim of production readiness or regulatory validation.

## 22. Architecture overview

```
┌──────────────────────────────────────────────┐
│                  React Frontend               │
│  Dashboard | Upload | Viewer | Mapping        │
│  Rating | Anomaly | History | Template        │
│  Approval | Audit                             │
└─────────────────────┬────────────────────────┘
                      │ HTTP/JSON
┌─────────────────────▼────────────────────────┐
│              Flask REST API                   │
│  /api/uploads   /api/mappings                 │
│  /api/scenarios  /api/templates               │
│  /api/historical  /api/audit                 │
└──────┬──────────┬──────────────┬─────────────┘
       │          │              │
┌──────▼───┐ ┌────▼────┐ ┌──────▼──────────────┐
│Extraction│ │ Rating  │ │   Deterministic      │
│ Service  │ │ Engine  │ │   Validation Rules   │
│(AI+fallbk│ │Simulated│ │   (rule engine)      │
└──────┬───┘ └────┬────┘ └──────┬──────────────┘
       │          │              │
┌──────▼──────────▼──────────────▼─────────────┐
│         SQLAlchemy ORM + SQLite (prototype)    │
│  SurveyUpload | Scenario | RatingRun          │
│  AnomalyException | SubmissionTemplate        │
│  AuditEvent | User | Role                     │
└──────────────────────────────────────────────┘
       │
┌──────▼──────────────────────────────────────┐
│   Document Parsers: PyMuPDF | python-docx    │
│   openpyxl                                  │
└─────────────────────────────────────────────┘
       │ (optional)
┌──────▼──────────────────────────────────────┐
│   Optional Ollama extraction (source-checked)│
│   Fallback: Deterministic keyword extractor │
└─────────────────────────────────────────────┘
```

PostgreSQL is a possible future deployment choice, not a configured database
backend in the current prototype.

### Architecture decision: Option A selected

#### Weighted evaluation criteria

| Criterion | Weight | Option A score | Option B score | Notes |
|---|---|---|---|---|
| Auditability (every decision traceable) | 25% | 5 | 3 | Option A: rule engine fully auditable; Option B: model reasoning opaque |
| Offline / fallback capability | 20% | 5 | 2 | Option A: works with no model; Option B: degrades severely without AI |
| Regulatory safety (no silent inference) | 20% | 5 | 3 | Option A: deterministic gates block unverified mappings |
| Extraction quality (accuracy) | 15% | 3 | 5 | Option B: AI-first extracts more accurately when model responds |
| Deployment complexity | 10% | 4 | 3 | Option A: simpler; Option B: requires model always available |
| Human review burden | 10% | 4 | 3 | Option A: analyst reviews AI proposals; Option B: analyst reviews model decisions |
| **Weighted total** | **100%** | **4.4** | **3.1** | |

**Option A — Deterministic pipeline with optional AI extraction (selected)**
- deterministic rule engine is source of truth for validation and rating;
- AI extracts and proposes mappings; every proposal is reviewable;
- fallback works without any model;
- strong auditability and reproducibility.

**Option B — Model-first extraction with deterministic control layer**
- AI drives primary extraction; deterministic checks validate outputs;
- higher extraction quality when model is available;
- weaker offline fallback; harder to audit.

**Option A selected** — auditability, offline fallback and regulatory safety score
(weighted 65%) outweigh extraction quality (15%) for a hackathon prototype in a
regulatory context. These scores are a qualitative design comparison, not
measured product outcomes.

**Downsides of Option A (chosen path — stated candidly):**
- extraction accuracy is lower than a model-first approach when the AI is healthy;
- deterministic keyword rules need manual maintenance if survey format changes;
- complex ambiguity detection requires careful rule authoring.

**What would change this decision (reversal triggers):**
- if Ollama uptime proves unreliable and fallback accuracy is unacceptable → move to Option B with a stronger offline model;
- if extraction error rate in pilot exceeds 20% with deterministic fallback → add a retrieval-augmented Option B layer on top of Option A gates.

## 23. AI design

### Candidate local models (not required or guaranteed to be installed)

The following candidates were considered during initial design. The list is
not a verified inventory for this machine, and model tags, memory use and
performance can change. Check `ollama list` and run the project's source/schema
tests before selecting a model. The current application only uses the single
configured `OLLAMA_MODEL`; it does not implement a separate reasoning-model or
embedding pipeline.

| Model | Ollama tag | Architecture | Size | Best use in this project |
|---|---|---|---|---|
| **Mistral 7B Instruct v0.3** | `mistral:7b` | llama / 32k ctx | ~4.1 GB | **Primary extraction** — structured JSON output, instruction following, scenario mapping |
| **DeepSeek R1 Distill Qwen 7B** | `deepseek-r1:latest` | qwen2 / 7B | ~4.4 GB | **Complex reasoning** — anomaly analysis, ambiguity detection, conflict resolution |
| **Llama 3.2 3B Instruct** | `llama3.2:latest` | llama / 131k ctx | ~2.0 GB | **Lightweight fallback** — fast extraction when memory is constrained |
| **Gemma 3 4B IT** | `gemma3-4b:latest` | gemma3 / 4B | ~2.5 GB | Alternative extraction model |
| **Devstral Small** | `devstral:latest` | llama / 131k ctx | ~14 GB | Code-focused; not recommended for survey text |
| **nomic-embed-text** | `nomic-embed-text:latest` | nomic-bert | ~274 MB | **Embeddings** — optional semantic document retrieval |
| **gte-large** | `gte-large:latest` | bert | ~341 MB | Alternative embeddings |
| **Qwen2.5.1 Coder 7B** | `qwen-2.5.1-coder-it:latest` | qwen2 / 7B | ~4.4 GB | Code generation only; not recommended for text extraction |
| **gemma 2b** | `gemma:2b` | gemma / 2B | ~1.6 GB | Lightweight; low accuracy for structured output |
| **llama2** | `llama2:latest` | llama / 4k ctx | ~3.8 GB | Outdated; short context; not recommended |

### Model selection status

No Ollama model has been demonstrated as a reliable extractor on this
development machine. In the previous local check, `mistral:7b` could not load
with available memory; `gemma:2b` produced output that failed source/schema
validation. Deterministic extraction is therefore the dependable demo path.
Any model recommendation is provisional until it passes the same tests and
human source review. The optional reasoning and embedding models listed above
are not wired into the current workflow.

### Provider modes

| Mode | Config | Label shown in UI |
|---|---|---|
| `ollama` with configured model | `AI_PROVIDER=ollama`, `OLLAMA_MODEL=<installed-tag>` | Ollama extraction; deterministic fallback on failure |
| `deterministic` | `AI_PROVIDER=deterministic` or configured Ollama unavailable | Deterministic extraction |

### Structured extraction contract

The optional Ollama extractor sends parsed document text (up to 12,000
characters) with page markers and asks for structured JSON. It does not use a
retrieval/vector index or process each source page as an isolated model call.
The current contract includes scenario fields and a numeric page reference:

```json
{
  "scenarios": [
    {
      "id": "S01",
      "description": "",
      "source_text": "",
      "page_number": 1,
      "confidence": 0.0,
      "fields": {
        "driver_profile": null,
        "vehicle_year": null,
        "vehicle_type": null,
        "limits": null,
        "deductible": null,
        "discounts": null,
        "tier": null
      }
    }
  ],
  "requirements": [
    {
      "type": "coverage",
      "description": "",
      "source_text": "",
      "page_number": 1,
      "confidence": 0.0
    }
  ]
}
```

Validate response shape, confidence, page reference and source excerpt before
merging. Proposed values must appear in their cited source text. Deterministic
values are not overwritten; a source-verified Ollama value may fill a missing
field. Ollama cannot silently resolve a conflict or confirm a mapping, and
human review is still required.

### Deterministic fallback

Keyword and pattern matching over parsed document text. It provides the
baseline scenario values and citations. A validated Ollama suggestion may add
only source-verified missing fields and may raise a matching scenario's
confidence; it does not overwrite deterministic values. Confidence below 0.60
is marked `Unverified`; higher-confidence mappings are still `Needs Review`
until a user confirms them. No external call is required for the fallback.

### Confidence thresholds

| Score | Status | Action |
|---|---|---|
| ≥ 0.60 | Needs Review | Analyst confirmation required |
| < 0.60 | Unverified | An authorized user must resolve/confirm before approval |

### Model health check at startup

On Flask startup, when `AI_PROVIDER=ollama`, call the local Ollama tags endpoint
and verify the configured model is listed. If missing or unreachable, use
deterministic extraction and log the reason. The active provider and fallback
reason are available from `/api/health`.

## 24. Security and controls

- Protected API actions use role checks (`@require_role`); Analyst cannot approve
  and Reviewer cannot run analyst-only rating/upload actions.
- Uploads are checked against the configured extension and MIME type, PDF
  signature or Office ZIP contents, and the configured maximum request size.
  Stored filenames are sanitized and use a random storage name.
- Uploaded files are stored under the configured upload folder. There is no
  public DOI submission or rating-mutation endpoint; do not claim a protected
  download/viewer endpoint unless one is added and tested.
- API responses contain operational database IDs, but must never contain
  credentials, secrets or internal prompts.
- Approval transitions create audit events. The database does not enforce
  append-only storage or cryptographic tamper evidence; production audit
  hardening remains open.
- No endpoint triggers a real DOI submission, rating-plan change or customer
  premium mutation.
- The prototype disables Flask-WTF CSRF (`WTF_CSRF_ENABLED=False`). Do not
  expose it to untrusted networks without adding and testing appropriate CSRF,
  session-cookie, secret-management and transport controls.
- Passwords are hashed through Werkzeug's password-hashing helpers. Use a
  non-default secret key and protect `.env` in any shared or deployed setup.
- Follow least privilege when adding routes; the current UI/API is a local
  synthetic demo, not production identity or access management.

## 25. Testing plan

### Current test commands

```powershell
python -m pytest -q
ruff check app tests seed_data.py
```

The current suite is organized under `tests/unit/` and `tests/integration/`;
there is no `tests/e2e/` directory or configured coverage plugin. Use the
project virtual environment's Python executable if global Python does not
contain the dependencies.

### Test categories

| Category | Coverage target | Framework |
|---|---|---|
| Unit: extraction rules | Deterministic extractor for each scenario | pytest |
| Unit: validation rules | Each rule ID fires correctly | pytest |
| Unit: rating engine | Deterministic output reproducible | pytest |
| Unit: anomaly detection | Each anomaly type detected | pytest |
| Integration: upload endpoint | File stored, extraction triggered | pytest + Flask test client |
| Integration: approval gate | Blocked when exceptions unresolved | pytest + Flask test client |
| Integration: audit recording | Events recorded after each action | pytest + Flask test client |
| Integration: demo workflow | Synthetic upload through validation, rating, history, template and review controls | pytest + Flask test client |
| Integration: fallback path | AI unavailable, deterministic used | pytest with mocked HTTP |
| Auth: role enforcement | 403 on unauthorized actions | pytest |

### Mock strategy

Mock the Ollama call in automated tests. Tests must not require a running
Ollama service or a model download.

### Untested or incomplete areas (known limitations)

- Real DOI template format compliance (no authoritative schema available).
- Actual rating-engine integration (no authorized engine available in prototype).
- Production-scale document parsing edge cases.
- Browser-level end-to-end testing of the full workflow is not part of the current
  pytest suite.
- Production security controls, concurrent users and tamper-evident audit storage.

## 26. Acceptance tests

Statuses below describe the current synthetic prototype, not regulatory
readiness. “Partial” means a related workflow exists but does not meet the
entire target requirement.

| Acceptance criterion | Status | Current evidence / limitation |
|---|---|---|
| Each provided sample scenario maps to a source instruction or an explicit unresolved state | Implemented for supported synthetic samples | PDF page, DOCX paragraph/table-row and XLSX worksheet-row references are retained; arbitrary documents are not guaranteed. |
| One missing input is detected and blocks rating/approval | Implemented | S05 missing deductible creates a blocking required-input finding. |
| One ambiguous instruction is detected and requires resolution | Implemented | S06 ambiguous limits create a blocking review finding. |
| Unusual premium movement is detected | Implemented for the synthetic history | AN01 compares a completed synthetic rating with stored synthetic history. |
| Missing discount detection produces an exception | Implemented | S03 creates a non-blocking missing-discount finding. |
| Tier inconsistency produces an exception | Implemented for the synthetic sample rule | S04 creates a blocking finding; the tier map is not a real rating rule. |
| Actual, mocked and simulated provenance are distinct | Partial | Local mock and simulator have separate labels; actual BRM/Earnix output is unavailable and rejected. |
| Historical premium changes link to factor or note versions | Implemented for synthetic history | Comparison and consolidated replay expose seeded history/version evidence. |
| Ambiguous and contradictory source text is preserved and routed for review | Implemented for the synthetic S06 case | Both limit statements are retained; S06 report PDF includes them on page 2. |
| Reviewer cannot approve while blocking requirements remain open | Implemented | Approval endpoint returns 422 when required fields, mapping verification or blocking exceptions remain. |
| Template generation creates a populated reviewable preview | Implemented | Preview carries synthetic values and rating provenance; it is not a certified DOI template. |
| Audit replay records source, mapping, calculation, history, exceptions, versions and reviewer decision | Implemented in the prototype | Consolidated replay is available; event storage is not tamper-proof. |
| Reviewer must explain material premium differences before approval | Partial | Evidence, history and traces are viewable; a separate mandatory narrative reconciliation for every material difference is not enforced. |
| No DOI submission or real premium/rating-plan mutation action is exposed | Implemented | No such route or action is provided. |
| Synthetic records are visibly labelled | Implemented for seeded/demo views and samples | Check the UI and uploaded sample; this is not a certification for every possible export. |
| App runs with `AI_PROVIDER=deterministic` and no Ollama process | Implemented | Deterministic unit/integration tests run without Ollama. |
| Role enforcement returns 403 for unauthorized role actions | Implemented | Covered by the auth/role integration test. |
| Six standalone, plain report-style PDFs extract one scenario each | Implemented | Individual PDF integration tests check scenario codes; S06 conflict text is checked. |
| Four fictional insurer-style premium reports remain synthetic and extract all six scenarios | Implemented | Integration test checks report notices, scenario coverage and S06 conflict evidence. |

## 27. API and test evidence

| Evidence item | Current status |
|---|---|
| Setup and API workflow documentation | README and upload/review guide exist |
| Synthetic seed scripts | Implemented in `seed_data.py` |
| Unit tests for extraction/configuration/rating | Implemented in `tests/unit/` |
| Integration tests for document formats, workflow, approval and roles | Implemented in `tests/integration/` |
| Consolidated audit replay tests | Implemented as part of the demo-workflow integration test |
| OpenAPI specification | Not implemented |
| Alembic/production schema migrations | Not implemented; seed script handles local schema setup/compatibility |
| Browser-level end-to-end suite | Not implemented |
| Test inventory linked to every requirement | This matrix is the working inventory; some target requirements remain partial |

## 28. Hackathon deliverables

### D1. Problem and success snapshot

Include:

- business problem;
- primary users;
- current process;
- stakeholders;
- constraints;
- assumptions;
- measurable success indicators;
- safety boundaries.

### D2. Architecture options and decision

Include at least two credible options:

1. deterministic pipeline with optional AI extraction;
2. model-first extraction with a deterministic mapping/rating control layer;

Compare:

- evidence quality;
- auditability;
- deployment complexity;
- cost;
- model dependency;
- explainability;
- fallback behavior;
- human review burden.

Record the selected architecture and why.

### D2 companion: Evidence, controls and value brief

Show how the evidence supports the demo and explain:

- source-instruction-to-rating-input traceability;
- rating-engine assumptions and whether each response is actual, mocked or
  simulated (including the absence of a live BRM/Earnix connection in the
  baseline prototype);
- anomaly rules, version control, exception review and audit evidence;
- anticipated productivity or accuracy benefit, with the measurement method
  and assumptions stated. Treat benefits as hypotheses until measured; do not
  claim production savings or accuracy from synthetic demo results.

### D3. Future-state solution and workflow

#### Happy-path workflow (actors shown explicitly)

```
[Analyst] Upload PDF/DOCX/XLSX
    ↓
[System] Parse document → extract scenarios, requirements, source citations
    ↓
[Analyst] Review instruction viewer → confirm or flag ambiguities
    ↓
[System] Propose scenario-to-rating-input mappings (AI or deterministic)
    ↓
[Analyst] Confirm / correct each mapping → link to source instruction
    ↓
[System] Run deterministic validation rules (completeness, ranges, dates)
    ↓  ← EXCEPTION PATH: missing input → blocking exception → Analyst resolves → re-validate
[System] Run simulated rating engine (labelled SIMULATED)
    ↓  ← EXCEPTION PATH: engine unavailable → labelled unavailable; Analyst selects explicit simulation
[System] Run anomaly checks (premium movement, missing discount, tier inconsistency)
    ↓  ← EXCEPTION PATH: anomaly detected → added to anomaly queue → Analyst/Reviewer resolves
[System] Compare with historical survey versions
    ↓
[System] Generate reviewable template preview
    ↓
[Analyst] Submit template for review
    ↓
[Reviewer] Inspect mappings, source citations, calculation trace, anomalies
    ↓  ← GATE: unresolved blocking exceptions → Reviewer cannot approve → returns to Analyst
[Reviewer] Approve or reject with comments + identity recorded
    ↓
[System] Record approval event in audit history
    ↓
[Audit trail] Source → extraction → mapping → validation → rating → anomaly → template → approval
```

#### Exception paths and controls

| Exception | Trigger | Handler | Control |
|---|---|---|---|
| Missing input | Required field absent in scenario | Blocking exception created | Approval blocked until resolved |
| Ambiguous instruction | S06 ambiguous limits or conflicting source text | Blocking review exception; preserve both excerpts | Authorized reviewer must document resolution |
| Conflicting instructions | Two source texts give different values | Conflict exception; both preserved | Reviewer must resolve with comment |
| AI unavailable | Ollama unreachable at extraction time | Auto-switch to deterministic fallback; labelled | Analyst notified; no silent substitution |
| Rating mode unavailable | Unsupported mode configured | Return unavailable; do not silently select another mode | Only local simulated/mock modes are supported |
| Database unavailable | SQLite locked or missing | Service-unavailable state | Approval and submission blocked |
| Unresolved exception at approval | Any blocking exception open | 422 returned from approval endpoint | Reviewer cannot approve |

### D4. POC and validation evidence

Demonstrate:

- upload and extraction of the six synthetic scenarios;
- source-linked mapping from each scenario to its instruction and rating input;
- an ambiguous instruction and a contradictory instruction pair, both
  preserved and flagged;
- missing-input, discount and tier-inconsistency exceptions;
- rating response with its provenance stated accurately; the current demo can
  show SIMULATED and local MOCKED only, not an actual engine response;
- historical comparison with documented factor or rate changes;
- exception log and populated sample template labelled synthetic/simulated;
- approval gate and audit replay.

Report what was validated and what remains assumed.

The demo's success criterion is that an authorized reviewer can inspect
source-linked mappings, validation findings, synthetic rating traces, history,
and approval controls in one workflow. Record observed workflow steps, but do
not claim fewer hours, fewer errors or a productivity gain unless those outcomes
were measured against a defined baseline.

### D5. Delivery and risk plan

#### Phased roadmap (hackathon timebox)

| Phase | Milestone | Key deliverables | Owner | Target | Current status |
|---|---|---|---|---|---|
| 1 | Upload + extraction | PDF/DOCX/XLSX upload and source-linked synthetic extraction | Backend engineer | Day 1 | Implemented; Ollama is optional and not reliable on every local environment |
| 2 | Mapping + exceptions | Scenario mapping UI, missing-input, ambiguity, conflict, discount and tier findings | Full team | Day 1–2 | Implemented for synthetic scenarios |
| 3 | Rating + anomaly | Deterministic simulated rating (SIMULATED label) and movement review | Backend engineer | Day 2 | Implemented; no live rating adapter |
| 4 | History + template | Synthetic history comparison and reviewable template preview | Full team | Day 2–3 | Implemented; no certified DOI export |
| 5 | Approval gate + audit | Reviewer approval gate, audit replay and role enforcement | Backend + frontend | Day 3 | Implemented; audit storage is not tamper-proof |
| 6 | Tests + demo prep | pytest suite, seed data, sample documents and known-limitations guide | QA lead | Day 3–4 | Implemented; 23 backend tests passed in the last recorded full run |

#### Risk register

| Risk ID | Risk | Likelihood | Impact | Mitigation | Owner | Trigger to escalate |
|---|---|---|---|---|---|---|
| RK01 | Ollama service/model unavailable or output rejected | High on constrained local hardware | Medium | Use deterministic extraction; Ollama is optional and source/schema-checked | Backend engineer | Ollama health check or extraction does not pass |
| RK02 | PDF parsing fails on complex survey layout | Medium | High | Use synthetic flat PDF; provide preloaded extraction as fallback | Backend engineer | Parsing error on demo document |
| RK03 | Approval gate not enforced correctly | Low | Critical | Integration test: verify 422 on unresolved exceptions; manual test before demo | QA lead | Test fails on approval endpoint |
| RK04 | Configured model produces invalid or unsupported output | Medium | Medium | Schema/source checks reject output; deterministic fallback; mocked-call tests | Backend engineer | Any configured model fails source-grounding tests |
| RK05 | Synthetic data not visibly labelled | Low | High | SYNTHETIC DATA banner in every UI page and seed data; acceptance test checks banner | Frontend engineer | Missing banner spotted in pre-demo check |
| RK06 | Role enforcement bypassed | Low | Critical | `@require_role` decorator on all mutating endpoints; auth integration test | Backend engineer | 403 test fails |
| RK07 | Audit events not recorded | Low | High | Integration test: verify audit record after each action | Backend engineer | Audit query returns empty after demo action |

#### Measurement cadence

| Metric | Baseline | Synthetic demo target | Measurement method | Cadence |
|---|---|---|---|---|
| Scenario extraction coverage | Not measured for a manual workflow | All six known sample scenarios are extracted | Integration tests inspect scenario codes | Each test run |
| Exception coverage | Not measured for a manual workflow | Sample missing input, ambiguity/conflict, discount, tier and movement cases are detected | Validation, anomaly and upload integration tests | Each test run |
| Approval gate | Not measured | Approval is blocked for unresolved blockers | Approval integration test | Each test run |
| Evidence replay | Not measured | Replay contains expected source, mapping, rating, history, exception, template and decision data | Audit replay integration test | Each test run |

#### Dependencies

- Ollama is optional; deterministic extraction is sufficient for the demo.
- Python 3.11+ and Node.js 20+ installed.
- SQLite available (built into Python — no install needed).
- Synthetic survey document prepared (PDF + DOCX + XLSX versions).

#### Contingency / rollback

- If Phase 1–2 incomplete: use preloaded seed data; skip live upload in demo.
- If an Ollama model is slow or invalid: set `AI_PROVIDER=deterministic` and
  restart Flask.
- If frontend incomplete: demonstrate the API with the Flask test client or
  `curl`; Swagger UI is not included.

## 29. Five-minute demo script

1. **0:00–0:45** — Explain the manual DOI survey problem and safety boundary.
2. **0:45–1:30** — Upload the synthetic instruction and show extracted requirements.
3. **1:30–2:15** — Open a source-linked mapping and show an ambiguous instruction.
4. **2:15–3:00** — Show missing input and tier inconsistency in the anomaly queue.
5. **3:00–3:45** — Run the simulation and emphasize its `SIMULATED` status.
6. **3:45–4:15** — Compare historical premiums and generation of the template.
7. **4:15–4:45** — Demonstrate required reviewer approval and audit history.
8. **4:45–5:00** — State implemented features and known limitations.

## 30. Backup demo plan

If uploads fail:

- use preloaded synthetic documents;
- open the precomputed scenario mapping;
- replay the stored rating trace;
- show the template and approval history.

If AI extraction fails:

- use the deterministic seed mappings;
- explicitly demonstrate AI fallback and evidence status;
- do not imply the mapping was completed by AI.

If the database fails:

- stop actions that require persistence;
- do not claim approval or persistent audit success. Use a pre-captured
  screenshot/video only if it exists and is clearly labelled as prior evidence.

## 31. Judge questions

Prepare concise answers:

- What exact operational problem is solved?
- Who uses it and what do they do today?
- What is AI doing, and what is deterministic software doing?
- Where does every important answer come from?
- How does the system handle missing or contradictory data?
- What happens if AI or the database is unavailable?
- Which actions require human approval?
- How are roles, privacy and auditability handled?
- What is implemented versus simulated?
- How could it integrate with enterprise systems?
- How would success be measured in a pilot?
- What are the known limitations and next steps?

## 32. Known limitations and open questions

| Item | Status |
|---|---|
| Real DOI template schema | Not supplied; the current template is a representative review preview, not a certified DOI form |
| Actual BRM/Earnix rating engine | Not connected or implemented; only local SIMULATED and MOCKED modes exist |
| Ollama extraction | Optional; configured model availability is environment-specific, and previous local attempts fell back after memory/schema-validation failures |
| Arbitrary instruction interpretation | Not demonstrated; deterministic rules cover the synthetic format and AI suggestions must pass citation/value checks |
| Simulated rating factors | Fictional factors only; vehicle year, deductible and tier are not currently used in the calculation |
| Premium comparison source | Prior-year values are seeded history rather than a second uploaded document; 2025 history lacks structured factor snapshots and is not attributed |
| Source locator precision | Page/paragraph/table-row/worksheet-row evidence; no exact character offsets |
| Multiple PDFs per survey packet | Each upload creates a packet; the current UI/API does not attach multiple separately uploaded PDFs to one existing packet |
| Insurer report names | Four generated reports use fictional company names, not USAA or real insurer identities; they are synthetic report-format examples only |
| PDF scans/OCR | Not supported; PDFs need selectable text |
| Legacy Office files | `.doc` and `.xls` are not supported; use `.docx` and `.xlsx` |
| Audit tamper resistance | Consolidated event replay exists; no append-only database permissions or cryptographic signatures |
| Database/migrations | SQLite prototype; seed-time schema compatibility only; no Alembic production migrations or concurrency guarantees |
| Web security | Local demo auth and role checks exist; CSRF is disabled and production session/transport hardening is not configured |
| Productivity/accuracy | No production accuracy, time savings or productivity benefits have been measured |
| Multi-user concurrent editing / enterprise SSO | Not in prototype scope |
| Real DOI submission or rating-plan mutation | Intentionally absent as a safety boundary |

## 33. Coding-agent implementation instruction

```text
You are the engineering team for Premium Survey AI Validator.

Read this document and the selected hackathon problem statement before coding.
Inspect the existing workspace and preserve compatible code. Do not overwrite
working features without explaining why.

Build the highest-value demo journey first:
1. synthetic document upload
2. source-linked extraction and scenarios
3. missing-input and tier exceptions
4. deterministic simulated rating
5. historical comparison
6. submission-template preview
7. reviewer approval gate
8. audit history

Use synthetic data only. Never imply that simulated rating output is a real
rating-engine result. Never invent DOI requirements or rating factors.
Every AI-proposed mapping must be reviewable and linked to source evidence.
All blocking exceptions must be resolved before approval.

Stack: Flask backend, React 18 + Vite + TypeScript frontend, SQLite,
Flask-SQLAlchemy, PyMuPDF, python-docx, openpyxl, pytest and Ruff. Verify
`requirements.txt` and `frontend/package.json` before proposing new dependencies.
PostgreSQL, Alembic, Pydantic and OCR are not part of the current installed stack.

Use the current stack when reasonable. Separate UI, API, domain logic,
persistence, AI extraction and deterministic validation. Add tests for
acceptance criteria and explain any assumptions or limitations in the README.
Do not add automatic DOI submission or real premium/rating-plan mutation.

Before completion:
- run `python -m pytest -q`;
- run `ruff check app tests seed_data.py`;
- verify the complete demo journey;
- verify role enforcement;
- verify simulated and local mocked modes are distinct and confirm actual mode
  remains unavailable unless a real authorized integration is supplied;
- verify audit events are recorded;
- document implemented versus simulated functionality.
```
