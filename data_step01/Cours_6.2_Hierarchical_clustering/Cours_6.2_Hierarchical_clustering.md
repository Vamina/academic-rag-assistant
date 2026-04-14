<!-- source_pdf: data_step00/Cours_6.2_Hierarchical_clustering.pdf -->

<!-- page: 1 -->


## Lecture: Hierarchical Clustering

Alexis BOGROFF SDA June 7, 2025


<!-- page: 2 -->


## Introduction to Hierarchical Clustering

Unsupervised learning method for grouping similar data points.

Alternative to K-means, GMM, DBSCAN which is easier to interpret.

Number of clusters is defined a-posteriori (as opposed to k-means).

Builds a hierarchy of clusters visualized using a dendrogram (sort of tree).

## Two approaches

## · Agglomerative

Bottom-Up.

Individual points are merged into larger clusters.

Covered in the next slides.

## · Divisive

Top-Down

The whole dataset is recursively splitted.

E.g. Recursive k-means.


<!-- page: 3 -->


## Dendrogram


<!-- page: 4 -->


## Steps in Agglomerative Clustering

Compute the distance matrix for all points using a specific distance metric .

Assign each point to its own cluster.

Find and merge the closest clusters using a linkage criteria .

Update the distance matrix and repeat until one cluster remains.


<!-- page: 5 -->


## Distance Metrics

Impact greatly the result, though no consistent statistical way to pick the best.

Quantitative variables: Manhattan distance, Euclidean Distance

Qualitative variables: Hamming Distance

1 https://www.youtube.com/watch?v=7xHsRkOdVwo

1


<!-- page: 6 -->


## Linkage Criteria Between Clusters

## How is the distance between clusters measured - impacts how they merge:

Single Linkage: Minimum distance between any two points in different clusters.

Complete Linkage: Maximum distance between points in different clusters.

Average Linkage: Mean distance between points in different clusters.

Ward's Method: Minimizes variance within clusters.

2 https://rpubs.com/inayatus/hierarchical-clustering


<!-- page: 7 -->


## Cluster Distance Measures

## Single Link (Minimum Distance) 3

Distance between the closest elements in clusters.

Produces long chains of clusters.

## Complete Link (Maximum Distance)

Distance between the farthest elements in clusters.

Encourages compact, spherical clusters.

3 https://www.youtube.com/watch?v=VMyXc3SiEqs


<!-- page: 8 -->


## Cluster Distance Measures (cont.)

## Average Link (Mean Pairwise Distance)

Average of all pairwise distances.

Less affected by outliers than single or complete link.

## Centroid Distance

Measures distance between the centroids (means) of two clusters.


<!-- page: 9 -->


## Ward's Method (Variance-Based)

## Ward's Method (Minimizes the Increase in Within-Cluster Variance)

Considers how merging two clusters affects the total variance.

Weighted by cluster sizes to prevent bias towards smaller clusters.


<!-- page: 10 -->


## How to Choose a Linkage Method?

Single Linkage: Good for identifying elongated clusters, but prone to chaining.

Complete Linkage: Produces compact clusters, but sensitive to outliers.

Average Linkage: A balanced approach.

Ward's Method: Optimal for variance minimization, commonly used in practice.


<!-- page: 11 -->


## Advantages and Disadvantages of Hierarchical Clustering

## Advantages:

No need to specify the number of clusters in advance.

Creates a hierarchical representation of data.

## Disadvantages:

Computationally expensive (O(n ² ) or O(n ³ )).

Sensitive to outliers.


<!-- page: 12 -->


## Use Cases

Gene expression analysis in biology.

Customer segmentation in marketing.

Document clustering in text analysis.

Fraud detection in finance.

Anomaly detection in network security.

Social network analysis for community detection.

Recommendation systems for personalized suggestions.


<!-- page: 13 -->


## Python Implementation

f rom scipy.cluster.hierarchy import dendrogram, linkage # Perform hierarchical clustering Z = linkage(X, method='ward') # Plot dendrogram(Z)


<!-- page: 14 -->


## Python Implementation

f rom scipy.cluster.hierarchy import dendrogram, linkage, fcluster # Compute the linkage matrix linkage matrix = linkage(data, method='ward') # Get clusters num clusters = 3 clusters = fcluster(linkage matrix, num clusters, criterion='maxclust') # Plot the dendrogram dendrogram(linkage matrix)


<!-- page: 15 -->


## Practice: Clustering Task with K-Means & Hierarchical Clustering

Objective: Choose a dataset and apply clustering methods.

## Steps:

Visit the following link to find a dataset: https://en.wikipedia.org/wiki/ List_of_datasets_for_machine-learning_research

Choose a dataset suitable for clustering.

Apply the following clustering methods:

K-Means Clustering

Hierarchical Clustering

Compare and analyze the results.
