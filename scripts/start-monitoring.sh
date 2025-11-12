#!/bin/bash
# Start Prometheus and Grafana

echo "📊 Starting Monitoring Services..."

docker-compose up -d prometheus grafana

echo "Waiting for services..."
sleep 10

echo ""
echo "✅ Monitoring services started!"
echo ""
echo "Access:"
echo "  Prometheus: http://localhost:9090"
echo "  Grafana:    http://localhost:3001 (admin/admin)"
echo ""
echo "Note: Grafana port is 3001 to avoid conflict with frontend (3000)"

