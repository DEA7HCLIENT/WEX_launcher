import json
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

APP_DIR = Path.home() / ".cs16_demo_loader"
CONFIG = APP_DIR / "settings.json"

DEFAULTS = {
    "aim_demo": False,
    "wh_demo": False,
    "game_path": ""
}

def load_settings():
    APP_DIR.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(CONFIG.read_text(encoding="utf-8"))
        return {**DEFAULTS, **data}
    except Exception:
        return DEFAULTS.copy()

settings = load_settings()

def save_settings():
    APP_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG.write_text(json.dumps(settings, indent=2), encoding="utf-8")

root = tk.Tk()
root.title("CS 1.6 | Demo Loader")
root.geometry("540x430")
root.resizable(False, False)
root.configure(bg="#101116")

ACCENT = "#e04444"
PANEL = "#191b23"
TEXT = "#f1f1f4"
MUTED = "#a3a6b2"

def label(parent, text, size=10, color=TEXT, bold=False):
    return tk.Label(parent, text=text, bg=parent["bg"], fg=color,
                    font=("Segoe UI", size, "bold" if bold else "normal"))

header = tk.Frame(root, bg="#151720", height=86)
header.pack(fill="x")
header.pack_propagate(False)
tk.Label(header, text="CS 1.6", bg="#151720", fg=TEXT,
         font=("Segoe UI", 23, "bold")).pack(anchor="w", padx=22, pady=(13, 0))
tk.Label(header, text="DEMO LOADER  •  LOCAL UI ONLY", bg="#151720", fg=ACCENT,
         font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=24)

main = tk.Frame(root, bg="#101116", padx=22, pady=18)
main.pack(fill="both", expand=True)

status_var = tk.StringVar(value="Status: ready")
game_var = tk.StringVar(value=settings.get("game_path", ""))

def toggle_row(title, subtitle, key):
    card = tk.Frame(main, bg=PANEL, padx=14, pady=10)
    card.pack(fill="x", pady=6)
    left = tk.Frame(card, bg=PANEL)
    left.pack(side="left", fill="x", expand=True)
    label(left, title, 12, TEXT, True).pack(anchor="w")
    label(left, subtitle, 9, MUTED).pack(anchor="w", pady=(2, 0))
    var = tk.BooleanVar(value=bool(settings.get(key, False)))

    def changed():
        settings[key] = var.get()
        save_settings()
        status_var.set(f"Status: {title} demo {'enabled' if var.get() else 'disabled'}")

    tk.Checkbutton(card, text="ON", variable=var, command=changed,
                   bg=PANEL, fg=ACCENT, selectcolor="#292c37",
                   activebackground=PANEL, activeforeground=TEXT,
                   font=("Segoe UI", 10, "bold"), bd=0,
                   highlightthickness=0).pack(side="right", padx=5)
    return var

toggle_row("AIM — demo switch", "UI toggle only; does not aim or interact with CS 1.6", "aim_demo")
toggle_row("WH — demo switch", "UI toggle only; does not reveal players or read game memory", "wh_demo")

path_card = tk.Frame(main, bg=PANEL, padx=14, pady=12)
path_card.pack(fill="x", pady=8)
label(path_card, "GAME EXECUTABLE", 9, MUTED, True).pack(anchor="w")
path_line = tk.Frame(path_card, bg=PANEL)
path_line.pack(fill="x", pady=(7, 0))
entry = tk.Entry(path_line, textvariable=game_var, bg="#252833", fg=TEXT,
                 insertbackground=TEXT, relief="flat", font=("Segoe UI", 9))
entry.pack(side="left", fill="x", expand=True, ipady=7, padx=(0, 8))

def browse():
    path = filedialog.askopenfilename(
        title="Select CS 1.6 executable",
        filetypes=[("Windows executable", "*.exe"), ("All files", "*.*")]
    )
    if path:
        game_var.set(path)
        settings["game_path"] = path
        save_settings()

tk.Button(path_line, text="BROWSE", command=browse, bg="#343846", fg=TEXT,
          activebackground="#454a5a", activeforeground=TEXT,
          relief="flat", font=("Segoe UI", 8, "bold"), padx=12, pady=7).pack(side="right")

def launch():
    path = game_var.get().strip()
    if not path:
        messagebox.showinfo("Select game", "Choose your hl.exe or game executable first.")
        return
    if not Path(path).is_file():
        messagebox.showerror("File not found", "The selected executable does not exist.")
        return
    settings["game_path"] = path
    save_settings()
    try:
        subprocess.Popen([path], cwd=str(Path(path).parent))
        status_var.set("Status: game launched")
    except OSError as exc:
        messagebox.showerror("Launch failed", str(exc))
        status_var.set("Status: launch failed")

bottom = tk.Frame(main, bg="#101116")
bottom.pack(fill="x", pady=(10, 0))
tk.Button(bottom, text="▶  LAUNCH CS 1.6", command=launch,
          bg=ACCENT, fg="white", activebackground="#bd3434",
          activeforeground="white", relief="flat",
          font=("Segoe UI", 10, "bold"), padx=18, pady=11).pack(side="left")
tk.Label(bottom, textvariable=status_var, bg="#101116", fg=MUTED,
         font=("Segoe UI", 9)).pack(side="left", padx=13)

tk.Label(root, text="Demo interface only • No game injection, memory access, AIM or wallhack",
         bg="#101116", fg="#777b88", font=("Segoe UI", 8)).pack(side="bottom", pady=(0, 10))

root.mainloop()
