"""Model training module for face embeddings."""

from __future__ import annotations

import os
import pickle
from pathlib import Path
from typing import Dict, List, Tuple

from config import DATASET_DIR, FACE_ENCODINGS_PATH
from utils import extract_feature_vector

try:
    import face_recognition
except ImportError:  # pragma: no cover - optional dependency
    face_recognition = None


def train_model() -> Tuple[bool, int, str]:
    """Create face embeddings for every student image folder."""
    if not DATASET_DIR.exists():
        return False, 0, "Dataset directory does not exist."

    student_dirs = [path for path in DATASET_DIR.iterdir() if path.is_dir()]
    if not student_dirs:
        return False, 0, "No student folders found in the dataset directory."

    encodings: List[Dict[str, object]] = []

    for student_dir in student_dirs:
        student_name = student_dir.name
        image_files = sorted(student_dir.glob("*.jpg")) + sorted(student_dir.glob("*.jpeg")) + sorted(student_dir.glob("*.png"))
        if not image_files:
            continue

        student_encodings = []
        for image_file in image_files:
            try:
                if face_recognition is not None:
                    image = face_recognition.load_image_file(str(image_file))
                    found_encodings = face_recognition.face_encodings(image)
                    if found_encodings:
                        student_encodings.append(found_encodings[0])
                else:
                    vector = extract_feature_vector(image_file)
                    if vector:
                        student_encodings.append(vector)
            except Exception:
                continue
        if student_encodings:
            encodings.append({"student_name": student_name, "encodings": student_encodings})

    with open(FACE_ENCODINGS_PATH, "wb") as handle:
        pickle.dump(encodings, handle)

    return True, len(encodings), f"Training completed for {len(encodings)} students."
