<!-- source_pdf: data_step00/Cours_6.3_Dbscan.pdf -->

<!-- page: 1 -->


## Lecture: DBSCAN, Density-Based Spatial Clustering of Applications with Noise

Alexis BOGROFF

SDA

June 7, 2025


<!-- page: 2 -->


## History

Introduced in 1996.

Developed by Martin Ester, Hans-Peter Kriegel, J¨ org Sander, and Xiaowei Xu 1 .

1 Wikipedia: https://en.wikipedia.org/wiki/DBSCAN


<!-- page: 3 -->


## Pros & Cons

## Pros

Non-parametric.

No need to set the number of clusters (k).

Can fit complex cluster shapes.

Reduces the single-link effect (thin lines of points connecting clusters).

Robust to outliers.

Intuitive hyperparameters.

## Cons

Sensitive to hyperparameters.

Difficult to handle varying cluster densities.

Suffers from the curse of dimensionality (Euclidean distance based).


<!-- page: 4 -->


## DBSCAN vs Other Clustering Methods


<!-- page: 5 -->


## What is Density?


<!-- page: 6 -->


## Algorithm

Core points : Must have at least MinPts neighbors (closer than glyph[epsilon1] ).

Border points : Neighbor of a core point but do not satisfy MinPts .

Noise points : Do not satisfy both, hence do not belong to any cluster.

Points within a cluster are mutually density-connected .


<!-- page: 7 -->


## Hyperparameters

Distance metric: Way to measure the distance between two points.

Default: Euclidean

High dim: Cosinus or reduce using PCA, T-SNE.

Other: Domain knowledge (Manhattan, Spherical)

glyph[epsilon1] : Maximum distance between two points to consider them neighbors.

Determined using the K-distance plot (similar to the Elbow plot).

Domain knowledge can help.

MinPts : Minimum number of points to form a cluster (including the point itself).

Must be ≥ 3.

A larger MinPts ensures significant clusters.

Empirical rule: MinPts ≈ n dim +1.


<!-- page: 8 -->


## Plots to Set Hyperparameters 2

45


<!-- page: 9 -->


## Alternative: HDBSCAN

Hierarchical version of DBSCAN:

Better suited for clusters of varying densities.

More difficult to interpret.

More computanionally expensive O ( n 3 ) vs O ( n 2 ) or O ( log ( n )) for DBSCAN.

DBSCAN with MinPts ≤ 2 is equivalent to hierarchical clustering with single-linkage, cutting the dendrogram at height glyph[epsilon1] .


<!-- page: 10 -->


## Scenario & Time Complexity Comparison

| Algorithm    | Time Complexity                                 | Scalability   | Strengths                                                | Weaknesses                                                    |
|--------------|-------------------------------------------------|---------------|----------------------------------------------------------|---------------------------------------------------------------|
| K-Means      | O ( nkdi )                                      | High          | Fast, scalable                                           | Needs k , spherical clusters                                  |
| GMM          | O ( nkdi )                                      | Mod-High      | Semi-flexible shapes                                     | Needs k , slow convergence (more iters than k-means)          |
| Hierarchical | O ( n 2 )                                       | Low           | No k, captures hierarchy                                 | Computationally expensive                                     |
| DBSCAN       | O ( n log n ) (KD-tree) O ( n 2 ) (Brute force) | Moderate      | No k, detects noise, finds ar- bitrarily shaped clusters | Does not force spherical shapes, sensitive to glyph[epsilon1] |


<!-- page: 11 -->


## Exercise: Olist Customers Analysis

Objective:

Analyze Olist customer data.

Load, analyze, and merge customer datasets (coherent variables).

Apply clustering methods: K-means, GMM, Hierarchical Clustering, DBSCAN.

Optimize each method (Elbow plot, Silhouette score).

Select the most appropriate method per use case.

Evaluate and compare clusters using T-SNE and ARI.

Assess maintenance frequency with backward evaluation and ARI.

Recommend a retraining periodicity.
