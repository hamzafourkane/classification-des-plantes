"""Chargement centralisé du meilleur modèle disponible."""

from pathlib import Path
import tensorflow as tf


def load_best_model(project_dir):
    project_dir = Path(project_dir)
    model_dir = project_dir / "models"

    candidates = [model_dir / "best_model.keras"]
    candidates.extend(sorted(model_dir.glob("*_best.keras")))
    candidates.extend(sorted(model_dir.glob("*.keras")))

    for candidate in candidates:
        if candidate.exists():
            return tf.keras.models.load_model(candidate), candidate
    return None, None
