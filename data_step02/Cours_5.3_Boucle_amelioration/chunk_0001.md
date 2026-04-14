---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_5.3_Boucle_amelioration
page_end: 13
page_start: 1
source: data_step00/Cours_5.3_Boucle_amelioration.pdf
title: Cours_5.3_Boucle_amelioration
---

## Machine Learning

## Session 8

## Boucle d'amélioration

Model based vs Data based

1.Vérification données

2.Augmentation données

3.Feature engineering

4.Interprétabilité

2.Data Ops, ML Ops

3.Limites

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

## Augmentation des données

## Volume.

Récolter davantage d'individus

## Qualité.

Reprendre le processus pour améliorer la qualité des données récupérées

## Variables.

Récupérer des nouveaux signaux

Transformer davantage les variables présentes (feature engineering)

## Données synthétiques.

Générer des nouvelles données à partir de modèles (basés sur compréhension de données déjà récupérées, e.g. via loi normale, LLMs)

## Interprétabilité

## Globale.

Importance d'une variable sur les prédictions de l'ensemble du jeu de données

Importance d'une variable pour un individu en particulier

SHAP

https://shap.readthedocs.io

## Data Ops

Quoi ?

Production en

continu

Principe d'agilité, permet de délivrer à une fréquence plus élevée, tente d'automatiser un maximum le workflow, obtenir le feedback des utilisateurs et clients.

Exemple : DevOps + utilisation de sklearn.pipeline, dashboard (Tableau, Power BI)

https://datascientest.com/dataops

## ML Ops

Production en continu !

Même principe que le DevOps et le DataOps, mais appliqué également à la mise en production des algorithmes de ML .

Exemple : DevOps + WandB

https://www.ml4devs.com/articles/mlopsmachine-learning-life-cycle/

## Limites

## Intrinsèques au modèle.

Extrapolation pour RF, LLMs

Hypothèses modèles : normalité, linéarité, lors d'évènement extrêmes

Modèle limité

Mesures inappropriées pour l'objectif métier

Volume et diversité des données non représentatives

Droit utilisation données (privées, protégées droits d'auteurs)

Ethique : sexe, contrôle continu vie privée (big brother)
