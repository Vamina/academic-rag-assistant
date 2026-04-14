---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_1
page_end: 22
page_start: 1
source: data_step00/Cours_1.pdf
title: Cours_1
---

## Machine Learning

Alexis BOGROFF

alexis.bogroff.prof@gmail.com

## Session 1

Introduction

Vue d'ensemble des cas d'usage

ML standard

Deep Learning

Categories

Méthodes

Sorbonne Data Analytics

1. Introduction

## Introduction

Présentation objectifs

Syllabus ensemble sessions

Présentation enseignant

## Objectifs

Culture ML & Deep Learning

Compréhension catégories & cas d'usage

Maîtrise théorique concepts fondamentaux

Connaissance méthodologie modélisation

Capacité implémentation Python

Capacité évaluation et amélioration des performances

Connaissances risques et limites

## Syllabus

Présentation du syllabus ML 1 de l'ensemble du cours cf. Machine Learning > syllabus_sda_ml.pdf

## Enseignant

## Alexis BOGROFF

Linkedin

Enseignement depuis 6 ans

Matières : Python, Data Analyse, Machine Learning

Ecoles : Sorbonne, ESILV, OpenClassrooms, Dauphine

Exp. pro.: Finance société de gestion, recherche H2020

2. Vue d'ensemble des cas d'usage

## Machine Learning (ML) standard

Régression: prédiction prix maison

Classification: prédiction spam / non-spam

Clustering: regroupement clients

Ressource: Scikit-Learn

## Deep Learning (DL)

Recommandation: Google Ads, Leroy Merlin

Vision: OCR (texte), reconnaissance objets

NLP: topic modeling, Chatbots (LLMs)

RL: Reinforcement Learning

## · Ressources:

PapersWithCode

HugginFace

3. Explication catégories / techniques

## AI, ML, DL, Maths

## Régression

## Régression linéaire >

| Surface (X) | Prix (Y) |
|---------------|------------|
| 20 m2 | 200.000 € |
| 40 m2 | 400.000 € |
| 60 m2 | 600.000 € |

## Régression polynomiale >

| 20 m2 | 350.000 € |
| 40 m2 | 410.000 € |
| 60 m2 | 460.000 € |

## Classification

## Régression logistique >

Prix surévalués au-dessus, sous-évalués en dessous

Comment expliquer ce constat ? Nécessite des données supplémentaires : "qualité du logement" ( 𝑋2 )

## SimulatedHousePriceswithClassification(OverpricedvsUnderpriced)

Classification visualisée selon la qualité du logement

Classification visualisée selon la surface du logement

## Clustering

Déduire des groupes cohérents

Toute personne normalement constituée voit ici 3 groupes.

Pourquoi ?

Comment un algorithme peut-il:

attribuer les individus à un groupe spécifique

déduire le nombre de groupes

## Customer Segmentation using K-Means Clustering

K-means: Oups ?

Ça n'a pas l'air si simple.

## Méthodologie:

Initialisation

Capture

Re-centrage

Itération jusqu'à convergence

## CustomerSegmentationusingK-MeansClustering

Gaussian Mixture Model (GMM)

Méthodologie similaire*, mais :

K-means distance sphérique

GMM distance élipsoïdale

*Même ordre des étapes, mais les étapes sont sensiblement différentes

DBSCAN

Mesure de densité, considère ensemble les points qui se "touchent"

Déduit automatiquement le nombre de groupes. Contrairement au k-means et GMM

## CustomerSegmentationusingDBSCAN
