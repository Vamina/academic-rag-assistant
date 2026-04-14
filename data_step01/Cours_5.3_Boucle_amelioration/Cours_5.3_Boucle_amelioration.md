<!-- source_pdf: data_step00/Cours_5.3_Boucle_amelioration.pdf -->

<!-- page: 1 -->


## Machine Learning

Alexis BOGROFF

alexis.bogroff.prof@gmail.com


<!-- page: 2 -->


## Session 8

## Boucle d'amélioration

Model based vs Data based

1.Vérification données

2.Augmentation données

3.Feature engineering

4.Interprétabilité

2.Data Ops, ML Ops

3.Limites


<!-- page: 3 -->


## Boucle d'amélioration

Model based vs Data based

Data Ops, ML Ops

Limites


<!-- page: 4 -->


## Vérification données

Étudier pourquoi certains individus sont mal classifiés

Approfondir le nettoyage de base

Données manquantes

Données redondantes

Outliers

Reprise encodage variables catégorielles

Corrélations

Etiquettes mal créées (label chien sur image de chat)

Equilibre des classes

Consistance des données (au fil du temps, entre les sources)


<!-- page: 5 -->


## Augmentation des données

## Volume.

Récolter davantage d'individus

## Qualité.

Reprendre le processus pour améliorer la qualité des données récupérées

## Variables.

Récupérer des nouveaux signaux

Transformer davantage les variables présentes (feature engineering)


<!-- page: 6 -->


## Augmentation des données

## Données synthétiques.

Générer des nouvelles données à partir de modèles (basés sur compréhension de données déjà récupérées, e.g. via loi normale, LLMs)


<!-- page: 7 -->


## Interprétabilité

## Globale.

Importance d'une variable sur les prédictions de l'ensemble du jeu de données

Importance d'une variable pour un individu en particulier

SHAP

https://shap.readthedocs.io


<!-- page: 8 -->


## Boucle d'amélioration

1. Model based vs Data based 2. Data Ops, ML Ops 3. Limites


<!-- page: 9 -->


## Data Ops

Quoi ?

Production en

continu

Principe d'agilité, permet de délivrer à une fréquence plus élevée, tente d'automatiser un maximum le workflow, obtenir le feedback des utilisateurs et clients.

Exemple : DevOps + utilisation de sklearn.pipeline, dashboard (Tableau, Power BI)

https://datascientest.com/dataops


<!-- page: 10 -->


## ML Ops

Quoi ?

Production en continu !

Même principe que le DevOps et le DataOps, mais appliqué également à la mise en production des algorithmes de ML .

Exemple : DevOps + WandB

https://www.ml4devs.com/articles/mlopsmachine-learning-life-cycle/


<!-- page: 11 -->


## Boucle d'amélioration

1. Model based vs Data based 2. Data Ops, ML Ops 3. Limites


<!-- page: 12 -->


## Limites

## Intrinsèques au modèle.

Extrapolation pour RF, LLMs

Hypothèses modèles : normalité, linéarité, lors d'évènement extrêmes

Modèle limité

Mesures inappropriées pour l'objectif métier

Volume et diversité des données non représentatives

Droit utilisation données (privées, protégées droits d'auteurs)

Ethique : sexe, contrôle continu vie privée (big brother)


<!-- page: 13 -->


Sorbonne Data Analytics

Questions

Merci pour votre attention
