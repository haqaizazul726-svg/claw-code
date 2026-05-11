@echo off
REM Battle Game Startup Script for Windows

echo.
echo 🎮 Starting Battle Game...
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is required but not installed.
    pause
    exit /b 1
)

REM Install dependencies
echo 📦 Installing Python dependencies...
pip install -r requirements.txt

REM Start server
echo.
echo 🚀 Starting Flask server on http://localhost:5000
echo.
start python server.py

REM Wait for server to start
timeout /t 3 /nobreak

REM Check npm
npm --version >nul 2>&1
if errorlevel 1 (
    echo ❌ npm is required but not installed.
    pause
    exit /b 1
)

REM Start frontend
echo.
echo 🎨 Starting React frontend on http://localhost:3000
echo.
cd battlegame-frontend
npm install
npm run dev

pause
