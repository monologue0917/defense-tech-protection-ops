@echo off
setlocal
cd /d "%~dp0.."

if exist ".venv\Scripts\python.exe" (
  set "PYTHON=.venv\Scripts\python.exe"
) else (
  set "PYTHON=python"
)

"%PYTHON%" scripts\check_all.py
if errorlevel 1 (
  echo.
  echo Checks failed.
  exit /b 1
)

echo.
echo All critical checks passed.
endlocal
