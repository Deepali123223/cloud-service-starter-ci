# Cloud Service Starter and CI Pipeline

Containerized FastAPI service exposing a health endpoint (/health) and a background worker with JSON logging.

## Quick Start
- Run API: uvicorn app.main:app --reload
- Run Worker: python -m app.worker
- Run Tests: pytest
