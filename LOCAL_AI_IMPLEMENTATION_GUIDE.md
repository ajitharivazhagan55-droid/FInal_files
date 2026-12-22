# Local AI Implementation Guide

## Goal

Add a real generative AI explanation path to ClaimIntel AI that runs on the same computer as the Flask app and requires **no hosted API key**. Keep the existing deterministic explanation as a clear fallback when the local model is unavailable.

## Current State — Read This First

- The app currently uses local TF-IDF for claim search.
- The current **Deterministic fallback** in AI Insights is rule-based. It is not a generative AI model.
- Ollama and local model files were not present when this guide was prepared.
- The current backend does not yet call Ollama.
- SQLite persistence and the existing search/compare/evidence workflows should remain unchanged.

Do not describe the current deterministic fallback as a real LLM.

## Recommended Local Runtime

Use **Ollama** for the first implementation. It runs a model locally and exposes a local HTTP interface that Flask can call. It does not need an API key and, after installation and model download, model prompts can stay on the computer.

Alternatives include LM Studio and GPT4All, which can also serve a local model. They require a separate local server configuration. Ollama is recommended here because its local endpoint is straightforward to call from Python.

### One-Time Computer Setup

1. Install Ollama for Windows from its official download page.
2. Open a PowerShell terminal and download a modest instruct model:

   ```powershell
   ollama pull qwen2.5:3b
   ollama list
   ```

3. Check that the local Ollama service is responding:

   ```powershell
   Invoke-RestMethod http://127.0.0.1:11434/api/tags
   ```

Model files use disk space and the initial pull requires internet access. Generation runs locally after the model is available. Model quality and speed depend on the computer's available memory and CPU/GPU.

## Flask Integration Requirements

1. Add configuration for a local model provider and model name, for example:

   ```text
   AI_PROVIDER=ollama
   OLLAMA_BASE_URL=http://127.0.0.1:11434
   OLLAMA_MODEL=qwen2.5:3b
   ```

   These settings do not contain a secret. Do not require `LLM_API_KEY` for the local provider.

2. In the existing `POST /api/ai/explain` workflow, retrieve historical claims and stored evidence first. Send only that retrieved context to the local model.
3. Request structured JSON, such as:

   ```json
   {
     "observations": [],
     "similarities": [],
     "differences": [],
     "investigation_steps": [],
     "uncertainties": [],
     "citations": []
   }
   ```

4. Validate the response shape and ensure every citation is one of the source references supplied in the retrieved context. Reject or flag unsupported citations.
5. Display the provider mode clearly in the UI: `Local model`, `Deterministic fallback`, or an actionable error state.
6. If Ollama is unreachable, the model is missing, the response times out, or output validation fails, use the existing deterministic fallback and identify why it was used. Never silently present the fallback as model-generated text.
7. Keep HTTP calls bounded by a timeout. Surface unexpected errors through the app's normal error response/logging pattern.
8. Update `/api/health` or system information to distinguish an installed/configured local model from a responding model.

Use Python's standard-library HTTP client unless the project has a clear need for an additional dependency.

## Responsible-Use Boundaries

- Use synthetic claim information for the competition demo.
- Do not send real claims or personal information to a hosted model.
- A local model's output is still unverified AI output.
- Do not approve or deny a claim, determine binding coverage, set liability, predict a settlement, or authorize payment.
- Keep human claims professionals responsible for decisions.
- Label similarity values as comparison scores, not approval probabilities.

## Required Tests

Add focused pytest coverage for:

- Local model success returns a structured explanation.
- Valid citations are retained and traceable.
- Unknown citations are rejected or flagged.
- Malformed model JSON is handled safely.
- Ollama unavailable/timeout uses the clearly labeled deterministic fallback.
- The app works with no API key and no Ollama process.
- No claim decision language or settlement prediction is presented as authoritative.

Mock the local HTTP response in automated tests; tests must not require a multi-gigabyte model download or a running Ollama service.

## Manual Smoke Test

1. Start Ollama and confirm `http://127.0.0.1:11434/api/tags` responds.
2. Confirm the selected model appears in `ollama list`.
3. Start ClaimIntel AI from the project directory:

   ```powershell
   .\.venv\Scripts\python.exe run.py
   ```

4. Open `http://127.0.0.1:5000/insights`, select a synthetic claim, and generate insights.
5. Confirm the UI says `Local model`, citations open stored evidence, and no claim disposition is recommended.
6. Stop the Ollama service and repeat. Confirm the app labels and displays deterministic fallback rather than pretending a model response was generated.

## Completion Criteria

- The local model can generate a grounded explanation without an API key.
- Every source citation maps to a stored evidence record.
- Offline deterministic fallback still works and is visibly labeled.
- The Flask UI reports the actual provider state.
- Automated tests pass without downloading a model.
- The demo preserves human decision authority.
