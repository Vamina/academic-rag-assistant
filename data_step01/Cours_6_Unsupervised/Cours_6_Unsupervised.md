<!-- source_pdf: data_step00/Cours_6_Unsupervised.pdf -->

<!-- page: 1 -->


## Advanced Data Analytics - Machine Learning with Python

Alexis Bogroff

June 7, 2025


<!-- page: 2 -->


## Presenter

Alexis Bogroff Lecturer and Mentor in Data Science at Paris 1 Panthéon-Sorbonne, ESILV, Openclassrooms, EM-Lyon


<!-- page: 3 -->


## Presenter

Alexis Bogroff Lecturer and Mentor in Data Science at Paris 1 Panthéon-Sorbonne, ESILV, Openclassrooms, EM-Lyon

4 years Teaching Assistant and lecturer in VBA, Python for finance, SQL, Data Analysis and Data Science

9 months Researcher Assistant at Paris 1 Panthéon-Sorbonne within H2020 European Project

1 year Data Scientist at Pléiade Asset Management


<!-- page: 4 -->


## Unsupervised Learning

Clustering

Dimensionality reduction

Anomaly detection


<!-- page: 5 -->


## Clustering Objective

Assemble points into groups

Result depend on data and algorithm


<!-- page: 6 -->


## Clustering Models

K-means

Hierarchical clustering (dendrogram)

DBSCAN

See more at Clusering models comparison


<!-- page: 7 -->


## K-means Clustering - Init phase

## Example data


<!-- page: 8 -->


## K-means Clustering - Init phase

## Randomly define centroids


<!-- page: 9 -->


## K-means Clustering - Init phase

Attribute data points to nearest centroid


<!-- page: 10 -->


## K-means Clustering - Iterate

Iterate

Re-compute centroids positions = average position of captured data points

Re-attribute data points to nearest centroid (since centroids moved, nearest data points might not be the same)

Stop when converged: all points attributed to same group after next iteration

See K-means demonstration notebook


<!-- page: 11 -->


## K-means Clustering - Characteristics

## Pros

Easy to understand and implement

Fast to converge on small to large datasets, no convergence issue

Drawbacks

Requires to pre-define the number of centroids (groups)

Mostly for spherical shaped groups

Poor to find groups of different sizes

Difficulty to handle noise


<!-- page: 12 -->


## K-means Clustering - Define number of clusters

Elbow method

Elbow on the plot is the best number of K (centroids)

Mathematically change sign of second order derivative for the marginal gain


<!-- page: 13 -->


## K-means Clustering - Define number of clusters

Silhouette method

Shows distance between points of a cluster with points of the nearest cluster

Silhouette coefficient should be higher than threshold

For more see Silhouette analysis


<!-- page: 14 -->


## Hierarchical Clustering / Dendrogram

Tree structure

Distance


<!-- page: 15 -->


## Dimensionality reduction - Objectives

Often used as data preparation techniques

Or for visualization purposes

Large dataset with many variables

Long and costly computations

Performances hindered by noise and multicolinearity

Difficulty for interpretation

Less is more: parcimony principle


<!-- page: 16 -->


## Dimensionality reduction - Models

Principal Components Analysis (PCA)

T-SNE for visualization mostly


<!-- page: 17 -->


## PCA for dimension reduction


<!-- page: 18 -->


## PCA for dimension reduction

PCA creates Factorial planes (F1, F2, F3, F4, etc.)

First planes capture the most variance (information)

PCA creates Principal Components (linear transformations of variables)

First components capture the most variance (information)

It also computes Eigenvalues

Using PCA partly means selecting the right number of PC (principal components)


<!-- page: 19 -->


## PCA for dimension reduction

Advantages

Helps understand relation between variables

Relatively simple and efficient method on small and large data

Conserves the general data aspect

Drawbacks

Opacify variables makes it harder for explanability

Linear model, requires linear relations (exists a kernel version)

Requires to standardize / normalize data


<!-- page: 20 -->


## T-SNE for dimension reduction


<!-- page: 21 -->


## T-SNE for dimension reduction

Goal is mostly knowing whether data can be categorized (i.e. groups are not overlapping)

Can still be used as a pre-processing method by changing the perplexity parameter for changing focus from local to global

Transform data into 2 dimensional data for visualization

Non-linear model

Can completely change the overall data aspect

With standard settings is a Local method, focused on respecting local differences. Looses general data aspect

See more on Distill website


<!-- page: 22 -->


## Anomaly detection - One-class classification

See more on standard models sklearn website

See more on the Autoencoder for anomaly detection
