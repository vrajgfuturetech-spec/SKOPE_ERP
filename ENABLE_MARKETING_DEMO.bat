@echo off
echo ========================================
echo   SKOPE ERP - Marketing Demo Setup
echo ========================================
echo.
echo This will enable FREE demo mode for:
echo   - Google Ads Integration
echo   - Meta (Facebook/Instagram) Ads
echo   - Sample campaigns with realistic data
echo.
echo No real money will be spent!
echo.
pause

echo.
echo Starting backend server...
cd backend
start cmd /k "python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

timeout /t 5

echo.
echo Starting frontend...
cd ../frontend
start cmd /k "npm run dev"

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Next Steps:
echo 1. Wait for both servers to start
echo 2. Open http://localhost:3000
echo 3. Login to your account
echo 4. Go to "Ad Integrations" page
echo 5. Click "Try Demo Mode (Free)" for Meta
echo 6. Click "Try Demo Mode (Free)" for Google
echo 7. Go to "Marketing" page to see campaigns!
echo.
echo ========================================
echo.
pause
