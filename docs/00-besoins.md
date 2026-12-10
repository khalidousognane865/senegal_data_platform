#  Analyse des besoins

## 1. Contexte et objectif

Les données publiques du Sénégal (météo, qualité de l'air et indicateurs socio-économiques) sont dispersées dans plusieurs API, difficiles à comparer et rarement historisées.

L'objectif est de construire une plateforme automatisée permettant de centraliser, historiser et analyser ces données de manière fiable et documentée.

## 2. Utilisateurs cibles

- **Analyste environnemental :** suivre l'évolution du PM2.5 par ville et comparer les niveaux de pollution aux seuils recommandés.
- **Journaliste / Chercheur :** croiser les données météorologiques, environnementales et socio-économiques.
- **Data Scientist :** exploiter des données propres et documentées pour ses analyses et modèles.

## 3. User Stories

- En tant qu'analyste, je veux consulter le PM2.5 moyen par ville et par mois afin d'identifier les villes les plus exposées.
- En tant que chercheur, je veux regrouper la météo et la qualité de l'air dans une même table horaire afin d'étudier leurs corrélations.
- En tant que mainteneur, je veux rejouer une collecte sans créer de doublons afin de corriger les erreurs.
- En tant que mainteneur, je veux être alerté lorsqu'une source est vide ou en retard afin d'éviter les données incorrectes.

## 4. Priorisation MoSCoW

| Priorité | Fonctionnalités |
|---|---|
| **Must** | Collecte météo et qualité de l'air pour 5 villes, stockage brut, chargement idempotent, transformations et tests de qualité. |
| **Should** | Indicateurs Banque mondiale, données historiques, dashboard et CI avec GitHub Actions. |
| **Could** | Alertes, documentation dbt publiée, adaptation à Snowflake ou Databricks. |
| **Won't** | Streaming temps réel, prévisions ML et cloud payant. |

## 5. Contraintes

- Machine personnelle avec RAM limitée.
- Connexion Internet variable : retries, timeouts et collectes rejouables.
- Budget nul : outils open source et services gratuits.
- Durée du projet : **2 semaines**.

## 6. Indicateurs de succès

- 10 villes intégrées sans lacune inexpliquée sur la période choisie.
- 0 doublon après rejeu d'une collecte.
- Au moins 50 tests dbt réussis.
- Démarrage complet avec une seule commande.
- Temps de traitement d'une journée inférieur à 2 minutes.