# WA Analysis

Windows desktop utility for the existing DL and IDL new-hire Excel workflows.

## Current repository audit

The repository currently contains the UI entry point, DL/IDL workflow modules, Excel transformation scripts and copy scripts. The redesign of `WAanalysis.py` keeps the existing workflow entry points and runs each workflow in a child process so the Tkinter UI can continue updating its log.

### Required files that are not currently tracked

The current workflow modules import `delete.py`, but that file is not present in this repository snapshot. The Excel input templates and destination workbooks are also external operational files and are not included. Do not substitute a guessed delete implementation: restore the approved `delete.py` from the existing production project before running either workflow.

The checked-in `bot.py` also needs a syntax/source integrity review before production use. Its retrieved content begins with a truncated code fragment rather than a valid module header. The DL workflow cannot be considered runnable until the original complete file is restored and passes compilation.

## UI features

- Modern dark desktop layout with DL and IDL workflow cards.
- Input-file check against the existing HR network folder structure.
- Run action disabled until the selected input file is found.
- Background process execution to keep the UI responsive.
- Timestamped execution log and status/progress indicator.
- Child-process isolation for the legacy workflow imports.

## Run from source

Use Windows with Python 3.10 or newer and Microsoft Excel installed. The legacy copy scripts use xlwings / COM automation and therefore require Windows and a working Excel installation.

1. Restore the complete, approved `bot.py` and missing `delete.py`.
2. Place the required Excel template workbooks in the locations expected by the original scripts.
3. Ensure the account can access `\\10.69.22.18\Site\Special\HR\WA`.
4. Run:

```bat
py -3 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python WAanalysis.py
```

## Build EXE

Run `build.bat` on Windows. It creates an onedir distribution:

```
dist/
  WAAnalysis/
    WAAnalysis.exe
    _internal/
    ...
```

Distribute the entire `dist\WAAnalysis` folder, not the EXE alone. Keep the approved workflow modules and required Excel templates in the expected application data locations. Build is intentionally blocked when the missing `delete.py` dependency has not been restored.

## Important operational notes

- Test with copies of the HR input and template workbooks before production.
- Keep backups of the Excel templates.
- The application must run under a Windows account with access to the HR network share.
- The UI redesign does not change HR mapping rules, workbook column mappings or destination share paths.
- Validate the DL and IDL outputs with HR/PeopleSoft owners before replacing the current operational executable.
