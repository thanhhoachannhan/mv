#!/bin/bash
# Start all services in background

set -e

echo "🚀 Starting E-commerce Microservices Platform..."

# Start infrastructure
echo "Starting infrastructure..."
docker-compose up -d postgres redis rabbitmq minio

echo "Waiting for infrastructure to be ready..."
sleep 15

# Start services in background
echo "Starting User Service..."
cd services/user-service && nohup .venv/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 > ../../logs/user-service.log 2>&1 &
cd ../..

echo "Starting Product Service..."
cd services/product-service && nohup .venv/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8002 > ../../logs/product-service.log 2>&1 &
cd ../..

echo "Starting Order Service..."
cd services/order-service && nohup .venv/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8003 > ../../logs/order-service.log 2>&1 &
cd ../..

echo "Starting API Gateway..."
cd infra/gateway && nohup .venv/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 > ../../logs/gateway.log 2>&1 &
cd ../..

echo "Starting Frontend..."
cd apps/web && nohup npm run dev > ../../logs/frontend.log 2>&1 &
cd ../..

echo ""
echo "✅ All services started in background!"
echo ""
echo "Access points:"
echo "  Frontend:    http://localhost:3000"
echo "  API Gateway: http://localhost:8000/docs"
echo "  RabbitMQ UI: http://localhost:15672"
echo "  MinIO UI:    http://localhost:9001"
echo ""
echo "View logs: tail -f logs/*.log"

