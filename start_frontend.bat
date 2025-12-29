@echo off
echo ================================================
echo Starting React Frontend
echo ================================================
echo.
echo Installing frontend dependencies (first time only)...
cd frontend

if not exist "node_modules" (
    echo Installing npm packages...
    call npm install
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install npm packages
        pause
        exit /b 1
    )
)

echo.
echo Starting development server...
call npm start

pause

