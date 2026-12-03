# Plan de soutenance — 15 minutes

## Slide 1 — Titre (30 s)
- Nom du projet, équipe, formation, date

## Slide 2 — Problématique (45 s)
- Diagnostic tardif des maladies des feuilles
- Besoin d’un outil rapide et accessible

## Slide 3 — Objectifs (45 s)
- Pipeline complet : données, modèle, évaluation, application
- Classes PlantVillage ciblées

## Slide 4 — Dataset (1 min)
- PlantVillage
- Tomate, pomme de terre, vigne
- Split 70/15/15, seed 42

## Slide 5 — Prétraitement (1 min)
- Redimensionnement 224 × 224
- Nettoyage, normalisation
- Augmentation légère

## Slide 6 — Méthodologie (1 min)
- MobileNetV2 principal
- EfficientNetB0 comparatif
- Feature extraction et fine-tuning

## Slide 7 — Contraintes matérielles (1 min)
- CPU AMD, 8 Go RAM
- Batch 16, early stopping, peu d’epochs
- Pas de CUDA

## Slide 8 — Entraînement (1 min)
- Optimiseur Adam
- Callbacks
- Learning rate initial puis faible en fine-tuning

## Slide 9 — Résultats globaux (1 min 30)
- Accuracy test
- Comparaison macro precision/recall/F1
- Présenter uniquement les valeurs mesurées

## Slide 10 — Matrice de confusion (1 min)
- Classements réussis
- Confusions principales

## Slide 11 — Latence CPU (1 min)
- Temps moyen d’inférence
- Nombre de paramètres
- Débit images/seconde

## Slide 12 — Grad-CAM (1 min)
- Zones visuelles utilisées par le modèle
- Explication ou limite si non disponible

## Slide 13 — Application (1 min 30)
- Upload Streamlit
- Classe, confiance, fiche maladie
- SQLite et historique

## Slide 14 — Limites et éthique (1 min)
- Faux positifs/négatifs
- Usage professionnel obligatoire
- Données et conditions de terrain

## Slide 15 — Conclusion (45 s)
- Résultat principal
- Modèle retenu
- Perspectives : données terrain, TFLite/ONNX

## Discours clés
- « Nous avons conçu un pipeline reproductible adapté à un ordinateur sans GPU. »
- « La mesure finale est effectuée sur le jeu test, jamais utilisé pendant l’entraînement. »
- « Le score de confiance n’est pas une certitude clinique. »
- « La solution aide au diagnostic mais ne remplace pas un expert. »
