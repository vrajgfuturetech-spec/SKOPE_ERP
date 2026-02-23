@echo off
echo ========================================
echo SKOPE ERP - Installation Verification
echo ========================================
echo.

echo [1/6] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
python --version
echo [OK] Python is installed
echo.

echo [2/6] Checking Node.js installation...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Node.js is not installed or not in PATH
    echo Please install Node.js 16+ from https://nodejs.org/
    pause
    exit /b 1
)
node --version
npm --version
echo [OK] Node.js and npm are installed
echo.

echo [3/6] Checking backend dependencies...
if not exist "backend\venv" (
    echo [WARNING] Virtual environment not found
    echo Run SETUP_AND_RUN.bat to create it
) else (
    echo [OK] Virtual environment exists
)
echo.

echo [4/6] Checking frontend dependencies...
if not exist "frontend\node_modules" (
    echo [WARNING] Node modules not found
    echo Run SETUP_AND_RUN.bat to install them
) else (
    echo [OK] Node modules exist
)
echo.

echo [5/6] Checking database...
if not exist "backend\skope_erp.db" (
    echo [WARNING] Database not found
    echo Run SETUP_AND_RUN.bat to create it
) else (
    echo [OK] Database exists
)
echo.

echo [6/6] Checking configuration files...
if not exist "backend\.env" (
    echo [WARNING] Backend .env not found
    echo Creating default .env file...
    copy "backend\.env.example" "backend\.env" >nul 2>&1
    echo [OK] Created backend .env
) else (
    echo [OK] Backend .env exists
)

if not exist "frontend\.env" (
    echo [WARNING] Frontend .env not found
    echo Creating default .env file...
    echo VITE_API_URL= > "frontend\.env"
    echo [OK] Created frontend .env
) else (
    echo [OK] Frontend .env exists
)
echo.

echo ========================================
echo Verification Complete!
echo ========================================
echo.
echo Next Steps:
echo 1. Run SETUP_AND_RUN.bat to setup and start servers
echo 2. Or manually start:
echo    - Backend: START_BACKEND.bat
echo    - Frontend: START_FRONTEND.bat
echo.
pause
