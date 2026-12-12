"""Modern desktop launcher for WA Direct Labor (DL) and Indirect Labor (IDL)."""
import contextlib
import queue
import threading
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

import analysisWA
import analysisWAIDL
from network_files import stage_input_file


class QueueWriter:
    """Forward stdout/stderr from worker threads to the GUI log queue."""
    def __init__(self, callback, kind=None):
        self.callback = callback
        self.kind = kind

    def write(self, message):
        if message and message.strip():
            line = message.rstrip()
            if self.kind and f"[{self.kind}]" not in line.upper():
                line = f"[{self.kind}] {line}"
            self.callback(line)

    def flush(self):
        pass


class WAAnalysisApp:
    COLORS = {
        "bg": "#F3F6FC",
        "surface": "#FFFFFF",
        "navy": "#172554",
        "muted": "#64748B",
        "dl": "#0F9D8A",
        "dl_dark": "#087F70",
        "dl_light": "#E6F7F4",
        "idl": "#7657D5",
        "idl_dark": "#6042BE",
        "idl_light": "#F0ECFF",
        "accent": "#2563EB",
        "danger": "#DC4755",
        "log_bg": "#111827",
        "log_fg": "#D7E0EF",
    }

    def __init__(self, root):
        self.root = root
        self.root.title("WVN | WA Analysis")
        self.root.geometry("1080x760")
        self.root.minsize(900, 650)
        self.root.configure(bg=self.COLORS["bg"])
        self.messages = queue.Queue()
        self.running = False
        self.preparing = False
        self.staging = False
        self.shutdown_requested = False
        self.stop_requested = threading.Event()
        self.input_ready = {"DL": False, "IDL": False}
        self.run_buttons = {}
        self.stage_buttons = {}
        self.status = tk.StringVar(value="Đang khởi tạo...")
        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.after(100, self._poll_messages)
        # Render the GUI first; shared-drive access starts in a worker afterwards.
        self.root.after(500, self.prepare_inputs)

    def _build_ui(self):
        c = self.COLORS
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=(12, 9))
        style.configure("DL.TButton", background=c["dl"], foreground="white")
        style.map("DL.TButton", background=[("active", c["dl_dark"]), ("disabled", "#A8CFC9")])
        style.configure("IDL.TButton", background=c["idl"], foreground="white")
        style.map("IDL.TButton", background=[("active", c["idl_dark"]), ("disabled", "#C7BCEB")])
        style.configure("Secondary.TButton", background="#E8EEF8", foreground=c["navy"])
        style.map("Secondary.TButton", background=[("active", "#D8E2F2")])
        style.configure("Danger.TButton", background=c["danger"], foreground="white")
        style.map("Danger.TButton", background=[("active", "#B93645")])

        page = tk.Frame(self.root, bg=c["bg"])
        page.pack(fill="both", expand=True, padx=24, pady=22)

        header = tk.Frame(page, bg=c["navy"], height=116)
        header.pack(fill="x")
        header.pack_propagate(False)
        header_inner = tk.Frame(header, bg=c["navy"])
        header_inner.pack(fill="both", expand=True, padx=24, pady=17)
        tk.Label(header_inner, text="WVN  /  HUMAN RESOURCES", bg=c["navy"],
                 fg="#9FB7E9", font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(header_inner, text="WA Analysis", bg=c["navy"], fg="white",
                 font=("Segoe UI", 25, "bold")).pack(anchor="w", pady=(2, 0))
        tk.Label(header_inner, text="New hire data processing  •  Direct Labor & Indirect Labor",
                 bg=c["navy"], fg="#CBD5E1", font=("Segoe UI", 10)).pack(anchor="w")

        status_bar = tk.Frame(page, bg=c["bg"])
        status_bar.pack(fill="x", pady=(14, 14))
        tk.Label(status_bar, text="WORKSPACE", bg=c["bg"], fg=c["muted"],
                 font=("Segoe UI", 9, "bold")).pack(side="left")
        self.status_label = tk.Label(status_bar, textvariable=self.status, bg=c["bg"],
                                     fg=c["accent"], font=("Segoe UI", 9, "bold"))
        self.status_label.pack(side="right")

        cards = tk.Frame(page, bg=c["bg"])
        cards.pack(fill="x")
        self._build_card(cards, "DL", "DIRECT LABOR", "Xử lý danh sách nhân viên trực tiếp",
                         c["dl"], c["dl_light"], "DL")
        self._build_card(cards, "IDL", "INDIRECT LABOR", "Xử lý danh sách nhân viên gián tiếp",
                         c["idl"], c["idl_light"], "IDL")

        log_header = tk.Frame(page, bg=c["bg"])
        log_header.pack(fill="x", pady=(20, 8))
        tk.Label(log_header, text="ACTIVITY LOG", bg=c["bg"], fg=c["navy"],
                 font=("Segoe UI", 11, "bold")).pack(side="left")
        tk.Label(log_header, text="DL xanh ngọc   •   IDL tím   •   System vàng   •   Error đỏ",
                 bg=c["bg"], fg=c["muted"], font=("Segoe UI", 8)).pack(side="right")

        log_card = tk.Frame(page, bg=c["log_bg"], highlightthickness=1,
                            highlightbackground="#263449")
        log_card.pack(fill="both", expand=True)
        self.log_text = tk.Text(
            log_card, wrap="word", font=("Cascadia Mono", 9),
            bg=c["log_bg"], fg=c["log_fg"], insertbackground="white",
            selectbackground="#334155", relief="flat", padx=16, pady=14,
            spacing1=2, spacing3=3, state="disabled"
        )
        scrollbar = ttk.Scrollbar(log_card, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        self.log_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.log_text.tag_configure("DL", foreground="#48D6C0")
        self.log_text.tag_configure("IDL", foreground="#B8A4FF")
        self.log_text.tag_configure("SYSTEM", foreground="#F6C76B")
        self.log_text.tag_configure("ERROR", foreground="#FF7B86")
        self.log_text.tag_configure("TIME", foreground="#7F91AA")
        self.log_text.tag_configure("DEFAULT", foreground=c["log_fg"])

        footer = tk.Frame(page, bg=c["bg"])
        footer.pack(fill="x", pady=(12, 0))
        tk.Label(footer, text="WVN IT  •  WA AUTOMATION", bg=c["bg"], fg="#94A3B8",
                 font=("Segoe UI", 8, "bold")).pack(side="left")
        ttk.Button(footer, text="Clear log", style="Secondary.TButton",
                   command=self.clear_log).pack(side="right", padx=(8, 0))
        ttk.Button(footer, text="Stop & Close", style="Danger.TButton",
                   command=self.close).pack(side="right")

    def _build_card(self, parent, kind, title, subtitle, accent, light, label):
        card = tk.Frame(parent, bg=self.COLORS["surface"], highlightthickness=1,
                        highlightbackground="#E2E8F0")
        card.pack(side="left", fill="both", expand=True,
                  padx=(0, 9) if kind == "DL" else (9, 0))
        tk.Frame(card, bg=accent, height=5).pack(fill="x")
        body = tk.Frame(card, bg=self.COLORS["surface"])
        body.pack(fill="both", expand=True, padx=18, pady=15)
        top = tk.Frame(body, bg=self.COLORS["surface"])
        top.pack(fill="x")
        tk.Label(top, text=label, bg=light, fg=accent,
                 font=("Segoe UI", 10, "bold"), padx=10, pady=5).pack(side="left")
        tk.Label(top, text=title, bg=self.COLORS["surface"], fg=self.COLORS["navy"],
                 font=("Segoe UI", 12, "bold")).pack(side="left", padx=10)
        tk.Label(body, text=subtitle, bg=self.COLORS["surface"], fg=self.COLORS["muted"],
                 font=("Segoe UI", 9)).pack(anchor="w", pady=(9, 13))
        actions = tk.Frame(body, bg=self.COLORS["surface"])
        actions.pack(fill="x")
        stage = ttk.Button(actions, text=f"Check & Copy {kind}",
                           style="Secondary.TButton",
                           command=lambda k=kind: self.check_file(k))
        stage.pack(side="left", fill="x", expand=True, padx=(0, 6))
        run = ttk.Button(actions, text=f"Run {kind}",
                         style="DL.TButton" if kind == "DL" else "IDL.TButton",
                         command=lambda k=kind: self.run_analysis(k), state="disabled")
        run.pack(side="left", fill="x", expand=True, padx=(6, 0))
        self.stage_buttons[kind] = stage
        self.run_buttons[kind] = run

    def log(self, message):
        self.messages.put(("log", str(message)))

    def _append_log(self, message):
        stamp = f"[{datetime.now():%H:%M:%S}] "
        upper = message.upper()
        if "[DL]" in upper or "===== START DL" in upper:
            tag = "DL"
        elif "[IDL]" in upper or "===== START IDL" in upper:
            tag = "IDL"
        elif any(word in upper for word in ("ERROR", "FAILED", "EXCEPTION", "STOPPED")):
            tag = "ERROR"
        elif any(word in upper for word in ("SYSTEM", "INITIAL", "READY", "CHECK/COPY FINISHED")):
            tag = "SYSTEM"
        else:
            tag = "DEFAULT"
        self.log_text.configure(state="normal")
        self.log_text.insert("end", stamp, "TIME")
        self.log_text.insert("end", message + "\n", tag)
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def _poll_messages(self):
        try:
            while True:
                event, payload = self.messages.get_nowait()
                if event == "log":
                    self._append_log(payload)
                elif event == "check_result":
                    kind, local_path, error = payload
                    self.input_ready[kind] = error is None
                    if error:
                        self._append_log(f"[{kind}] CHECK/COPY FAILED: {error}")
                        self.run_buttons[kind].configure(state="disabled")
                        self.status.set(f"{kind}: không thể lấy file đầu vào")
                    else:
                        self._append_log(f"[{kind}] Local input ready: {local_path}")
                        self.run_buttons[kind].configure(state="normal" if not self.running else "disabled")
                        self.status.set(f"{kind}: file đầu vào đã sẵn sàng")
                elif event == "prepare_finished":
                    self.preparing = False
                    ready = [k for k, ok in payload.items() if ok]
                    failed = [k for k, ok in payload.items() if not ok]
                    for kind in self.run_buttons:
                        self.run_buttons[kind].configure(
                            state="normal" if self.input_ready[kind] and not self.running else "disabled")
                    self.status.set("Đã sẵn sàng" if not failed else
                                    f"Sẵn sàng: {', '.join(ready) or 'không có'} | Lỗi: {', '.join(failed)}")
                    for button in self.stage_buttons.values():
                        button.configure(state="normal")
                    self._append_log("===== INITIAL INPUT CHECK/COPY FINISHED =====")
                    if self.shutdown_requested:
                        self.root.destroy()
                        return
                elif event == "stage_finished":
                    self.staging = False
                    for button in self.stage_buttons.values():
                        button.configure(state="normal")
                    if self.shutdown_requested:
                        self.root.destroy()
                        return
                elif event == "finished":
                    self.running = False
                    self.status.set("Đã sẵn sàng")
                    for kind, button in self.run_buttons.items():
                        button.configure(state="normal" if self.input_ready[kind] else "disabled")
                    for button in self.stage_buttons.values():
                        button.configure(state="normal")
                    self._append_log(payload)
                    if self.shutdown_requested:
                        self.root.destroy()
                        return
        except queue.Empty:
            pass
        if self.root.winfo_exists():
            self.root.after(100, self._poll_messages)

    def prepare_inputs(self):
        if self.preparing or self.running or self.shutdown_requested:
            return
        self.preparing = True
        self.status.set("Đang kiểm tra và copy file đầu vào...")
        self._append_log("===== SYSTEM: INITIAL SHARED-DRIVE CHECK/COPY =====")
        for button in self.run_buttons.values():
            button.configure(state="disabled")

        def worker():
            results = {}
            for kind in ("DL", "IDL"):
                if self.shutdown_requested:
                    break
                try:
                    path = stage_input_file(kind, log=self.log)
                    results[kind] = True
                    self.messages.put(("check_result", (kind, str(path), None)))
                except Exception as exc:
                    results[kind] = False
                    self.messages.put(("check_result", (kind, None, str(exc))))
            self.messages.put(("prepare_finished", results))

        threading.Thread(target=worker, name="WA-input-staging", daemon=True).start()

    def check_file(self, kind):
        if self.running or self.preparing or self.shutdown_requested:
            return
        self.staging = True
        self.run_buttons[kind].configure(state="disabled")
        self.stage_buttons[kind].configure(state="disabled")
        self.status.set(f"Đang kiểm tra file {kind}...")
        self._append_log(f"[{kind}] Manual check/copy requested.")

        def worker():
            try:
                path = stage_input_file(kind, log=self.log)
                self.messages.put(("check_result", (kind, str(path), None)))
            except Exception as exc:
                self.messages.put(("check_result", (kind, None, str(exc))))
            finally:
                self.messages.put(("stage_finished", None))

        threading.Thread(target=worker, name=f"WA-{kind}-stage", daemon=True).start()

    def run_analysis(self, kind):
        if self.running or self.preparing or self.shutdown_requested:
            return
        if not self.input_ready[kind]:
            messagebox.showwarning("Input not ready", f"Please check and copy the {kind} input file first.")
            return
        self.stop_requested.clear()
        self.running = True
        for button in self.run_buttons.values():
            button.configure(state="disabled")
        for button in self.stage_buttons.values():
            button.configure(state="disabled")
        self.status.set(f"Đang xử lý {kind}...")
        self._append_log(f"===== START {kind} =====")
        runner = analysisWA.run_logic if kind == "DL" else analysisWAIDL.run_logic

        def worker():
            writer = QueueWriter(self.log, kind)
            try:
                with contextlib.redirect_stdout(writer), contextlib.redirect_stderr(writer):
                    self.log(f"[{kind}] Workflow started.")
                    result = runner(log=self.log, should_stop=self.stop_requested.is_set)
                self.messages.put(("finished", f"===== {kind} SUCCESS: {result} ====="))
            except InterruptedError as exc:
                self.log(f"[{kind}] STOPPED: {exc}")
                self.messages.put(("finished", f"===== {kind} STOPPED BY USER ====="))
            except Exception as exc:
                self.log(f"[{kind}] ERROR: {type(exc).__name__}: {exc}")
                self.messages.put(("finished", f"===== {kind} FAILED - see error above ====="))

        threading.Thread(target=worker, name=f"WA-{kind}-worker", daemon=True).start()

    def clear_log(self):
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")

    def close(self):
        if self.shutdown_requested:
            return
        if self.running or self.preparing or self.staging:
            if not messagebox.askyesno(
                "Stop & Close",
                "A task is still running. Request a safe stop and close after the current operation finishes?"
            ):
                return
            self.shutdown_requested = True
            self.stop_requested.set()
            self.status.set("Đang dừng an toàn, vui lòng chờ...")
            self._append_log("[SYSTEM] Stop requested. Waiting for the current operation to finish.")
            for button in self.run_buttons.values():
                button.configure(state="disabled")
            return
        self.root.destroy()


def main():
    root = tk.Tk()
    WAAnalysisApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
