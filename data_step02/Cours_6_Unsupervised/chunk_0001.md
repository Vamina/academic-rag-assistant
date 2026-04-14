---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_6_Unsupervised
page_end: 20
page_start: 1
source: data_step00/Cours_6_Unsupervised.pdf
title: Cours_6_Unsupervised
---

## Advanced Data Analytics - Machine Learning with Python

Alexis Bogroff

June 7, 2025

## Presenter

Alexis Bogroff Lecturer and Mentor in Data Science at Paris 1 Panthéon-Sorbonne, ESILV, Openclassrooms, EM-Lyon

4 years Teaching Assistant and lecturer in VBA, Python for finance, SQL, Data Analysis and Data Science

9 months Researcher Assistant at Paris 1 Panthéon-Sorbonne within H2020 European Project

1 year Data Scientist at Pléiade Asset Management

## Unsupervised Learning

Clustering

Dimensionality reduction

Anomaly detection

## Clustering Objective

Assemble points into groups

Result depend on data and algorithm

## Clustering Models

K-means

Hierarchical clustering (dendrogram)

DBSCAN

See more at Clusering models comparison

## K-means Clustering - Init phase

## Example data

## Randomly define centroids

Attribute data points to nearest centroid

## K-means Clustering - Iterate

Iterate

Re-compute centroids positions = average position of captured data points

Re-attribute data points to nearest centroid (since centroids moved, nearest data points might not be the same)

Stop when converged: all points attributed to same group after next iteration

See K-means demonstration notebook

## K-means Clustering - Characteristics

## Pros

Easy to understand and implement

Fast to converge on small to large datasets, no convergence issue

Drawbacks

Requires to pre-define the number of centroids (groups)

Mostly for spherical shaped groups

Poor to find groups of different sizes

Difficulty to handle noise

## K-means Clustering - Define number of clusters

Elbow method

Elbow on the plot is the best number of K (centroids)

Mathematically change sign of second order derivative for the marginal gain

Silhouette method

Shows distance between points of a cluster with points of the nearest cluster

Silhouette coefficient should be higher than threshold

For more see Silhouette analysis

## Hierarchical Clustering / Dendrogram

Tree structure

Distance

## Dimensionality reduction - Objectives

Often used as data preparation techniques

Or for visualization purposes

Large dataset with many variables

Long and costly computations

Performances hindered by noise and multicolinearity

Difficulty for interpretation

Less is more: parcimony principle

## Dimensionality reduction - Models

Principal Components Analysis (PCA)

T-SNE for visualization mostly

## PCA for dimension reduction

PCA creates Factorial planes (F1, F2, F3, F4, etc.)

First planes capture the most variance (information)

PCA creates Principal Components (linear transformations of variables)

First components capture the most variance (information)

It also computes Eigenvalues

Using PCA partly means selecting the right number of PC (principal components)

Advantages

Helps understand relation between variables

Relatively simple and efficient method on small and large data

Conserves the general data aspect

Opacify variables makes it harder for explanability

Linear model, requires linear relations (exists a kernel version)

Requires to standardize / normalize data
