@echo off
setlocal
cd /d "%~dp0"

echo [1/3] Installing dependencies...
py -m pip install --upgrade pip
if errorlevel 1 goto :error
py -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo [2/3] Building executable...
py -m PyInstaller --noconfirm --clean --onefile --windowed --name WA_Analysis WAanalysis.py
if errorlevel 1 goto :error

echo [3/3] Build completed.
echo Executable: dist\WA_Analysis.exe
echo Keep the Excel template .xlsm files beside the executable.
pause
exit /b 0

:error
echo Build failed. Review the error above.
pause
exit /b 1
