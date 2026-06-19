# 3. Opportunité de marché et positionnement concurrentiel

## 3.1 Paysage concurrentiel

Le diagnostic de maladies des cultures par image n'est pas une idée
inédite : plusieurs applications, certaines très établies, proposent déjà
cette fonctionnalité à l'échelle mondiale ou continentale.

| Solution | Origine | Forces | Limites pour le contexte ouest-africain |
|---|---|---|---|
| **Plantix** | Allemagne (PEAT) | Couvre 30 cultures principales et plus de 400 dommages aux plantes, disponible en 18 langues, plus de 10 millions de téléchargements ; communauté d'agronomes intégrée | Couverture des langues locales ouest-africaines (dioula, bambara, wolof...) absente ; pas d'intégration IoT/drone ; pas de couche de fusion avec données de capteurs locaux |
| **PlantVillage Nuru** | USA (Penn State University, CGIAR) | Fonctionne sans connexion Internet, partenariat avec l'IITA et la FAO, approche scientifique rigoureuse | Diagnostic isolé (pas de fusion avec capteurs/drone) ; cultures et langues couvertes orientées Afrique de l'Est |
| **Clinic Plant** | Cameroun | Application développée localement pour l'Afrique francophone, bonne compréhension du contexte régional | Périmètre centré sur le diagnostic image ; pas d'écosystème IoT/drone/voix intégré identifié |

## 3.2 Ce qui différencie réellement AgriSentinel Africa

Le diagnostic d'image seul est désormais un standard du secteur, accessible
gratuitement via des applications internationales matures. **La
différenciation d'AgriSentinel Africa ne réside donc pas dans la
fonctionnalité de diagnostic par image elle-même, mais dans son
intégration au sein d'un écosystème de fusion de données**, qui est, à
notre connaissance, peu présent dans les solutions accessibles aux
agriculteurs ouest-africains :

1. **Fusion image + IoT + drone** : aucune des solutions identifiées
   ci-dessus ne combine, dans une même plateforme, l'analyse d'image, les
   données de capteurs au sol et la cartographie aérienne pour produire un
   score de risque consolidé par parcelle. Cette approche transforme un
   diagnostic ponctuel ("votre feuille est malade") en surveillance
   continue ("votre parcelle nord présente un risque élevé compte tenu de
   l'image et des conditions actuelles du sol").

2. **Assistant vocal en langues ouest-africaines locales** : Plantix
   couvre 18 langues internationales, mais aucune des solutions
   identifiées ne couvre le dioula, le baoulé, le bambara, le wolof ou le
   lingala — des langues parlées par des millions de personnes dans la
   zone cible, dont une large part d'agriculteurs peu alphabétisés en
   français. Cet axe répond directement à une barrière d'adoption réelle
   et documentée, et constitue un investissement en partenariats locaux
   difficile à répliquer rapidement par un acteur international.

3. **Carte de santé agricole orientée pilotage d'exploitation** : la
   visualisation par parcelle (zone saine / à surveiller / critique),
   alimentée par la fusion des données, est conçue pour un usage de
   pilotage à l'échelle de l'exploitation ou de la coopérative, plutôt que
   pour un diagnostic isolé plante par plante.

4. **Vision d'infrastructure nationale** : à terme, l'agrégation des
   données remontées par les utilisateurs peut alimenter un système de
   suivi à l'échelle régionale utile aux coopératives et institutions
   publiques (anticipation des risques de pénurie, optimisation des
   politiques agricoles), un usage qui dépasse le périmètre d'une
   application de diagnostic individuel.

## 3.3 Positionnement

AgriSentinel Africa ne se positionne pas comme un concurrent frontal de
Plantix ou PlantVillage sur leur cœur de métier (diagnostic d'image), mais
comme une **couche d'intelligence collaborative complémentaire**, pensée
dès l'origine pour :

- les réalités linguistiques de l'Afrique de l'Ouest francophone et de ses
  langues locales,
- les contraintes de connectivité rurale (architecture mobile-first,
  inférence embarquée),
- une intégration native avec des capteurs IoT et des drones, plutôt
  qu'un module de diagnostic isolé.

Cette stratégie permet également d'envisager, à terme, des partenariats
plutôt qu'une concurrence frontale avec les acteurs établis : par exemple,
l'intégration d'API de diagnostic existantes (dont celles de Plantix ou de
PlantVillage, qui proposent des interfaces de programmation) au sein de la
couche de fusion d'AgriSentinel, plutôt qu'un développement isolé d'un
modèle de diagnostic supplémentaire — une option à évaluer selon les
conditions d'accès à ces API.

## 3.4 Risques concurrentiels et de marché

Par souci de rigueur, plusieurs risques doivent être reconnus :

- **Risque d'entrée tardive sur le diagnostic seul** : si AgriSentinel
  Africa se limitait au diagnostic d'image, son avantage concurrentiel
  serait faible face à des acteurs disposant de millions d'images
  d'entraînement et d'une présence établie. La stratégie du projet repose
  donc sur la différenciation par la fusion de données et les langues
  locales plutôt que sur la compétition directe sur la précision du
  diagnostic.
- **Coût et déploiement du matériel IoT/drone** : la valeur ajoutée
  différenciante du produit dépend de l'adoption de capteurs physiques,
  dont le coût et la logistique de déploiement représentent un risque
  d'exécution à maîtriser (cf. section 6).
- **Disponibilité de ressources linguistiques** : la qualité de l'assistant
  vocal en langues locales dépend de partenariats avec des locuteurs natifs
  et des agronomes, qui restent à établir.

Ces risques sont intégrés dans la feuille de route et le plan de
financement présentés en section 6.
