<!-- source_pdf: data_step00/Cours_1.pdf -->

<!-- page: 1 -->


## Machine Learning

Alexis BOGROFF

alexis.bogroff.prof@gmail.com


<!-- page: 2 -->


## Session 1

Introduction

Vue d'ensemble des cas d'usage

ML standard

Deep Learning

Categories

Méthodes


<!-- page: 3 -->


Sorbonne Data Analytics

1. Introduction


<!-- page: 4 -->


## Introduction

Présentation objectifs

Syllabus ensemble sessions

Présentation enseignant


<!-- page: 5 -->


## Objectifs

Culture ML & Deep Learning

Compréhension catégories & cas d'usage

Maîtrise théorique concepts fondamentaux

Connaissance méthodologie modélisation

Capacité implémentation Python

Capacité évaluation et amélioration des performances

Connaissances risques et limites


<!-- page: 6 -->


## Syllabus

Présentation du syllabus ML 1 de l'ensemble du cours cf. Machine Learning > syllabus_sda_ml.pdf


<!-- page: 7 -->


## Enseignant

## Alexis BOGROFF

alexis.bogroff.prof@gmail.com

Linkedin

Enseignement depuis 6 ans

Matières : Python, Data Analyse, Machine Learning

Ecoles : Sorbonne, ESILV, OpenClassrooms, Dauphine

Exp. pro.: Finance société de gestion, recherche H2020


<!-- page: 8 -->


2. Vue d'ensemble des cas d'usage


<!-- page: 9 -->


## Machine Learning (ML) standard

Régression: prédiction prix maison

Classification: prédiction spam / non-spam

Clustering: regroupement clients

Ressource: Scikit-Learn


<!-- page: 10 -->


## Deep Learning (DL)

Recommandation: Google Ads, Leroy Merlin

Vision: OCR (texte), reconnaissance objets

NLP: topic modeling, Chatbots (LLMs)

RL: Reinforcement Learning

## · Ressources:

PapersWithCode

HugginFace


<!-- page: 11 -->


3. Explication catégories / techniques


<!-- page: 12 -->


## AI, ML, DL, Maths


<!-- page: 13 -->


## Régression

## Régression linéaire >

| Surface (X)   | Prix (Y)   |
|---------------|------------|
| 20 m2         | 200.000 €  |
| 40 m2         | 400.000 €  |
| 60 m2         | 600.000 €  |


<!-- page: 14 -->


## Régression

## Régression polynomiale >

| Surface (X)   | Prix (Y)   |
|---------------|------------|
| 20 m2         | 350.000 €  |
| 40 m2         | 410.000 €  |
| 60 m2         | 460.000 €  |


<!-- page: 15 -->


## Classification

## Régression logistique >

Prix surévalués au-dessus, sous-évalués en dessous

Comment expliquer ce constat ? Nécessite des données supplémentaires : "qualité du logement" ( 𝑋2 )

## SimulatedHousePriceswithClassification(OverpricedvsUnderpriced)


<!-- page: 16 -->


## Classification

## Régression logistique >

Classification visualisée selon la  qualité  du logement


<!-- page: 17 -->


## Classification

## Régression logistique >

Classification visualisée selon la  surface  du logement


<!-- page: 18 -->


## Clustering

Déduire des groupes cohérents

Toute personne normalement constituée voit ici 3 groupes.

Pourquoi ?

Comment un algorithme peut-il:

attribuer les individus à un groupe spécifique

déduire le nombre de groupes

## Customer Segmentation using K-Means Clustering


<!-- page: 19 -->


## Clustering

K-means: Oups ?

Ça n'a pas l'air si simple.

## Méthodologie:

Initialisation

Capture

Re-centrage

Itération jusqu'à convergence

## CustomerSegmentationusingK-MeansClustering


<!-- page: 20 -->


## Clustering

Gaussian Mixture Model (GMM)

Méthodologie similaire*, mais :

K-means distance sphérique

GMM distance élipsoïdale

*Même ordre des étapes, mais les étapes sont sensiblement différentes


<!-- page: 21 -->


## Clustering

DBSCAN

Mesure de densité, considère ensemble les points qui se "touchent"

Déduit automatiquement le nombre de groupes. Contrairement au k-means et GMM

## CustomerSegmentationusingDBSCAN


<!-- page: 22 -->


## Autres catégories

Réduction dimension

Avec le  T-SNE .

Evaluation locale i.e. délimitations des clusters

Error = 2.08%

Error = 1.13%


<!-- page: 23 -->


## Autres catégories

Réduction dimension

Avec le  PCA .

Evaluation globale i.e. forme principale


<!-- page: 24 -->


## Formulation problème

Définir le problème:

Type: Régression, classification, clustering ?

Approche: Supervisée, non supervisée ? (à suivre)

Évaluer les données disponibles:

Volume nécessaire

Disponibilité et qualité des données

Objectifs et contraintes:

Résultats attendus, et mesures d'évaluation (KPIs)

Temps, ressources, budget, techniques


<!-- page: 25 -->


Sorbonne Data Analytics

4. Méthodes


<!-- page: 26 -->


## ML Supervisé vs Non Supervisé

Supervisé  = étiquette / label / Y Régression, classification

Non supervisé  = pas d'étiquette

Clustering, réduction dimension


<!-- page: 27 -->


## Modèles simples vs DL

Adapté au problème: overfitting/underfitting

Interprétable: poids, variables, résultats

Complexité algorithmique / scalable: 𝐵𝑖𝑔 𝑂 𝑛

Volume données requis, prétraitements requis

Temps de développement / déploiement

Robustesse, flexibilité

Maintenance, mise à jour


<!-- page: 28 -->


## Modèles simples vs DL

Goodness of fit vs

Complexité


<!-- page: 29 -->


## Méthodes complémentaires

Semi-supervisé

Reinforcement Learning

Self-play

Diffusion

Auto-encoder

GANs


<!-- page: 30 -->


Sorbonne Data Analytics

Merci pour votre attention
