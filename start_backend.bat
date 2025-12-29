@echo off
echo ================================================
echo Starting Flask Backend Server
echo ================================================
echo.

call venv\Scripts\activate.bat
cd backend
python app.py

pause

