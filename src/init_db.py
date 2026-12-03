"""Initialisation SQLite locale pour les fiches maladies et l’historique."""

import sqlite3
from pathlib import Path

from .disease_info import DISEASES


PROJECT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DB = PROJECT_DIR / "data" / "diseases.db"


def init_database(db_path=DEFAULT_DB):
    db_path = Path(db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as connection:
        connection.executescript("""
        CREATE TABLE IF NOT EXISTS disease_fiches (
            class_name TEXT PRIMARY KEY,
            plant_name TEXT NOT NULL,
            disease_name TEXT NOT NULL,
            symptoms TEXT,
            causes TEXT,
            prevention TEXT,
            treatment TEXT
        );

        CREATE TABLE IF NOT EXISTS prediction_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            image_name TEXT,
            predicted_class TEXT NOT NULL,
            confidence REAL NOT NULL
        );
        """)

        for class_name, fiche in DISEASES.items():
            connection.execute("""
                INSERT INTO disease_fiches
                    (class_name, plant_name, disease_name, symptoms, causes, prevention, treatment)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(class_name) DO UPDATE SET
                    plant_name=excluded.plant_name,
                    disease_name=excluded.disease_name,
                    symptoms=excluded.symptoms,
                    causes=excluded.causes,
                    prevention=excluded.prevention,
                    treatment=excluded.treatment
            """, (
                class_name, fiche["plant"], fiche["name"], fiche["symptoms"],
                fiche["causes"], fiche["prevention"], fiche["treatment"],
            ))
        connection.commit()
    return db_path


def get_disease(db_path, class_name):
    with sqlite3.connect(db_path) as connection:
        row = connection.execute("""
            SELECT class_name, plant_name, disease_name, symptoms, causes, prevention, treatment
            FROM disease_fiches WHERE class_name = ?
        """, (class_name,)).fetchone()
    if not row:
        return None
    return dict(zip(
        ("class_name", "plant", "name", "symptoms", "causes", "prevention", "treatment"),
        row,
    ))


if __name__ == "__main__":
    print(init_database())
