#!/bin/bash
# AQUA-AI Backend Starter Script for Linux/Mac

cd "$(dirname "$0")"

echo ""
echo "===================================================================="
echo "    🌊 AQUA-AI - FastAPI Backend Starter"
echo "===================================================================="
echo ""

# Check if python is available
if ! command -v python &> /dev/null; then
    echo "❌ Python not found! Please install Python 3.10+"
    exit 1
fi

echo "✅ Python found"
echo ""
echo "🚀 Starting AQUA-AI backend on http://localhost:8000"
echo ""
echo "📋 Press Ctrl+C to stop the server"
echo "🌐 Frontend available at: http://localhost:8000"
echo "📊 API endpoints at: http://localhost:8000/api/"
echo ""
echo "===================================================================="
echo ""

# Run the backend
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

echo ""
echo "❌ Backend stopped"
