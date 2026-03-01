#!/bin/bash
# Start MLFlow Hub development servers

echo "Starting MLFlow Hub development environment..."

# Start backend
echo "Starting backend on port 8000..."
uvicorn backend.api.main:app --reload --port 8000 &
BACKEND_PID=$!

# Start frontend
echo "Starting frontend on port 5173..."
cd frontend && npm run dev &
FRONTEND_PID=$!

echo ""
echo "MLFlow Hub is running:"
echo "  Backend API: http://localhost:8000"
echo "  Frontend:    http://localhost:5173"
echo "  API Docs:    http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit 0" SIGINT SIGTERM
wait
