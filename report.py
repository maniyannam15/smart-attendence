"""Reporting and export utilities."""

from __future__ import annotations

import csv
import os
import tkinter as tk
from tkinter import messagebox, ttk
from pathlib import Path

import pandas as pd

from config import ATTENDANCE_CSV_PATH, REPORTS_DIR
from database import get_all_attendance, get_all_students


class ReportsWindow:
    """Generate reports and export them to CSV/Excel."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Reports")
        self.root.geometry("400x260")

        ttk.Label(root, text="Reports", font=("Segoe UI", 16, "bold")).pack(pady=10)
        ttk.Button(root, text="Daily Report", command=self.export_daily_report).pack(pady=6)
        ttk.Button(root, text="Monthly Report", command=self.export_monthly_report).pack(pady=6)
        ttk.Button(root, text="Department Report", command=self.export_department_report).pack(pady=6)
        ttk.Button(root, text="Export Excel", command=self.export_excel).pack(pady=6)

    def export_daily_report(self) -> None:
        """Export the current day's attendance to CSV."""
        attendance = get_all_attendance()
        today = [row for row in attendance if row["date"] == pd.Timestamp.today().strftime("%Y-%m-%d")]
        df = pd.DataFrame(today)
        output_path = REPORTS_DIR / "daily_report.csv"
        df.to_csv(output_path, index=False)
        messagebox.showinfo("Success", f"Daily report exported to {output_path}")

    def export_monthly_report(self) -> None:
        """Create a monthly attendance summary."""
        attendance = get_all_attendance()
        df = pd.DataFrame(attendance)
        output_path = REPORTS_DIR / "monthly_report.csv"
        df.to_csv(output_path, index=False)
        messagebox.showinfo("Success", f"Monthly report exported to {output_path}")

    def export_department_report(self) -> None:
        """Export a department-wise attendance summary."""
        students = pd.DataFrame(get_all_students())
        attendance = pd.DataFrame(get_all_attendance())
        if not attendance.empty and not students.empty:
            merged = students.merge(attendance, left_on="student_id", right_on="student_id", how="left")
            output_path = REPORTS_DIR / "department_report.csv"
            merged.to_csv(output_path, index=False)
            messagebox.showinfo("Success", f"Department report exported to {output_path}")
        else:
            messagebox.showwarning("No Data", "No attendance data is available yet.")

    def export_excel(self) -> None:
        """Export the current attendance records to Excel."""
        attendance = pd.DataFrame(get_all_attendance())
        if attendance.empty:
            messagebox.showwarning("No Data", "No attendance data is available yet.")
            return
        output_path = REPORTS_DIR / "attendance_report.xlsx"
        attendance.to_excel(output_path, index=False)
        messagebox.showinfo("Success", f"Excel report exported to {output_path}")
