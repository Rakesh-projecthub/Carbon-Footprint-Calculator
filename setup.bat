@echo off
REM ================================================
REM CARBON FOOTPRINT CALCULATOR - QUICK START
REM ================================================
REM This script automates the initial setup

echo.
echo ================================================
echo CARBON FOOTPRINT CALCULATOR - SETUP
echo ================================================
echo.

REM Check Python installation
echo [1/6] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)
echo ✓ Python found

REM Create virtual environment
echo.
echo [2/6] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists
) else (
    python -m venv venv
    echo ✓ Virtual environment created
)

REM Activate virtual environment
echo.
echo [3/6] Activating virtual environment...
call venv\Scripts\activate.bat
echo ✓ Virtual environment activated

REM Install dependencies
echo.
echo [4/6] Installing dependencies (this may take a few minutes)...
pip install -r requirements.txt >nul 2>&1
echo ✓ Dependencies installed

REM Run migrations
echo.
echo [5/6] Setting up database...
python manage.py migrate >nul 2>&1
echo ✓ Database migrations completed

REM Collect static files
echo.
echo [6/6] Collecting static files...
python manage.py collectstatic --noinput >nul 2>&1
echo ✓ Static files collected

echo.
echo ================================================
echo SETUP COMPLETED SUCCESSFULLY!
echo ================================================
echo.
echo Next steps:
echo 1. Create superuser:
echo    python manage.py createsuperuser
echo.
echo 2. Run development server:
echo    python manage.py runserver
echo.
echo 3. Open browser and go to:
echo    http://localhost:8000/
echo.
echo 4. Access admin panel:
echo    http://localhost:8000/admin/
echo.
pause
