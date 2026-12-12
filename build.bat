@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo   WVN WA Analysis - Build Windows EXE
echo ==========================================

if not exist ".venv\\Scripts\\python.exe" (
    echo [1/4] Creating isolated Python environment...
    py -3.10 -m venv .venv
    if errorlevel 1 goto :error
) else (
    echo [1/4] Using existing .venv...
)

echo [2/4] Upgrading pip...
".venv\\Scripts\\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :error

echo [3/4] Installing project dependencies...
".venv\\Scripts\\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo [4/4] Building executable...
".venv\\Scripts\\python.exe" -m PyInstaller --noconfirm --clean --onefile --windowed ^
  --name WA_Analysis ^
  --hidden-import=pythoncom ^
  --hidden-import=pywintypes ^
  --hidden-import=win32timezone ^
  --collect-submodules=xlwings ^
  WAanalysis.py
if errorlevel 1 goto :error

echo.
echo BUILD SUCCESS!
echo EXE: %CD%\\dist\\WA_Analysis.exe
echo Copy required Excel templates/reference workbooks beside the EXE.
pause
exit /b 0

:error
echo.
echo BUILD FAILED. Check the error messages above.
pause
exit /b 1
