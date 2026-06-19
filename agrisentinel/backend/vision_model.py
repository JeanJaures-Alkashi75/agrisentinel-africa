"""
Module de Vision par Ordinateur - AgriSentinel Africa
=======================================================

Ce module fournit le moteur de diagnostic visuel des cultures.

ARCHITECTURE PRODUCTION (cible) :
----------------------------------
En production, ce module chargerait un modèle CNN (ex: EfficientNet-B0
ou MobileNetV3 via transfer learning) fine-tuné sur un dataset de
maladies de cultures africaines (base PlantVillage étendue avec
images locales : cacao, manioc, maïs, igname, etc.).
Le pipeline d'entraînement complet est fourni dans `training_script.py`.

IMPLÉMENTATION DU PROTOTYPE :
-------------------------------
Faute de GPU et de dataset volumineux dans cet environnement de
prototypage, ce module implémente un moteur de diagnostic FONCTIONNEL
basé sur l'extraction de caractéristiques visuelles classiques
(distribution des couleurs, détection de taches/zones anormales,
texture) combinée à un système de règles agronomiques.

Cette approche reproduit le COMPORTEMENT et l'INTERFACE (entrée image
-> sortie diagnostic structuré) d'un modèle CNN, ce qui permet de
démontrer l'architecture complète du système end-to-end. Le
remplacement par le CNN entraîné ne nécessite aucun changement de
l'API ou du frontend : seule la fonction `analyze_image()` serait
substituée par un appel `model.predict()`.
"""

import numpy as np
from PIL import Image
import io

# -------------------------------------------------------------------------
# Base de connaissances agronomiques
# Chaque "classe" correspond à une sortie possible du futur modèle CNN
# entraîné sur PlantVillage + données locales.
# -------------------------------------------------------------------------

DISEASE_CLASSES = {
    "feuille_saine": {
        "label": "Feuille saine",
        "severity": "aucune",
        "recommendation": (
            "Aucune anomalie détectée. Poursuivez la surveillance "
            "régulière de la parcelle."
        ),
    },
    "mildiou": {
        "label": "Mildiou (maladie fongique)",
        "severity": "élevée",
        "recommendation": (
            "Risque élevé de propagation par temps humide. Appliquez un "
            "fongicide adapté et améliorez la circulation de l'air entre "
            "les plants. Évitez l'arrosage par aspersion le soir."
        ),
    },
    "rouille": {
        "label": "Rouille foliaire",
        "severity": "moyenne",
        "recommendation": (
            "Retirez et détruisez les feuilles atteintes. Surveillez "
            "l'évolution sur 48h. Un traitement fongicide préventif est "
            "recommandé si la propagation continue."
        ),
    },
    "carence_azote": {
        "label": "Carence en azote",
        "severity": "moyenne",
        "recommendation": (
            "Le jaunissement uniforme des feuilles indique un manque "
            "d'azote. Appliquez un engrais riche en azote (ex: urée) et "
            "vérifiez le pH du sol."
        ),
    },
    "stress_hydrique": {
        "label": "Stress hydrique",
        "severity": "moyenne",
        "recommendation": (
            "Les signes de flétrissement suggèrent un manque d'eau. "
            "Vérifiez le système d'irrigation et augmentez la fréquence "
            "d'arrosage si l'humidité du sol est faible."
        ),
    },
    "attaque_parasitaire": {
        "label": "Attaque parasitaire (ravageurs)",
        "severity": "élevée",
        "recommendation": (
            "Présence probable de ravageurs (chenilles, pucerons ou "
            "acariens). Inspectez le revers des feuilles et envisagez un "
            "traitement biologique ciblé."
        ),
    },
}


