"""Run the DL (Direct Labor) analysis pipeline."""
from bot import main as bot_main
from Copy import copy
from delete import delete


def run_logic(log=print):
    log("[DL] Starting analysis...")
    result = bot_main()
    if result != "Fill Success":
        raise RuntimeError(f"DL analysis did not complete successfully: {result}")
    log("[DL] Analysis completed. Exporting Excel files...")
    copy_result = copy()
    if copy_result != "Copy Done":
        raise RuntimeError(f"DL export did not complete successfully: {copy_result}")
    removed = delete("DL")
    log(f"[DL] Completed. Temporary files removed: {removed}")
    return "Done"
