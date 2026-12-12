import tkinter as tk
import subprocess
import threading
import os 
from datetime import datetime
import analysisWA 
import analysisWAIDL

# ================= LOG =================
def write_log(message):
    log_text.insert(tk.END, message + "\n")
    log_text.see(tk.END)


# ================= RUN SCRIPT =================
def run_script(type):
    log_text.delete(1.0, tk.END)
    
    def task():
        try:
            if type == "DL":
                write_log("▶ Start running Analysis WA DL...")
                # Gọi trực tiếp hàm main() bên trong file analysisWA.py
                analysisWA.run_logic() # Bạn nên đặt code trong analysisWA vào 1 hàm
            else:
                write_log("▶ Start running Analysis WA IDL...")
                analysisWAIDL.run_logic()
                
            write_log("\n✅ Run success!")
        except Exception as e:
            write_log(f"\n❌ Error: {str(e)}")

    threading.Thread(target=task, daemon=True).start()
def run_file_dl():
    threading.Thread(target=analysisWA.run_logic, daemon=True).start()


def run_file_idl():
    threading.Thread(target=analysisWAIDL.run_logic, daemon=True).start()


# ================= CHECK FILE =================
def check_file_dl():
    check_file("DL")


def check_file_idl():
    check_file_IDL("IDL")


def check_file(file_type):
    log_text.delete(1.0, tk.END)

    dt_time = datetime.now()
    date = dt_time.strftime("%Y%m%d")
    month = dt_time.strftime("%Y%m")     # chỉnh lại nếu format khác

    file_path = (
        f"\\\\10.69.22.18\\Site\\Special\\HR\\WA\\Danh sách nhận việc\\"
        f"Danh sách nhận việc {file_type}\\Thang {month}\\"
        f"Danh sách nhận việc {date}.xlsx"
    )

    write_log(f"🔍 Checking file {file_type}...\n")
    write_log("📂 Path:")
    write_log(file_path)
    write_log("")

    if os.path.isfile(file_path):
        write_log("✅ FILE TỒN TẠI")
        btn_run_dl.config(state=tk.NORMAL)   # ✅ bật nút
    else:
        write_log("❌ FILE KHÔNG TỒN TẠI")
        btn_run_dl.config(state=tk.DISABLED)

def check_file_IDL(file_type):
    log_text.delete(1.0, tk.END)

    dt_time = datetime.now()
    date = dt_time.strftime("%Y%m%d")
    month = dt_time.strftime("%m")     

    file_path = (
        f"\\\\10.69.22.18\\Site\\Special\\HR\\WA\\Danh sách nhận việc\\Danh sách nhận việc IDL\\"
        f"Tháng {month}\\IDL NHÂN VIÊN MỚI  {date}.xlsx"
    )

    write_log(f"🔍 Checking file {file_type}...\n")
    write_log("📂 Path:")
    write_log(file_path)
    write_log("")

    if os.path.isfile(file_path):
        write_log("✅ FILE TỒN TẠI")
        btn_run_idl.config(state=tk.NORMAL)
    else:
        write_log("❌ FILE KHÔNG TỒN TẠI")
        btn_run_idl.config(state=tk.DISABLED)

# ================= CLOSE APP =================
def close_app():
    root.destroy()


# ================= UI =================
root = tk.Tk()
root.title("Application Analysis WA DL / IDL")
root.geometry("720x450")

# -------- RUN Buttons --------
run_frame = tk.Frame(root)
run_frame.pack(pady=5)


btn_run_dl = tk.Button(
    run_frame, text="Run DL", width=15,
    command=run_file_dl, state=tk.DISABLED
)
btn_run_dl.pack(side="left", padx=5)

btn_run_idl = tk.Button(
    run_frame, text="Run IDL", width=15,
    command=run_file_idl, state=tk.DISABLED
)
btn_run_idl.pack(side="left", padx=5)


# -------- CHECK Buttons --------
check_frame = tk.Frame(root)
check_frame.pack(pady=5)

btn_check_dl = tk.Button(check_frame, text="Check file DL", width=15, command=check_file_dl)
btn_check_dl.pack(side="left", padx=5)

btn_check_idl = tk.Button(check_frame, text="Check file IDL", width=15, command=check_file_idl)
btn_check_idl.pack(side="left", padx=5)

# -------- LOG AREA --------
log_text = tk.Text(root, height=16, wrap="word")
log_text.pack(padx=10, pady=10, fill="both", expand=True)

# -------- CLOSE --------
btn_close = tk.Button(root, text="Close Application", width=20, command=close_app)
btn_close.pack(pady=10)

root.mainloop()