---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_5.1_Random_forests
page_end: 9
page_start: 1
source: data_step00/Cours_5.1_Random_forests.pdf
title: Cours_5.1_Random_forests
---

## Lecture: Random Forests

## Introduction to Random Forests

Random Forest is an ensemble learning method.

It builds multiple decision trees and combines their outputs.

Used for both classification and regression tasks.

Helps reduce overfitting compared to a single decision tree.

Model from Breiman's original paper (2001)

## Difference Between a Decision Tree and Random Forest

## 1. Bootstrapping (Sampling with Replacement)

Generates multiple datasets of the same size as the original.

Each sample contains about 63.2% of unique data points.

## 2. Training Multiple Decision Trees

Each tree is trained independently on a different bootstrap sample.

## 3. Trees use a Random Set of Feature at Each Split

Instead of using all features, each split considers a random subset . √

Classification: Uses m = d features.

Regression: Uses m = d / 3 features.

## 4. Aggregation of Predictions

Classification: Uses majority voting among trees.

Regression: Averages predictions from all trees.

## What is Bootstrap

## Bagging = B ootstrap Agg regat ing .

Given dataset D = { ( x 1 , y 1 ) , ..., ( x n , y n ) } .

Create B bootstrap samples D b (same size than D), by sampling with replacement.

Each bootstrap sample contains approximately 63 . 2% unique samples.

Reminder: ( 1 -1 n ) n ≈ e -1 as n →∞ , which explains the sampling probability.

These 37% are used as Out-of-Bag (OOB) data to provide an unbaised estimate of the model errors.

## What is Aggregating

This aggregation is the mechanism to compute the overall prediction of the model by combining the independent predictions of each tree.

It reduces variance over a simple Tree model by averaging multiple independent models (same than financial porfolio risk minimisation).

Classification:

Majority Voting.

Regression:

Averaging.

## Decision Tree Construction in Random Forest

## Splitting Criteria:

Reminder of metrics:

For Classification: Gini Impurity G ( X ) = 1 -∑ C i =1 p 2 i

For Regression: Mean Squared Error MSE = 1 n ∑ n i =1 ( y i -¯ y ) 2

Random Feature Selection:

Each node considers only a random subset of m features.

This reduces the correlation between trees, improving generalization. √

For Classification: m = d

For Regression: m = d 3

## Feature Importance in Random Forest

Mean Decrease in Impurity (MDI)

## Where Random Forest Shines

## Conditions for Optimal Performance:

The data is structured (tabular)

It contains both numerical and categorical features.

There are many features , which may have weak individual predictive power.

There are complex feature interactions , but deep learning would be overkill.

The data is of small to medium size.

The data is noisy or have missing values.

## Random Forest and Dataset Size

## Best Suited for Small to Medium-Sized Datasets:

Scalability and Training Time: Handles moderately large datasets, but computational and memory demands increase significantly with size.

Interpretability: Ideal for smaller datasets where feature importance scores provide actionable insights.

Data Requirements: Performs well with limited data by combining weak signals into strong predictions, unlike deep learning which requires large datasets.
