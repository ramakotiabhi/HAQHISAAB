# HAQHISAAB
### Your Ration. Your Rights. Your Record.

**HAQHISAAB is an independent, voice-first ration accountability prototype for Indian beneficiaries.** It helps people describe Public Distribution System (PDS) concerns in Telugu, Hindi or English, review an AI-assisted explanation, record beneficiary-reported details and prepare an incident summary for their own review.

It is not a government service and is not affiliated with any government department.

## What this release implements

- Saaras v4 speech recognition through Sarvam's API, including the live voice WebSocket route.
- A separate microphone workflow for answering conversational follow-up questions.
- Sarvam `sarvam-105b-conversations` for multilingual conversational responses.
- Telugu, Hindi and English response-language instructions.
- Rule-based issue classification and basic quantity extraction in the analysis endpoint.
- AI-assisted extraction of reported entitlement, received quantity, payment and evidence details during conversation.
- SQLite storage for beneficiary-confirmed incident records.
- A multilingual grievance/incident summary.
- FastAPI health endpoint and interactive API documentation.

## Important boundaries and known limitations

This is a hackathon prototype, not a production-ready public benefits platform.

- The application does **not** connect to government PDS, ONORC, Aadhaar, ePoS or state ration databases.
- It does **not** independently verify a person's eligibility, entitlement, dealer conduct or transaction.
- It prepares an incident summary; it does **not** file a grievance automatically or track an official case.
- Model outputs and speech transcripts can be wrong. Users must review every quantity and statement before saving.
- The current incident API does not implement beneficiary authentication or per-beneficiary access control. **Do not expose this build with real personal or beneficiary data on a public network.** Use synthetic demonstration data only.
- The current evidence field is a text note; receipt/image upload and evidence verification are not implemented.
- The current conversation history is maintained by the browser during the active conversation and sent to Sarvam for model processing.
- No Aadhaar number, OTP, bank details or other unnecessary sensitive information should be entered.

## Requirements

- Docker Desktop with Docker Compose, or Python 3.11+.
- A Sarvam API key is required for voice transcription and AI conversation features.
- The server can start without an API key so the health page and non-AI application shell can be demonstrated; AI endpoints will return a configuration error until a key is supplied.

## Run with Docker (recommended)

From the directory containing `Dockerfile` and `docker-compose.yml`:

```bash
docker compose up --build
```

Open:

- App: http://localhost:8000
- Health: http://localhost:8000/health
- API docs: http://localhost:8000/docs

To enable Sarvam-powered voice and conversation features, set `SARVAM_API_KEY` in your shell or in a local `.env` file (never commit the real key):

```env
SARVAM_API_KEY=your_sarvam_api_key
```

Then restart:

```bash
docker compose up --build -d
```

SQLite data is stored in the named Docker volume `haqhisaab_data` and survives container recreation. To remove the demo database as well, use `docker compose down -v` (this permanently deletes the stored records).

## Run locally on Windows PowerShell

From the project root (the directory containing `app/`):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a local `.env` file:

```env
SARVAM_API_KEY=your_sarvam_api_key
DB_PATH=haqhisaab.db
```

Start the server:

```powershell
uvicorn app.main:app --reload
```

Open http://localhost:8000.

## Main API routes

| Route | Purpose |
|---|---|
| `GET /health` | Health check |
| `POST /api/transcribe` | Transcribe a short audio upload with Saaras v4 |
| `WS /ws/voice` | Live Saaras v4 speech session |
| `POST /api/conversation` | Multilingual conversational turn |
| `POST /api/analyze` | Basic issue classification and numeric extraction |
| `POST /api/incidents` | Save a confirmed beneficiary-reported incident |
| `GET /api/incidents` | List saved incident records |
| `GET /api/grievance/{id}` | Generate an incident/grievance summary |

## Quick acceptance test

1. Start the application.
2. Select Telugu and record a short synthetic ration-related complaint.
3. Confirm the transcript appears in the complaint field.
4. Run the conversational analysis and wait for a follow-up question.
5. Use the follow-up microphone; confirm its transcript appears in the follow-up answer field, not the original complaint field.
6. Submit the answer and check that the next response considers the previous turn.
7. Review the incident form and correct any incorrect extracted values.
8. Confirm the beneficiary-reported details before saving.
9. Open the saved incident summary and verify its content.
10. Repeat a short workflow in Hindi and English.

Use only fictional data during demonstrations.

## Architecture (current implementation)

- Frontend: HTML, CSS and browser JavaScript.
- Backend: Python and FastAPI.
- Voice: Sarvam Saaras v4 (API-backed speech recognition).
- Conversational model: Sarvam `sarvam-105b-conversations`.
- Persistence: SQLite.
- Deployment: Docker / Docker Compose.

## Roadmap (not yet implemented)

- Beneficiary authentication and secure per-user record isolation.
- Structured, persistent conversation turn history.
- Retrieval from verified NFSA and state-specific PDS sources, with source citations and freshness checks.
- Receipt and document upload with safe file validation.
- Stronger case management, evidence provenance and complaint-status tracking.
- Automated tests for language coverage, quantity extraction, API failures and privacy boundaries.
- Government integrations only where official APIs and permissions are available.

## Version notes

### Round 2 submission candidate
Includes the multilingual voice workflow, follow-up microphone, conversational API integration, incident saving, basic summaries and Docker setup. This README documents the implemented prototype and explicitly identifies the remaining production gaps.

## Voice welcome screen
Choose Telugu, Hindi or English, then speak “నమస్కారం”, “नमस्ते” or “Hi” to enter. The greeting is recognized through Sarvam Saaras v4. It is not identity verification.
