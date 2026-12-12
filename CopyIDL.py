import xlwings as xw
import win32com.client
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
    try:
        # Kiểm tra xem thư mục đích có tồn tại không, nếu không thì tạo nó
        if not os.path.exists(dest_folder):
            os.makedirs(dest_folder)
            print(f"Thư mục {dest_folder} đã được tạo thành công.")
        else:
            print(f"Thư mục {dest_folder} đã tồn tại.")

        # Copy tất cả các file từ src_folder sang dest_folder
        for item in os.listdir(src_folder):
            s = os.path.join(src_folder, item)
            d = os.path.join(dest_folder, item)
            if os.path.isdir(s):
                shutil.copytree(s, d, dirs_exist_ok=True)
                os.remove(s)

            else:
                shutil.copy2(s, d)
        print(f"Đã sao chép tất cả các tệp từ {src_folder} đến {dest_folder}.")
    except Exception as e:
        print(f"Đã xảy ra lỗi: {e}")


def copy():

    # Iterate over each mapping to copy data
    for key, value in source_files.items():
        source_file, source_sheet = value
        source_wb = xw.Book(source_file)
        source_ws = source_wb.sheets[source_sheet]

        des_file = destination_files[key]
        des_wb = xw.Book(des_file)
        des_ws = des_wb.sheets["Data Input"]

        num_columns = column_mappings[key]

        # Di chuyển dữ liệu
        for row in range(2, source_ws.range("A1").expand("down").last_cell.row + 1):
            for col in range(1, num_columns + 1):
                des_ws.range((row + 3, col + 1)).value = source_ws.range(
                    (row, col)
                ).value

        # Lưu lại và đóng workbook

        # des_folder = f"D:\\Test\\{today}"
        folder_sav = f"{path_program}\\LogsIDL\\{today}"
        if not os.path.exists(folder_sav):
            os.makedirs(folder_sav)
        des_wb.save(f"{folder_sav}\\{des_file}")
        source_wb.close()
        des_wb.close()

        print(f"Copy & Save File {key} Success!")
    soucre_folder = get_date_folder()
    print(f"Source Folder : {soucre_folder}")
    des_folder = f"\\\\10.69.22.18\\Site\\Special\\HR\\WA\\IDL\\{today}"
    #des_folder = f"C:\\Users\\V21070066\\Downloads\\analysisWA\\WA\\{today}"
    excel = win32com.client.Dispatch("Excel.Application")
    excel.Quit()
    print("Excel closed")
    copy_all_files(soucre_folder, des_folder)
    return "Copy Done"
