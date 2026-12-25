#!/usr/bin/env bash
set -e
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
ruff check app tests
pytest
echo "Bootstrap complete. Start API with: uvicorn app.main:app --reload"
