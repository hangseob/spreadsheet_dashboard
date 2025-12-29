@echo off
echo ================================================
echo KRW IRS Dashboard - Setup Verification
echo ================================================
echo.

echo [1/5] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.12+ from https://www.python.org/
    pause
    exit /b 1
)
python --version
echo [OK] Python is installed
echo.

echo [2/5] Checking virtual environment...
if exist "venv\Scripts\python.exe" (
    echo [OK] Virtual environment exists
) else (
    echo [WARNING] Virtual environment not found
    echo Please run setup.bat first
)
echo.

echo [3/5] Checking database...
if exist "backend\financial_data.db" (
    echo [OK] Database file exists
) else (
    echo [WARNING] Database not found
    echo Please run setup.bat first
)
echo.

echo [4/5] Checking Node.js installation...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Node.js is not installed
    echo Please install Node.js 18+ from https://nodejs.org/
) else (
    node --version
    echo [OK] Node.js is installed
)
echo.

echo [5/5] Checking frontend dependencies...
if exist "frontend\node_modules" (
    echo [OK] Frontend dependencies installed
) else (
    echo [WARNING] Frontend dependencies not installed
    echo They will be installed when you run start_frontend.bat
)
echo.

echo ================================================
echo Setup Verification Complete
echo ================================================
echo.
echo Next steps:
echo 1. If any warnings above, run setup.bat
echo 2. Run run_all.bat to start the application
echo 3. Open http://localhost:3000 in your browser
echo.
pause

