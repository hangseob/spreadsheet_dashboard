@echo off
echo ====================================
echo Starting Backend in Debug Mode
echo ====================================
echo.

cd backend

echo [Step 1] Activating virtual environment...
call ..\venv\Scripts\activate.bat

echo.
echo [Step 2] Starting Flask in debug mode...
echo.
echo ============================================
echo   Press Ctrl+C to stop the server
echo   Detailed logs will be shown below
echo ============================================
echo.

set FLASK_APP=app.py
set FLASK_ENV=development
set FLASK_DEBUG=1

python app.py

pause

