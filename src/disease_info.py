"""Fiches descriptives des maladies prises en charge."""

DISEASES = {
    "Tomato_Bacterial_spot": {
        "plant": "Tomate", "name": "Tache bactérienne", "symptoms": "Petites taches huileuses brunâtres entourées d’un halo jaune.",
        "causes": "Bactérie Xanthomonas propagée par l’humidité, les éclaboussures et le matériel contaminé.",
        "prevention": "Éviter l’arrosage aérien, désinfecter les outils, retirer les plants infectés et privilégier des variétés résistantes.",
        "treatment": "Consulter un spécialiste agricole; retirer les feuilles touchées et appliquer uniquement un traitement homologué.",
    },
    "Tomato_Early_blight": {
        "plant": "Tomate", "name": "Alternariose", "symptoms": "Taches concentriques brun foncé ressemblant à des cernes.",
        "causes": "Champignon Alternaria solani favorisé par chaleur, humidité et feuilles mouillées.",
        "prevention": "Rotation des cultures, paillage, espacement des plants et retrait des feuilles basses.",
        "treatment": "Éliminer les parties atteintes; utiliser un fongicide homologué selon les recommandations locales.",
    },
    "Tomato_Late_blight": {
        "plant": "Tomate", "name": "Mildiou", "symptoms": "Taches irrégulières vert sombre ou brunâtres et duvet blanchâtre sous les feuilles.",
        "causes": "Oomycète Phytophthora infestans favorisé par humidité prolongée et fraîcheur.",
        "prevention": "Cultiver des variétés résistantes, éviter les arrosages aériens et surveiller rapidement après la pluie.",
        "treatment": "Retirer les plants fortement atteints et appliquer un traitement homologué dès les premiers signes.",
    },
    "Tomato_Leaf_Mold": {
        "plant": "Tomate", "name": "Cladosporiose", "symptoms": "Taches jaunes sur le dessus des feuilles, moisissure olive sous les feuilles.",
        "causes": "Champignon Passalora fulva favorisé par serre humide et mauvaise ventilation.",
        "prevention": "Aérer les serres, réduire l’humidité et éviter les projections d’eau.",
        "treatment": "Élaguer les feuilles touchées et utiliser un fongicide homologué si nécessaire.",
    },
    "Tomato_Septoria_leaf_spot": {
        "plant": "Tomate", "name": "Septoriose", "symptoms": "Petites taches circulaires grises ou brunes avec centres plus clairs.",
        "causes": "Champignon Septoria lycopersici propagé par humidité et éclaboussures.",
        "prevention": "Paillage, arrosage au pied, rotation et retrait des feuilles infectées.",
        "treatment": "Détruire les déchets infectés et appliquer un traitement agricole approprié.",
    },
    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "plant": "Tomate", "name": "Araignée rouge", "symptoms": "Feuilles pâles ou jaunies, fines toiles et piqûres ponctuelles.",
        "causes": "Acariens Tetranychus urticae, souvent prolifiques par temps chaud et sec.",
        "prevention": "Surveiller les feuilles, maintenir une bonne hygrométrie et favoriser les auxiliaires naturels.",
        "treatment": "Retirer les parties touchées et utiliser un acaricide homologué en respectant les doses.",
    },
    "Tomato_Target_Spot": {
        "plant": "Tomate", "name": "Tache cible", "symptoms": "Taches brun foncé concentriques pouvant entraîner un dessèchement foliaire.",
        "causes": "Champignon Corynespora cassiicola favorisé par humidité élevée.",
        "prevention": "Aérer la culture, retirer les feuilles infectées et éviter l’humidité prolongée.",
        "treatment": "Éliminer les feuilles atteintes et demander conseil pour un fongicide homologué.",
    },
    "Tomato_Tomato_YellowLeaf__Curl_Virus": {
        "plant": "Tomate", "name": "Virus jaune en cuillère", "symptoms": "Feuilles jaunes, crispées, déformées et nanisme de la plante.",
        "causes": "Virus TYLCV transmis principalement par les aleurodes.",
        "prevention": "Variétés résistantes, filets antiparasitaires, lutte contre les aleurodes et plants indemnes.",
        "treatment": "Aucun traitement curatif fiable: retirer et détruire les plants infectés.",
    },
    "Tomato_Tomato_mosaic_virus": {
        "plant": "Tomate", "name": "Virus de la mosaïque", "symptoms": "Mosaïque jaune-vert, feuilles déformées et croissance irrégulière.",
        "causes": "Virus transmis par outils, manipulation et graines contaminées.",
        "prevention": "Désinfecter les outils, laver les mains et retirer les plants infectés.",
        "treatment": "Aucun traitement curatif; isolation et élimination des plants malades.",
    },
    "Tomato_healthy": {
        "plant": "Tomate", "name": "Feuille saine", "symptoms": "Feuillage vert homogène, sans tache ni déformation visible.",
        "causes": "Absence de signe compatible avec une maladie du dataset.",
        "prevention": "Arrosage adapté, fertilisation équilibrée, rotation et surveillance régulière.",
        "treatment": "Aucun traitement nécessaire si l’observation est confirmée.",
    },
    "Potato_Early_blight": {
        "plant": "Pomme de terre", "name": "Alternariose", "symptoms": "Taches brunes concentriques sur les feuilles âgées.",
        "causes": "Alternaria solani favorisé par chaleur, sécheresse alternant avec humidité.",
        "prevention": "Rotation, irrigation régulière, paillage et variétés résistantes.",
        "treatment": "Retirer les folioles atteintes; utiliser un fongicide homologué si nécessaire.",
    },
    "Potato_Late_blight": {
        "plant": "Pomme de terre", "name": "Mildiou", "symptoms": "Taches huileuses brunâtres, parfois avec duvet blanc sur la face inférieure.",
        "causes": "Phytophthora infestans favorisé par temps frais et humide.",
        "prevention": "Buttage, semences saines, surveillance météo et variétés résistantes.",
        "treatment": "Détruire les foyers sévères et appliquer une protection homologuée rapidement.",
    },
    "Potato_healthy": {
        "plant": "Pomme de terre", "name": "Feuille saine", "symptoms": "Feuilles vertes sans lésion, moisissure ou décoloration anormale.",
        "causes": "Absence de signe compatible avec une maladie du dataset.",
        "prevention": "Semences certifiées, rotation, irrigation au pied et surveillance.",
        "treatment": "Aucun traitement nécessaire.",
    },
    "Grape_Black_rot": {
        "plant": "Vigne", "name": "Pourriture noire", "symptoms": "Taches brunes arrondies devenant noires avec petits points pycniques.",
        "causes": "Champignon Guignardia bidwellii favorisé par pluie et humidité.",
        "prevention": "Retirer les feuilles mortes, aérer la végétation et utiliser des variétés résistantes.",
        "treatment": "Éliminer les organes infectés et appliquer un fongicide homologué au bon stade.",
    },
    "Grape_Esca_(Black_Measles)": {
        "plant": "Vigne", "name": "Esca", "symptoms": "Rayures foliaires rouges/brunes ou jaunes, décoloration réticulaire.",
        "causes": "Complexe de champignons associés aux plaies de taille et au vieillissement du bois.",
        "prevention": "Éviter les blessures, désinfecter les outils et retirer les bois sévèrement atteints.",
        "treatment": "Pas de traitement curatif simple; gestion de la parcelle et suivi agronomique.",
    },
    "Grape_Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "plant": "Vigne", "name": "Isariopsis", "symptoms": "Taches angulaires rougeâtres ou brunes se regroupant sur les feuilles.",
        "causes": "Champignon Pseudocercospora vitis favorisé par humidité prolongée.",
        "prevention": "Aération du feuillage, retrait des feuilles infectées et surveillance.",
        "treatment": "Traiter uniquement avec un produit homologué et adapté à la vigne.",
    },
    "Grape_healthy": {
        "plant": "Vigne", "name": "Feuille saine", "symptoms": "Feuille verte, régulière, sans tache ni altération visible.",
        "causes": "Absence de signe compatible avec une maladie du dataset.",
        "prevention": "Taillage sanitaire, aération, fertilisation équilibrée et surveillance.",
        "treatment": "Aucun traitement nécessaire.",
    },
    "Pepper__bell___Bacterial_spot": {
        "plant": "Poivron", "name": "Tache bactérienne", "symptoms": "Petites taches humides devenant brun foncé, parfois entourées d’un halo jaune.",
        "causes": "Bactérie Xanthomonas propagée par humidité, pluie, éclaboussures et outils contaminés.",
        "prevention": "Utiliser des semences saines, éviter l’arrosage aérien, désinfecter les outils et retirer les plants atteints.",
        "treatment": "Éliminer les feuilles infectées et consulter un spécialiste pour un traitement homologué.",
    },
    "Pepper__bell___healthy": {
        "plant": "Poivron", "name": "Feuille saine", "symptoms": "Feuilles vertes, régulières, sans tache ni moisissure visible.",
        "causes": "Absence de signe compatible avec une maladie du dataset.",
        "prevention": "Maintenir une irrigation adaptée, une bonne circulation d’air et surveiller régulièrement.",
        "treatment": "Aucun traitement nécessaire.",
    },
}


def get_disease_info(class_name):
    """Retourne une fiche ou une fiche générique sécurisée."""
    if class_name in DISEASES:
        return DISEASES[class_name]
    return {
        "plant": "Inconnu", "name": class_name.replace("_", " "),
        "symptoms": "Informations détaillées non disponibles pour cette classe.",
        "causes": "À confirmer par une expertise agricole.",
        "prevention": "Isoler la feuille concernée et surveiller son évolution.",
        "treatment": "Consulter un professionnel agricole avant toute intervention.",
    }
