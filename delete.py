import os
import glob

def delete():
    # Đường dẫn tới folder chứa các file Excel
    folder_path = "D:\\ExcelToCI_VNM\\WA\\Logs\\"

    # Tạo danh sách tất cả các file Excel trong folder
    excel_files = glob.glob(os.path.join(folder_path, "*.xlsx"))

    # Xóa từng file trong danh sách
    for file_path in excel_files:
        print(file_path)
        try:
            os.remove(file_path)
            print(f"Đã xóa file: {file_path}")
        except Exception as e:
            print(f"Không thể xóa file: {file_path}. Lỗi: {e}")

    # Thông báo tổng số file đã được xóa
    print(f"Tổng số file Excel đã xóa: {len(excel_files)}")
