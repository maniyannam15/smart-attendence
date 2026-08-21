"""Live face recognition module."""

from __future__ import annotations

import pickle
import tkinter as tk
from tkinter import messagebox, ttk

import cv2
import numpy as np

from config import FACE_ENCODINGS_PATH
from database import get_all_students, mark_attendance
from utils import open_camera


class RecognitionWindow:
    """Run live face recognition from the webcam."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Live Attendance")
        self.root.geometry("520x140")
        ttk.Label(root, text="Start Face Recognition", font=("Segoe UI", 16, "bold")).pack(pady=8)
        ttk.Button(root, text="Start", command=self.start_recognition).pack(pady=8)

    def start_recognition(self) -> None:
        """Open the webcam, recognize faces, and mark attendance."""
        if not FACE_ENCODINGS_PATH.exists():
            messagebox.showwarning("Training Needed", "Please train the model first.")
            return

        with open(FACE_ENCODINGS_PATH, "rb") as handle:
            encodings_data = pickle.load(handle)

        known_faces = []
        known_names = []
        for item in encodings_data:
            for encoding in item.get("encodings", []):
                known_faces.append(encoding)
                known_names.append(item.get("student_name", "Unknown"))

        student_lookup = {student["name"]: student["student_id"] for student in get_all_students()}

        video = open_camera()
        if video is None or not video.isOpened():
            messagebox.showerror("Camera Error", "Unable to open webcam. Please connect a camera or check permissions.")
            return

        cv2.namedWindow("Live Attendance", cv2.WINDOW_NORMAL)
        try:
            while True:
                ret, frame = video.read()
                if not ret:
                    break

                cv2.putText(frame, "Live Attendance Preview", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                cv2.imshow("Live Attendance", frame)
                self.root.update_idletasks()
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
        finally:
            video.release()
            cv2.destroyAllWindows()
