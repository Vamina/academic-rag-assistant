<!-- source_pdf: data_step00/Cours_2.pdf -->

<!-- page: 1 -->


## Machine Learning

Alexis BOGROFF

alexis.bogroff.prof@gmail.com


<!-- page: 2 -->


## Session 2

## 1. Préparation des données

Sélection des variables

Principe de parcimonie, compléxité

Equilibre des classes

Dataset split

Good fit, overfitting et double descent

Optimisation hyper-paramètres

Features transformations

Entraînement I


<!-- page: 3 -->


## Préparation des données

Sélection des variables

Principe de parcimonie, compléxité

Equilibre des classes

Dataset split

Good fit, overfitting et double descent

Optimisation hyper-paramètres

Features transformations


<!-- page: 4 -->


## Sélection des variables

Pour quel objectif ? (RGPD)

## Prédiction prix voiture

Marque

Modèle

Etat

Nb kilomètres

Lieu

## Prédiction prix poire

Espèce

Poids

Etat

Bio

Lieu


<!-- page: 5 -->


## Sélection des variables

Pour quel objectif ? (RGPD)

## Prédiction défaut faux billet

Longueur

Largeur

Poids

## Prédiction météo

Température

Humidité

Pression

Précipitations ml


<!-- page: 6 -->


## Sélection des variables

Pour quel objectif ? (RGPD)

## Régression

vs.

-Texte

Variables qualitatives

-Chiffres Variables quantitatives Variables booléennes

## Computer Vision  (Deep Learning)

-Photos

-Vidéos


<!-- page: 7 -->


## Sélection des variables

Pour quel objectif ? (RGPD)

## Computer Vision.

Photos / vidéos bonne & mauvaise poire Photos / vidéos bonne & mauvaise voiture Photos / vidéos vrais & faux billets Photos / vidéos satellite au cours du temps

## Dimension problème ?

Combien de variables 4 vs 1920 x 1080 x 3

Quel espace de stockage Pour 100.000 data: 4 x 600 KB vs 600 GB

Quel compute CPU vs GPU

Quel modèle Régression simple vs Deep (CNN, Transfo.)


<!-- page: 8 -->


## Sélection des variables

## Domain Knowledge

Recul, bon sens

Solutions simples

Programmes spécifiques

Variables utiles connues via expérience et formation

vs.

## Approche Quantitative.

Manque de recul

Solution complexes

Modèles généraux

Variables utiles trouvées via mesures statistiques


<!-- page: 9 -->


## Sélection des variables (individus)

## Non Représent..

Déséquilibre classes

Volume données insuffisant

Mauvaise sélection des individus (biais)

## Représentative.

Equilibre classes

Volume données adapté

Sélection individus aléatoire ou attentive

Variable faiblement corrélée

## Sur-Représent..

Déséquilibre classes

Variable fortement corrélée

Transformation onehot encoder explosive


<!-- page: 10 -->


## Préparation des données

Sélection des variables

Principe de parcimonie, compléxité

Equilibre des classes

Dataset split

Good fit, overfitting et double descent

Optimisation hyper-paramètres

Features transformations


<!-- page: 11 -->


## Parcimonie

= Maximiser performances en minimisant le coût / risque

= Equilibre et précaution

## Quoi ?

Complexité approche et modèle

Volume données

Quantité et complexité compute

Stabilité, évolutivité, maintenance, interprétabilité


<!-- page: 12 -->


## Parcimonie

## Peu complexe

Facile

Rapide

Interprétable

Peu de maintenance

Risque underfitting

Problèmes simples uniquement

Peu scalable

Pas de transfert learning

## Très complexe

Implémentation complexe

Lourd et lent

Difficilement interprétable

Maintenance coûteuse

Risque overfitting

Problèmes complexes

Scalable

Transfert learning


<!-- page: 13 -->


## Préparation des données

Sélection des variables

Principe de parcimonie, compléxité

Equilibre des classes

Dataset split

Good fit, overfitting et double descent

