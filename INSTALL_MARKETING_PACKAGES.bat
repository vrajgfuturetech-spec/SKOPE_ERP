@echo off
echo ========================================
echo   Installing Marketing Module Packages
echo ========================================
echo.
echo This will install:
echo   - google-ads (Google Ads API)
echo   - facebook-business (Meta Ads SDK)
echo   - requests (HTTP client)
echo.
pause

cd backend

echo.
echo Installing Google Ads API...
pip install google-ads

echo.
echo Installing Facebook Business SDK...
pip install facebook-business

echo.
echo Installing requests...
pip install requests

echo.
echo Verifying installations...
pip list | findstr "google-ads facebook-business requests"

echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Copy backend/.env.example to backend/.env
echo 2. Add your API credentials to .env
echo 3. Run: python -m uvicorn app.main:app --reload
echo.
pause
