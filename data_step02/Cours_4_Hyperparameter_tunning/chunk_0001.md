---
auteur du cours: Alexis Bogroff
chunk_index: 1
document_dir: data_step01\Cours_4_Hyperparameter_tunning
page_end: 8
page_start: 1
source: data_step00/Cours_4_Hyperparameter_tunning.pdf
title: Cours_4_Hyperparameter_tunning
---

## Lecture: Regularisation & Model Selection

## Learning Objectives

Quickly refresh key model selection and hyperparameter tuning techniques.

Understand the trade-offs of different tuning strategies in practice.

## Model Selection: Key Trade-offs

## Choosing the Right Model:

Simplicity vs. complexity (e.g., linear models vs. ensembles).

Performance vs. interpretability (when is a black-box model acceptable?).

Computational cost vs. predictive power.

## Practical Considerations:

Business constraints (speed, deployment feasibility).

Data availability and quality.

Model robustness and stability.

## Hyperparameter Tuning with Cross-Validation

## Cross-Validation Methods:

K-Fold Cross-Validation: Splits data into k subsets, trains on k -1 and validates on the remaining, iterating k times.

Leave-One-Out Cross-Validation (LOOCV): Special case of K-Fold where k = N (number of samples), computationally expensive but unbiased.

Stratified K-Fold: Ensures class proportions are maintained in each fold, useful for imbalanced datasets.

Nested Cross-Validation: Uses inner folds for hyperparameter tuning and outer folds for evaluation, reducing bias in model selection.

## Choosing the Right Method:

Small Datasets: LOOCV or K-Fold (small k ).

Large Datasets: K-Fold or Stratified K-Fold.

Preventing Overfitting: Nested Cross-Validation for robust model selection.

Computational Constraints: K-Fold is a good trade-off between accuracy and efficiency.

## Example: 3-Fold Nested Cross-Validation

| Outer Fold | Best Hyperparameters |
|---------------|--------------------------------------------------------------------------------------------------------|
| Fold 1 Fold 2 | max depth=2, min samples leaf=4, criterion='entropy' max depth=8, min samples leaf=4, criterion='gini' |

Inner fold helps in selecting the best optimal hyperparameters (for this fold).

Outer fold uses these optimal hyperparameters to evaluate the model performance.

We need a strategy to choose the final model:

Most Frequently Selected Values For discrete values, pick the hyperparameter set that appears most often across folds (here 8, 4, gini).

For continuous values, compute the average of the best hyperparameter values (here 6,

Averaging Numeric Values 6, not applicable).

Retrain on Full Dataset Use the most common/best hyperparameters to train the final model on the entire dataset.

## Hyperparameter Tuning Strategies

## Common Methods:

Grid Search: Exhaustive but expensive.

Random Search: More efficient, explores diverse options.

Bayesian Optimization: Uses probabilistic models to guide search.

## Choosing the Right Strategy:

Based on Computational Budget: Grid search for small parameter spaces, random search for larger ones.

Model Complexity: Bayesian optimization is better for expensive models.

Time Constraints: Random search and Bayesian optimization are generally faster than exhaustive methods.

## Evaluating Regression Model Predictions

## 1. Predicted vs. True Values Plot:

Scatter plot of predicted vs actual values.

Ideal case: Points should align along the y = x line.

Helps identify bias, underfitting, or systematic errors.
