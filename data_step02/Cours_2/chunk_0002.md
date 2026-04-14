---
auteur du cours: Alexis Bogroff
chunk_index: 2
document_dir: data_step01\Cours_2
page_end: 29
page_start: 17
source: data_step00/Cours_2.pdf
title: Cours_2
---

## Accuracy.

Focus sur les bonnes réponses

Focus sur les défauts de paiements (classe minoritaire)

## Dataset Split

Quoi et pourquoi ?

Objectif ultime : fonctionner en production.

Entraînement sur données passées

Evaluation performances sur données passées

=> Besoin de simuler le futur sur données passées

## Comment ?

>>> from sklearn.model_selection import train_test_split >>> X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)

## Possibilités

70% train, 30% test

50% train, 20% cross-validation, 30% test

Dépend du volume de données, si petit => majorité en train

## Good fit, over/under-fitting

Objectif ultime ?

fonctionner en production.

Equilibre complexité modèle,. adaptée au problème

Mémorisation vs.

Détection de pattern

Evaluation performances sur jeu de train et jeu de test .

Objectif : perf. train = perf. test

## Double descent

Modèles simples vs.

Deep Learning

Intérêt à augmenter complexité du modèle au-delà du point d'overfitting maximum

## Optimisation hyper-paramètres

Hyper-paramètres = paramètres qui ne s'entraînent pas*

## Méthodes

Manuelle

Grid-search

Optimisation Bayesienne

## Features transformations

Quoi ? Objectif ultime ? fonctionner en production. Modification des variables Création de variables synthétiques exemples - date de naissance => age - prix => log(prix)

## Entraînement I

Install & Import Sklearn

Fit régression linéaire

Fit régression polynomiale

Séparer jeu de données en train et test

Evaluation goodness of fit train et test sets

Définir le degré de polynome idéal
