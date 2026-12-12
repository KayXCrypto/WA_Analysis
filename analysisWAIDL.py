"""IDL processing pipeline: stage from network, process locally, then export."""
from network_files import stage_input_file
from botIDL import main as bot_main
from CopyIDL import copy
from delete import delete


def run_logic(log=print):
    log("[IDL] Step 1/4 - Check and copy input from shared drive")
    stage_input_file("IDL", log=log)
    log("[IDL] Step 2/4 - Process local Excel workbooks")
    result = bot_main()
    if result != "Fill Success":
        raise RuntimeError(f"IDL analysis failed: {result}")
    log("[IDL] Step 3/4 - Create output workbooks and copy results to shared drive")
    copy_result = copy()
    if copy_result != "Copy Done":
        raise RuntimeError(f"IDL export failed: {copy_result}")
    log("[IDL] Step 4/4 - Clean temporary generated workbooks")
    removed = delete("IDL")
    log(f"[IDL] Completed successfully. Temporary files removed: {removed}")
    return "Done"
