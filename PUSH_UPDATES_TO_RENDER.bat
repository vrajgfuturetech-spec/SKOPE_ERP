@echo off
echo ========================================
echo  Push Updates to GitHub and Render
echo ========================================
echo.
echo This will:
echo 1. Commit the updated configuration files
echo 2. Push to GitHub
echo 3. Trigger automatic redeployment on Render
echo.
pause

echo.
echo [1/3] Adding files to git...
git add render.yaml backend/app/main.py

echo.
echo [2/3] Committing changes...
git commit -m "Connect frontend and backend services with correct URLs"

echo.
echo [3/3] Pushing to GitHub...
git push origin main

echo.
echo ========================================
echo  Done!
echo ========================================
echo.
echo Next steps:
echo 1. Go to Render Dashboard: https://dashboard.render.com
echo 2. Wait for automatic redeployment (2-3 minutes)
echo 3. Update VITE_API_URL in frontend environment variables
echo 4. Test your application!
echo.
echo Frontend: https://skope-erp-frontend-e8qd.onrender.com
echo Backend:  https://skope-erp-backend-h1r5.onrender.com
echo.
pause
