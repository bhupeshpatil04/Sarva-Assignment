# KPA Form Data — Backend (FastAPI)

## Summary
This repository implements two KPA APIs:
1. **POST** `/api/forms/wheel-specifications` — Accept and store wheel-specification forms.
2. **GET** `/api/forms/search` — Search stored forms by formNumber, inspector, and date range.

## Tech stack
- Python 3.11
- FastAPI
- SQLAlchemy (async)
- PostgreSQL
- Docker / docker-compose (optional)
- Pydantic for validation

## Setup
1. Copy `.env.example` to `.env` and edit DATABASE_URL if needed.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run Postgres (locally or using docker-compose).
4. Run server:
   ```
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
5. Open Swagger docs at `http://localhost:8000/docs`.

## Implemented APIs
- `POST /api/forms/wheel-specifications` — Request body: JSON (see example in `postman_collection.json`). Returns 201 with stored record.
- `GET /api/forms/search` — Query params: `formNumber`, `inspector`, `fromDate`, `toDate`.

## Notes & assumptions
- Nested form fields stored as JSON in DB.
- Unique `formNumber` enforced.
- Date format: `YYYY-MM-DD`.
