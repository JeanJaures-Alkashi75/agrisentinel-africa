# 2. Analyse du problème et du marché

## 2.1 Le poids de l'agriculture dans l'économie burkinabè

L'agriculture est un pilier central de l'économie du Burkina Faso :
elle occupe près de 90% de la population active et représente près de 40% du PIB national (agriculture 25%, élevage 12%, foresterie et pêche 3%).
Le pays dispose d'un potentiel agricole important mais sous-exploité :
sur 11,8 millions d'hectares de terres à potentialités agricoles, seuls 5,7 millions sont actuellement cultivés.

La structure du secteur est dominée par les petites et moyennes
exploitations familiales. Une part significative des exploitations,
environ 335 000 (soit 26% de l'ensemble), cultivent des superficies comprises entre 5 et 20 hectares,
ce qui correspond précisément au profil d'exploitants pour lesquels une
aide à la décision numérique peut avoir l'impact le plus direct : des
surfaces suffisamment grandes pour qu'une détection tardive de maladie
représente une perte économique significative, mais trop petites pour
justifier le recours systématique à un conseil agronomique professionnel
payant.

## 2.2 Les défis concrets auxquels le produit répond

Plusieurs facteurs structurels limitent aujourd'hui la productivité
agricole et la résilience des exploitations :

- **Détection tardive des maladies et ravageurs** : en l'absence d'accès
  régulier à un agronome, les agriculteurs identifient souvent un problème
  (maladie fongique, carence, attaque parasitaire) seulement lorsque les
  symptômes sont visibles et déjà étendus, réduisant les options de
  traitement et augmentant les pertes.
- **Gestion de l'irrigation peu optimisée** : les décisions d'arrosage
  reposent largement sur l'observation empirique plutôt que sur des
  mesures d'humidité du sol, ce qui peut conduire à du sur-arrosage
  (favorisant les maladies fongiques) ou du sous-arrosage (stress
  hydrique).
- **Variabilité climatique** : les variations interannuelles de la pluviométrie fluctuent entre 20 et 30% au Burkina Faso, et le risque climatique est le phénomène le plus courant affectant les récoltes.
  Une surveillance continue des conditions de sol permet d'anticiper et
  d'atténuer ces effets à l'échelle de la parcelle.
- **Barrière linguistique** : une large partie des outils numériques
  agricoles existants sont disponibles uniquement en français ou en
  anglais, ce qui limite leur adoption par les agriculteurs peu
  alphabétisés ou non francophones, majoritaires en zone rurale.

Ces défis se traduisent par une perte de rendement évitable : un
diagnostic précoce et une recommandation d'action immédiate peuvent, dans
de nombreux cas documentés sur des problématiques comparables ailleurs en
Afrique, réduire significativement les pertes post-attaque et améliorer
les revenus (cf. section 2.4, benchmarks).

## 2.3 Connectivité : une contrainte structurante pour la conception produit

La conception d'AgriSentinel Africa tient compte directement des
réalités de connectivité du pays. Les données disponibles varient selon
les sources et les méthodologies, mais convergent sur un constat : le paysage numérique du Burkina Faso se caractérise par une faible pénétration d'Internet et une forte dépendance aux réseaux mobiles,
avec un taux de pénétration de la téléphonie mobile par carte SIM dépassant 100% de la population (28,1 millions de cartes SIM actives pour 23,8 millions d'habitants en janvier 2025), tandis que
la couverture Internet mobile haut débit (3G/4G) atteindrait 91% de la population selon les données les plus récentes. Cette
disponibilité du réseau mobile, contrastant avec un accès Internet fixe
encore marginal, conforte le choix d'une architecture **mobile-first**, avec
un modèle d'inférence embarqué sur smartphone (cf. section 4) capable de
fonctionner avec une connectivité intermittente, condition réaliste en
zone rurale.

## 2.4 Marché adressable

### Marché primaire — Burkina Faso

Avec environ 335 000 exploitations dans la tranche 5-20 hectares (segment
cible prioritaire) et un secteur agricole employant 90% de la population
active, le marché potentiel pour des outils numériques d'aide à la
décision agricole est large. Le marché adressable initial (SAM) se
concentre sur les exploitations disposant d'un accès, même partagé ou
communautaire, à un smartphone — une réalité croissante compte tenu de la
pénétration mobile observée.

### Marché secondaire — Extension régionale Afrique de l'Ouest

La feuille de route du projet prévoit une extension vers d'autres pays de
la sous-région partageant des profils agricoles et linguistiques proches
(Côte d'Ivoire, Mali, Niger), élargissant significativement le marché
adressable total (TAM). Le secteur agritech africain dans son ensemble
connaît une dynamique d'investissement notable : plus de 1,56 milliard de dollars ont été levés par 400 startups actives dans ce domaine entre 2014 et 2024,
signe d'un écosystème en croissance et d'un intérêt confirmé des
investisseurs pour les solutions combinant IA, IoT et agriculture en
Afrique.

### Canaux de distribution

Le déploiement à grande échelle d'outils numériques agricoles en Afrique
de l'Ouest passe généralement par des intermédiaires structurés : des startups comparables travaillent avec des coopératives agricoles, des ONG et des agences gouvernementales pour atteindre les agriculteurs,
une approche que la stratégie commerciale d'AgriSentinel Africa reprend
(cf. section 6, modèle économique).

## 2.5 Alignement avec les priorités nationales et régionales

Le projet s'inscrit dans la continuité des politiques agricoles
existantes. Le Programme National d'Investissement Agricole (PNIA) du Burkina Faso identifie sept axes prioritaires, dont la gestion durable des terres et l'adaptation au changement climatique, l'amélioration de la gestion de l'eau, le développement durable des exploitations agricoles, et la prévention et la gestion des crises alimentaires.
AgriSentinel Africa adresse directement quatre de ces sept axes par la
surveillance continue des sols, l'optimisation de l'irrigation et la
détection précoce des risques sanitaires sur les cultures.

## 2.6 Synthèse du problème adressé

| Problème identifié | Conséquence | Réponse AgriSentinel Africa |
|---|---|---|
| Détection tardive des maladies/ravageurs | Pertes de récolte évitables | Diagnostic par image en quelques secondes |
| Gestion empirique de l'irrigation | Sur/sous-arrosage, maladies fongiques | Capteurs IoT + recommandations |
| Variabilité climatique | Risque de perte de rendement | Surveillance continue, alertes précoces |
| Barrière linguistique | Faible adoption des outils numériques | Assistant vocal en langues locales |
| Accès limité aux experts agricoles | Décisions sous-informées | Diagnostic et recommandations automatisés |
