---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_5.2_Boosting
page_end: 12
page_start: 1
source: data_step00/Cours_5.2_Boosting.pdf
title: Cours_5.2_Boosting
---

## Lecture 7: Boosting Methods

## Alexis BOGROFF Course on Supervised Learning Problems @Albert School March 2, 2025

## Roadmap

Adaboost

Gradient Boosting (GBM)

Extreme Gradient Boosting (XGBoost)

## What is Boosting?

Boosting is an ensemble learning technique that combines multiple weak learners to create a strong classifier.

Weak learners are often shallow decision trees (stumps).

Models are trained sequentially, with each model correcting the errors of its predecessor.

Reduces bias and variance, improving model performance.

## Boosting Framework

Given training data:

Boosting constructs an additive model:

where:

h m ( x ): Weak learners (e.g., decision trees)

α m : Model weights

M : Number of learners

Each learner corrects the mistakes of the previous one.

## AdaBoost (Adaptive Boosting)

## Key Steps:

Initialize weights: w (1) i = 1 n for all samples.

Train a weak learner h m ( x ).

Compute weighted error:

Compute weight of weak learner:

Update sample weights:

Final classifier:

## Training the Second Weak Model in AdaBoost

Train the second weak model h 2 ( x ) using the reweighted dataset. This decision stump selects the best split based on weighted Gini impurity .

Compute weight of the second weak model:

Repeat the process by adjusting weights and training additional weak learners.

## Standard vs. Weighted Dataset in Decision Stumps

## Standard Dataset (Equal Weights)

| Sample | Feature x 1 | Feature x 2 | True Class y | Initial Weight w (1) i |
|----------|---------------|---------------|----------------|--------------------------|
| 1 | 1 | 3 | +1 | 0.2 |
| 2 | 2 | 2 | -1 | 0.2 |
| 3 | 3 | 1 | +1 | 0.2 |
| 4 | 3 | 3 | -1 | 0.2 |
| 5 | 2 | 1 | +1 | 0.2 |

First Decision Stump Rule:

'If x 1 < 2, predict - 1, otherwise predict +1'

Misclassified Samples:

1, 2, 4

Weighted Error:

glyph[epsilon1] 1 = 0 . 6

## Updated Weighted Dataset After First Stump

## New Weights After First Iteration

| Sample | Feature x 1 | Feature x 2 | True Class y | Updated Weight w (2) i |
| 1 | 1 | 3 | +1 | 0.33 |
| 2 | 2 | 2 | -1 | 0.33 |
| 3 | 3 | 1 | +1 | 0.1 |
| 4 | 3 | 3 | -1 | 0.33 |
| 5 | 2 | 1 | +1 | 0.1 |

## Impact on the Next Stump:

Misclassified samples now have a higher weight.

The next decision stump prioritizes reducing errors on these high-weight samples.

The process continues iteratively, refining the model.

## Weighted Gini Impurity Calculation

## Weighted Gini Impurity:

where W j is the total weight of samples in node j , and G j is the Gini impurity of node j , and for p c the probability of class c in a given node:

## Example Calculation:

Left Node: W L = 0 . 80 , G L = 0 . 50

Right Node: W R = 1 . 20 , G R = 0 .

The split with the lowest weighted Gini impurity is chosen.

## Why Are Weights Updated in AdaBoost?

Main Concept: AdaBoost adjusts the sample weights after each iteration to focus on most important errors (sort of attention mechanism).

Misclassified samples have their weight increased.

Correctly classified samples have their weight decreased.

α m controls this update based on the quality of the previous model.

If a model is unreliable, it has less impact on sample weights.

This ensures that only strong models influence future learning.
