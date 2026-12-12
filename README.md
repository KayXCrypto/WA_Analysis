# WVN WA Analysis

Windows desktop application for processing new-hire Excel workbooks for Direct Labor (DL) and Indirect Labor (IDL).

## Highlights

- Modern dashboard-style Tkinter interface with colored DL and IDL action cards.
- Separate log colors: DL (teal), IDL (purple), system messages (amber), errors (red).
- GUI appears before the application checks/copies files from the WVN shared drive.
- DL and IDL input files are staged locally before Excel processing.
- Background workers keep the interface responsive.
- **Stop & Close** requests a safe stop and closes after the active operation reaches a safe point.

## Requirements

Use a Windows 10/11 64-bit PC with:

1. **Python 3.10 64-bit** (recommended for a consistent build environment).
2. Microsoft Excel desktop installed. The project uses `xlwings` to automate Excel.
3. Network/VPN access and permission to read/write the configured WVN HR shared folders.
4. The existing DL/IDL Excel templates and the IDL reference workbook used by the scripts.

The target PC needs Excel and the required workbook files even when running the packaged EXE.

## 1. Create an isolated Python environment

Open PowerShell in the project folder:

```powershell
py -3.10 --version
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation for this session, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Alternatively, double-click `setup_env.bat`; it creates `.venv` and installs the dependencies without requiring manual activation.

To verify the environment:

```powershell
python --version
python -m pip list
```

## 2. Run from Python

With `.venv` activated:

```powershell
python WAanalysis.py
```

Or double-click `run.bat`. The GUI opens first, then checks/copies today's DL and IDL input files from the shared drive. Click **Run DL** or **Run IDL** when the corresponding input is ready.

## 3. Build the Windows EXE

On the Windows build PC, double-click:

```text
build.bat
```

The script reuses the isolated `.venv`, installs the dependencies, and runs PyInstaller. The output is:

```text
dist\WA_Analysis.exe
```

The build uses `--onefile --windowed`, so the application starts without a console window. Build on Windows; a Windows EXE cannot be built reliably from macOS/Linux.

### Files to place beside the EXE

The application resolves its working directory beside the EXE. Copy the required workbook templates and IDL reference workbook into the same folder as `WA_Analysis.exe`. Do not rename those workbooks unless the corresponding filenames/paths in the Python scripts are updated.

The daily DL/IDL input workbooks are copied from the shared drive into this folder automatically. Ensure the EXE folder is writable. For a managed deployment, use a writable application folder (not a protected Program Files directory).

### Deploy to another PC

Copy the EXE and all required template/reference workbooks into one folder on the target Windows PC. The target PC must have Microsoft Excel desktop installed and have access to the WVN HR shared drive. Python is not required on the target PC when using the packaged EXE.

## Network input locations

- DL: `\\10.69.22.18\Site\Special\HR\WA\Danh sách nhận việc\Danh sách nhận việc DL\Thang YYYYMM\Danh sách nhận việc YYYYMMDD.xlsx`
- IDL: `\\10.69.22.18\Site\Special\HR\WA\Danh sách nhận việc\Danh sách nhận việc IDL\Tháng MM\IDL NHÂN VIÊN MỚI  YYYYMMDD.xlsx`

## Stop behavior

Python cannot safely force-terminate a thread while it is controlling Excel. If **Stop & Close** is clicked during an Excel operation, the application requests cancellation, waits for the current Excel call to return, skips the next pipeline stage when possible, and then closes. It does not forcibly kill Excel.

## Troubleshooting

- **Python launcher cannot find 3.10:** install Python 3.10 64-bit and enable the Python Launcher (`py`).
- **Excel automation error:** confirm Microsoft Excel desktop is installed and can be opened by the same Windows account.
- **Shared file not found / access denied:** check VPN/network connectivity and permissions to the WVN share.
- **EXE exits or fails to start:** rebuild using `build.bat`; for diagnosis, run `python WAanalysis.py` from the activated virtual environment to see the error.
- **Missing workbook/template:** place the required source templates and IDL reference workbook beside the EXE.

## Cleanup

Temporary generated `*_copy.xlsx` files are cleaned by the existing cleanup process after successful export. Date-stamped output folders are retained.
