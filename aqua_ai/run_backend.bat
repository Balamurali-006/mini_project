@echo off
REM AQUA-AI Backend Starter Script for Windows

cd /d "%~dp0"

echo.
echo ====================================================================
echo    🌊 AQUA-AI - FastAPI Backend Starter
echo ====================================================================
echo.

REM Check if python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.10+
    pause
    exit /b 1
)

echo ✅ Python found
echo.
echo 🚀 Starting AQUA-AI backend on http://localhost:8000
echo.
echo 📋 Press Ctrl+C to stop the server
echo 🌐 Frontend available at: http://localhost:8000
echo 📊 API endpoints at: http://localhost:8000/api/
echo.
echo ====================================================================
echo.

REM Run the backend
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

echo.
echo ❌ Backend stopped
pause
