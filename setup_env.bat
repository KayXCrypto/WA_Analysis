@echo off
setlocal
cd /d "%~dp0"

echo [1/3] Checking Python 3.10...
py -3.10 --version
if errorlevel 1 (
    echo Python 3.10 was not found. Install Python 3.10 64-bit first.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo [2/3] Creating virtual environment...
    py -3.10 -m venv .venv
    if errorlevel 1 goto :error
) else (
    echo [2/3] Virtual environment already exists.
)

echo [3/3] Installing dependencies...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :error
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo.
echo Environment setup completed.
echo Run the application with run.bat or:
echo .venv\Scripts\python.exe WAanalysis.py
pause
exit /b 0

:error
echo Environment setup failed.
pause
exit /b 1
