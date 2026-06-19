"""
AgriSentinel Africa - API Backend
===================================

Serveur Flask exposant les endpoints du prototype :

    POST /api/diagnose          -> analyse une image de culture
    GET  /api/sensors           -> données IoT simulées (toutes parcelles)
    GET  /api/sensors/<id>      -> données IoT simulées (une parcelle)
    POST /api/analyze-full      -> diagnostic image + fusion IoT pour une parcelle
    GET  /api/health-map        -> carte de santé agricole (toutes parcelles)

Le frontend statique est servi depuis le dossier ../frontend.
"""

from flask import Flask, request, jsonify, send_from_directory
import os

from vision_model import analyze_image, DISEASE_CLASSES
from iot_simulator import get_all_parcels_data, get_parcel_data, PARCELS
from fusion_engine import fuse_diagnosis_with_sensors

FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")


@app.after_request
def add_cors_headers(response):
    """Autorise les requêtes cross-origin (utile pour les tests/démos)."""
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


# ---------------------------------------------------------------------------
# Frontend statique
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


# ---------------------------------------------------------------------------
# Pilier 1 : Intelligence Artificielle Visuelle
# ---------------------------------------------------------------------------

@app.route("/api/diagnose", methods=["POST"])
def diagnose():
    """
    Reçoit une image de culture et retourne le diagnostic IA.

    Requête : multipart/form-data avec un champ 'image'
    Réponse : JSON (diagnosis_label, confidence, severity, recommendation, ...)
    """
    if "image" not in request.files:
        return jsonify({"error": "Aucune image reçue. Champ attendu : 'image'."}), 400

    file = request.files["image"]
    image_bytes = file.read()

    if not image_bytes:
        return jsonify({"error": "Fichier image vide."}), 400

    try:
        result = analyze_image(image_bytes)
    except Exception as exc:
        return jsonify({"error": f"Image illisible : {exc}"}), 400

    return jsonify(result)


# ---------------------------------------------------------------------------
# Pilier 2 : Réseau de Capteurs IoT
# ---------------------------------------------------------------------------

@app.route("/api/sensors", methods=["GET"])
def sensors_all():
    """Retourne les données capteurs simulées pour toutes les parcelles."""
    return jsonify(get_all_parcels_data())


@app.route("/api/sensors/<parcel_id>", methods=["GET"])
def sensors_one(parcel_id):
    """Retourne les données capteurs simulées pour une parcelle donnée."""
    data = get_parcel_data(parcel_id.upper())
    if data is None:
        return jsonify({"error": f"Parcelle '{parcel_id}' inconnue."}), 404
    return jsonify(data)


# ---------------------------------------------------------------------------
# Pilier 4 : Intelligence collaborative (fusion IA + IoT)
# ---------------------------------------------------------------------------

@app.route("/api/analyze-full", methods=["POST"])
def analyze_full():
    """
    Diagnostic complet : analyse d'image + fusion avec les données
    IoT d'une parcelle sélectionnée.

    Requête : multipart/form-data avec :
        - 'image' : fichier image
        - 'parcel_id' : identifiant de parcelle (ex: 'P1')
    """
    if "image" not in request.files:
        return jsonify({"error": "Aucune image reçue. Champ attendu : 'image'."}), 400

    parcel_id = request.form.get("parcel_id", "P1").upper()
    sensor_data = get_parcel_data(parcel_id)
    if sensor_data is None:
        return jsonify({"error": f"Parcelle '{parcel_id}' inconnue."}), 404

    image_bytes = request.files["image"].read()
    if not image_bytes:
        return jsonify({"error": "Fichier image vide."}), 400

    try:
        vision_result = analyze_image(image_bytes)
    except Exception as exc:
        return jsonify({"error": f"Image illisible : {exc}"}), 400

    fusion_result = fuse_diagnosis_with_sensors(vision_result, sensor_data)

    return jsonify({
        "vision": vision_result,
        "sensors": sensor_data,
        "fusion": fusion_result,
    })


# ---------------------------------------------------------------------------
# Pilier 3 : Carte de santé agricole (vue drone)
# ---------------------------------------------------------------------------

@app.route("/api/health-map", methods=["GET"])
def health_map():
    """
    Retourne un statut de santé par parcelle (vert/jaune/rouge),
    simulant la synthèse produite après une mission de drone.
    """
    data = get_all_parcels_data()
    status_color = {"saine": "vert", "a_surveiller": "jaune", "critique": "rouge"}
    for parcel in data:
        parcel["status_color"] = status_color.get(parcel["status"], "vert")
    return jsonify(data)


# ---------------------------------------------------------------------------
# Métadonnées
# ---------------------------------------------------------------------------

@app.route("/api/disease-classes", methods=["GET"])
def disease_classes():
    """Retourne la liste des classes de maladies reconnues par le moteur."""
    return jsonify(DISEASE_CLASSES)


@app.route("/api/parcels", methods=["GET"])
def parcels():
    """Retourne la liste des parcelles disponibles pour la démo."""
    return jsonify(PARCELS)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
