"""Safely remove only generated temporary Excel files for a completed run."""
from pathlib import Path
import sys


def get_app_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def delete(file_type: str = "DL") -> int:
    """Delete generated *_copy.xlsx files from Logs (DL) or Logs/IDL (IDL)."""
    kind = file_type.strip().upper()
    if kind not in {"DL", "IDL"}:
        raise ValueError("file_type must be 'DL' or 'IDL'")

    folder = get_app_dir() / "Logs"
    if kind == "IDL":
        folder = folder / "IDL"
    if not folder.exists():
        print(f"[{kind}] Temporary folder does not exist: {folder}")
        return 0
    if not folder.is_dir():
        raise NotADirectoryError(str(folder))

    removed = 0
    for file_path in folder.glob("*_copy.xlsx"):
        if file_path.is_file():
            try:
                file_path.unlink()
                removed += 1
                print(f"[{kind}] Deleted: {file_path.name}")
            except OSError as exc:
                raise OSError(f"Could not delete {file_path}: {exc}") from exc
    print(f"[{kind}] Temporary Excel files removed: {removed}")
    return removed


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Clean WA Analysis temporary Excel files.")
    parser.add_argument("type", choices=("DL", "IDL"))
    delete(parser.parse_args().type)
