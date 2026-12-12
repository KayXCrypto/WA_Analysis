from __future__ import annotations

import os
import sys
import queue
import threading
import subprocess
from datetime import datetime
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox

APP_NAME = "WA ANALYSIS"
APP_VERSION = "2.0.0"
BASE_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent
HR_ROOT = Path(r"\\10.69.22.18\Site\Special\HR\WA\Danh sách nhận việc")
COLORS = {
    "bg": "#0B1220",
    "sidebar": "#111C2E",
    "panel": "#172438",
    "panel2": "#1D2D43",
    "border": "#2A3B52",
    "text": "#E8EEF7",
    "muted": "#91A1B7",
    "accent": "#5B9CFF",
    "green": "#35C98A",
    "red": "#FF6B75",
    "yellow": "#F2B84B",
}

def resource_path(*parts: str) -> Path:
    return BASE_DIR.joinpath(*parts)

def expected_input(mode: str, now: datetime | None = None) -> Path:
    now = now or datetime.now()
    date = now.strftime("%Y%m%d")
    if mode == "DL":
        month = now.strftime("%Y%m")
        return HR_ROOT / "Danh sách nhận việc DL" / f"Thang {month}" / f"Danh sách nhận việc {date}.xlsx"
    month = now.strftime("%m")
    return HR_ROOT / "Danh sách nhận việc IDL" / f"Tháng {month}" / f"IDL NHÂN VIÊN MỚI  {date}.xlsx"

class WAAnalysisApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title(f"{APP_NAME}  |  Workforce Automation")
        self.root.geometry("1120x760")
        self.root.minsize(900, 620)
        self.root.configure(bg=COLORS["bg"])
        self.events: queue.Queue[tuple[str, str]] = queue.Queue()
        self.running = False
        self.process: subprocess.Popen | None = None
        self.mode = tk.StringVar(value="DL")
        self.status_vars = {
            "DL": tk.StringVar(value="Chưa kiểm tra"),
            "IDL": tk.StringVar(value="Chưa kiểm tra"),
        }
        self._configure_styles()
        self._build_layout()
        self.root.after(100, self._poll_events)
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.log("WA Analysis đã sẵn sàng.")
        self.log("Chọn DL hoặc IDL, kiểm tra file đầu vào trước khi chạy.")

    def _configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=COLORS["panel"], foreground=COLORS["text"],
                        fieldbackground=COLORS["panel"], borderwidth=0, rowheight=28)
        style.configure("Treeview.Heading", background=COLORS["panel2"], foreground=COLORS["muted"],
                        relief="flat", font=("Segoe UI", 9, "bold"))
        style.map("Treeview", background=[("selected", "#29466B")])
        style.configure("Horizontal.TProgressbar", troughcolor=COLORS["panel2"],
                        background=COLORS["accent"], bordercolor=COLORS["panel2"],
                        lightcolor=COLORS["accent"], darkcolor=COLORS["accent"])

    def _label(self, parent, text, size=10, color=None, bold=False):
        return tk.Label(parent, text=text, bg=parent.cget("bg"), fg=color or COLORS["text"],
                        font=("Segoe UI", size, "bold" if bold else "normal"))

    def _button(self, parent, text, command, color, width=14):
        return tk.Button(parent, text=text, command=command, width=width, cursor="hand2",
                         bg=color, fg="#FFFFFF", activebackground=color, activeforeground="#FFFFFF",
                         relief="flat", bd=0, padx=12, pady=10, font=("Segoe UI", 10, "bold"))

    def _build_layout(self):
        shell = tk.Frame(self.root, bg=COLORS["bg"])
        shell.pack(fill="both", expand=True)

        sidebar = tk.Frame(shell, bg=COLORS["sidebar"], width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)
        brand = tk.Frame(sidebar, bg=COLORS["sidebar"])
        brand.pack(fill="x", padx=22, pady=(28, 26))
        tk.Label(brand, text="WA", bg=COLORS["accent"], fg="white",
                 font=("Segoe UI", 18, "bold"), width=3, height=1).pack(anchor="w")
        tk.Label(brand, text="ANALYSIS", bg=COLORS["sidebar"], fg=COLORS["text"],
                 font=("Segoe UI", 16, "bold")).pack(anchor="w", pady=(12, 2))
        tk.Label(brand, text="WORKFORCE AUTOMATION", bg=COLORS["sidebar"], fg=COLORS["muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Frame(sidebar, bg=COLORS["border"], height=1).pack(fill="x", padx=18, pady=(0, 18))
        for item, sub in [("01  Dashboard", "Run and monitor DL / IDL"), ("02  Processing", "Excel transformation"),
                          ("03  Activity log", "Execution messages")]:
            block = tk.Frame(sidebar, bg=COLORS["sidebar"])
            block.pack(fill="x", padx=20, pady=9)
            tk.Label(block, text=item, bg=COLORS["sidebar"], fg=COLORS["text"],
                     font=("Segoe UI", 10, "bold")).pack(anchor="w")
            tk.Label(block, text=sub, bg=COLORS["sidebar"], fg=COLORS["muted"],
                     font=("Segoe UI", 8)).pack(anchor="w", pady=(3, 0))
        tk.Frame(sidebar, bg=COLORS["border"], height=1).pack(fill="x", padx=18, pady=(22, 12))
        tk.Label(sidebar, text="ENVIRONMENT", bg=COLORS["sidebar"], fg=COLORS["muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=22)
        tk.Label(sidebar, text="Windows  •  Excel  •  HR Network", bg=COLORS["sidebar"],
                 fg=COLORS["muted"], font=("Segoe UI", 8), wraplength=175, justify="left").pack(anchor="w", padx=22, pady=8)
        tk.Label(sidebar, text=f"Version {APP_VERSION}", bg=COLORS["sidebar"], fg=COLORS["muted"],
                 font=("Segoe UI", 8)).pack(side="bottom", anchor="w", padx=22, pady=20)

        main = tk.Frame(shell, bg=COLORS["bg"])
        main.pack(side="left", fill="both", expand=True, padx=28, pady=24)
        header = tk.Frame(main, bg=COLORS["bg"])
        header.pack(fill="x", pady=(0, 22))
        left = tk.Frame(header, bg=COLORS["bg"])
        left.pack(side="left", fill="x", expand=True)
        self._label(left, "WA Analysis Center", 22, bold=True).pack(anchor="w")
        self._label(left, "Automate new-hire Excel preparation and delivery", 10, COLORS["muted"]).pack(anchor="w", pady=(4, 0))
        self.clock = self._label(header, "", 10, COLORS["muted"])
        self.clock.pack(side="right", anchor="n")
        self._update_clock()

        cards = tk.Frame(main, bg=COLORS["bg"])
        cards.pack(fill="x", pady=(0, 18))
        self._metric_card(cards, "DL WORKFLOW", "Domestic Labor", "DL", 0)
        self._metric_card(cards, "IDL WORKFLOW", "International / IDL", "IDL", 1)

        control = tk.Frame(main, bg=COLORS["panel"], highlightbackground=COLORS["border"], highlightthickness=1)
        control.pack(fill="x", pady=(0, 16))
        top = tk.Frame(control, bg=COLORS["panel"])
        top.pack(fill="x", padx=20, pady=(18, 12))
        self._label(top, "Processing control", 13, bold=True).pack(side="left")
        self.state_label = tk.Label(top, text="● IDLE", bg=COLORS["panel"], fg=COLORS["green"],
                                    font=("Segoe UI", 9, "bold"))
        self.state_label.pack(side="right")
        body = tk.Frame(control, bg=COLORS["panel"])
        body.pack(fill="x", padx=20, pady=(0, 18))
        mode_box = tk.Frame(body, bg=COLORS["panel"])
        mode_box.pack(side="left", fill="x", expand=True)
        self._label(mode_box, "WORKFLOW", 8, COLORS["muted"], True).pack(anchor="w", pady=(0, 7))
        for value, label in [("DL", "DL  •  Domestic"), ("IDL", "IDL  •  International")]:
            tk.Radiobutton(mode_box, text=label, variable=self.mode, value=value,
                           bg=COLORS["panel"], fg=COLORS["text"], selectcolor=COLORS["panel2"],
                           activebackground=COLORS["panel"], activeforeground=COLORS["text"],
                           font=("Segoe UI", 10), command=self._selection_changed).pack(side="left", padx=(0, 18))
        actions = tk.Frame(body, bg=COLORS["panel"])
        actions.pack(side="right")
        self.check_btn = self._button(actions, "Check input file", self.check_selected, COLORS["panel2"], 16)
        self.check_btn.pack(side="left", padx=5)
        self.run_btn = self._button(actions, "Run workflow", self.run_selected, COLORS["accent"], 15)
        self.run_btn.pack(side="left", padx=5)
        self.run_btn.configure(state="disabled")
        self.progress = ttk.Progressbar(control, mode="indeterminate", style="Horizontal.TProgressbar")
        self.progress.pack(fill="x", padx=20, pady=(0, 16))

        details = tk.Frame(main, bg=COLORS["bg"])
        details.pack(fill="x", pady=(0, 16))
        self.path_label = tk.Label(details, text="Input: chưa kiểm tra", bg=COLORS["bg"],
                                   fg=COLORS["muted"], font=("Segoe UI", 9), anchor="w", justify="left",
                                   wraplength=820)
        self.path_label.pack(fill="x")

        log_panel = tk.Frame(main, bg=COLORS["panel"], highlightbackground=COLORS["border"], highlightthickness=1)
        log_panel.pack(fill="both", expand=True)
        log_head = tk.Frame(log_panel, bg=COLORS["panel"])
        log_head.pack(fill="x", padx=18, pady=(14, 8))
        self._label(log_head, "Execution log", 12, bold=True).pack(side="left")
        self._button(log_head, "Clear log", self.clear_log, COLORS["panel2"], 10).pack(side="right")
        log_wrap = tk.Frame(log_panel, bg=COLORS["panel"])
        log_wrap.pack(fill="both", expand=True, padx=18, pady=(0, 16))
        self.log_text = tk.Text(log_wrap, bg="#0A111D", fg="#C9D6E5", insertbackground="white",
                                relief="flat", bd=0, wrap="word", font=("Consolas", 9),
                                padx=14, pady=12, state="disabled")
        scroll = ttk.Scrollbar(log_wrap, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scroll.set)
        self.log_text.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def _metric_card(self, parent, title, subtitle, mode, column):
        card = tk.Frame(parent, bg=COLORS["panel"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.grid(row=0, column=column, sticky="nsew", padx=(0, 10) if column == 0 else (10, 0))
        parent.grid_columnconfigure(column, weight=1)
        inner = tk.Frame(card, bg=COLORS["panel"])
        inner.pack(fill="x", padx=18, pady=16)
        tk.Label(inner, text=title, bg=COLORS["panel"], fg=COLORS["muted"],
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(inner, text=subtitle, bg=COLORS["panel"], fg=COLORS["text"],
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(5, 10))
        status = tk.Label(inner, textvariable=self.status_vars[mode], bg=COLORS["panel"],
                          fg=COLORS["yellow"], font=("Segoe UI", 9, "bold"))
        status.pack(anchor="w")

    def _update_clock(self):
        self.clock.configure(text=datetime.now().strftime("%A, %d %b %Y  •  %H:%M:%S"))
        self.root.after(1000, self._update_clock)

    def _selection_changed(self):
        mode = self.mode.get()
        self.path_label.configure(text=f"Input: {expected_input(mode)}")
        self.run_btn.configure(state="disabled")

    def log(self, message: str):
        stamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.configure(state="normal")
        self.log_text.insert("end", f"[{stamp}]  {message}\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def clear_log(self):
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")

    def check_selected(self):
        mode = self.mode.get()
        path = expected_input(mode)
        self.path_label.configure(text=f"Input: {path}")
        self.log(f"Đang kiểm tra file {mode}: {path}")
        if path.is_file():
            self.status_vars[mode].set("● FILE READY")
            self.run_btn.configure(state="normal")
            self.log("Tìm thấy file đầu vào. Có thể chạy workflow.")
        else:
            self.status_vars[mode].set("● FILE NOT FOUND")
            self.run_btn.configure(state="disabled")
            self.log("Không tìm thấy file đầu vào. Kiểm tra ngày, thư mục hoặc quyền truy cập mạng.")
            messagebox.showwarning("Input file not found", f"Không tìm thấy file:\n{path}")

    def run_selected(self):
        if self.running:
            return
        mode = self.mode.get()
        path = expected_input(mode)
        if not path.is_file():
            self.check_selected()
            return
        # Fail early when repository files required by the workflow are absent.
        required = ["analysisWA.py" if mode == "DL" else "analysisWAIDL.py",
                    "bot.py" if mode == "DL" else "botIDL.py",
                    "delete.py"]
        missing = [name for name in required if not resource_path(name).is_file()]
        if missing:
            self.log("Không thể chạy: thiếu file phụ thuộc: " + ", ".join(missing))
            messagebox.showerror("Missing project files",
                                 "Thiếu file phụ thuộc trong thư mục ứng dụng:\n" + "\n".join(missing) +
                                 "\n\nHãy bổ sung đầy đủ source trước khi chạy.")
            return
        self.running = True
        self.run_btn.configure(state="disabled")
        self.check_btn.configure(state="disabled")
        self.state_label.configure(text="● RUNNING", fg=COLORS["yellow"])
        self.progress.start(10)
        self.log(f"Bắt đầu workflow {mode}...")
        threading.Thread(target=self._worker, args=(mode,), daemon=True).start()

    def _worker(self, mode: str):
        try:
            if getattr(sys, "frozen", False):
                command = [sys.executable, "--wa-worker", mode]
            else:
                command = [sys.executable, str(Path(__file__).resolve()), "--wa-worker", mode]
            self.process = subprocess.Popen(command, cwd=str(BASE_DIR),
                                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                             text=True, encoding="utf-8", errors="replace",
                                             bufsize=1, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            assert self.process.stdout is not None
            for line in self.process.stdout:
                self.events.put(("log", line.rstrip()))
            code = self.process.wait()
            self.events.put(("done", str(code)))
        except Exception as exc:
            self.events.put(("error", str(exc)))

    def _poll_events(self):
        try:
            while True:
                kind, value = self.events.get_nowait()
                if kind == "log":
                    if value:
                        self.log(value)
                elif kind == "done":
                    self._finish(int(value))
                elif kind == "error":
                    self.log("Lỗi khởi chạy: " + value)
                    self._finish(-1)
        except queue.Empty:
            pass
        self.root.after(100, self._poll_events)

    def _finish(self, code: int):
        self.running = False
        self.progress.stop()
        self.check_btn.configure(state="normal")
        self.run_btn.configure(state="normal" if expected_input(self.mode.get()).is_file() else "disabled")
        if code == 0:
            self.state_label.configure(text="● COMPLETED", fg=COLORS["green"])
            self.log("Workflow hoàn tất.")
        else:
            self.state_label.configure(text="● FAILED", fg=COLORS["red"])
            self.log(f"Workflow kết thúc với mã lỗi {code}. Xem log để xác định nguyên nhân.")
        self.status_vars[self.mode.get()].set("● COMPLETED" if code == 0 else "● CHECK LOG")

    def close(self):
        if self.running and not messagebox.askyesno("Exit", "Workflow đang chạy. Bạn có chắc muốn đóng ứng dụng?"):
            return
        if self.process and self.process.poll() is None:
            self.process.terminate()
        self.root.destroy()

def worker_main(mode: str) -> int:
    # Run legacy Excel/COM processing in a child process so the UI remains responsive.
    try:
        if mode == "DL":
            from analysisWA import run_logic
        elif mode == "IDL":
            from analysisWAIDL import run_logic
        else:
            raise ValueError(f"Unsupported workflow: {mode}")
        result = run_logic()
        if result != "Done":
            print(f"WORKFLOW DID NOT COMPLETE: {result}", flush=True)
            return 1
        return 0
    except Exception as exc:
        print(f"WORKFLOW ERROR: {type(exc).__name__}: {exc}", flush=True)
        return 1

def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--wa-worker":
        raise SystemExit(worker_main(sys.argv[2].upper()))
    root = tk.Tk()
    WAAnalysisApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
