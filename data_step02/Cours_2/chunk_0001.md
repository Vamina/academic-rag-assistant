---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_2
page_end: 18
page_start: 1
source: data_step00/Cours_2.pdf
title: Cours_2
---

## Machine Learning

Alexis BOGROFF

alexis.bogroff.prof@gmail.com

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

## Préparation des données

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

Bio

## Prédiction défaut faux billet

Longueur

Largeur

## Prédiction météo

Température

Humidité

Pression

Précipitations ml

## Régression

vs.

-Texte

Variables qualitatives

-Chiffres Variables quantitatives Variables booléennes

## Computer Vision (Deep Learning)

-Photos

-Vidéos

## Computer Vision.

Photos / vidéos bonne & mauvaise poire Photos / vidéos bonne & mauvaise voiture Photos / vidéos vrais & faux billets Photos / vidéos satellite au cours du temps

## Dimension problème ?

Combien de variables 4 vs 1920 x 1080 x 3

Quel espace de stockage Pour 100.000 data: 4 x 600 KB vs 600 GB

Quel compute CPU vs GPU

Quel modèle Régression simple vs Deep (CNN, Transfo.)

## Domain Knowledge

Recul, bon sens

Solutions simples

Programmes spécifiques

Variables utiles connues via expérience et formation

## Approche Quantitative.

Manque de recul

Solution complexes

Modèles généraux

Variables utiles trouvées via mesures statistiques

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

Variable fortement corrélée

Transformation onehot encoder explosive

## Parcimonie

= Maximiser performances en minimisant le coût / risque

= Equilibre et précaution

## Quoi ?

Complexité approche et modèle

Volume données

Quantité et complexité compute

Stabilité, évolutivité, maintenance, interprétabilité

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

## Equilibre des classes

## Classes équilibrées.

Accuracy utilisable

50 % chien 50 % chats

Modèle naïf = 50% perf.

## Classes déséquilibrées .

Accuracy in utilisable

99 % chien 1 % chats

Modèle naïf = 99% perf.

Comment corriger problème déséquilibre ?

Utilisation autre mesure de performance (Accuracy => Recall)

Création données synthétiques (transformations, interpolations) (2k chiens vs 1k chats => 2k chiens vs 2k chats)

Suppression données classe majoritaire (2k chiens vs 1k chats => 1k chiens vs 1k chats)

Réviser le problème (finance prédiction défaut vs prédiction baisse)

Modèle connu: SMOTE.

## Accuracy.

Focus sur les bonnes réponses

Focus sur les défauts de paiements (classe minoritaire)
