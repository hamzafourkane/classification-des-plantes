# Trame de rapport — 20 à 30 pages

## 1. Page de garde et résumé
- Sujet, auteur, établissement, encadrant, date
- Résumé en français et mots-clés

## 2. Introduction
- Contexte agricole, enjeux économiques et sanitaires
- Problématique de diagnostic à partir d’une image
- Objectifs général et spécifiques

## 3. Revue de littérature
- Classification d’images et réseaux convolutifs
- Transfer Learning
- MobileNetV2, EfficientNetB0 et ResNet50
- PlantVillage et limites des datasets publics
- Grad-CAM et explicabilité

## 4. Contexte matériel et contraintes
- AMD Ryzen 5 3500U, 8 Go RAM, exécution CPU
- Choix de 224 × 224, batch 16, 10–20 epochs
- Impact sur les architectures et optimisations

## 5. Méthodologie
- Acquisition Kaggle PlantVillage
- Filtrage Tomate/Pomme de terre/Vigne
- Nettoyage, split 70/15/15 avec seed 42
- Prétraitement et augmentation
- Architectures, feature extraction et fine-tuning
- Callbacks, métriques et benchmark CPU

## 6. Base de données locale
- Justification de SQLite
- Schémas `disease_fiches` et `prediction_history`
- Initialisation automatique

## 7. Implémentation
- Organisation VS Code
- Pipeline de données
- Code TensorFlow
- Application Streamlit

## 8. Résultats
- Statistiques du dataset
- Tableau des expérimentations
- Courbes d’apprentissage
- Matrice de confusion
- Précision, rappel et F1-score
- Latence, débit et nombre de paramètres

## 9. Discussion
- Comparaison des modèles
- Feature extraction contre fine-tuning
- Erreurs fréquentes
- Génération artificielle des exemples
- Biais de fond, éclairement et angle
- Limites CPU et mémoire

## 10. Déploiement
- Installation Windows
- Lancement Streamlit
- Exemple d’utilisation
- Export ONNX/TFLite éventuel

## 11. Aspects éthiques
- Usage non substitutif à l’avis d’un professionnel
- Confidentialité des images
- Transparence sur la confiance
- Risques de faux positifs/négatifs
- Non-discrimination culturelle et agronomique

## 12. Conclusion et perspectives
- Synthèse des performances
- Améliorations futures
- Dataset terrain et détection multi-maladies
- Optimisation Edge

## Annexes
- Table des classes
- Hyperparamètres
- Captures d’écran
- Journal des exécutions
- Références bibliographiques
