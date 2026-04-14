---
auteur du cours: Alexis Bogroff
chunk_index: 2
document_dir: data_step01\Cours_6.2_Hierarchical_clustering
page_end: 15
page_start: 12
source: data_step00/Cours_6.2_Hierarchical_clustering.pdf
title: Cours_6.2_Hierarchical_clustering
---

## Advantages and Disadvantages of Hierarchical Clustering

## Advantages:

No need to specify the number of clusters in advance.

Creates a hierarchical representation of data.

## Disadvantages:

Computationally expensive (O(n ² ) or O(n ³ )).

Sensitive to outliers.

## Use Cases

Gene expression analysis in biology.

Customer segmentation in marketing.

Document clustering in text analysis.

Fraud detection in finance.

Anomaly detection in network security.

Social network analysis for community detection.

Recommendation systems for personalized suggestions.

## Python Implementation

f rom scipy.cluster.hierarchy import dendrogram, linkage # Perform hierarchical clustering Z = linkage(X, method='ward') # Plot dendrogram(Z)

f rom scipy.cluster.hierarchy import dendrogram, linkage, fcluster # Compute the linkage matrix linkage matrix = linkage(data, method='ward') # Get clusters num clusters = 3 clusters = fcluster(linkage matrix, num clusters, criterion='maxclust') # Plot the dendrogram dendrogram(linkage matrix)

## Practice: Clustering Task with K-Means & Hierarchical Clustering

Objective: Choose a dataset and apply clustering methods.

## Steps:

Visit the following link to find a dataset: https://en.wikipedia.org/wiki/ List_of_datasets_for_machine-learning_research

Choose a dataset suitable for clustering.

Apply the following clustering methods:

K-Means Clustering

Hierarchical Clustering

Compare and analyze the results.
