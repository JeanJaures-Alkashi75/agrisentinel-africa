# 4. Présentation détaillée du produit

## 4.1 Vue d'ensemble

AgriSentinel Africa est une plateforme agricole intelligente qui combine
intelligence artificielle, Internet des objets (IoT), imagerie par drone
et assistant vocal multilingue pour aider les agriculteurs ouest-africains
à détecter précocement les maladies des cultures, optimiser l'irrigation et
réduire les pertes de récoltes.

La plateforme repose sur quatre piliers technologiques complémentaires,
unifiés par un moteur de fusion de données qui croise leurs sorties pour
produire des diagnostics et recommandations plus fiables qu'une analyse
isolée.

## 4.2 Architecture du système

```
                     ┌─────────────────────────┐
                     │   Application mobile /   │
                     │   interface agriculteur  │
                     └────────────┬─────────────┘
                                   │
                     ┌─────────────────────────┐
                     │      API Backend          │
                     │   (REST, Flask/Python)    │
                     └──┬──────┬──────┬──────┬──┘
                        │      │      │      │
            ┌───────────┘  ┌───┘  ┌───┘  ┌───┘
            ▼               ▼      ▼      ▼
     ┌────────────┐  ┌──────────┐ ┌─────────┐ ┌──────────────┐
     │ Module      │  │ Module   │ │ Module  │ │ Assistant    │
     │ Vision IA   │  │ IoT      │ │ Drone /  │ │ vocal        │
     │ (diagnostic │  │ (capteurs│ │ Carte de │ │ multilingue  │
     │ image)      │  │ sol/air) │ │ santé)   │ │ (TTS)        │
     └─────┬──────┘  └────┬─────┘ └────┬────┘ └──────┬───────┘
           │               │            │             │
           └───────┬───────┴────────────┴─────────────┘
                    ▼
          ┌───────────────────────┐
          │  Moteur de fusion      │
          │  (analyse de risque    │
          │  consolidée)           │
          └───────────────────────┘
```

Cette architecture modulaire permet à chaque pilier d'évoluer
indépendamment : par exemple, le module de vision peut passer d'un moteur
de règles à un modèle CNN entraîné sans modifier l'API ni les autres
modules, car l'interface (image en entrée, diagnostic structuré en sortie)
reste identique.

## 4.3 Pilier 1 — Intelligence artificielle visuelle

**Fonction** : à partir d'une photo prise au smartphone ou par drone, le
système identifie les maladies fongiques, attaques parasitaires, carences
nutritives, signes de stress hydrique et anomalies de croissance, avec un
score de confiance et une recommandation de traitement.

**État actuel (prototype)** : un moteur de diagnostic fonctionnel basé sur
l'extraction de caractéristiques visuelles (distribution colorimétrique,
détection de taches, analyse de texture) couplé à un système de règles
agronomiques. Ce moteur reproduit fidèlement le comportement et l'interface
d'un modèle d'apprentissage profond (image en entrée → diagnostic structuré
en sortie), ce qui permet de démontrer l'architecture complète du système
de bout en bout dès cette phase.

**Trajectoire technique** : le passage à un modèle de classification par
apprentissage profond (architecture EfficientNet-B0, par transfert
d'apprentissage) est spécifié dans le pipeline d'entraînement du projet.
La stratégie retenue repose sur :
- un pré-entraînement sur la base PlantVillage (référence académique pour
  la détection de maladies de cultures),
- un ré-entraînement (fine-tuning) sur un corpus d'images de cultures
  ouest-africaines (cacao, manioc, igname, maïs, riz) collectées via
  l'application et annotées avec des agronomes partenaires,
- une exportation au format TensorFlow Lite (quantifié) pour permettre une
  inférence directement sur smartphone, essentielle dans les zones à
  connectivité limitée.

Le remplacement du moteur de règles par ce modèle entraîné ne nécessitera
aucune modification de l'API ni du frontend.

## 4.4 Pilier 2 — Réseau de capteurs IoT

**Fonction** : des capteurs déployés dans les parcelles mesurent en continu
l'humidité du sol, la température de l'air et du sol, le pH, la luminosité,
la qualité de l'air et les conditions météorologiques locales, permettant
une surveillance même en l'absence de l'agriculteur sur le terrain.

**État actuel (prototype)** : un simulateur reproduisant des relevés
réalistes pour plusieurs parcelles types (cacao, maïs, manioc, igname,
riz), avec des seuils de risque (excès d'humidité favorable aux maladies
fongiques, stress hydrique, pH non optimal) qui alimentent le moteur de
fusion.

**Trajectoire technique** : déploiement de capteurs physiques bas coût
(sondes d'humidité capacitives, capteurs DHT pour température/humidité de
l'air, capteurs de pH) transmettant via réseau LoRaWAN ou GSM, adaptés aux
contraintes de connectivité rurale et à l'autonomie énergétique (panneaux
solaires).

## 4.5 Pilier 3 — Drone agricole et carte de santé

**Fonction** : un drone effectue des inspections programmées des parcelles
et alimente une carte de santé agricole où chaque parcelle est classée
selon trois niveaux (zone saine, zone à surveiller, zone critique),
permettant à l'agriculteur d'identifier en un coup d'œil les zones
nécessitant une intervention.

**État actuel (prototype)** : la carte de santé est fonctionnelle dans
l'interface, générée à partir des données du moteur de fusion (image +
capteurs). Le pilier drone est, à ce stade, simulé : la sortie attendue
d'une mission drone (cartographie + statut par parcelle) est produite par
le système, sans matériel volant déployé.

