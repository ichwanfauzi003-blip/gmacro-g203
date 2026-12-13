import json
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

APP_NAME = "G-Macro Support All Mouse"
VERSION = "2.4.9"
CONFIG = Path.home() / "GMacro_G203_config.json"

DEFAULTS = {
    "wait_delay": 20,
    "qc_delay": 50,
    "switch_mode": "Mode 1",
    "qc_mode": "Normal",
    "profile": "Point Blank - G203"
}

class GMacroApp:
    def __init__(self, root):
        self.root = root
        self.root.title(f"{APP_NAME} v{VERSION}")
        self.root.geometry("680x510")
        self.root.minsize(620, 470)
        self.root.configure(bg="#111111")
        self.enabled = False
        self.settings = DEFAULTS.copy()
        self.load_settings()
        self._style()
        self._build()
        self.root.bind("<F1>", self.toggle_macro)
        self.root.bind("<Escape>", lambda e: self.root.destroy())
        self.refresh_status()

    def _style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground="#252525",
                        background="#252525", foreground="white")
        style.configure("TEntry", fieldbackground="#252525",
                        foreground="white")
        style.configure("TButton", padding=8, font=("Segoe UI", 10, "bold"))
        style.configure("TLabel", background="#171717", foreground="#eeeeee",
                        font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"),
                        foreground="#ff3333", background="#111111")
        style.configure("Sub.TLabel", font=("Segoe UI", 9),
                        foreground="#aaaaaa", background="#111111")

    def panel(self, parent, title):
        frame = tk.LabelFrame(parent, text=title, bg="#171717", fg="#ff4444",
                              font=("Segoe UI", 10, "bold"), bd=1,
                              relief="groove", padx=12, pady=10)
        return frame

    def _build(self):
        header = tk.Frame(self.root, bg="#111111")
        header.pack(fill="x", padx=22, pady=(18, 10))
        ttk.Label(header, text="G-MACRO SUPPORT ALL MOUSE",
                  style="Header.TLabel").pack(anchor="w")
        ttk.Label(header, text=f"VERSION {VERSION}  |  LOGITECH G203  |  WINDOWS 11",
                  style="Sub.TLabel").pack(anchor="w", pady=(3, 0))

        status_box = self.panel(self.root, "STATUS")
        status_box.pack(fill="x", padx=22, pady=8)
        self.status_label = tk.Label(status_box, text="MACRO DISABLED",
            bg="#171717", fg="#ff5555", font=("Segoe UI", 12, "bold"))
        self.status_label.pack(side="left", padx=5)
        self.toggle_btn = tk.Button(status_box, text="ENABLE  [F1]",
            command=self.toggle_macro, bg="#a82020", fg="white",
            activebackground="#d03030", activeforeground="white",
            relief="flat", padx=18, pady=8, font=("Segoe UI", 10, "bold"))
        self.toggle_btn.pack(side="right", padx=5)

        settings = tk.Frame(self.root, bg="#111111")
        settings.pack(fill="both", expand=True, padx=22, pady=8)
        left = self.panel(settings, "DELAY SETTINGS")
        left.pack(side="left", fill="both", expand=True, padx=(0, 7))
        right = self.panel(settings, "MODE SETTINGS")
        right.pack(side="left", fill="both", expand=True, padx=(7, 0))

        self.wait_var = tk.StringVar(value=str(self.settings["wait_delay"]))
        self.qc_var = tk.StringVar(value=str(self.settings["qc_delay"]))
        self._field(left, "Wait Delay (ms)", self.wait_var)
        self._field(left, "QC Delay (ms)", self.qc_var)

        ttk.Label(right, text="Switch Mode").pack(anchor="w", pady=(2, 4))
        self.switch_var = tk.StringVar(value=self.settings["switch_mode"])
        ttk.Combobox(right, textvariable=self.switch_var,
                     values=["Mode 1", "Mode 2", "Mode 3"],
                     state="readonly").pack(fill="x", pady=(0, 12))
        ttk.Label(right, text="QC Mode").pack(anchor="w", pady=(2, 4))
        self.qc_mode_var = tk.StringVar(value=self.settings["qc_mode"])
        ttk.Combobox(right, textvariable=self.qc_mode_var,
                     values=["Normal", "Custom", "Off"],
                     state="readonly").pack(fill="x", pady=(0, 12))
        ttk.Label(right, text="Profile").pack(anchor="w", pady=(2, 4))
        self.profile_var = tk.StringVar(value=self.settings["profile"])
        ttk.Entry(right, textvariable=self.profile_var).pack(fill="x")

        footer = tk.Frame(self.root, bg="#111111")
        footer.pack(fill="x", padx=22, pady=(5, 18))
        tk.Button(footer, text="SAVE SETTINGS", command=self.save_settings,
            bg="#b52222", fg="white", activebackground="#d33",
            activeforeground="white", relief="flat", padx=18, pady=9,
            font=("Segoe UI", 10, "bold")).pack(side="left")
        tk.Button(footer, text="RESET", command=self.reset_settings,
            bg="#333333", fg="white", activebackground="#555",
            activeforeground="white", relief="flat", padx=18, pady=9,
            font=("Segoe UI", 10, "bold")).pack(side="left", padx=8)
        tk.Label(footer, text="F1: toggle UI status   |   ESC: exit",
            bg="#111111", fg="#888888", font=("Segoe UI", 9)).pack(side="right")
        tk.Label(self.root,
            text="Configuration interface only — no recoil, rapid-fire, or anti-cheat bypass.",
            bg="#111111", fg="#777777", font=("Segoe UI", 8)).pack(pady=(0, 8))

    def _field(self, parent, label, variable):
        ttk.Label(parent, text=label).pack(anchor="w", pady=(2, 4))
        ttk.Entry(parent, textvariable=variable).pack(fill="x", pady=(0, 12))

    def toggle_macro(self, event=None):
        self.enabled = not self.enabled
        self.refresh_status()

    def refresh_status(self):
        if self.enabled:
            self.status_label.config(text="INTERFACE ENABLED", fg="#55dd77")
            self.toggle_btn.config(text="DISABLE  [F1]", bg="#267a3a")
        else:
            self.status_label.config(text="MACRO DISABLED", fg="#ff5555")
            self.toggle_btn.config(text="ENABLE  [F1]", bg="#a82020")

    def collect(self):
        try:
            wait = int(self.wait_var.get())
            qc = int(self.qc_var.get())
            if not 0 <= wait <= 5000 or not 0 <= qc <= 5000:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid delay",
                "Delay harus berupa angka 0–5000 milidetik.")
            return None
        return {
            "wait_delay": wait, "qc_delay": qc,
            "switch_mode": self.switch_var.get(),
            "qc_mode": self.qc_mode_var.get(),
            "profile": self.profile_var.get().strip() or "Point Blank - G203"
        }

    def save_settings(self):
        data = self.collect()
        if data is None:
            return
        CONFIG.write_text(json.dumps(data, indent=2), encoding="utf-8")
        self.settings = data
        messagebox.showinfo("Saved", f"Pengaturan tersimpan di:\\n{CONFIG}")

    def load_settings(self):
        try:
            if CONFIG.exists():
                self.settings.update(json.loads(CONFIG.read_text(encoding="utf-8")))
        except Exception:
            pass

    def reset_settings(self):
        self.settings = DEFAULTS.copy()
        self.wait_var.set(str(DEFAULTS["wait_delay"]))
        self.qc_var.set(str(DEFAULTS["qc_delay"]))
        self.switch_var.set(DEFAULTS["switch_mode"])
        self.qc_mode_var.set(DEFAULTS["qc_mode"])
        self.profile_var.set(DEFAULTS["profile"])

if __name__ == "__main__":
    root = tk.Tk()
    app = GMacroApp(root)
    root.mainloop()
