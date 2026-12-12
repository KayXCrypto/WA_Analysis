# WA Analysis

Windows desktop tool for processing WA new-hire Excel files for Direct Labor (DL) and Indirect Labor (IDL).

## Workflow

1. Start `WAanalysis.py` / `WA_Analysis.exe`. The desktop interface opens first; no network file scan or copy is performed while the window is being created.
2. Choose **Run DL** or **Run IDL**.
3. The selected workflow checks the matching dated input workbook on the WVN shared drive and copies it into the local application folder.
4. The analysis reads the local copy and local Excel templates. It does not read the daily input workbook directly from the network during processing.
5. Completed output workbooks are saved locally and copied to the corresponding dated DL/IDL folder on the shared drive.
6. Temporary generated `*_copy.xlsx` files are cleaned only after successful export.

All Python `print()` output and workflow messages are streamed into the **Execution Log** panel in the desktop interface. The window remains responsive while copying and processing.

## Network input locations

- DL: `\\10.69.22.18\Site\Special\HR\WA\Danh sách nhận việc\Danh sách nhận việc DL\Thang YYYYMM\Danh sách nhận việc YYYYMMDD.xlsx`
- IDL: `\\10.69.22.18\Site\Special\HR\WA\Danh sách nhận việc\Danh sách nhận việc IDL\Tháng MM\IDL NHÂN VIÊN MỚI  YYYYMMDD.xlsx`

The local copy is placed beside the application executable/script and is used by the analysis scripts.

## Requirements

- Windows 10/11
- Python 3.10+
- Microsoft Excel desktop (required by xlwings)
- Access to the WVN HR network share
- Existing Excel `.xlsm` templates and the IDL code workbook used by the current process

## Install

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run

```powershell
python WAanalysis.py
```

## Build EXE

Run `build.bat` on Windows. The executable is created at `dist\WA_Analysis.exe`.

Keep the Excel templates and IDL reference workbook beside the executable. Excel desktop and access to the configured network share are required.

## Cleanup behavior

- DL generated temporary files: `Logs`
- IDL generated temporary files: `Logs\IDL`
- Cleanup only removes files matching `*_copy.xlsx` in the corresponding temporary folder.
- Date-stamped export folders are retained locally.
- Network destination folders are the existing WVN HR share locations configured in `Copy.py` and `CopyIDL.py`.
