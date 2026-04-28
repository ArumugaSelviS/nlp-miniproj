@echo off
echo.
echo ========================================
echo  Tamil NLP App - Quick Start
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/update dependencies
echo Installing dependencies...
pip install -r requirements.txt --quiet

REM Run the Flask backend
echo.
echo ========================================
echo  Starting Tamil NLP Engine Backend...
echo ========================================
echo.
echo Flask server will start on http://localhost:5000
echo.
echo NEXT STEP:
echo 1. Open your browser
echo 2. Navigate to: grammar.html (double-click the file)
echo.
echo Press Ctrl+C to stop the server
echo.

python backend.py
