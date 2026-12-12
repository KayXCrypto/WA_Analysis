"""Network input discovery and local staging for WA Analysis."""
from datetime import datetime
from pathlib import Path
import shutil


NETWORK_ROOT = Path(r"\\10.69.22.18\Site\Special\HR\WA")


def app_dir():
    import sys
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def input_source(kind, today=None):
    kind = kind.strip().upper()
    today = today or datetime.now()
    if kind == "DL":
        return (
            NETWORK_ROOT / "Danh sách nhận việc" / "Danh sách nhận việc DL"
            / f"Thang {today:%Y%m}" / f"Danh sách nhận việc {today:%Y%m%d}.xlsx"
        )
    if kind == "IDL":
        return (
            NETWORK_ROOT / "Danh sách nhận việc" / "Danh sách nhận việc IDL"
            / f"Tháng {today:%m}" / f"IDL NHÂN VIÊN MỚI  {today:%Y%m%d}.xlsx"
        )
    raise ValueError("kind must be DL or IDL")


def local_input_name(kind, today=None):
    today = today or datetime.now()
    return (f"Danh sách nhận việc {today:%Y%m%d}.xlsx" if kind.upper() == "DL"
            else f"IDL NHÂN VIÊN MỚI  {today:%Y%m%d}.xlsx")


def stage_input_file(kind, log=print, today=None):
    """Check the shared source and copy it to the local application folder."""
    source = input_source(kind, today)
    destination = app_dir() / local_input_name(kind, today)
    log(f"[{kind}] Checking shared file: {source}")
    if not source.is_file():
        raise FileNotFoundError(f"Input file not found on shared drive: {source}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_file() and destination.stat().st_mtime >= source.stat().st_mtime:
        log(f"[{kind}] Existing local input is up to date: {destination}")
        return destination
    log(f"[{kind}] Copying input file to local workspace...")
    shutil.copy2(source, destination)
    log(f"[{kind}] Local copy ready: {destination}")
    return destination
