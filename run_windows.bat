@echo off
chcp 65001 >nul
setlocal

cd /d "%~dp0"
set "PYTHONPATH=%CD%\src;%PYTHONPATH%"

echo.
echo ============================================================
echo  Defense-Tech Protection Ops Center
echo  Local Streamlit Runner
echo ============================================================
echo.

where py >nul 2>nul
if %errorlevel%==0 (
    set "PY=py -3"
) else (
    set "PY=python"
)

if not exist "requirements.txt" (
    echo [ERROR] requirements.txt not found.
    echo Please run this file from the project root directory.
    pause
    exit /b 1
)

if not exist "app.py" (
    echo [WARNING] app.py not found yet.
    echo The run script is ready, but the Streamlit app file must be created before launch.
    echo.
    pause
    exit /b 1
)

if not exist ".venv" (
    echo [1/4] Creating virtual environment...
    %PY% -m venv .venv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to create virtual environment.
        pause
        exit /b 1
    )
)

echo [2/4] Activating virtual environment...
call ".venv\Scripts\activate.bat"

echo [3/4] Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies.
    pause
    exit /b 1
)

pip install -e .
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install local package.
    pause
    exit /b 1
)

echo [4/4] Starting Streamlit app...
echo.
echo Open browser: http://localhost:8501
echo Press Ctrl+C to stop the server.
echo.

streamlit run app.py

pause
