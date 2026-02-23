@echo off
setlocal enabledelayedexpansion

echo ========================================
echo SKOPE ERP - Complete Setup and Run
echo ========================================
echo.
echo This will:
echo 1. Setup Python virtual environment
echo 2. Install backend dependencies
echo 3. Install frontend dependencies
echo 4. Create and seed database
echo 5. Start both servers
echo.
pause

REM ===== BACKEND SETUP =====
echo.
echo [1/5] Setting up Backend...
echo ========================================
cd /d "%~dp0backend"

echo Checking for virtual environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
) else (
    echo [OK] Virtual environment already exists
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment activated

echo.
echo Installing backend dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install backend dependencies
    pause
    exit /b 1
)
echo [OK] Backend dependencies installed

REM ===== DATABASE SETUP =====
echo.
echo [2/5] Setting up Database...
echo ========================================
echo Creating database with sample data...
python setup_and_seed.py --reset
if %errorlevel% neq 0 (
    echo [ERROR] Failed to setup database
    pause
    exit /b 1
)
echo [OK] Database created and seeded

REM ===== FRONTEND SETUP =====
echo.
echo [3/5] Setting up Frontend...
echo ========================================
cd /d "%~dp0frontend"

echo Installing frontend dependencies...
call npm install
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install frontend dependencies
    pause
    exit /b 1
)
echo [OK] Frontend dependencies installed

REM ===== ENVIRONMENT FILES =====
echo.
echo [4/5] Checking Environment Files...
echo ========================================

cd /d "%~dp0"

if not exist "backend\.env" (
    echo Creating backend .env file...
    (
        echo DATABASE_URL=sqlite:///./skope_erp.db
        echo SECRET_KEY=your-secret-key-change-in-production-skope-erp-2026
        echo ALGORITHM=HS256
        echo ACCESS_TOKEN_EXPIRE_MINUTES=1440
    ) > "backend\.env"
    echo [OK] Backend .env created
) else (
    echo [OK] Backend .env exists
)

if not exist "frontend\.env" (
    echo Creating frontend .env file...
    echo VITE_API_URL= > "frontend\.env"
    echo [OK] Frontend .env created
) else (
    echo [OK] Frontend .env exists
)

REM ===== START SERVERS =====
echo.
echo [5/5] Starting Servers...
echo ========================================
echo.
echo Starting Backend Server...
echo Backend will run on: http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.

cd /d "%~dp0backend"
start "SKOPE ERP - Backend" cmd /k "venv\Scripts\activate.bat && python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

echo Waiting for backend to start...
timeout /t 5 /nobreak >nul

echo.
echo Starting Frontend Server...
echo Frontend will run on: http://localhost:3000
echo.

cd /d "%~dp0frontend"
start "SKOPE ERP - Frontend" cmd /k "npm run dev"

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Both servers are starting in separate windows.
echo.
echo Access URLs:
echo - Frontend: http://localhost:3000
echo - Backend API: http://localhost:8000
echo - API Docs: http://localhost:8000/docs
echo.
echo Default Login Credentials:
echo - Username: admin@store.com
echo - Password: admin123
echo.
echo Press any key to open the application in your browser...
pause >nul

start http://localhost:3000

echo.
echo Application opened in browser!
echo Keep the server windows open.
echo Close them to stop the servers.
echo.
pause
