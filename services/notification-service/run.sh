#!/bin/bash
set -e
echo "🚀 Starting Notification Service..."
if [ -f ../../.env ]; then export $(cat ../../.env | grep -v '^#' | xargs); fi
pip install uv 2>/dev/null || true
uv sync
uv run python -m app.main

