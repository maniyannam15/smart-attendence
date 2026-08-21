"""Bootstrap script for creating the SQLite database and tables."""

from database import initialize_database


if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully.")
