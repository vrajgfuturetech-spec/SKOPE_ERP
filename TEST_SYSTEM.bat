@echo off
echo ========================================
echo SKOPE ERP - System Test
echo ========================================
echo.

echo Testing Backend Health...
curl -s http://localhost:8000/health >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Backend is not running or not responding
    echo Please start backend with START_BACKEND.bat
    echo.
    pause
    exit /b 1
)
echo [OK] Backend is healthy
echo.

echo Testing Backend API Documentation...
curl -s http://localhost:8000/docs >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Cannot access API docs
) else (
    echo [OK] API docs accessible at http://localhost:8000/docs
)
echo.

echo Testing Frontend...
curl -s http://localhost:3000 >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Frontend is not running or not responding
    echo Please start frontend with START_FRONTEND.bat
    echo.
    pause
    exit /b 1
)
echo [OK] Frontend is running
echo.

echo ========================================
echo System Test Complete!
echo ========================================
echo.
echo All services are running properly!
echo.
echo Access URLs:
echo - Frontend: http://localhost:3000
echo - Backend API: http://localhost:8000
echo - API Docs: http://localhost:8000/docs
echo.
echo Default Login:
echo - Username: admin@store.com
echo - Password: admin123
echo.
pause
