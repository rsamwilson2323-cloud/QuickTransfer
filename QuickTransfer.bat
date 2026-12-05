@echo off
title QUICK TRANSFER
cd /d "%~dp0"
echo.
echo ==============================================
echo              QUICK TRANSFER
echo ==============================================
echo.
where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3 and enable Add Python to PATH.
  echo Then run START.bat again.
  pause
  exit /b 1
)
python server.py
echo.
echo Quick Transfer has stopped.
pause
