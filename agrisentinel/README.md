# AgriSentinel Africa — Prototype technique

Prototype développé dans le cadre du **Sahal Tech Innovation Challenge 2026**
(« AI Solutions for Africa » — catégorie AgriTech).

## Vue d'ensemble

Ce prototype démontre l'architecture complète d'AgriSentinel Africa à
travers ses quatre piliers :

| Pilier | Démonstration dans ce prototype |
|---|---|
| 1. IA Visuelle | Moteur de diagnostic d'image fonctionnel (`vision_model.py`) |
| 2. Capteurs IoT | Simulateur de relevés temps réel (`iot_simulator.py`) |
| 3. Drone / Carte de santé | Carte des parcelles vert/jaune/rouge (endpoint `/api/health-map`) |
| 4. Assistant vocal multilingue | Sélecteur de 6 langues (FR + 5 langues africaines), démo fonctionnelle en français avec audio, autres langues affichées avec architecture prête et notice "traduction en cours de validation" |
| Intelligence collaborative | Moteur de fusion image + IoT (`fusion_engine.py`) |

## Lancer le prototype

```bash
cd backend
pip install flask pillow numpy
python3 app.py
```

Puis ouvrir `http://localhost:5000` dans un navigateur.

## Structure du projet

```
agrisentinel/
├── backend/
│   ├── app.py              # API Flask (endpoints REST)
│   ├── vision_model.py     # Moteur de diagnostic d'image (prototype fonctionnel)
│   ├── iot_simulator.py     # Génération de données capteurs simulées
│   ├── fusion_engine.py     # Fusion diagnostic image + données IoT
│   └── training_script.py  # Spécification du pipeline d'entraînement CNN (production)
└── frontend/
    ├── index.html          # Dashboard
    ├── style.css
    └── app.js
```

## Note méthodologique importante

Le module `vision_model.py` implémente un moteur de diagnostic
**fonctionnel** basé sur l'extraction de caractéristiques visuelles
(couleur, texture, taches) et un système de règles agronomiques. Cette
approche reproduit fidèlement l'interface et le comportement d'un
modèle CNN (entrée image → diagnostic structuré avec score de
confiance), ce qui permet de démontrer l'architecture end-to-end du
système.

Le passage à un modèle CNN entraîné (EfficientNet-B0 par transfer
learning sur PlantVillage + données locales) est documenté dans
`training_script.py` et ne nécessitera **aucune modification** de
l'API, du frontend ou de la logique de fusion : seule la fonction
`analyze_image()` sera remplacée par un appel au modèle entraîné.

### Assistant vocal multilingue

L'interface propose un sélecteur pour 6 langues : français, dioula,
baoulé, bambara, wolof et lingala. La démonstration fonctionnelle
(réponses textuelles + synthèse vocale) est opérationnelle en
français. Pour les 5 autres langues, l'architecture (sélecteur,
composant d'affichage, intégration TTS) est en place, mais le contenu
traduit n'est pas encore intégré : ces langues nécessitent une
collaboration avec des locuteurs natifs et des agronomes locaux pour
garantir la justesse du vocabulaire technique (maladies, traitements,
sols), conformément à l'approche qualité du projet. Ce point est
présenté comme une étape de la feuille de route (partenariats
linguistiques locaux), ce qui constitue également un levier d'impact
social et d'inclusion.

## Endpoints API

| Méthode | Endpoint | Description |
|---|---|---|
| POST | `/api/diagnose` | Diagnostic d'une image seule |
| GET | `/api/sensors` | Données IoT simulées (toutes parcelles) |
| GET | `/api/sensors/<id>` | Données IoT d'une parcelle |
| POST | `/api/analyze-full` | Diagnostic image + fusion IoT (parcel_id requis) |
| GET | `/api/health-map` | Carte de santé des parcelles |
| GET | `/api/parcels` | Liste des parcelles disponibles |
| GET | `/api/disease-classes` | Classes de maladies reconnues |

## Exemple d'utilisation (cas Daloa — cacao)

1. Sélectionner la "Parcelle Nord" (cacao) dans le menu déroulant
2. Importer une photo de feuille présentant des taches
3. Le système retourne un diagnostic visuel (ex: mildiou) **et** croise
   ce résultat avec les données IoT de la parcelle (humidité,
   température) pour déterminer un niveau de risque global et
   recommander une action — reproduisant le scénario décrit dans la
   note de projet.
