@echo off
echo ============================================
echo Starting Text Summarization API Server
echo ============================================

REM Activate virtual environment if exists
if exist "venv_gpu\Scripts\activate.bat" (
    call venv_gpu\Scripts\activate.bat
)

REM Set environment variables
set PYTHONPATH=%~dp0

REM Start server
echo.
echo Starting FastAPI server on http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.

python -m uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload

pause