def _extract_features(image: Image.Image) -> dict:
    """
    Extrait des caractéristiques visuelles de l'image qui, dans un
    modèle CNN entraîné, correspondraient aux cartes d'activation des
    dernières couches convolutionnelles. Ici, on utilise des
    statistiques colorimétriques et de texture comme proxy.
    """
    img = image.convert("RGB").resize((224, 224))
    arr = np.asarray(img, dtype=np.float32) / 255.0

    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

    # Indices colorimétriques utiles en agronomie
    green_mean = float(g.mean())
    yellow_ratio = float(np.mean((r > 0.5) & (g > 0.5) & (b < 0.45)))
    brown_dark_ratio = float(np.mean((r < 0.45) & (g < 0.4) & (b < 0.35)))
    spot_ratio = float(np.mean(np.abs(g - g.mean()) > 0.22))  # taches/texture irrégulière

    # Variance de texture (proxy pour irrégularité de surface)
    # Mise à l'échelle (x20) pour être comparable aux ratios 0-1 ci-dessus
    gray = arr.mean(axis=2)
    texture_variance = float(gray.var()) * 20.0

    return {
        "green_mean": green_mean,
        "yellow_ratio": yellow_ratio,
        "brown_dark_ratio": brown_dark_ratio,
        "spot_ratio": spot_ratio,
        "texture_variance": texture_variance,
    }


def _classify(features: dict) -> tuple[str, float]:
    """
    Classifie les caractéristiques extraites selon des règles
    agronomiques. Retourne (classe, score_confiance).

    Dans la version production, cette fonction est remplacée par
    `model.predict(image_tensor)` -> distribution softmax sur les
    classes de DISEASE_CLASSES.
    """
    scores = {}

    # Feuille saine : verte dominante, peu de taches
    scores["feuille_saine"] = (
        features["green_mean"] * 1.4
        - features["spot_ratio"] * 2.0
        - features["yellow_ratio"] * 1.5
        - features["brown_dark_ratio"] * 1.5
    )

    # Mildiou : taches sombres irrégulières + texture élevée
    scores["mildiou"] = (
        features["brown_dark_ratio"] * 2.2
        + features["texture_variance"] * 4.0
        + features["spot_ratio"] * 1.2
        - features["green_mean"] * 0.5
    )

    # Rouille : présence de taches orangées (jaune+brun) sur fond vert
    scores["rouille"] = (
        features["yellow_ratio"] * 1.3
        + features["brown_dark_ratio"] * 1.0
        + features["spot_ratio"] * 1.5
        - features["green_mean"] * 0.3
    )

    # Carence en azote : jaunissement uniforme, peu de taches
    scores["carence_azote"] = (
        features["yellow_ratio"] * 2.0
        - features["spot_ratio"] * 1.5
        - features["brown_dark_ratio"] * 0.5
    )

    # Stress hydrique : faible verdeur, texture faible (feuille flétrie lisse)
    scores["stress_hydrique"] = (
        (1 - features["green_mean"]) * 1.2
        - features["texture_variance"] * 2.0
        + features["brown_dark_ratio"] * 0.8
    )

    # Attaque parasitaire : forte irrégularité/texture + taches multiples
    scores["attaque_parasitaire"] = (
        features["spot_ratio"] * 2.2
        + features["texture_variance"] * 3.0
        - features["green_mean"] * 0.4
    )

    # Normalisation type softmax pour obtenir une "confiance"
    values = np.array(list(scores.values()))
    values = values - values.min()  # éviter exponentielles négatives extrêmes
    exp_values = np.exp(values * 3.0)  # température pour accentuer l'écart
    probs = exp_values / exp_values.sum()

    classes = list(scores.keys())
    best_idx = int(np.argmax(probs))
    return classes[best_idx], float(probs[best_idx])


def analyze_image(image_bytes: bytes) -> dict:
    """
    Point d'entrée principal du module de vision.

    Args:
        image_bytes: contenu brut du fichier image envoyé par l'utilisateur.

    Returns:
        dict structuré contenant le diagnostic, identique au format
        qu'un endpoint d'inférence CNN retournerait.
    """
    image = Image.open(io.BytesIO(image_bytes))
    features = _extract_features(image)
    disease_key, confidence = _classify(features)
    info = DISEASE_CLASSES[disease_key]

    return {
        "diagnosis_key": disease_key,
        "diagnosis_label": info["label"],
        "confidence": round(confidence, 3),
        "severity": info["severity"],
        "recommendation": info["recommendation"],
        "model_info": {
            "engine": "AgriSentinel Vision Engine v0 (prototype)",
            "production_target": "EfficientNet-B0 fine-tuned (PlantVillage + données locales)",
        },
    }
