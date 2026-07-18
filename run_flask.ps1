#!/usr/bin/env powershell
# Stock Management System - Flask Application Launcher

Write-Host ""
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  Stock Management System" -ForegroundColor Cyan
Write-Host "  Flask Application Launcher" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Installing required packages..." -ForegroundColor Yellow
pip install Flask openpyxl -q

Write-Host ""
Write-Host "Starting Flask application..." -ForegroundColor Green
Write-Host ""
Write-Host "✓ Server is running at http://localhost:5000" -ForegroundColor Green
Write-Host "✓ Press CTRL+C to stop the server" -ForegroundColor Green
Write-Host ""

python flask_app.py

Read-Host "Press Enter to exit"