**Trajectoire technique** : intégration de drones agricoles équipés de
caméras multispectrales (permettant de détecter le stress hydrique et les
carences avant l'apparition de symptômes visibles à l'œil nu), avec
traitement des images de cartographie par les mêmes modèles de vision que
le pilier 1.

## 4.6 Pilier 4 — Assistant vocal multilingue

**Fonction** : un assistant vocal permet à l'agriculteur de poser des
questions en langage naturel ("Pourquoi mes feuilles deviennent jaunes ?",
"Dois-je arroser aujourd'hui ?") et reçoit une réponse vocale basée sur les
données de la plateforme, dans sa langue.

**État actuel (prototype)** : interface fonctionnelle en français
(questions prédéfinies, réponse textuelle et synthèse vocale). Un
sélecteur permet de choisir entre le français et cinq langues
ouest-africaines (dioula, baoulé, bambara, wolof, lingala) : l'architecture
d'affichage et d'intégration de synthèse vocale est en place pour ces
langues, mais leur contenu n'est pas encore intégré.

**Trajectoire technique** : l'intégration des langues locales nécessite
une collaboration avec des locuteurs natifs et des agronomes locaux pour
garantir la justesse du vocabulaire technique (maladies, traitements,
caractéristiques des sols), un enjeu de qualité qui conditionne l'adoption
réelle par les agriculteurs peu alphabétisés. Cette collaboration constitue
un axe de partenariat local et un levier d'impact social et d'inclusion.

## 4.7 Moteur de fusion — l'intelligence collaborative

L'innovation centrale d'AgriSentinel Africa réside dans le croisement des
sorties des quatre piliers plutôt que dans leur exploitation isolée. Par
exemple, un diagnostic visuel détectant des signes de maladie fongique sur
une feuille, combiné à des données IoT indiquant une humidité du sol
élevée et une température favorable au développement fongique, élève le
niveau de risque global de la parcelle et déclenche une recommandation
renforcée (traitement préventif accéléré).

Ce moteur est, dans le prototype, un système de règles métier explicites —
un choix qui garantit l'interprétabilité des recommandations pour
l'agriculteur et pour les partenaires agronomiques. À terme, ce moteur
pourra intégrer un modèle de scoring de risque entraîné sur les historiques
diagnostic + capteurs + issues réelles, sans remettre en cause son
interprétabilité.

## 4.8 Pile technologique

| Composant | Technologie (prototype) | Technologie (cible production) |
|---|---|---|
| Backend / API | Python, Flask | Python, Flask/FastAPI, conteneurisation |
| Vision par ordinateur | Analyse colorimétrique et de texture (règles agronomiques) | EfficientNet-B0 (transfer learning), export TensorFlow Lite |
| Capteurs IoT | Simulateur de données | Capteurs physiques (humidité, température, pH), transmission LoRaWAN/GSM |
| Drone | Sortie simulée (carte de santé) | Drone multispectral + traitement d'image |
| Assistant vocal | Web Speech API (français) | Synthèse vocale multilingue, partenariats linguistiques locaux |
| Frontend | HTML, CSS, JavaScript | Application mobile (Android prioritaire, faible consommation de données) |
| Hébergement | Local (démonstration) | Cloud africain ou hybride edge/cloud pour réduire la dépendance à la connectivité |

## 4.9 Stade de maturité

Le projet se situe au stade de **prototype fonctionnel** : une application
web opérationnelle démontre l'architecture complète et le scénario
d'utilisation de bout en bout (analyse d'image, fusion avec données
environnementales, carte de santé, restitution vocale). Les composants
matériels (capteurs, drone) et le modèle d'apprentissage profond final
restent à développer et constituent l'objet du plan de financement présenté
en section 6.
