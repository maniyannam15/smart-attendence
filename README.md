# Smart Attendance System using Face Recognition

## Overview
This project is a desktop-based smart attendance system that uses facial recognition via webcam to recognize students and record attendance automatically.

## Features
- Student registration with validation
- Face dataset collection from webcam
- Face embedding training
- Live recognition and attendance marking
- SQLite-backed storage
- Dashboard summary
- Reports and export to CSV/Excel

## Project Structure
- app.py: Main GUI application
- database.py: SQLite access layer
- register_student.py: Student registration form
- capture_images.py: Dataset collection from webcam
- train_model.py: Trains face embeddings
- recognize.py: Live recognition and attendance marking
- attendance.py: Attendance history UI
- report.py: Reports and export
- utils.py: Shared helpers

## Installation
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python app.py
   ```

## Notes
- The recognition flow uses a lightweight placeholder matching approach and can be upgraded to full face_recognition embeddings if the environment supports dlib.
- Ensure your webcam is available when capturing images or running recognition.
