# Détection des maladies des plantes

Projet Deep Learning de classification des feuilles de **tomate**, **pomme de terre** et **poivron** à partir du dataset PlantVillage. Le pipeline utilise TensorFlow CPU, MobileNetV2, une interface Streamlit et une base SQLite locale.

## Reproduire une prédiction

Les [indices de classes](results/metrics/class_indices.json) indiquent les libellés du modèle. Les poids entraînés et les images doivent être produits localement avec les notebooks ci-dessous.

Après entraînement, lancez `python test_predictions.py` à la racine. Le script affiche un exemple par classe disponible avec sa prédiction et son score. Ce contrôle rapide complète l’évaluation sur le jeu de test. Le score d’une image ne mesure pas la précision globale.

## Fonctionnalités

- Prétraitement et découpage reproductible Train/Validation/Test
- Data augmentation légère
- Transfer Learning avec MobileNetV2
- Comparaison avec EfficientNetB0
- Feature extraction et fine-tuning partiel
- Métriques, matrice de confusion, latence CPU et Grad-CAM
- Application Streamlit avec confiance, fiche maladie et historique
- Fiches stockées automatiquement dans SQLite

## Arborescence

```text
projet_Plantes/
├── .vscode/
├── data/
│   ├── raw/
│   ├── processed/
│   └── diseases.db
├── notebooks/
│   ├── 01_data_preparation.ipynb
│   ├── 02_training_comparison.ipynb
│   └── 03_evaluation_xai.ipynb
├── models/
├── results/
│   ├── figures/
│   └── metrics/
├── src/
│   ├── disease_info.py
│   ├── preprocessing.py
│   ├── init_db.py
│   └── model_loader.py
├── app.py
├── LIVRABLE_RAPPORT.md
├── SOUTENANCE_15MIN.md
├── requirements.txt
└── README.md
```

## Prérequis

- Windows 11 Pro 64-bit
- Python 3.11 recommandé
- AMD Ryzen 5 3500U ou CPU comparable
- 8 Go de RAM
- Aucun GPU CUDA requis

## Installation sous VS Code

Ouvrir le dossier du projet puis exécuter dans PowerShell :

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
python -m ipykernel install --user --name plant-village-cpu --display-name "Python (PlantVillage CPU)"
```

Sélectionner ensuite l’interpréteur `.venv\Scripts\python.exe` avec `Ctrl+Shift+P` puis `Python: Select Interpreter`. Pour les notebooks, sélectionner le noyau `Python (PlantVillage CPU)`.

Si Windows bloque l’environnement virtuel :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Préparation des données

1. Télécharger PlantVillage depuis Kaggle.
2. Placer les classes dans `data/raw/` ou décompresser la base directement dedans.
3. Exécuter `notebooks/01_data_preparation.ipynb` dans son intégralité.
4. Vérifier `data/processed/train`, `val` et `test` ainsi que `class_names.json`.

Configuration Kaggle facultative :

```powershell
kaggle datasets download -d emmarex/plantdisease -p data/raw --unzip
```

## Entraînement

Exécuter `notebooks/02_training_comparison.ipynb`.

Paramètres par défaut :

- Taille : 224 × 224
- Batch : 16
- Feature extraction : 12 epochs
- Fine-tuning : 8 epochs
- EarlyStopping : patience 5
- ReduceLROnPlateau
- Seed : 42
- Modèle principal : MobileNetV2
- Modèle comparatif : EfficientNetB0

Les modèles sont enregistrés dans `models/` et les courbes dans `results/figures/`.

## Évaluation

Exécuter `notebooks/03_evaluation_xai.ipynb` pour générer :

- Accuracy
- Precision, Recall et F1-score
- Rapport de classification
- Matrice de confusion
- Temps d’inférence CPU
- Débit d’inférence
- Fiche du modèle retenu

Les fichiers CSV sont enregistrés dans `results/metrics/`.

## Application Streamlit

Après l’entraînement :

```powershell
streamlit run app.py
```

L’application est accessible à l’adresse affichée dans le terminal, généralement `http://localhost:8501`.

Une configuration de lancement VS Code est disponible dans `.vscode/launch.json` : choisir `Lancer Streamlit` puis exécuter.

## Base SQLite

`src/init_db.py` crée automatiquement :

- `disease_fiches` : noms, symptômes, causes, prévention et traitements
- `prediction_history` : date, nom d’image, classe prédite et confiance

Exécuter directement l’initialisation :

```powershell
python -m src.init_db
```

## Vérification TensorFlow CPU

```powershell
python -c "import tensorflow as tf; print(tf.__version__); print(tf.config.list_physical_devices())"
```

## Livrables complémentaires

- `LIVRABLE_RAPPORT.md` : trame détaillée du rapport 20–30 pages
- `SOUTENANCE_15MIN.md` : plan des 15 minutes de présentation

## Limites

Cette application constitue un outil pédagogique d’aide au diagnostic. Une prédiction ne remplace pas un diagnostic agronomique professionnel. Les traitements doivent respecter les règles locales et les autorisations sanitaires applicables.
