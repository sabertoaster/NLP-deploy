@echo off
echo ========================================
echo NLP Model Deployment - FastAPI
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from python.org
    pause
    exit /b 1
)

echo Python found!
echo.

echo Starting FastAPI server...
echo The API will be available at: http://localhost:8000
echo Interactive docs will be at: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py
