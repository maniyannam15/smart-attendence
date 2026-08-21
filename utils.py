"""Utility helpers for the Smart Attendance System."""

from __future__ import annotations

import hashlib
import json
import os
import re
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Dict

import cv2

from config import SETTINGS_PATH


def ensure_directories() -> None:
    """Create required folders if they do not already exist."""
    for path in [SETTINGS_PATH.parent]:
        path.mkdir(parents=True, exist_ok=True)


def generate_student_id() -> str:
    """Create a unique student ID."""
    return f"STU{uuid.uuid4().hex[:6].upper()}"


def hash_password(password: str) -> str:
    """Return a SHA-256 hash of the provided password."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def verify_password(password: str, hashed: str) -> bool:
    """Validate a password against a stored hash."""
    return hash_password(password) == hashed


def validate_email(email: str) -> bool:
    """Validate email format."""
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email))


def validate_phone(phone: str) -> bool:
    """Validate phone format."""
    return bool(re.fullmatch(r"\+?[0-9]{10,15}", phone))


def get_current_date() -> str:
    """Return the current date as YYYY-MM-DD."""
    return datetime.now().strftime("%Y-%m-%d")


def get_current_time() -> str:
    """Return the current time as HH:MM:SS."""
    return datetime.now().strftime("%H:%M:%S")


def open_camera(camera_id: int | None = None):
    """Open a webcam using a few common Windows-friendly camera backends and indices."""
    candidates = []
    if camera_id is not None:
        candidates.append(camera_id)
    else:
        candidates.extend([0, 1, 2])

    backend_list = []
    if hasattr(cv2, "CAP_DSHOW"):
        backend_list.append(cv2.CAP_DSHOW)
    if hasattr(cv2, "CAP_MSMF"):
        backend_list.append(cv2.CAP_MSMF)
    backend_list.append(cv2.CAP_ANY)

    for index in candidates:
        for backend in backend_list:
            try:
                cap = cv2.VideoCapture(index, backend)
            except Exception:
                continue
            if cap.isOpened():
                cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                return cap
            cap.release()
    return None


def extract_feature_vector(image_path: str | os.PathLike[str]) -> list[float]:
    """Create a lightweight grayscale feature vector from an image for fallback matching."""
    image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
    if image is None:
        return []
    resized = cv2.resize(image, (64, 64))
    return (resized.flatten() / 255.0).tolist()


def load_settings() -> Dict[str, Any]:
    """Load user settings from a JSON file."""
    ensure_directories()
    if not SETTINGS_PATH.exists():
        return {
            "camera_id": 0,
            "attendance_time": "09:00",
            "theme": "light",
        }
    with open(SETTINGS_PATH, "r", encoding="utf-8") as handle:
        return json.load(handle)


def save_settings(settings: Dict[str, Any]) -> None:
    """Persist settings to disk."""
    ensure_directories()
    with open(SETTINGS_PATH, "w", encoding="utf-8") as handle:
        json.dump(settings, handle, indent=2)
