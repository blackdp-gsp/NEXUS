@echo off
setlocal
cd /d "%~dp0"
title PROJECT NEXUS
if not exist ".venv\Scripts\python.exe" (
  echo Setup has not been completed. Please run INSTALL_WINDOWS.bat first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" main.py --prompt-mysql
if errorlevel 1 (
  echo.
  echo PROJECT NEXUS could not start. Please send the complete error shown above.
  pause
  exit /b 1
)
exit /b 0
