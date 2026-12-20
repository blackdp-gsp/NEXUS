@echo off
setlocal
cd /d "%~dp0"
title PROJECT NEXUS - Setup
echo =================================================
echo            PROJECT NEXUS - SETUP
echo =================================================
echo This installs the app in its own .venv folder.
echo Internet is required and PySide6 is a large download.
echo.
py --version >nul 2>&1
if errorlevel 1 (
  echo ERROR: Python launcher not found. Install 64-bit Python from python.org,
  echo select Add Python to PATH, then reopen this installer.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  py -m venv .venv
  if errorlevel 1 goto :error
)
".venv\Scripts\python.exe" -m ensurepip --upgrade
if errorlevel 1 goto :error
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :error
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :error
echo.
echo Setup complete! Double-click START_NEXUS.bat to open the app.
pause
exit /b 0
:error
echo.
echo SETUP FAILED. Please send the complete error shown above.
echo If you copied an old .venv into this folder, delete .venv and retry.
pause
exit /b 1
