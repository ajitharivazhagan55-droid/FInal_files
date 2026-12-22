# Premium Survey AI Validator

Local prototype for reviewing **synthetic** DOI premium-survey instructions.
It is not a filing system and does not connect to a real rating engine.

For the step-by-step document upload, extraction, validation, and review
workflow, see the [Document Upload and Review Guide](./PDF_UPLOAD_AND_REVIEW_GUIDE.md).
The [Evidence and Value Brief](./EVIDENCE_AND_VALUE_BRIEF.md) summarizes tested
controls, rating provenance, limitations, and a plan for measuring future value.

## Current implementation

- Flask API for upload, extraction, scenario mapping, validation, simulated
  rating, historical comparison, template review, role checks and audit events.
- PDF, DOCX and XLSX parsing, including Word paragraphs/tables and Excel
  header-based scenario rows; source citations retain page, paragraph, table-row,
  worksheet and row references.
- Six-scenario Miranova synthetic seed, including missing input, tier mismatch,
  missing discount signal, ambiguous limits and contradictory sample statements.
- Reviewer approval is blocked by unresolved blocking exceptions or mappings
  without source evidence.
- The overview dashboard compares matched rated scenarios with a selected
  versioned synthetic history, explains supported factor impacts, and opens a
  scenario drill-down with changed inputs, current calculation traces and
  source evidence. Unrated/blocked scenarios are excluded, not counted as zero.
- Dashboard quality checks show evidence coverage and arithmetic reconciliation;
  they do not claim measured extraction or explanation accuracy. Comparison CSV
  exports contain rated scenarios only.
- A local `MOCKED_RATING_ENGINE` mode is available separately from the default
  `SIMULATED_RATING_ENGINE`; neither mode calls an external rating system.
- The Activity section provides a consolidated replay of source pages,
  requirements, mappings, rating inputs/outputs/traces, history, exceptions,
  templates, decisions, and audit events.
- React/Vite review workspace for upload, mappings, rating, exception resolution,
  historical comparison, template review and audit replay.

Every seeded survey, factor, prior premium and rating is fictional. Local rating
output is explicitly labelled `SIMULATED` or `MOCKED`; no BRM/Earnix integration
or DOI submission endpoint is configured.

## Backend setup (Windows PowerShell)

```powershell
cd C:\Users\GenAICHNSIRUSR74\Desktop\Project\survey_validator
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python seed_data.py
flask --app app:create_app run --debug
```

The seed command prompts for local demo passwords for `analyst`, `reviewer`, and
`admin`; passwords are not stored in source code. It creates the SQLite tables,
applies local compatibility updates for older rating-run and historical-premium
tables, and updates the synthetic prior-year factor snapshots. The
formatted six-scenario PDF, six plain report-style individual scenario PDFs,
four fictional insurer-style premium reports, DOCX and XLSX synthetic samples
are written to `uploads/`. Each individual scenario PDF is a separate
one-scenario upload; use the combined PDF, any fictional company report, DOCX,
or XLSX to demonstrate all six scenarios in one survey packet. The company
reports are explicitly marked synthetic and are not affiliated with real
insurers.
API health is available at `http://127.0.0.1:5000/api/health`.

## Frontend setup

In a second PowerShell window:

```powershell
cd C:\Users\GenAICHNSIRUSR74\Desktop\Project\survey_validator\frontend
npm install
npm run dev
```

The Vite development server proxies `/api` requests to Flask at
`http://127.0.0.1:5000`.

To run the tests and linter:

```powershell
python -m pytest -q
ruff check app tests seed_data.py
```

## Important limitations

- Rates and historical records are invented for the demonstration; they are not
  insurer, BRM, Earnix or DOI rates.
- The prototype has no live rating-engine connector, external DOI submission,
  production SSO, or authoritative DOI template schema.
- Deterministic extraction is the default; optional local Ollama suggestions
  must be source-verified and human-reviewed. Scanned PDFs are not OCR-processed.
- Productivity benefits are anticipated, not measured. See the value brief for
  an evaluation plan.
- The 2026 prior-year reference has structured scenario/factor snapshots; the
  2025 history does not support detailed attribution. Prior-year values are
  seeded history, not extracted from an uploaded prior-year document.
- SQLite tables are created/locally upgraded by the seed script; production
  Alembic migrations and multi-user concurrency are not implemented yet.
