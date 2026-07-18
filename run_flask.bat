@echo off
REM Stock Management System - Flask Application Launcher
REM This script runs the Flask application on http://localhost:5000

echo.
echo =====================================
echo  Stock Management System
echo  Flask Application Launcher
echo =====================================
echo.

echo Installing required packages...
pip install Flask openpyxl --quiet

echo.
echo Starting Flask application...
echo.
echo ✓ Server is running at http://localhost:5000
echo ✓ Press CTRL+C to stop the server
echo.

python flask_app.py

pause
