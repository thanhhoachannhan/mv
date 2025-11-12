#!/bin/bash
set -e

echo "🚀 Starting User Service..."

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m' # No Color

# Load environment variables from root .env
if [ -f ../../.env ]; then
    export $(cat ../../.env | grep -v '^#' | xargs)
    echo -e "${GREEN}✓ Loaded environment variables${NC}"
fi

# Set service-specific variables
export DATABASE_URL="${DATABASE_URL:-postgresql+asyncpg://postgres:postgres@localhost:5432/user_db}"
export REDIS_URL="${REDIS_URL:-redis://localhost:6379/0}"
export RABBITMQ_URL="${RABBITMQ_URL:-amqp://guest:guest@localhost:5672/}"
export JWT_SECRET_KEY="${JWT_SECRET_KEY:-dev-secret-key-change-in-production}"
export JWT_ALGORITHM="${JWT_ALGORITHM:-HS256}"
export JWT_ACCESS_TOKEN_EXPIRE_MINUTES="${JWT_ACCESS_TOKEN_EXPIRE_MINUTES:-30}"
export JWT_REFRESH_TOKEN_EXPIRE_DAYS="${JWT_REFRESH_TOKEN_EXPIRE_DAYS:-7}"

echo -e "${BLUE}Checking dependencies...${NC}"
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}Installing uv...${NC}"
    pip install uv
fi

# Install dependencies if needed
if [ ! -f "pyproject.toml" ]; then
    echo -e "${YELLOW}Error: pyproject.toml not found${NC}"
    exit 1
fi

echo -e "${BLUE}Installing dependencies...${NC}"
uv sync

# Run migrations
echo -e "${BLUE}Running database migrations...${NC}"
if [ -f "alembic.ini" ]; then
    uv run alembic upgrade head
    echo -e "${GREEN}✓ Migrations completed${NC}"
else
    echo -e "${YELLOW}Warning: alembic.ini not found, skipping migrations${NC}"
fi

# Start service
echo -e "${GREEN}✓ User Service starting on http://localhost:8001${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""
uv run uvicorn app.main:app --reload --port 8001 --host 0.0.0.0

