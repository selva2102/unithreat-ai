@echo off
echo Starting UniThreat AI Backend and Frontend...
start cmd /k "python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000"
start cmd /k "cd frontend && npm run dev"
echo UniThreat AI running at http://localhost:5173
