#!/bin/bash
set -e

echo "🚀 Starting Product Service..."

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m'

# Load environment variables
if [ -f ../../.env ]; then
    export $(cat ../../.env | grep -v '^#' | xargs)
    echo -e "${GREEN}✓ Loaded environment variables${NC}"
fi

# Set service-specific variables
export DATABASE_URL="${DATABASE_URL:-postgresql+asyncpg://postgres:postgres@localhost:5432/product_db}"
export REDIS_URL="${REDIS_URL:-redis://localhost:6379/1}"
export RABBITMQ_URL="${RABBITMQ_URL:-amqp://guest:guest@localhost:5672/}"
export MINIO_ENDPOINT="${MINIO_ENDPOINT:-localhost:9000}"
export MINIO_ACCESS_KEY="${MINIO_ACCESS_KEY:-minioadmin}"
export MINIO_SECRET_KEY="${MINIO_SECRET_KEY:-minioadmin}"
export MINIO_BUCKET_NAME="${MINIO_BUCKET_NAME:-products}"
export MINIO_SECURE="${MINIO_SECURE:-false}"

echo -e "${BLUE}Checking dependencies...${NC}"
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}Installing uv...${NC}"
    pip install uv
fi

echo -e "${BLUE}Installing dependencies...${NC}"
uv sync

echo -e "${GREEN}✓ Product Service starting on http://localhost:8002${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""
uv run uvicorn app.main:app --reload --port 8002 --host 0.0.0.0

