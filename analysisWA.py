"""DL workflow orchestration.

Importing this module is side-effect free. The workflow is started explicitly by
WAanalysis.py in its isolated worker process.
"""

def run_logic():
    from bot import main as bot_main
    result = bot_main()
    if result != "Fill Success":
        print("DL: input transformation did not complete; copy/delete steps skipped.")
        return result

    from Copy import copy
    from delete import delete

    copy()
    delete()
    print("DL workflow completed.")
    return "Done"


if __name__ == "__main__":
    run_logic()
