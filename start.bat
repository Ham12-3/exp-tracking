@echo off
title MLFlow Hub - Starting...
echo ==========================================
echo    MLFlow Hub - Starting Up
echo ==========================================
echo.

cd /d "%~dp0"

echo [1/4] Installing Python dependencies...
pip install fastapi uvicorn pydantic pydantic-settings httpx --quiet
if errorlevel 1 (
    echo ERROR: Failed to install Python dependencies
    pause
    exit /b 1
)
echo       Done!

echo [2/4] Installing frontend dependencies...
cd frontend
call npm install --silent
if errorlevel 1 (
    echo ERROR: Failed to install frontend dependencies
    pause
    exit /b 1
)
echo       Done!
cd ..

echo [3/4] Starting backend API on port 8000...
start "MLFlow Hub Backend" cmd /c "cd /d %~dp0 && uvicorn backend.api.main:app --reload --port 8000"
timeout /t 3 /nobreak >nul

echo [4/4] Starting frontend on port 5173...
start "MLFlow Hub Frontend" cmd /c "cd /d %~dp0\frontend && npm run dev"
timeout /t 5 /nobreak >nul

echo.
echo ==========================================
echo    MLFlow Hub is running!
echo ==========================================
echo.
echo    Frontend:  http://localhost:5173
echo    Backend:   http://localhost:8000
echo    API Docs:  http://localhost:8000/docs
echo.
echo    Opening browser...
start http://localhost:5173
echo.
echo    Close this window to keep servers running.
echo    To stop, close the Backend and Frontend windows.
echo.
pause
