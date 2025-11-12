#!/bin/bash
# Stop all services

echo "🛑 Stopping all services..."

# Stop backend services
pkill -f "uvicorn app.main:app" || true

# Stop frontend
pkill -f "next dev" || true

# Stop Docker containers
docker-compose down

echo "✅ All services stopped"

