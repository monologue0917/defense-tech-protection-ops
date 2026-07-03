@echo off
setlocal
cd /d "%~dp0.."
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0bootstrap_windows.ps1" %*
if errorlevel 1 (
  echo.
  echo Bootstrap failed. Check the messages above.
  exit /b 1
)
echo.
echo Bootstrap finished.
endlocal
