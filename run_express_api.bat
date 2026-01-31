@echo off
echo ================================================
echo Starting Express.js Text Summarization API
echo ================================================
echo.

cd /d "%~dp0express-api"

:: Check if node_modules exists
if not exist "node_modules\" (
    echo Installing dependencies...
    npm install
    echo.
)

:: Start the server
echo Starting server on port 3000...
echo.
npm start

pause
