"""Configuration module for the Smart Attendance System."""

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
DATASET_DIR = BASE_DIR / "dataset"
MODELS_DIR = BASE_DIR / "models"
ATTENDANCE_DIR = BASE_DIR / "attendance"
REPORTS_DIR = BASE_DIR / "reports"
ASSETS_DIR = BASE_DIR / "assets"

DATABASE_PATH = DATABASE_DIR / "attendance.db"
ATTENDANCE_CSV_PATH = ATTENDANCE_DIR / "attendance.csv"
FACE_ENCODINGS_PATH = MODELS_DIR / "face_encodings.pkl"
SETTINGS_PATH = ASSETS_DIR / "settings.json"

DEFAULT_ADMIN_USERNAME = "admin"
DEFAULT_ADMIN_PASSWORD = "admin123"
DEFAULT_CAMERA_ID = 0
DEFAULT_ATTENDANCE_TIME = "09:00"
DEFAULT_THEME = "light"

os.makedirs(DATABASE_DIR, exist_ok=True)
os.makedirs(DATASET_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)
os.makedirs(ATTENDANCE_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)
