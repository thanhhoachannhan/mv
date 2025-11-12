#!/bin/bash
set -e
echo "🚀 Starting API Gateway Service..."
if [ -f ../../.env ]; then export $(cat ../../.env | grep -v '^#' | xargs); fi
export JWT_SECRET_KEY="${JWT_SECRET_KEY:-dev-secret-key-change-in-production}"
export USER_SERVICE_URL="${USER_SERVICE_URL:-http://localhost:8001}"
export PRODUCT_SERVICE_URL="${PRODUCT_SERVICE_URL:-http://localhost:8002}"
export ORDER_SERVICE_URL="${ORDER_SERVICE_URL:-http://localhost:8003}"
pip install uv 2>/dev/null || true
uv sync
echo "✓ API Gateway starting on http://localhost:8000"
uv run uvicorn app.main:app --reload --port 8000 --host 0.0.0.0

