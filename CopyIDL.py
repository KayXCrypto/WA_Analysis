import xlwings as xw
from botIDL import get_script_path
import os
from datetime import datetime
import shutil

path_program = get_script_path()
today = datetime.now().strftime("%Y-%m-%d")
# Create mappings for source files and destination files
source_files = {
    "0": (f"{path_program}\\Logs\\IDL\\0_PersonData_copy.xlsx", "0_PersonData"),
    "1": (f"{path_program}\\Logs\\IDL\\1_JobDataEMP_copy.xlsx", "1_JobDataEMP"),
    # "2": (f"{path_program}\\Logs\\IDL\\2_JobDataCWR_copy.xlsx", "2_JobDataCWR"),
    "3": (f"{path_program}\\Logs\\IDL\\3_WorkSchedule_copy.xlsx", "3_WorkSchedule"),
    "4": (f"{path_program}\\Logs\\IDL\\4_Badge_copy.xlsx", "4_Badge"),
    "5": (
        f"{path_program}\\Logs\\IDL\\5_CreateTimeReporter_copy.xlsx",
        "5_CreateTimeReporter",
    ),
    "8": (f"{path_program}\\Logs\\IDL\\8_ContractData_copy.xlsx", "8_ContractData"),
    "8_1": (
        f"{path_program}\\Logs\\IDL\\8_EmergencyContact_copy.xlsx",
        "8_EmergencyContact",
    ),
    "9": (f"{path_program}\\Logs\\IDL\\9_Education 01_copy.xlsx", "9_Education"),
    "9_1": (f"{path_program}\\Logs\\IDL\\9_Education 02_copy.xlsx", "9_Education"),
    "11": (
        f"{path_program}\\Logs\\IDL\\11_PersApplicantInfo_copy.xlsx",
        "11_PersApplicantInfo",
    ),
}

destination_files = {
    "0": "ExcelToCI_NewHire_0_PersonData.xlsm",
    "1": "ExcelToCI_NewHire_1_JobDataEMP.xlsm",
    # "2": "ExcelToCI_NewHire_2_JobDataCWR.xlsm",
    "3": "ExcelToCI_NewHire_3_WorkSchedule.xlsm",
    "4": "ExcelToCI_NewHire_4_Badge.xlsm",
    "5": "ExcelToCI_NewHire_5_CreateTimeReporter.xlsm",
    "8": "ExcelToCI_NewHire_8_ContractData.xlsm",
    "8_1": "ExcelToCI_Transaction_8_EmergencyContact.xlsm",
    "9": "ExcelToCI_NewHire_9_Education 01.xlsm",
    "9_1": "ExcelToCI_NewHire_9_Education 02.xlsm",
    "11": "ExcelToCI_NewHire_11_PersApplicantInfo.xlsm",
}

# Mappings of the number of columns for each sheet
column_mappings = {
    "0": 37,
    "1": 28,
    # "2": 27,
    "3": 5,
    "4": 9,
    "5": 8,
    "8": 12,
    "8_1": 18,
    "9": 9,
    "9_1": 9,
    "11": 7,
}


def get_date_folder():

    folder_path = os.path.join(f"{path_program}\\LogsIDL\\", today)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    return folder_path


def copy_all_files(src_folder, dest_folder):
    """Copy the completed export folder to the network share without deleting local files."""
    if not os.path.isdir(src_folder):
        raise FileNotFoundError(f"Export folder not found: {src_folder}")
    os.makedirs(dest_folder, exist_ok=True)
    for item in os.listdir(src_folder):
        source = os.path.join(src_folder, item)
        target = os.path.join(dest_folder, item)
        if os.path.isdir(source):
            shutil.copytree(source, target, dirs_exist_ok=True)
        else:
            shutil.copy2(source, target)
    print(f"Copied export files: {src_folder} -> {dest_folder}")


def copy():
    """Populate the Excel templates, save dated exports, and publish them to the share."""
    folder_sav = os.path.join(path_program, "LogsIDL", today)
    os.makedirs(folder_sav, exist_ok=True)
    app = xw.App(visible=False, add_book=False)
    app.display_alerts = False
    app.screen_updating = False
    try:
        for key, value in source_files.items():
            source_file, source_sheet = value
            source_file = os.path.normpath(source_file)
            template_file = os.path.join(path_program, destination_files[key])
            if not os.path.isfile(source_file):
                raise FileNotFoundError(f"Source workbook not found: {source_file}")
            if not os.path.isfile(template_file):
                raise FileNotFoundError(f"Excel template not found: {template_file}")

            source_wb = None
            destination_wb = None
            try:
                source_wb = app.books.open(source_file, update_links=False, read_only=True)
                source_ws = source_wb.sheets[source_sheet]
                destination_wb = app.books.open(template_file, update_links=False)
                destination_ws = destination_wb.sheets["Data Input"]

                last_row = source_ws.range("A1").expand("down").last_cell.row
                for row in range(2, last_row + 1):
                    for col in range(1, column_mappings[key] + 1):
                        destination_ws.range((row + 3, col + 1)).value = source_ws.range((row, col)).value

                output_file = os.path.join(folder_sav, destination_files[key])
                destination_wb.save(output_file)
                print(f"Copy & Save File {key} Success!")
            finally:
                if source_wb is not None:
                    source_wb.close()
                if destination_wb is not None:
                    destination_wb.close()
    finally:
        app.quit()

    source_folder = folder_sav
    print(f"Source Folder: {source_folder}")
    destination_folder = os.path.join(r"\\10.69.22.18\Site\Special\HR\WA\IDL", today)
    copy_all_files(source_folder, destination_folder)
    return "Copy Done"
