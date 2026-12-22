#!/bin/bash
echo "Starting UniThreat AI Backend and Frontend..."
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 &
cd frontend && npm run dev &
echo "UniThreat AI running at http://localhost:5173"
wait
