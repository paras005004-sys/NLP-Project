@echo off
echo =============================================
echo  Starting SummarizeAI (Backend + Frontend)
echo =============================================
echo.

:: Start Express API in a new window
echo Starting Express.js Backend...
start "SummarizeAI Backend" cmd /k "cd /d %~dp0 && call run_express_api.bat"

:: Wait a bit for backend to initialize
echo Waiting for backend to initialize...
timeout /t 5 /nobreak > nul

:: Start Frontend in a new window
echo Starting Next.js Frontend...
start "SummarizeAI Frontend" cmd /k "cd /d %~dp0 && call run_frontend.bat"

echo.
echo =============================================
echo  Both servers are starting...
echo =============================================
echo.
echo  Backend:  http://localhost:3000
echo  Frontend: http://localhost:3001
echo.
echo  Open http://localhost:3001 in your browser
echo =============================================
echo.
pause
