@echo off
setlocal
cd /d "%~dp0"

echo ==========================================
echo   WA ANALYSIS - BUILD WINDOWS APPLICATION
echo ==========================================

where py >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python launcher not found.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo [INFO] Creating virtual environment...
    py -3 -m venv .venv
    if errorlevel 1 goto :error
)

call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
if errorlevel 1 goto :error
python -m pip install -r requirements.txt
if errorlevel 1 goto :error

if not exist "delete.py" (
    echo [ERROR] Missing delete.py. The original workflow imports this module.
    echo Add the verified project delete.py before building.
    pause
    exit /b 1
)

if not exist "bot.py" (
    echo [ERROR] Missing bot.py
    pause
    exit /b 1
)

python -m PyInstaller --noconfirm --clean --onedir --windowed ^
  --name WAAnalysis ^
  --collect-all pandas ^
  --collect-all openpyxl ^
  --collect-all xlwings ^
  --hidden-import=analysisWA ^
  --hidden-import=analysisWAIDL ^
  --hidden-import=bot ^
  --hidden-import=botIDL ^
  --hidden-import=Copy ^
  --hidden-import=CopyIDL ^
  --hidden-import=delete ^
  --hidden-import=win32com.client ^
  --hidden-import=pythoncom ^
  --hidden-import=pywintypes ^
  WAanalysis.py

if errorlevel 1 goto :error

echo.
echo [SUCCESS] Build output: dist\WAAnalysis\WAAnalysis.exe
echo Keep the entire dist\WAAnalysis folder together.
echo Copy the required Excel templates and verified delete.py workflow dependency beside the EXE.
pause
exit /b 0

:error
echo.
echo [ERROR] Build failed. Review the messages above.
pause
exit /b 1
