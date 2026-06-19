"""
Moteur de Fusion de Données - AgriSentinel Africa
===================================================

Ce module incarne le pilier 4 ("Intelligence collaborative") de
l'architecture AgriSentinel Africa : il croise le diagnostic visuel
(image smartphone/drone) avec les données environnementales du réseau
IoT pour produire une analyse de risque consolidée et une
recommandation affinée.

En production, cette logique de fusion serait elle-même un modèle
(ex: un classifieur de risque léger - gradient boosting ou petit
réseau dense - entraîné sur des historiques diagnostic+capteurs+issue
réelle). Le prototype implémente une version par règles métier
explicites, ce qui a l'avantage d'être interprétable pour
l'agriculteur et le jury.
"""


def fuse_diagnosis_with_sensors(vision_result: dict, sensor_data: dict) -> dict:
    """
    Combine le résultat du module de vision et les données capteurs
    d'une parcelle pour produire une analyse de risque consolidée.

    Args:
        vision_result: sortie de vision_model.analyze_image()
        sensor_data: une lecture issue de iot_simulator.get_parcel_data()

    Returns:
        dict contenant le niveau de risque global, les facteurs
        contributifs et une recommandation finale enrichie.
    """
    diagnosis = vision_result["diagnosis_key"]
    confidence = vision_result["confidence"]
    risk_flags = sensor_data.get("risk_flags", [])

    contributing_factors = []
    risk_score = 0.0

    # Contribution du diagnostic visuel
    severity_weight = {"aucune": 0.0, "moyenne": 0.4, "élevée": 0.7}
    risk_score += severity_weight.get(vision_result["severity"], 0.0) * confidence
    if vision_result["severity"] != "aucune":
        contributing_factors.append(
            f"Analyse d'image : {vision_result['diagnosis_label']} "
            f"(confiance {confidence * 100:.0f}%)"
        )

    # Contribution des données IoT
    if "risque_fongique" in risk_flags:
        risk_score += 0.35
        contributing_factors.append(
            "Capteurs IoT : humidité du sol élevée et température favorable "
            "au développement fongique"
        )
    if "stress_hydrique" in risk_flags:
        risk_score += 0.25
        contributing_factors.append(
            "Capteurs IoT : humidité du sol faible, risque de stress hydrique"
        )
    if "ph_non_optimal" in risk_flags:
        risk_score += 0.15
        contributing_factors.append(
            "Capteurs IoT : pH du sol hors plage optimale"
        )

    risk_score = min(risk_score, 1.0)

    # Niveau de risque global
    if risk_score >= 0.6:
        global_risk = "critique"
    elif risk_score >= 0.3:
        global_risk = "a_surveiller"
    else:
        global_risk = "faible"

    # Recommandation consolidée
    final_recommendation = vision_result["recommendation"]
    if "risque_fongique" in risk_flags and diagnosis in ("mildiou", "rouille", "feuille_saine"):
        final_recommendation += (
            " Les conditions d'humidité et de température actuelles sur cette "
            "parcelle augmentent le risque de propagation fongique : une "
            "intervention rapide est recommandée."
        )
    if "stress_hydrique" in risk_flags and diagnosis != "stress_hydrique":
        final_recommendation += (
            " Par ailleurs, l'humidité du sol est en dessous du seuil "
            "recommandé : vérifiez l'irrigation de la parcelle."
        )

    return {
        "global_risk_level": global_risk,
        "risk_score": round(risk_score, 2),
        "contributing_factors": contributing_factors or [
            "Aucun facteur de risque significatif détecté."
        ],
        "final_recommendation": final_recommendation,
        "parcel": {
            "id": sensor_data["parcel_id"],
            "name": sensor_data["parcel_name"],
            "crop": sensor_data["crop"],
        },
    }
