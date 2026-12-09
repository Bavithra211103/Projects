# Job Application Tracker

FastAPI + PostgreSQL CRUD project.

## Setup
1. Create the database: `createdb job_tracker` (or via pgAdmin)
2. `python -m venv venv` then activate it
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and set your Postgres password
5. `uvicorn main:app --reload`
6. Open http://127.0.0.1:8000/docs

## Roadmap
- [ ] Filter by status
- [ ] Alembic migrations
- [ ] Pytest tests
- [ ] Resume-vs-JD match score (AI feature)
