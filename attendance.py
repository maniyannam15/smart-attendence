"""Attendance viewing window."""

from __future__ import annotations

import csv
import tkinter as tk
from tkinter import ttk

from database import get_all_attendance


class AttendanceWindow:
    """Display and export attendance records."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Attendance Records")
        self.root.geometry("900x500")

        columns = ("Attendance ID", "Student ID", "Name", "Date", "Time", "Status")
        self.tree = ttk.Treeview(root, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.load_records()

    def load_records(self) -> None:
        """Populate the table with attendance history."""
        for row in self.tree.get_children():
            self.tree.delete(row)
        for record in get_all_attendance():
            self.tree.insert("", "end", values=(record["attendance_id"], record["student_id"], record["name"], record["date"], record["time"], record["status"]))