Optimisation hyper-paramètres

Features transformations


<!-- page: 14 -->


## Equilibre des classes

## Classes équilibrées.

Accuracy utilisable

50 % chien 50 % chats

Modèle naïf = 50% perf.

## Classes déséquilibrées .

Accuracy in utilisable

99 % chien 1 % chats

Modèle naïf = 99% perf.


<!-- page: 15 -->


## Equilibre des classes

Comment corriger problème déséquilibre ?

Utilisation autre mesure de performance (Accuracy => Recall)

Création données synthétiques (transformations, interpolations) (2k chiens vs 1k chats => 2k chiens vs 2k chats)

Suppression données classe majoritaire (2k chiens vs 1k chats => 1k chiens vs 1k chats)

Réviser le problème (finance prédiction défaut vs prédiction baisse)

Modèle connu:  SMOTE.


<!-- page: 16 -->


## Equilibre des classes

## Accuracy.

Focus sur les bonnes réponses

Focus sur les défauts de paiements (classe minoritaire)


<!-- page: 17 -->


## Préparation des données

Sélection des variables

Principe de parcimonie, compléxité

Equilibre des classes

Dataset split

Good fit, overfitting et double descent

Optimisation hyper-paramètres

Features transformations


<!-- page: 18 -->


## Dataset Split

Quoi et pourquoi ?

Objectif ultime : fonctionner en  production.

mais

Entraînement sur données passées

Evaluation performances sur données passées

=> Besoin de simuler le futur sur données passées


<!-- page: 19 -->


## Dataset Split

## Comment ?

>>> from sklearn.model_selection import train_test_split >>> X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=42)

## Possibilités

70% train, 30% test

50% train, 20% cross-validation, 30% test

Dépend du volume de données, si petit => majorité en train


<!-- page: 20 -->


## Préparation des données

Sélection des variables

Principe de parcimonie, compléxité

Equilibre des classes

Dataset split

Good fit, overfitting et double descent

Optimisation hyper-paramètres

Features transformations


<!-- page: 21 -->


## Good fit, over/under-fitting

## Quoi ?

Objectif ultime ?

fonctionner en  production.

Equilibre  complexité modèle,. adaptée au problème

Mémorisation vs.

Détection de pattern


<!-- page: 22 -->


## Good fit, over/under-fitting

## Comment ?

Objectif ultime ?

fonctionner en  production.

Evaluation performances sur jeu de train et jeu de test .

Objectif : perf. train = perf. test


<!-- page: 23 -->


## Double descent

## Quoi ?

Modèles simples vs.

Deep Learning

Intérêt à augmenter complexité du modèle au-delà du point d'overfitting maximum


<!-- page: 24 -->


## Préparation des données

Sélection des variables

Principe de parcimonie, compléxité

Equilibre des classes

Dataset split

Good fit, overfitting et double descent

Optimisation hyper-paramètres

Features transformations


<!-- page: 25 -->


## Optimisation hyper-paramètres

## Quoi ?

Objectif ultime ?

fonctionner en  production.

Hyper-paramètres = paramètres qui ne s'entraînent pas*

## Méthodes

Manuelle

Grid-search

Optimisation Bayesienne


<!-- page: 26 -->


## Préparation des données

Sélection des variables

Principe de parcimonie, compléxité

Equilibre des classes

Dataset split

Good fit, overfitting et double descent

Optimisation hyper-paramètres

Features transformations


<!-- page: 27 -->


## Features transformations

Quoi ? Objectif ultime ? fonctionner en  production. Modification des variables Création de variables synthétiques exemples - date de naissance => age - prix => log(prix)


<!-- page: 28 -->


## Entraînement I

Install & Import Sklearn

Fit régression linéaire

Fit régression polynomiale

Séparer jeu de données en train et test

Evaluation goodness of fit train et test sets

Définir le degré de polynome idéal


<!-- page: 29 -->


Sorbonne Data Analytics

Merci pour votre attention
