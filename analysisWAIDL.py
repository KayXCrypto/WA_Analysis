"""Run the IDL (Indirect Labor) analysis pipeline."""
from botIDL import main as bot_main
from CopyIDL import copy
from delete import delete


def run_logic(log=print):
    log("[IDL] Starting analysis...")
    result = bot_main()
    if result != "Fill Success":
        raise RuntimeError(f"IDL analysis did not complete successfully: {result}")
    log("[IDL] Analysis completed. Exporting Excel files...")
    copy_result = copy()
    if copy_result != "Copy Done":
        raise RuntimeError(f"IDL export did not complete successfully: {copy_result}")
    removed = delete("IDL")
    log(f"[IDL] Completed. Temporary files removed: {removed}")
    return "Done"
