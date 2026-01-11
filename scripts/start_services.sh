#!/bin/bash

echo "========================================"
echo "Order Status Agent - Service Starter"
echo "========================================"
echo ""

echo "Starting Order API (Port 8000)..."
cd "$(dirname "$0")/.."
uv run python order_api.py &
API_PID=$!

sleep 3

echo "Starting Web Application (Port 5000)..."
uv run python app.py &
APP_PID=$!

echo ""
echo "========================================"
echo "Services Started!"
echo "========================================"
echo ""
echo "Order API: http://localhost:8000"
echo "Web App: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for user interrupt
trap "kill $API_PID $APP_PID; exit" INT
wait

