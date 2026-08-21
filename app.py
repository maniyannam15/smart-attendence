"""Main entry point for the Smart Attendance System GUI."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from attendance import AttendanceWindow
from capture_images import CaptureImagesWindow
from config import DEFAULT_ADMIN_PASSWORD, DEFAULT_ADMIN_USERNAME
from database import initialize_database, verify_admin
from recognize import RecognitionWindow
from register_student import StudentRegistrationWindow
from report import ReportsWindow
from train_model import train_model
from utils import load_settings, save_settings


class LoginWindow:
    """Administrative login window."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Smart Attendance System - Login")
        self.root.geometry("420x320")
        self.root.configure(bg="#f4f8fb")

        ttk.Style().theme_use("clam")
        ttk.Style().configure("TLabel", background="#f4f8fb")
        ttk.Style().configure("TButton", padding=6)

        title = ttk.Label(root, text="Admin Login", font=("Segoe UI", 20, "bold"))
        title.pack(pady=(20, 10))

        ttk.Label(root, text="Username").pack(anchor="w", padx=40, pady=(10, 2))
        self.username_entry = ttk.Entry(root, width=30)
        self.username_entry.pack(padx=40, pady=2)
        self.username_entry.insert(0, DEFAULT_ADMIN_USERNAME)

        ttk.Label(root, text="Password").pack(anchor="w", padx=40, pady=(10, 2))
        self.password_entry = ttk.Entry(root, width=30, show="*")
        self.password_entry.pack(padx=40, pady=2)
        self.password_entry.insert(0, DEFAULT_ADMIN_PASSWORD)

        ttk.Button(root, text="Login", command=self.login).pack(pady=(20, 8))
        ttk.Button(root, text="Exit", command=root.destroy).pack()

    def login(self) -> None:
        """Authenticate the administrator and open the dashboard."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        if verify_admin(username, password):
            self.root.destroy()
            self.open_dashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def open_dashboard(self) -> None:
        """Display the main dashboard window."""
        dashboard = tk.Tk()
        dashboard.title("Smart Attendance System")
        dashboard.geometry("1100x700")
        dashboard.configure(bg="#f4f8fb")
        DashboardWindow(dashboard)
        dashboard.mainloop()


class DashboardWindow:
    """Main dashboard with navigation buttons."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.configure(bg="#f4f8fb")
        self.build_ui()

    def build_ui(self) -> None:
        """Render dashboard widgets and action buttons."""
        ttk.Label(self.root, text="Smart Attendance System", font=("Segoe UI", 24, "bold")).pack(pady=(20, 10))
        ttk.Label(self.root, text="AI-powered face recognition for secure attendance", font=("Segoe UI", 11)).pack(pady=(0, 25))

        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=10)

        actions = [
            ("Register Student", self.open_register_student),
            ("Capture Images", self.open_capture_images),
            ("Train Model", self.train_model_action),
            ("Take Attendance", self.open_recognition),
            ("View Attendance", self.open_attendance),
            ("Reports", self.open_reports),
            ("Settings", self.open_settings),
            ("Exit", self.root.destroy),
        ]

        for text, command in actions:
            ttk.Button(button_frame, text=text, width=18, command=command).pack(pady=4)

        summary_frame = ttk.LabelFrame(self.root, text="System Summary", padding=15)
        summary_frame.pack(fill="both", expand=True, padx=20, pady=20)

        from database import get_all_students, get_absent_students, get_todays_attendance

        total_students = len(get_all_students())
        todays = get_todays_attendance()
        absent = get_absent_students()
        attendance_percentage = round((len(todays) / total_students * 100), 2) if total_students else 0.0

        stats = [
            ("Total Students", str(total_students)),
            ("Today's Attendance", str(len(todays))),
            ("Absent Students", str(len(absent))),
            ("Attendance %", f"{attendance_percentage}%"),
        ]

        for idx, (label, value) in enumerate(stats):
            ttk.Label(summary_frame, text=f"{label}: {value}", font=("Segoe UI", 12)).grid(row=idx // 2, column=idx % 2, padx=8, pady=6, sticky="w")

    def open_register_student(self) -> None:
        StudentRegistrationWindow(tk.Toplevel(self.root))

    def open_capture_images(self) -> None:
        CaptureImagesWindow(tk.Toplevel(self.root))

    def open_recognition(self) -> None:
        RecognitionWindow(tk.Toplevel(self.root))

    def open_attendance(self) -> None:
        AttendanceWindow(tk.Toplevel(self.root))

    def open_reports(self) -> None:
        ReportsWindow(tk.Toplevel(self.root))

    def open_settings(self) -> None:
        self.show_settings_dialog()

    def show_settings_dialog(self) -> None:
        settings = load_settings()
        window = tk.Toplevel(self.root)
        window.title("Settings")
        window.geometry("360x260")
        ttk.Label(window, text="Camera ID").pack(pady=(10, 2))
        camera_var = tk.StringVar(value=str(settings.get("camera_id", 0)))
        ttk.Entry(window, textvariable=camera_var).pack(pady=2)

        ttk.Label(window, text="Attendance Time").pack(pady=(10, 2))
        time_var = tk.StringVar(value=settings.get("attendance_time", "09:00"))
        ttk.Entry(window, textvariable=time_var).pack(pady=2)

        ttk.Label(window, text="Theme").pack(pady=(10, 2))
        theme_var = tk.StringVar(value=settings.get("theme", "light"))
        ttk.Entry(window, textvariable=theme_var).pack(pady=2)

        def save() -> None:
            settings.update({
                "camera_id": int(camera_var.get()),
                "attendance_time": time_var.get(),
                "theme": theme_var.get(),
            })
            save_settings(settings)
            messagebox.showinfo("Settings", "Settings saved successfully.")
            window.destroy()

        ttk.Button(window, text="Save", command=save).pack(pady=20)

    def train_model_action(self) -> None:
        success, count, message = train_model()
        if success:
            messagebox.showinfo("Training", f"{message}\nStudents trained: {count}")
        else:
            messagebox.showwarning("Training", message)


def main() -> None:
    """Initialize the database and launch the login UI."""
    initialize_database()
    root = tk.Tk()
    LoginWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
