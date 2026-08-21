"""Database helpers for the Smart Attendance System."""

from __future__ import annotations

import os
import sqlite3
from typing import Any, Dict, List, Optional

from config import DATABASE_PATH, DEFAULT_ADMIN_PASSWORD, DEFAULT_ADMIN_USERNAME
from utils import hash_password, get_current_date, get_current_time


def get_connection() -> sqlite3.Connection:
    """Create a SQLite database connection."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database() -> None:
    """Create required tables and seed default admin account."""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.executescript(
            """
            CREATE TABLE IF NOT EXISTS students (
                student_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                year TEXT NOT NULL,
                section TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL,
                photo_path TEXT
            );

            CREATE TABLE IF NOT EXISTS attendance (
                attendance_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                name TEXT NOT NULL,
                date TEXT NOT NULL,
                time TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Present'
            );

            CREATE TABLE IF NOT EXISTS admins (
                username TEXT PRIMARY KEY,
                password TEXT NOT NULL
            );
            """
        )
        connection.commit()

        # Seed the default administrator account if it does not exist.
        cursor.execute("SELECT 1 FROM admins WHERE username = ?", (DEFAULT_ADMIN_USERNAME,))
        if cursor.fetchone() is None:
            cursor.execute(
                "INSERT INTO admins (username, password) VALUES (?, ?)",
                (DEFAULT_ADMIN_USERNAME, hash_password(DEFAULT_ADMIN_PASSWORD)),
            )
            connection.commit()
    finally:
        connection.close()


def create_student(student: Dict[str, Any]) -> bool:
    """Insert a new student record into the database."""
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            INSERT INTO students (student_id, name, department, year, section, email, phone, photo_path)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                student["student_id"],
                student["name"],
                student["department"],
                student["year"],
                student["section"],
                student["email"],
                student["phone"],
                student.get("photo_path", ""),
            ),
        )
        connection.commit()
        return True
    except sqlite3.Error:
        connection.rollback()
        return False
    finally:
        connection.close()


def get_all_students() -> List[Dict[str, Any]]:
    """Return all registered students."""
    connection = get_connection()
    try:
        rows = connection.execute("SELECT * FROM students ORDER BY name").fetchall()
        return [dict(row) for row in rows]
    finally:
        connection.close()


def get_student_by_id(student_id: str) -> Optional[Dict[str, Any]]:
    """Fetch a student by their student ID."""
    connection = get_connection()
    try:
        row = connection.execute("SELECT * FROM students WHERE student_id = ?", (student_id,)).fetchone()
        return dict(row) if row else None
    finally:
        connection.close()


def verify_admin(username: str, password: str) -> bool:
    """Validate admin login credentials."""
    connection = get_connection()
    try:
        row = connection.execute("SELECT password FROM admins WHERE username = ?", (username,)).fetchone()
        if row is None:
            return False
        return row["password"] == hash_password(password)
    finally:
        connection.close()


def mark_attendance(student_id: str, name: str, status: str = "Present") -> bool:
    """Mark attendance for the current date, avoiding duplicate entries."""
    today = get_current_date()
    connection = get_connection()
    try:
        existing = connection.execute(
            "SELECT 1 FROM attendance WHERE student_id = ? AND date = ?",
            (student_id, today),
        ).fetchone()
        if existing:
            return False
        connection.execute(
            "INSERT INTO attendance (student_id, name, date, time, status) VALUES (?, ?, ?, ?, ?)",
            (student_id, name, today, get_current_time(), status),
        )
        connection.commit()
        return True
    except sqlite3.Error:
        connection.rollback()
        return False
    finally:
        connection.close()


def get_todays_attendance() -> List[Dict[str, Any]]:
    """Return today's attendance records."""
    connection = get_connection()
    try:
        rows = connection.execute(
            "SELECT * FROM attendance WHERE date = ? ORDER BY time",
            (get_current_date(),),
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        connection.close()


def get_all_attendance() -> List[Dict[str, Any]]:
    """Return all attended records."""
    connection = get_connection()
    try:
        rows = connection.execute("SELECT * FROM attendance ORDER BY date DESC, time DESC").fetchall()
        return [dict(row) for row in rows]
    finally:
        connection.close()


def get_absent_students() -> List[Dict[str, Any]]:
    """Return students without attendance for today."""
    students = get_all_students()
    present_ids = {row["student_id"] for row in get_todays_attendance()}
    return [student for student in students if student["student_id"] not in present_ids]


def backup_database(backup_path: str) -> bool:
    """Create a backup copy of the SQLite database."""
    try:
        import shutil

        shutil.copy2(DATABASE_PATH, backup_path)
        return True
    except Exception:
        return False
