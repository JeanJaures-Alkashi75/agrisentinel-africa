# 7. Rapport sur la performance et les résultats déjà obtenus

## 7.1 État d'avancement

AgriSentinel Africa est, à ce jour, au stade de **prototype fonctionnel**.
Le projet n'a pas encore fait l'objet d'un déploiement auprès
d'utilisateurs réels ; il n'existe donc pas, à ce stade, de métriques
d'usage, de satisfaction utilisateur ou d'impact mesurable sur le terrain.
Cette section présente les résultats concrets obtenus durant la phase de
conception et de prototypage.

## 7.2 Réalisations techniques

- **Architecture complète et opérationnelle** : une application web
  end-to-end a été développée, intégrant les quatre piliers du projet
  (analyse d'image, capteurs IoT, carte de santé par parcelle, assistant
  vocal) ainsi qu'un moteur de fusion de données reliant ces piliers entre
  eux.
- **Démonstration du cas d'usage central** : le scénario de référence du
  projet — croisement d'un diagnostic visuel et de données
  environnementales pour détecter un risque élevé de maladie fongique sur
  une parcelle de cacao — a été implémenté et testé avec succès de bout en
  bout sur le prototype.
- **Module de diagnostic visuel fonctionnel** : un moteur d'analyse
  d'image, reconnaissant six catégories d'état des cultures (feuille saine,
  mildiou, rouille, carence en azote, stress hydrique, attaque
  parasitaire), a été développé et validé sur des cas de test représentatifs
  de chaque catégorie.
- **Pipeline d'évolution vers l'apprentissage profond documenté** : la
  méthodologie de passage du moteur de diagnostic actuel à un modèle de
  classification par apprentissage profond (transfer learning sur base
  PlantVillage et données locales) a été spécifiée, avec une architecture
  conçue pour ne nécessiter aucune modification de l'API lors de cette
  transition.
- **Architecture multilingue préparée** : l'interface intègre un
  sélecteur pour six langues (français et cinq langues ouest-africaines),
  avec une démonstration fonctionnelle complète (réponses et synthèse
  vocale) en français, posant les bases de l'intégration future des
  langues locales en partenariat avec des locuteurs natifs.

## 7.3 Prochaines étapes de validation

Les prochaines étapes visent à transformer ce prototype en résultats
mesurables :

- Déploiement pilote auprès d'une coopérative partenaire (objectif détaillé
  en section 6) pour collecter les premiers retours d'usage réels.
- Constitution d'un corpus d'images de cultures ouest-africaines (cacao,
  manioc, igname, maïs, riz) en conditions réelles, pour l'entraînement du
  modèle de vision par ordinateur de production.
- Mesure des premiers indicateurs d'impact : taux d'adoption, nombre de
  diagnostics réalisés, et, à plus long terme, retours qualitatifs des
  agriculteurs sur l'utilité des recommandations.

Ces étapes constituent la base sur laquelle les résultats quantitatifs
(rendements, réduction des pertes, revenus) pourront être mesurés et
documentés lors des prochaines phases du projet.
