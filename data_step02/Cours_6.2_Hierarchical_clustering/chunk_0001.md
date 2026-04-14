---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_6.2_Hierarchical_clustering
page_end: 12
page_start: 1
source: data_step00/Cours_6.2_Hierarchical_clustering.pdf
title: Cours_6.2_Hierarchical_clustering
---

## Lecture: Hierarchical Clustering

Alexis BOGROFF SDA June 7, 2025

## Introduction to Hierarchical Clustering

Unsupervised learning method for grouping similar data points.

Alternative to K-means, GMM, DBSCAN which is easier to interpret.

Number of clusters is defined a-posteriori (as opposed to k-means).

Builds a hierarchy of clusters visualized using a dendrogram (sort of tree).

## Two approaches

## · Agglomerative

Bottom-Up.

Individual points are merged into larger clusters.

## · Divisive

Top-Down

The whole dataset is recursively splitted.

E.g. Recursive k-means.

## Dendrogram

## Steps in Agglomerative Clustering

Compute the distance matrix for all points using a specific distance metric .

Assign each point to its own cluster.

Find and merge the closest clusters using a linkage criteria .

Update the distance matrix and repeat until one cluster remains.

## Distance Metrics

Impact greatly the result, though no consistent statistical way to pick the best.

Quantitative variables: Manhattan distance, Euclidean Distance

Qualitative variables: Hamming Distance

## Linkage Criteria Between Clusters

## How is the distance between clusters measured - impacts how they merge:

Single Linkage: Minimum distance between any two points in different clusters.

Complete Linkage: Maximum distance between points in different clusters.

Average Linkage: Mean distance between points in different clusters.

Ward's Method: Minimizes variance within clusters.

## Cluster Distance Measures

## Single Link (Minimum Distance) 3

Distance between the closest elements in clusters.

Produces long chains of clusters.

## Complete Link (Maximum Distance)

Distance between the farthest elements in clusters.

Encourages compact, spherical clusters.

## Cluster Distance Measures (cont.)

## Average Link (Mean Pairwise Distance)

Average of all pairwise distances.

Less affected by outliers than single or complete link.

## Centroid Distance

Measures distance between the centroids (means) of two clusters.

## Ward's Method (Variance-Based)

## Ward's Method (Minimizes the Increase in Within-Cluster Variance)

Considers how merging two clusters affects the total variance.

Weighted by cluster sizes to prevent bias towards smaller clusters.

## How to Choose a Linkage Method?

Single Linkage: Good for identifying elongated clusters, but prone to chaining.

Complete Linkage: Produces compact clusters, but sensitive to outliers.

Average Linkage: A balanced approach.

Ward's Method: Optimal for variance minimization, commonly used in practice.

## Advantages and Disadvantages of Hierarchical Clustering

## Advantages:

No need to specify the number of clusters in advance.

Creates a hierarchical representation of data.

## Disadvantages:

Computationally expensive (O(n ² ) or O(n ³ )).

Sensitive to outliers.
