"""
Simulateur de Réseau de Capteurs IoT - AgriSentinel Africa
============================================================

En production, ces données proviendraient de capteurs physiques
déployés sur le terrain (sondes d'humidité du sol, thermomètres,
pH-mètres, capteurs de luminosité, stations météo locales) transmettant
via LoRaWAN, GSM ou Wi-Fi vers la plateforme.

Ce module simule ces flux de données pour permettre la démonstration
du moteur de fusion IA + IoT sans déploiement matériel réel.
"""

import random
from datetime import datetime, timezone


# Définition de parcelles fictives pour la démo
PARCELS = [
    {"id": "P1", "name": "Parcelle Nord", "crop": "Cacao"},
    {"id": "P2", "name": "Parcelle Est", "crop": "Maïs"},
    {"id": "P3", "name": "Parcelle Sud", "crop": "Manioc"},
    {"id": "P4", "name": "Parcelle Ouest", "crop": "Igname"},
    {"id": "P5", "name": "Parcelle Centrale", "crop": "Cacao"},
    {"id": "P6", "name": "Parcelle Rivière", "crop": "Riz"},
]


def _generate_reading(parcel: dict) -> dict:
    """Génère une lecture de capteurs réaliste pour une parcelle."""
    soil_humidity = round(random.uniform(20, 90), 1)       # %
    air_temperature = round(random.uniform(22, 38), 1)     # °C
    soil_temperature = round(random.uniform(20, 34), 1)    # °C
    soil_ph = round(random.uniform(4.5, 7.5), 2)
    luminosity = round(random.uniform(10000, 100000), 0)   # lux
    air_quality_index = round(random.uniform(20, 90), 0)   # indice arbitraire

    # Détermination d'un statut global de la parcelle selon les seuils
    risk_flags = []
    if soil_humidity > 75 and air_temperature > 28:
        risk_flags.append("risque_fongique")
    if soil_humidity < 30:
        risk_flags.append("stress_hydrique")
    if soil_ph < 5.5 or soil_ph > 7.0:
        risk_flags.append("ph_non_optimal")

    if len(risk_flags) >= 2:
        status = "critique"
    elif len(risk_flags) == 1:
        status = "a_surveiller"
    else:
        status = "saine"

    return {
        "parcel_id": parcel["id"],
        "parcel_name": parcel["name"],
        "crop": parcel["crop"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "soil_humidity_pct": soil_humidity,
        "air_temperature_c": air_temperature,
        "soil_temperature_c": soil_temperature,
        "soil_ph": soil_ph,
        "luminosity_lux": luminosity,
        "air_quality_index": air_quality_index,
        "risk_flags": risk_flags,
        "status": status,
    }


def get_all_parcels_data() -> list:
    """Retourne les données capteurs simulées pour toutes les parcelles."""
    return [_generate_reading(parcel) for parcel in PARCELS]


def get_parcel_data(parcel_id: str) -> dict | None:
    """Retourne les données simulées pour une parcelle spécifique."""
    for parcel in PARCELS:
        if parcel["id"] == parcel_id:
            return _generate_reading(parcel)
    return None
