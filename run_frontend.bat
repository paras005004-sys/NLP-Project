@echo off
echo ========================================
echo  Starting SummarizeAI Frontend (Next.js)
echo ========================================
echo.

cd /d "%~dp0frontend"

:: Check if node_modules exists
if not exist "node_modules\" (
    echo Installing dependencies...
    call npm install
    echo.
)

echo Starting Next.js development server on port 3001...
echo.
echo Frontend URL: http://localhost:3001
echo Backend URL:  http://localhost:3000 (make sure it's running)
echo.

set PORT=3001
call npm run dev
