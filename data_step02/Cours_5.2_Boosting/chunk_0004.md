---
auteur du cours: Alexis Bogroff
chunk_index: 4
document_dir: data_step01\Cours_5.2_Boosting
page_end: 30
page_start: 26
source: data_step00/Cours_5.2_Boosting.pdf
title: Cours_5.2_Boosting
---

## Step 2: Compute Gradients and Hessians

To optimize the loss function, XGBoost uses a second-order Taylor approximation:

First-order derivative (Gradient):

Second-order derivative (Hessian):

## Step 3: Build Decision Trees by Finding the Best Splits

## Find the best feature j and threshold s that maximizes gain:

Instead of all possible thresholds, XGBoost uses a histogram-based approach .

Feature values are grouped into bins (default: 256 bins).

Select the split that maximizes the gain:

g i : First-order gradient of the loss function.

h i : Second-order derivative (Hessian).

g L , g R , g P : Gradient sums for left, right, and parent nodes.

h L , h R , h P : Hessian sums for left, right, and parent nodes.

λ : Regularization parameter.

γ : Complexity penalty for adding new splits (minimum gain).

Missing values are assigned to the branch that maximizes gain.

## Step 4: Build the Final (Intermediary) Model

Each tree corrects errors made by previous trees.

The prediction is updated iteratively:

where η is the learning rate and h m ( x ) is the new tree.

## Step 5: Regularization

XGBoost includes L1 and L2 regularization to prevent overfitting.

The regularized loss function:

## where:

λ controls L2 regularization (shrinks weights).

γ penalizes tree complexity (fewer leaves).

T is the number of leaves in the tree.

## Step 6: Make Final Prediction

The final prediction is made by summing the outputs of all trees.

For classification, apply the sigmoid function:

Convert to class labels using a threshold (e.g., 0.5):

## Comparison of Boosting Methods

| Feature | AdaBoost | XGBoost | LightGBM |
|-------------------------|---------------------------------------|--------------------------------------------|------------------------------------------------------|
| Tree Growth | Depth-1 stumps | Depth-wise (level- wise) | Leaf-wise (splits most promising leaf) |
| Split Finding | Weighted in- stances | Histogram-based binning | GOSS + EFB (opti- mized for speed) |
| Parallelization | Not parallel- friendly | Partial paralleliza- tion | Highly optimized for parallel execution |
| Speed | Slow | Faster than GBM | Fastest (especially for large datasets) |
| Memory Usage | Low | Moderate (stores histograms) | Low (feature bundling reduces memory) |
| Overfitting Risk | High (very sen- sitive to noisy data) | Low (L1/L2 regular- ization, pruning) | Higher (aggressive leaf-wise splitting) |
| Missing Values Handling | Not handled au- tomatically | Learns best split di- rection dynamically | Similar to XGBoost, but sometimes more efficient |
| Best For | Simple, weak learners | Balanced per- formance, inter- pretability | Big data, high- dimensional sparse features March 2, |
