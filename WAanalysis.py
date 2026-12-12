"""Desktop launcher for WA Direct Labor (DL) and Indirect Labor (IDL) analysis."""
import os
import queue
import threading
import tkinter as tk
import contextlib
from datetime import datetime
from tkinter import messagebox, ttk

import analysisWA
import analysisWAIDL

NETWORK_ROOT = r"\\10.69.22.18\Site\Special\HR\WA"


class QueueWriter:
    """Redirect print output from worker threads into the GUI log queue."""
    def __init__(self, callback):
        self.callback = callback

    def write(self, message):
        message = message.rstrip()
        if message:
            self.callback(message)

    def flush(self):
        pass


class WAAnalysisApp:
    def __init__(self, root):
        self.root = root
        self.root.title("WVN - WA Analysis")
        self.root.geometry("900x600")
        self.root.minsize(760, 500)
        self.root.configure(bg="#f3f6f8")
        self.messages = queue.Queue()
        self.running = False
        self.run_buttons = {}
        self._build_ui()
        self.root.after(100, self._poll_messages)
        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def _build_ui(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background="#f3f6f8")
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"), background="#f3f6f8", foreground="#17324d")
        style.configure("Sub.TLabel", font=("Segoe UI", 10), background="#f3f6f8", foreground="#526579")
        style.configure("TButton", font=("Segoe UI", 10), padding=(12, 8))

        outer = ttk.Frame(self.root, padding=20)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="WA Analysis", style="Title.TLabel").pack(anchor="w")
        ttk.Label(outer, text="New Hire Data Processing | Direct Labor & Indirect Labor", style="Sub.TLabel").pack(anchor="w", pady=(2, 18))

        actions = ttk.Frame(outer)
        actions.pack(fill="x", pady=(0, 12))
        for kind, title in (("DL", "Direct Labor (DL)"), ("IDL", "Indirect Labor (IDL)")):
            panel = ttk.LabelFrame(actions, text=title, padding=12)
            panel.pack(side="left", fill="both", expand=True, padx=(0, 8) if kind == "DL" else (8, 0))
            ttk.Button(panel, text=f"Check {kind} file", command=lambda k=kind: self.check_file(k)).pack(fill="x", pady=(0, 8))
            button = ttk.Button(panel, text=f"Run {kind}", command=lambda k=kind: self.run_analysis(k), state="disabled")
            button.pack(fill="x")
            self.run_buttons[kind] = button

        log_panel = ttk.LabelFrame(outer, text="Execution Log", padding=10)
        log_panel.pack(fill="both", expand=True)
        self.log_text = tk.Text(log_panel, wrap="word", height=18, font=("Consolas", 10),
                                bg="#101b2a", fg="#d9e5f2", insertbackground="#ffffff",
                                relief="flat", padx=12, pady=10, state="disabled")
        scrollbar = ttk.Scrollbar(log_panel, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        self.log_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        footer = ttk.Frame(outer)
        footer.pack(fill="x", pady=(12, 0))
        self.status = tk.StringVar(value="Ready")
        ttk.Label(footer, textvariable=self.status, style="Sub.TLabel").pack(side="left")
        ttk.Button(footer, text="Clear log", command=self.clear_log).pack(side="right", padx=(8, 0))
        ttk.Button(footer, text="Close", command=self.close).pack(side="right")

    def log(self, message):
        self.messages.put(("log", f"[{datetime.now():%H:%M:%S}] {message}"))

    def _append_log(self, message):
        self.log_text.configure(state="normal")
        self.log_text.insert("end", message + "\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def _poll_messages(self):
        try:
            while True:
                event, payload = self.messages.get_nowait()
                if event == "log":
                    self._append_log(payload)
                elif event == "check_result":
                    kind, path, exists, error = payload
                    if error:
                        self._append_log(f"[{kind}] CHECK ERROR: {error}")
                        self.run_buttons[kind].configure(state="disabled")
                        self.status.set(f"{kind}: check failed")
                    else:
                        self._append_log(f"[{kind}] {'FILE FOUND' if exists else 'FILE NOT FOUND'}: {path}")
                        self.run_buttons[kind].configure(state="normal" if exists and not self.running else "disabled")
                        self.status.set(f"{kind}: input file {'available' if exists else 'not found'}")
                elif event == "finished":
                    self.running = False
                    self.status.set("Ready")
                    # Require a fresh input-file check before the next run.
                    for button in self.run_buttons.values():
                        button.configure(state="disabled")
                    self._append_log(payload)
        except queue.Empty:
            pass
        if self.root.winfo_exists():
            self.root.after(100, self._poll_messages)

    def check_file(self, kind):
        now = datetime.now()
        if kind == "DL":
            path = os.path.join(NETWORK_ROOT, "Danh sách nhận việc", "Danh sách nhận việc DL",
                                f"Thang {now:%Y%m}", f"Danh sách nhận việc {now:%Y%m%d}.xlsx")
        else:
            path = os.path.join(NETWORK_ROOT, "Danh sách nhận việc", "Danh sách nhận việc IDL",
                                f"Tháng {now:%m}", f"IDL NHÂN VIÊN MỚI  {now:%Y%m%d}.xlsx")

        self.run_buttons[kind].configure(state="disabled")
        self.status.set(f"Checking {kind} file on shared drive...")
        self._append_log(f"[{kind}] Checking shared input file: {path}")

        def worker():
            try:
                exists = os.path.isfile(path)
                self.messages.put(("check_result", (kind, path, exists, None)))
            except Exception as exc:
                self.messages.put(("check_result", (kind, path, False, str(exc))))

        threading.Thread(target=worker, name=f"WA-{kind}-check", daemon=True).start()

    def run_analysis(self, kind):
        if self.running:
            return
        self.running = True
        for button in self.run_buttons.values():
            button.configure(state="disabled")
        self.status.set(f"Running {kind}...")
        self._append_log(f"===== START {kind} =====")
        runner = analysisWA.run_logic if kind == "DL" else analysisWAIDL.run_logic

        def worker():
            writer = QueueWriter(self.log)
            try:
                # Capture print() messages from bot.py, botIDL.py and Copy scripts.
                with contextlib.redirect_stdout(writer), contextlib.redirect_stderr(writer):
                    self.log(f"[{kind}] Workflow started. The window remains responsive.")
                    result = runner(log=self.log)
                self.messages.put(("finished", f"===== {kind} SUCCESS: {result} ====="))
            except Exception as exc:
                self.log(f"[{kind}] ERROR: {type(exc).__name__}: {exc}")
                self.messages.put(("finished", f"===== {kind} FAILED - see error above ====="))

        threading.Thread(target=worker, name=f"WA-{kind}-worker", daemon=True).start()

    def clear_log(self):
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")

    def close(self):
        if self.running:
            messagebox.showwarning(
                "Analysis is running",
                "Please wait for the current Excel process to finish before closing the application."
            )
            return
        self.root.destroy()


def main():
    root = tk.Tk()
    WAAnalysisApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
