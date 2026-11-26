# CareerPilot — AI-Powered Job Application Tracker

FastAPI + SQLite + JavaScript dashboard. Track companies, roles, statuses, dates, links, notes, and job descriptions.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://localhost:8000.

## Docker
```bash
docker compose up --build
```
Open http://localhost:8001.

## Important AI note
The included matcher is a transparent local keyword-overlap baseline. It is not a trained AI model, validated ATS score, or LLM integration. Resume text stays within the app. For a genuinely AI-powered version, add a consent-based Gemini/OpenAI integration with privacy controls and API-key management.

## Next improvements
Authentication, per-user data isolation, PDF/DOCX resume parsing, semantic embeddings, reminders, calendar integration, tests, and database migrations.

## Resume bullet (after testing)
Built a full-stack job application tracker using FastAPI, SQLite, and JavaScript, with application lifecycle management, status analytics, and resume-to-job-description keyword matching.
