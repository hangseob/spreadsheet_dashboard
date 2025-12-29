@echo off
echo ================================================
echo KRW IRS Dashboard - Starting All Services
echo ================================================
echo.

echo Starting Backend Server in new window...
start "Flask Backend" cmd /k start_backend.bat

timeout /t 3 /nobreak > nul

echo Starting Frontend in new window...
start "React Frontend" cmd /k start_frontend.bat

echo.
echo ================================================
echo Both services are starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo ================================================
echo.
echo Press any key to close this window
pause > nul

