"""IDL workflow orchestration.

Importing this module is side-effect free. The workflow is started explicitly by
WAanalysis.py in its isolated worker process.
"""

def run_logic():
    from botIDL import main as bot_main
    result = bot_main()
    if result != "Fill Success":
        print("IDL: input transformation did not complete; copy/delete steps skipped.")
        return result

    from CopyIDL import copy
    from delete import delete

    copy()
    delete()
    print("IDL workflow completed.")
    return "Done"


if __name__ == "__main__":
    run_logic()
