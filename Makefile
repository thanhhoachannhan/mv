.PHONY: help start stop logs test clean

help:
	@echo "E-commerce Microservices - Commands:"
	@echo ""
	@echo "  make start    - Start all services"
	@echo "  make stop     - Stop all services"
	@echo "  make logs     - View logs"
	@echo "  make test     - Run all tests"
	@echo "  make clean    - Clean everything"
	@echo ""

start:
	@echo "🚀 Starting infrastructure..."
	@docker-compose up -d postgres redis rabbitmq minio
	@echo "⏳ Waiting 15 seconds for infrastructure..."
	@sleep 15
	@echo "🚀 Starting backend services..."
	@mkdir -p logs
	@cd services/user-service && nohup ../../.venv/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8001 > ../../logs/user.log 2>&1 & echo $$! > ../../logs/user.pid || (cd services/user-service && nohup .venv/Scripts/python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8001 > ../../logs/user.log 2>&1 &)
	@cd services/product-service && nohup .venv/Scripts/python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8002 > ../../logs/product.log 2>&1 &
	@cd services/order-service && nohup .venv/Scripts/python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8003 > ../../logs/order.log 2>&1 &
	@cd infra/gateway && nohup .venv/Scripts/python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000 > ../../logs/gateway.log 2>&1 &
	@echo "🚀 Starting frontend..."
	@cd apps/web && nohup npm run dev > ../../logs/frontend.log 2>&1 &
	@echo "⏳ Waiting for services to start..."
	@sleep 10
	@echo ""
	@echo "✅ All services started!"
	@echo ""
	@echo "Access:"
	@echo "  Frontend:    http://localhost:3000"
	@echo "  API Gateway: http://localhost:8000/docs"
	@echo "  RabbitMQ:    http://localhost:15672"
	@echo "  MinIO:       http://localhost:9001"
	@echo ""
	@echo "Logs: make logs"
	@echo "Test: make test"

stop:
	@echo "🛑 Stopping all services..."
	@-pkill -f "uvicorn app.main:app" 2>/dev/null || true
	@-pkill -f "next dev" 2>/dev/null || true
	@-taskkill //F //IM python.exe 2>/dev/null || true
	@-taskkill //F //IM node.exe 2>/dev/null || true
	@docker-compose down
	@rm -f logs/*.pid 2>/dev/null || true
	@echo "✅ All services stopped"

logs:
	@echo "📋 Service Logs (Ctrl+C to exit):"
	@tail -f logs/*.log 2>/dev/null || echo "No logs yet. Run 'make start' first."

test:
	@./scripts/run-tests.sh

clean:
	@echo "🧹 Cleaning up..."
	@make stop
	@docker-compose down -v
	@rm -rf logs/*.log logs/*.pid
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	@echo "✅ Cleanup complete"
