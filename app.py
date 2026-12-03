"""Application Streamlit de détection des maladies des feuilles."""

from datetime import datetime
import sqlite3
import sys
from pathlib import Path

import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_DIR))

from src.preprocessing import preprocess_image
from src.init_db import DEFAULT_DB, init_database, get_disease


@st.cache_resource
def load_model():
    import tensorflow as tf

    candidate_paths = [
        PROJECT_DIR / "models" / "best_model.keras",
        *sorted((PROJECT_DIR / "models").glob("*_best.keras")),
        *sorted((PROJECT_DIR / "models").glob("*.keras")),
    ]
    for model_path in candidate_paths:
        if model_path.exists():
            return tf.keras.models.load_model(model_path), model_path
    return None, None


@st.cache_resource
def load_class_names():
    import json

    class_names_path = PROJECT_DIR / "data" / "processed" / "class_names.json"
    if class_names_path.exists():
        with class_names_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    indices_path = PROJECT_DIR / "results" / "metrics" / "class_indices.json"
    if indices_path.exists():
        import json
        with indices_path.open("r", encoding="utf-8") as file:
            indices = json.load(file)
        return [name for name, index in sorted(indices.items(), key=lambda item: item[1])]
    return []


def log_prediction(db_path, image_name, predicted_class, confidence):
    with sqlite3.connect(db_path) as connection:
        connection.execute("""
            INSERT INTO prediction_history
                (date, image_name, predicted_class, confidence)
            VALUES (?, ?, ?, ?)
        """, (
            datetime.now().isoformat(timespec="seconds"),
            image_name,
            predicted_class,
            float(confidence),
        ))
        connection.commit()


st.set_page_config(page_title="Détection des maladies des plantes", page_icon="🪴", layout="wide")
st.markdown("# 🪴 Détection des maladies des feuilles")
st.caption("Application de démonstration — les résultats doivent être confirmés par un professionnel agricole.")

DB_PATH = init_database(DEFAULT_DB)
model, model_path = load_model()
class_names = load_class_names()

if model is None:
    st.error("Aucun modèle entraîné n’a été trouvé dans le dossier `models/`.")
    st.info("Exécutez les notebooks d’entraînement puis redémarrez l’application.")
    st.stop()

uploaded_file = st.file_uploader(
    "Importer une photographie de feuille",
    type=["jpg", "jpeg", "png", "bmp"],
)

if uploaded_file:
    col_image, col_result = st.columns([1, 1])

    with col_image:
        st.image(uploaded_file, caption="Image importée", use_container_width=True)

    with col_result:
        with st.spinner("Analyse en cours…"):
            import numpy as np

            image_array = preprocess_image(uploaded_file, target_size=(160, 160))
            probabilities = model.predict(image_array, verbose=0)[0]

        if len(probabilities) != len(class_names):
            st.error("Incohérence entre le nombre de classes du modèle et `class_names.json`.")
            st.stop()

        predicted_index = int(np.argmax(probabilities))
        predicted_class = class_names[predicted_index]
        confidence = float(probabilities[predicted_index])

        st.subheader("Résultat")
        st.metric("Classe prédite", predicted_class.replace("_", " "))
        st.progress(min(max(confidence, 0.0), 1.0))
        st.write(f"Confiance : **{confidence:.2%}**")
        if confidence < 0.50:
            st.warning("Confiance faible : cette image ressemble probablement à un cas hors du dataset entraîné. Faites vérifier la feuille par un spécialiste.")

        fiche = get_disease(DB_PATH, predicted_class)
        if fiche:
            st.markdown("## Fiche descriptive")
            st.markdown(f"**Plante :** {fiche['plant']}  ")
            st.markdown(f"**Maladie / état :** {fiche['name']}")
            st.markdown("### Symptômes")
            st.write(fiche["symptoms"])
            st.markdown("### Causes probables")
            st.write(fiche["causes"])
            st.markdown("### Prévention")
            st.write(fiche["prevention"])
            st.markdown("### Traitement / conduite à tenir")
            st.write(fiche["treatment"])

        log_prediction(DB_PATH, uploaded_file.name, predicted_class, confidence)

    with st.expander("Voir les scores des autres classes"):
        scores = {
            class_names[index].replace("_", " "): float(probability)
            for index, probability in enumerate(probabilities)
        }
        st.bar_chart(dict(sorted(scores.items(), key=lambda item: item[1], reverse=True)))

with st.sidebar:
    st.header("À propos")
    st.write("Modèle chargé :")
    st.code(model_path.name if model_path else "Aucun modèle")
    st.write("Le système utilise TensorFlow CPU et SQLite.")

    with sqlite3.connect(DB_PATH) as connection:
        count = connection.execute("SELECT COUNT(*) FROM prediction_history").fetchone()[0]
    st.metric("Prédictions enregistrées", count)
