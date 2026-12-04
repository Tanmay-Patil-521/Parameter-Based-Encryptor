import os
import json
import datetime
import tkinter as tk
import customtkinter as ctk
from tkinter import filedialog, messagebox
from encoder import Encoder

USER_DB = "users.json"


# ---------- FIX OLD USER DATABASE ----------
def normalize_user_db():
    if not os.path.exists(USER_DB):
        return

    with open(USER_DB, "r") as f:
        data = json.load(f)

    updated = False

    for username, value in list(data.items()):
        if isinstance(value, str):
            data[username] = {
                "password": value,
                "history": []
            }
            updated = True
        elif isinstance(value, dict) and "history" not in value:
            data[username]["history"] = []
            updated = True

    if updated:
        with open(USER_DB, "w") as f:
            json.dump(data, f, indent=4)


# ---------- LOGIN PAGE ----------
class LoginPage:
    def __init__(self, app):
        normalize_user_db()

        self.app = app
        self.frame = ctk.CTkFrame(app.root)
        self.frame.pack(expand=True, fill="both")

        ctk.CTkLabel(
            self.frame, text="🔐 DAC Encoder Login",
            font=("Segoe UI", 26, "bold")
        ).pack(pady=30)

        self.user_entry = ctk.CTkEntry(self.frame, placeholder_text="Username")
        self.user_entry.pack(pady=10, ipadx=60, ipady=8)

        self.pass_entry = ctk.CTkEntry(self.frame, placeholder_text="Password", show="*")
        self.pass_entry.pack(pady=10, ipadx=60, ipady=8)

        ctk.CTkButton(
            self.frame, text="▶ Login", width=220,
            command=self.login
        ).pack(pady=12)

        ctk.CTkButton(
            self.frame, text="➕ Register", width=220,
            fg_color="gray30", command=self.register
        ).pack()

    def load_users(self):
        if os.path.exists(USER_DB):
            with open(USER_DB, "r") as f:
                return json.load(f)
        return {}

    def save_users(self, data):
        with open(USER_DB, "w") as f:
            json.dump(data, f, indent=4)

    def login(self):
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()

        data = self.load_users()

        if username in data and data[username]["password"] == password:
            messagebox.showinfo("Success", f"Welcome, {username}!")
            self.frame.destroy()
            DACPage(self.app, username)
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def register(self):
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Enter username & password")
            return

        data = self.load_users()

        if username in data:
            messagebox.showerror("Error", "User already exists!")
            return

        data[username] = {"password": password, "history": []}
        self.save_users(data)

        messagebox.showinfo("Success", "User registered! Please login.")


