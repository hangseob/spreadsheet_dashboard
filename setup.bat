@echo off
echo ================================================
echo KRW IRS Dashboard - Setup Script
echo ================================================
echo.

echo [1/4] Creating Python virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)
echo ✓ Virtual environment created
echo.

echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat
echo ✓ Virtual environment activated
echo.

echo [3/4] Installing Python dependencies...
pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install Python dependencies
    pause
    exit /b 1
)
echo ✓ Python dependencies installed
echo.

echo [4/4] Initializing database with sample data...
cd backend
python init_db.py
if %errorlevel% neq 0 (
    echo ERROR: Failed to initialize database
    cd ..
    pause
    exit /b 1
)
cd ..
echo ✓ Database initialized
echo.

echo ================================================
echo Setup completed successfully!
echo ================================================
echo.
echo Next steps:
echo 1. Run "start_backend.bat" to start the Flask server
echo 2. Run "start_frontend.bat" to start the React app
echo 3. Open http://localhost:3000 in your browser
echo.
pause

