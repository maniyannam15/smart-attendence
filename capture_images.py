"""Face dataset capture module."""

from __future__ import annotations

import os
import tkinter as tk
from tkinter import messagebox, ttk
from pathlib import Path

import cv2

from config import DATASET_DIR
from database import get_all_students
from utils import open_camera


class CaptureImagesWindow:
    """Capture a set of face images for a selected student."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Capture Images")
        self.root.geometry("500x220")

        ttk.Label(root, text="Capture Face Dataset", font=("Segoe UI", 16, "bold")).pack(pady=10)

        self.student_var = tk.StringVar()
        students = get_all_students()
        if not students:
            messagebox.showwarning("No Students", "Register at least one student before capturing images.")
            self.root.destroy()
            return

        student_names = [student["name"] for student in students]
        ttk.Label(root, text="Select Student").pack(pady=4)
        ttk.Combobox(root, textvariable=self.student_var, values=student_names, state="readonly", width=30).pack(pady=4)
        self.student_var.set(student_names[0])

        ttk.Button(root, text="Start Capture", command=self.start_capture).pack(pady=12)

    def start_capture(self) -> None:
        """Open webcam and capture 30 images for the selected student."""
        student_name = self.student_var.get().strip()
        if not student_name:
            messagebox.showwarning("Validation", "Please select a student.")
            return

        student_folder = DATASET_DIR / student_name.replace(" ", "_")
        student_folder.mkdir(parents=True, exist_ok=True)

        camera = open_camera()
        count = 0
        if camera is None or not camera.isOpened():
            messagebox.showerror("Camera Error", "Unable to open webcam. Please connect a camera or check permissions.")
            return

        cv2.namedWindow("Capture Images", cv2.WINDOW_NORMAL)
        try:
            while count < 30:
                ret, frame = camera.read()
                if not ret:
                    break

                cv2.putText(frame, "Press SPACE to capture", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                cv2.putText(frame, f"Captured: {count}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                cv2.imshow("Capture Images", frame)
                self.root.update_idletasks()
                key = cv2.waitKey(1) & 0xFF
                if key == ord("q"):
                    break
                if key == ord(" "):
                    image_path = student_folder / f"image_{count + 1}.jpg"
                    cv2.imwrite(str(image_path), frame)
                    count += 1
        finally:
            camera.release()
            cv2.destroyAllWindows()

        messagebox.showinfo("Success", f"Captured {count} images for {student_name}.")
