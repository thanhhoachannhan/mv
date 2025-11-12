#!/bin/bash
set -e
echo "🚀 Starting Order Service..."
if [ -f ../../.env ]; then export $(cat ../../.env | grep -v '^#' | xargs); fi
export DATABASE_URL="${DATABASE_URL:-postgresql+asyncpg://postgres:postgres@localhost:5432/order_db}"
pip install uv 2>/dev/null || true
uv sync
echo "✓ Order Service starting on http://localhost:8003"
uv run uvicorn app.main:app --reload --port 8003 --host 0.0.0.0

