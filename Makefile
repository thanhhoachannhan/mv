.PHONY: help install install-frontend dev-setup infra-up infra-down up down logs clean test migrate seed

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
RED := \033[0;31m
NC := \033[0m

help:
	@echo "$(BLUE)E-commerce Microservices - Available Commands$(NC)"
	@echo ""
	@echo "$(GREEN)Setup & Installation:$(NC)"
	@echo "  make install           - Install all backend dependencies (uv)"
	@echo "  make install-frontend  - Install frontend dependencies (npm)"
	@echo "  make dev-setup         - Setup development environment"
	@echo ""
	@echo "$(GREEN)Infrastructure (Docker):$(NC)"
	@echo "  make infra-up          - Start infrastructure only (postgres, redis, rabbitmq, minio)"
	@echo "  make infra-down        - Stop infrastructure"
	@echo "  make up                - Start all services with Docker Compose"
	@echo "  make down              - Stop all services"
	@echo "  make logs              - View all logs"
	@echo ""
	@echo "$(GREEN)Development (Process Mode):$(NC)"
	@echo "  make dev-user          - Run user service locally (port 8001)"
	@echo "  make dev-product       - Run product service locally (port 8002)"
	@echo "  make dev-order         - Run order service locally (port 8003)"
	@echo "  make dev-notification  - Run notification service locally (port 8004)"
	@echo "  make dev-gateway       - Run API gateway service locally (port 8000)"
	@echo "  make dev-frontend      - Run frontend locally (port 3000)"
	@echo ""
	@echo "$(GREEN)Database:$(NC)"
	@echo "  make migrate           - Run all database migrations"
	@echo "  make migrate-user      - Run user service migrations"
	@echo "  make migrate-product   - Run product service migrations"
	@echo "  make migrate-order     - Run order service migrations"
	@echo "  make seed              - Seed database with test data"
	@echo "  make db-reset          - Reset all databases (WARNING: Deletes all data)"
	@echo ""
	@echo "$(GREEN)Testing:$(NC)"
	@echo "  make test              - Run all tests"
	@echo "  make test-user         - Run user service tests"
	@echo "  make test-product      - Run product service tests"
	@echo "  make test-order        - Run order service tests"
	@echo "  make test-frontend     - Run frontend tests"
	@echo ""
	@echo "$(GREEN)Utilities:$(NC)"
	@echo "  make clean             - Clean up containers, volumes, and cache"
	@echo "  make clean-frontend    - Clean frontend node_modules and .next"
	@echo "  make logs-user         - View user service logs"
	@echo "  make logs-product      - View product service logs"
	@echo "  make logs-order        - View order service logs"
	@echo "  make logs-gateway      - View API gateway logs"
	@echo "  make logs-frontend     - View frontend logs"

# ============================================
# Setup & Installation
# ============================================

install:
	@echo "$(BLUE)Installing backend dependencies...$(NC)"
	@which uv > /dev/null || pip install uv
	@cd services/user-service && uv sync
	@cd services/product-service && uv sync
	@cd services/order-service && uv sync
	@cd services/notification-service && uv sync
	@cd infra/gateway && uv sync
	@echo "$(GREEN)✓ Backend dependencies installed$(NC)"

install-frontend:
	@echo "$(BLUE)Installing frontend dependencies...$(NC)"
	@cd apps/web && npm install
	@echo "$(GREEN)✓ Frontend dependencies installed$(NC)"

dev-setup: install install-frontend
	@echo "$(BLUE)Setting up development environment...$(NC)"
	@if [ ! -f .env ]; then cp env.example .env; echo "$(YELLOW)Created .env file$(NC)"; fi
	@echo "$(BLUE)Starting infrastructure services...$(NC)"
	@docker-compose up -d postgres redis rabbitmq minio
	@echo "$(YELLOW)Waiting for services to be ready...$(NC)"
	@sleep 10
	@$(MAKE) migrate
	@echo "$(GREEN)✓ Development environment ready!$(NC)"

# ============================================
# Infrastructure (Docker)
# ============================================

infra-up:
	@echo "$(BLUE)Starting infrastructure services...$(NC)"
	@docker-compose up -d postgres redis rabbitmq minio prometheus grafana
	@echo "$(GREEN)✓ Infrastructure services started$(NC)"

infra-down:
	@echo "$(BLUE)Stopping infrastructure services...$(NC)"
	@docker-compose stop postgres redis rabbitmq minio prometheus grafana
	@echo "$(GREEN)✓ Infrastructure services stopped$(NC)"

up:
	@echo "$(BLUE)Starting all services with Docker Compose...$(NC)"
	@docker-compose up -d
	@echo "$(GREEN)✓ All services started$(NC)"

down:
	@echo "$(BLUE)Stopping all services...$(NC)"
	@docker-compose down
	@echo "$(GREEN)✓ All services stopped$(NC)"

logs:
	@docker-compose logs -f

logs-user:
	@docker-compose logs -f user-service

logs-product:
	@docker-compose logs -f product-service

logs-order:
	@docker-compose logs -f order-service

logs-gateway:
	@docker-compose logs -f api-gateway

logs-frontend:
	@docker-compose logs -f frontend

# ============================================
# Development (Process Mode)
# ============================================

dev-user:
	@echo "$(BLUE)Starting User Service (Port 8001)...$(NC)"
	@cd services/user-service && chmod +x run.sh && ./run.sh

dev-product:
	@echo "$(BLUE)Starting Product Service (Port 8002)...$(NC)"
	@cd services/product-service && chmod +x run.sh && ./run.sh

dev-order:
	@echo "$(BLUE)Starting Order Service (Port 8003)...$(NC)"
	@cd services/order-service && chmod +x run.sh && ./run.sh

dev-notification:
	@echo "$(BLUE)Starting Notification Service (Port 8004)...$(NC)"
	@cd services/notification-service && chmod +x run.sh && ./run.sh

dev-gateway:
	@echo "$(BLUE)Starting API Gateway Service (Port 8000)...$(NC)"
	@cd infra/gateway && chmod +x run.sh && ./run.sh

dev-frontend:
	@echo "$(BLUE)Starting Frontend (Port 3000)...$(NC)"
	@cd apps/web && npm run dev

# ============================================
# Database
# ============================================

migrate: migrate-user migrate-product migrate-order
	@echo "$(GREEN)✓ All migrations completed$(NC)"

migrate-user:
	@echo "$(BLUE)Running user service migrations...$(NC)"
	@cd services/user-service && uv run alembic upgrade head
	@echo "$(GREEN)✓ User service migrations completed$(NC)"

migrate-product:
	@echo "$(BLUE)Running product service migrations...$(NC)"
	@cd services/product-service && uv run alembic upgrade head
	@echo "$(GREEN)✓ Product service migrations completed$(NC)"

migrate-order:
	@echo "$(BLUE)Running order service migrations...$(NC)"
	@cd services/order-service && uv run alembic upgrade head
	@echo "$(GREEN)✓ Order service migrations completed$(NC)"

seed:
	@echo "$(BLUE)Seeding database with test data...$(NC)"
	@python scripts/seed-data.py
	@echo "$(GREEN)✓ Database seeded$(NC)"

db-reset:
	@echo "$(RED)WARNING: This will delete all data!$(NC)"
	@read -p "Are you sure? (yes/no): " confirm && [ "$$confirm" = "yes" ] || exit 1
	@docker-compose down -v
	@docker-compose up -d postgres
	@sleep 5
	@$(MAKE) migrate
	@echo "$(GREEN)✓ Database reset completed$(NC)"

# ============================================
# Testing
# ============================================

test: test-user test-product test-order test-frontend
	@echo "$(GREEN)✓ All tests completed$(NC)"

test-user:
	@echo "$(BLUE)Running user service tests...$(NC)"
	@cd services/user-service && uv run pytest -v

test-product:
	@echo "$(BLUE)Running product service tests...$(NC)"
	@cd services/product-service && uv run pytest -v

test-order:
	@echo "$(BLUE)Running order service tests...$(NC)"
	@cd services/order-service && uv run pytest -v

test-frontend:
	@echo "$(BLUE)Running frontend tests...$(NC)"
	@cd apps/web && npm run test

# ============================================
# Utilities
# ============================================

clean:
	@echo "$(BLUE)Cleaning up...$(NC)"
	@docker-compose down -v
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@echo "$(GREEN)✓ Cleanup completed$(NC)"

clean-frontend:
	@echo "$(BLUE)Cleaning frontend...$(NC)"
	@cd apps/web && rm -rf node_modules .next
	@echo "$(GREEN)✓ Frontend cleaned$(NC)"

# ============================================
# Quick Start
# ============================================

quickstart: dev-setup infra-up
	@echo ""
	@echo "$(GREEN)✓ Quick start completed!$(NC)"
	@echo ""
	@echo "$(YELLOW)To start developing:$(NC)"
	@echo "  Terminal 1: make dev-user"
	@echo "  Terminal 2: make dev-product"
	@echo "  Terminal 3: make dev-order"
	@echo "  Terminal 4: make dev-notification"
	@echo "  Terminal 5: make dev-gateway"
	@echo "  Terminal 6: make dev-frontend"