# ---------- MAIN APP PAGE ----------
class DACPage:
    def __init__(self, app, username):
        self.app = app
        self.username = username
        self.file_path = None

        self.frame = ctk.CTkFrame(app.root)
        self.frame.pack(expand=True, fill="both", padx=10, pady=10)

        # HEADER BAR
        top = ctk.CTkFrame(self.frame)
        top.pack(fill="x", pady=(0, 15))

        ctk.CTkLabel(
            top, text=f"👤 User: {username}", font=("Segoe UI", 14, "bold")
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            top, text="📜 History", width=100, command=self.show_history
        ).pack(side="right", padx=5)

        ctk.CTkButton(
            top, text="🚪 Logout", width=100, command=self.logout
        ).pack(side="right", padx=5)

        # DAC WARNING
        ctk.CTkLabel(
            self.frame,
            text="⚠ DAC must be exactly 10 digits.",
            font=("Segoe UI", 15, "bold"),
            text_color="orange"
        ).pack(pady=(0, 8))

        # DAC ENTRY
        self.dac_entry = ctk.CTkEntry(
            self.frame, placeholder_text="Enter 10-digit DAC"
        )
        self.dac_entry.pack(pady=10, ipadx=60, ipady=8)

        # FILE SELECTION
        file_frame = ctk.CTkFrame(self.frame)
        file_frame.pack(pady=12)

        ctk.CTkButton(
            file_frame, text="📁 Browse File", width=160,
            command=self.browse_file
        ).pack(side="left", padx=10)

        self.file_label = ctk.CTkLabel(
            file_frame, text="No file selected", text_color="gray"
        )
        self.file_label.pack(side="left", padx=10)

        # BUTTONS
        btns = ctk.CTkFrame(self.frame)
        btns.pack(pady=12)

        ctk.CTkButton(
            btns, text="🔐 Encode", width=130,
            command=self.encode_file
        ).pack(side="left", padx=10)

        ctk.CTkButton
        (
            btns, text="🔓 Decode", width=130,
            command=self.decode_file
        ).pack(side="left", padx=10)

        # PROGRESS
        self.progress = ctk.CTkProgressBar(self.frame, width=330)
        self.progress.pack(pady=12)
        self.progress.set(0)

        # THEME SWITCH
        ctk.CTkSwitch(
            self.frame, text="Dark / Light mode",
            command=self.toggle_theme
        ).pack(pady=10)

    # ---------- FILE SELECT ----------
    def browse_file(self):
        path = filedialog.askopenfilename()
        if not path:
            return
        self.file_path = path
        filename = os.path.basename(path)
        self.file_label.configure(text=f"Selected: {filename}", text_color="white")
        messagebox.showinfo("File Selected", filename)

    # ---------- HISTORY ----------
    def show_history(self):
        with open(USER_DB, "r") as f:
            data = json.load(f)

        history = data[self.username]["history"]

        win = tk.Toplevel(self.app.root)
        win.title("User History")
        win.geometry("480x380")
        win.resizable(False, False)

        container = ctk.CTkFrame(win)
        container.pack(fill="both", expand=True, padx=10, pady=10)

        ctk.CTkLabel(
            container,
            text=f"History for {self.username}",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=10)

        if not history:
            ctk.CTkLabel(
                container, text="No history yet.", font=("Segoe UI", 14)
            ).pack(pady=20)
            return

        box = ctk.CTkTextbox(container, width=450)
        box.pack(pady=10, fill="both", expand=True)

        for h in reversed(history):
            box.insert(
                "end",
                f"{h['time']} — {h['action'].upper()}\n"
                f"Input:  {h['file']}\n"
                f"Output: {h['output']}\n\n"
            )

        box.configure(state="disabled")

    # ---------- VALIDATION ----------
    def validate_dac(self):
        dac = self.dac_entry.get().strip()
        if len(dac) != 10 or not dac.isdigit():
            messagebox.showerror("Invalid DAC", "DAC must be exactly 10 digits.")
            return None
        return dac

    def validate_file(self):
        if not self.file_path:
            messagebox.showerror("No File Selected", "Please select a file first.")
            return None
        return self.file_path

    # ---------- PROGRESS ----------
    def run_progress(self):
        self.progress.set(0)
        for i in range(1, 101):
            self.progress.set(i / 100)
            self.app.root.update_idletasks()

    # ---------- ACTIONS ----------
    def encode_file(self):
        dac = self.validate_dac()
        file = self.validate_file()
        if not (dac and file): return

        enc = Encoder(dac)
        out = enc.encode_file(file)
        self.run_progress()
        self.save_history("encode", file, out)
        messagebox.showinfo("Success", f"Encoded → {out}")

    def decode_file(self):
        dac = self.validate_dac()
        file = self.validate_file()
        if not (dac and file): return

        enc = Encoder(dac)
        out = enc.decode_file(file)
        self.run_progress()
        self.save_history("decode", file, out)
        messagebox.showinfo("Success", f"Decoded → {out}")

    # ---------- HISTORY SAVE ----------
    def save_history(self, action, input_path, output_path):
        with open(USER_DB, "r") as f:
            data = json.load(f)

        entry = {
            "action": action,
            "file": input_path,
            "output": output_path,
            "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        data[self.username]["history"].append(entry)

        with open(USER_DB, "w") as f:
            json.dump(data, f, indent=4)

    def logout(self):
        self.frame.destroy()
        LoginPage(self.app)

    def toggle_theme(self):
        mode = ctk.get_appearance_mode()
        ctk.set_appearance_mode("light" if mode == "Dark" else "dark")


# ---------- APP ----------
class App:
    def __init__(self):
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.root = ctk.CTk()
        self.root.title("DAC Secure Encoder")
        self.root.geometry("520x500")
        self.root.resizable(False, False)

    def run(self):
        LoginPage(self)
        self.root.mainloop()


if __name__ == "__main__":
    App().run()
