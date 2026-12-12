# WA Analysis

Windows desktop tool for processing WA new-hire Excel files for Direct Labor (DL) and Indirect Labor (IDL).

## Requirements

- Windows 10/11
- Python 3.10+
- Microsoft Excel desktop (required by xlwings)
- Access to the WVN HR network share
- Excel template workbooks used by the existing process

## Install

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run

Place the Excel template workbooks in the application folder, then run:

```powershell
python WAanalysis.py
```

1. Select **Check DL file** or **Check IDL file** to verify today's input workbook on the network share.
2. Select **Run DL** or **Run IDL** to execute the corresponding workflow.
3. Follow the execution log. DL and IDL cannot run simultaneously.

## Build EXE

Run `build.bat` on Windows. The executable is created at `dist\WA_Analysis.exe`.

Keep the Excel template `.xlsm` files beside the executable. Excel desktop and access to the configured network share are still required.

## Cleanup behavior

- DL temporary generated files are stored under `Logs`.
- IDL temporary generated files are stored under `Logs\IDL`.
- Cleanup removes only files matching `*_copy.xlsx` in the corresponding folder, and only after analysis and export both report success.
- Date-stamped export folders are retained locally.
- Network destination folders are the existing WVN HR share locations configured in `Copy.py` and `CopyIDL.py`.
