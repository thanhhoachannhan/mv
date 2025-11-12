#!/bin/bash
# Initial Setup Script for E-commerce Microservices

set -e

# Colors
BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}================================${NC}"
echo -e "${BLUE}E-commerce Microservices Setup${NC}"
echo -e "${BLUE}================================${NC}"
echo ""

# Check prerequisites
echo -e "${BLUE}Checking prerequisites...${NC}"

# Check Docker
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Error: Docker is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Docker found${NC}"

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}Error: Docker Compose is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Docker Compose found${NC}"

# Check Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python 3 found${NC}"

# Check Node.js
if ! command -v node &> /dev/null; then
    echo -e "${YELLOW}Warning: Node.js is not installed (required for frontend)${NC}"
else
    echo -e "${GREEN}✓ Node.js found${NC}"
fi

# Check uv
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}Installing uv (Python package manager)...${NC}"
    pip install uv
fi
echo -e "${GREEN}✓ uv found${NC}"

echo ""

# Create .env if not exists
if [ ! -f .env ]; then
    echo -e "${BLUE}Creating .env file from env.example...${NC}"
    cp env.example .env
    echo -e "${YELLOW}⚠️  Please edit .env file and set your configurations!${NC}"
    echo -e "${YELLOW}   Especially: JWT_SECRET_KEY, SMTP credentials${NC}"
else
    echo -e "${GREEN}✓ .env file already exists${NC}"
fi

echo ""

# Start infrastructure
echo -e "${BLUE}Starting infrastructure services...${NC}"
docker-compose up -d postgres redis rabbitmq minio

echo -e "${YELLOW}Waiting for services to be ready (30 seconds)...${NC}"
sleep 30

echo -e "${GREEN}✓ Infrastructure services started${NC}"
echo ""

# Run migrations
echo -e "${BLUE}Running database migrations...${NC}"
echo -e "${YELLOW}Note: This will fail if services are not built yet${NC}"
echo -e "${YELLOW}Run 'make migrate' after building services${NC}"

echo ""
echo -e "${GREEN}================================${NC}"
echo -e "${GREEN}Setup completed!${NC}"
echo -e "${GREEN}================================${NC}"
echo ""
echo -e "${YELLOW}Next steps:${NC}"
echo "  1. Edit .env file with your configurations"
echo "  2. Build services: docker-compose build"
echo "  3. Run migrations: make migrate"
echo "  4. Start all services: make up"
echo "  5. Access frontend at http://localhost"
echo ""
echo -e "${YELLOW}Or use process mode for development:${NC}"
echo "  1. Terminal 1: make dev-user"
echo "  2. Terminal 2: make dev-product"
echo "  3. Terminal 3: make dev-order"
echo "  4. Terminal 4: make dev-notification"
echo "  5. Terminal 5: make dev-gateway"
echo "  6. Terminal 6: make dev-frontend"
echo ""
echo -e "${BLUE}Access Points:${NC}"
echo "  Frontend:        http://localhost"
echo "  API Gateway:     http://localhost/api/v1"
echo "  RabbitMQ UI:     http://localhost:15672 (guest/guest)"
echo "  MinIO Console:   http://localhost:9001 (minioadmin/minioadmin)"
echo "  Prometheus:      http://localhost:9090"
echo "  Grafana:         http://localhost:3001 (admin/admin)"
echo ""

