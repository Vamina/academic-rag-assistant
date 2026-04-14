---
auteur du cours: Alexis Bogroff
chunk_index: 3
document_dir: data_step01\Cours_5.2_Boosting
page_end: 26
page_start: 20
source: data_step00/Cours_5.2_Boosting.pdf
title: Cours_5.2_Boosting
---

## Regularization in GBM vs AdaBoost

## Gradient Boosting (GBM):

Supports shrinkage (learning rate) to control the contribution of each new weak learner and prevent overfitting.

Uses subsampling (stochastic boosting) by training on a randomly selected subset of the data to improve generalization.

Applies tree constraints (max depth, min samples per leaf) and supports L1/L2 regularization on leaf values (e.g., XGBoost).

Lacks an explicit learning rate to scale the influence of weak learners.

Does not perform random subsampling ; trains on the full dataset, only adjusting sample weights.

Typically uses decision stumps (depth-1 trees) but does not have built-in mechanisms to constrain deeper trees.

## Summary:

GBM optimizes the overall model using gradient-based updates.

AdaBoost naively minimizes errors by adjusting sample importance.

## What is XGBoost?

XGBoost (eXtreme Gradient Boosting) is an optimized, scalable, and efficient gradient boosting algorithm.

Used for both classification and regression tasks.

Based on decision trees but improved with:

Gradient-based optimization

Regularization to prevent overfitting

Histogram-based split finding

Automatically handles missing values

Instead of predicting the actual target y , the tree learns the adjustments needed to bring the predictions closer to the correct values.

## GBM vs XGBoost: Key Differences

| Feature | GBM | XGBoost |
|-----------------------------|----------------------------------|-----------------|
| Uses gradient only | Gradient + Hessian | Optimization |
| Tries all thresholds (slow) | Histogram-based binning (faster) | Split Finding |
| No built-in regularization | L1 and L2 regularization | Regularization |
| Requires imputation | Handles missing values | Missing Values |
| Hard to parallelize | Optimized for parallel execution | Parallelization |
| Pre-pruning | Post-pruning with ( γ ) | Tree Pruning |
| Medium datasets | Optimized for large-scale data | Scalability |

## Summary of XGBoost Process

Initialize the model : Use the mean ( F 0 ) for regression or log-odds for classification.

Compute gradients and Hessians : First and second derivatives of the loss function.

Find the best split : Use histogram-based binning and compute split gain.

Build decision trees : Each tree corrects previous errors.

Apply regularization : Avoid overfitting with L1/L2 penalties.

Make final predictions : Convert log-odds to probabilities (classification) or sum up tree predictions (regression).

## Step 1: Initialize the Model

XGBoost starts with an initial prediction F 0 ( x ).

Regression: F 0 is the mean of the target values.

Binary Classification: F 0 is initialized using log-odds:

Example: If p = 0 . 3, then F 0 = log(0 . 4286) ≈ -0 . 847.

Final prediction: Convert log-odds to probability using the sigmoid function and classify based on a threshold (e.g., 0.5).

## Step 2: Compute Gradients and Hessians

To optimize the loss function, XGBoost uses a second-order Taylor approximation:

First-order derivative (Gradient):

Second-order derivative (Hessian):

## Step 3: Build Decision Trees by Finding the Best Splits
