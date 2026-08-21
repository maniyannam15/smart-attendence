"""Student registration UI."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from config import DATASET_DIR
from database import create_student
from utils import generate_student_id, validate_email, validate_phone


class StudentRegistrationWindow:
    """Window for registering a new student."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Register Student")
        self.root.geometry("500x500")
        self.root.configure(bg="#f4f8fb")

        ttk.Label(root, text="Student Registration", font=("Segoe UI", 18, "bold")).pack(pady=(16, 10))

        self.fields = {}
        labels = [
            ("Student Name", "name"),
            ("Department", "department"),
            ("Year", "year"),
            ("Section", "section"),
            ("Email", "email"),
            ("Phone Number", "phone"),
        ]

        for label_text, key in labels:
            frame = ttk.Frame(root)
            frame.pack(fill="x", padx=20, pady=4)
            ttk.Label(frame, text=label_text, width=15).pack(side="left")
            entry = ttk.Entry(frame)
            entry.pack(side="left", fill="x", expand=True)
            self.fields[key] = entry

        ttk.Button(root, text="Register", command=self.register_student).pack(pady=16)

    def register_student(self) -> None:
        """Collect the form values, validate them, and save the student."""
        student = {
            "student_id": generate_student_id(),
            "name": self.fields["name"].get().strip(),
            "department": self.fields["department"].get().strip(),
            "year": self.fields["year"].get().strip(),
            "section": self.fields["section"].get().strip(),
            "email": self.fields["email"].get().strip(),
            "phone": self.fields["phone"].get().strip(),
            "photo_path": "",
        }

        if not all(student[k] for k in ["name", "department", "year", "section", "email", "phone"]):
            messagebox.showwarning("Validation", "Please fill in all fields.")
            return

        if not validate_email(student["email"]):
            messagebox.showwarning("Validation", "Please enter a valid email address.")
            return

        if not validate_phone(student["phone"]):
            messagebox.showwarning("Validation", "Please enter a valid phone number.")
            return

        if create_student(student):
            target_dir = DATASET_DIR / student["name"].replace(" ", "_")
            target_dir.mkdir(parents=True, exist_ok=True)
            messagebox.showinfo("Success", f"Student registered successfully. Student ID: {student['student_id']}")
            self.root.destroy()
        else:
            messagebox.showerror("Error", "Could not save student record.")
