# 1. Résumé exécutif

Au Burkina Faso, l'agriculture occupe près de 90 % de la population active
et représente près de 40 % du PIB national, mais reste freinée par une
détection tardive des maladies et ravageurs, une gestion empirique de
l'irrigation, une forte variabilité climatique et un accès limité aux
experts agronomiques. Les agriculteurs peu alphabétisés ou non
francophones font face à une barrière linguistique vis-à-vis des outils
numériques existants.

**AgriSentinel Africa** est une plateforme agricole intelligente qui
combine quatre technologies complémentaires — intelligence artificielle
visuelle, capteurs IoT, imagerie par drone et assistant vocal multilingue —
au sein d'un moteur de fusion de données unique. Le système croise un
diagnostic visuel (photo de feuille prise au smartphone ou par drone) avec
les conditions environnementales réelles d'une parcelle (humidité du sol,
température) pour produire un niveau de risque consolidé et une
recommandation contextualisée — par exemple, distinguer un simple
jaunissement bénin d'un risque élevé de propagation fongique compte tenu de
l'humidité ambiante.

Le diagnostic de maladies par image n'est pas une fonctionnalité inédite :
des applications comme Plantix ou PlantVillage Nuru sont déjà largement
déployées en Afrique. La différenciation d'AgriSentinel Africa réside dans
ce que ces solutions ne proposent pas : une fusion native avec des données
de capteurs et de drones pour un pilotage continu de l'exploitation, et un
assistant vocal couvrant des langues ouest-africaines locales (dioula,
baoulé, bambara, wolof, lingala) absentes des solutions existantes —
répondant à la barrière linguistique identifiée comme un frein majeur à
l'adoption des outils numériques agricoles.

Le projet est au stade de **prototype fonctionnel** : une application web
démontre l'architecture complète de bout en bout, incluant un module de
diagnostic d'image opérationnel (six catégories de maladies et anomalies,
validé sur cas de test), un simulateur de capteurs IoT, une carte de santé
par parcelle et une démonstration de l'assistant vocal en français, avec
une architecture multilingue déjà en place pour les autres langues. La
trajectoire vers un modèle d'apprentissage profond entraîné sur des données
locales (transfer learning, base PlantVillage étendue) est documentée et
conçue pour s'intégrer sans modification de l'architecture existante.

Porté par un étudiant en informatique ayant développé, lors de son stage de
fin d'études, un système temps réel de gestion de files d'attente
(SmartQueue), et disposant d'une connaissance directe du monde agricole
acquise auprès de son père, agriculteur, le projet associe compétence
technique et compréhension du terrain.

Le modèle économique repose sur une approche freemium combinée à des
abonnements individuels accessibles (environ 1 500 FCFA/mois) et à des
licences destinées aux coopératives et institutions, réduisant
progressivement la dépendance aux subventions. Le plan sur 3 ans prévoit un
déploiement pilote progressif au Burkina Faso, avec une feuille de route
d'extension vers l'Afrique de l'Ouest (Côte d'Ivoire, Mali), dans un secteur
agritech africain ayant attiré plus de 1,56 milliard de dollars
d'investissements sur la dernière décennie.

AgriSentinel Africa s'inscrit dans les priorités du Programme National
d'Investissement Agricole du Burkina Faso et vise à devenir un outil de
surveillance agricole utile aux exploitants comme aux coopératives et
institutions publiques.
