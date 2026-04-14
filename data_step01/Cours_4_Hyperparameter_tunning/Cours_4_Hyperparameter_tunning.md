<!-- source_pdf: data_step00/Cours_4_Hyperparameter_tunning.pdf -->

<!-- page: 1 -->


## Lecture: Regularisation & Model Selection

## Alexis BOGROFF Paris 1 Panth´ eon-Sorbonne June 7, 2025


<!-- page: 2 -->


## Learning Objectives

Quickly refresh key model selection and hyperparameter tuning techniques.

Understand the trade-offs of different tuning strategies in practice.


<!-- page: 3 -->


## Model Selection: Key Trade-offs

## Choosing the Right Model:

Simplicity vs. complexity (e.g., linear models vs. ensembles).

Performance vs. interpretability (when is a black-box model acceptable?).

Computational cost vs. predictive power.

## Practical Considerations:

Business constraints (speed, deployment feasibility).

Data availability and quality.

Model robustness and stability.


<!-- page: 4 -->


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


<!-- page: 5 -->


## Example: 3-Fold Nested Cross-Validation

1


<!-- page: 6 -->


## Example: 3-Fold Nested Cross-Validation

| Outer Fold    | Best Hyperparameters                                                                                   |
|---------------|--------------------------------------------------------------------------------------------------------|
| Fold 1 Fold 2 | max depth=2, min samples leaf=4, criterion='entropy' max depth=8, min samples leaf=4, criterion='gini' |

Inner fold helps in selecting the best optimal hyperparameters (for this fold).

Outer fold uses these optimal hyperparameters to evaluate the model performance.

We need a strategy to choose the final model:

Most Frequently Selected Values For discrete values, pick the hyperparameter set that appears most often across folds (here 8, 4, gini).

For continuous values, compute the average of the best hyperparameter values (here 6,

Averaging Numeric Values 6, not applicable).

Retrain on Full Dataset Use the most common/best hyperparameters to train the final model on the entire dataset.


<!-- page: 7 -->


## Hyperparameter Tuning Strategies

## Common Methods:

Grid Search: Exhaustive but expensive.

Random Search: More efficient, explores diverse options.

Bayesian Optimization: Uses probabilistic models to guide search.

## Choosing the Right Strategy:

Based on Computational Budget: Grid search for small parameter spaces, random search for larger ones.

Model Complexity: Bayesian optimization is better for expensive models.

Time Constraints: Random search and Bayesian optimization are generally faster than exhaustive methods.


<!-- page: 8 -->


## Evaluating Regression Model Predictions

## 1. Predicted vs. True Values Plot:

Scatter plot of predicted vs actual values.

Ideal case: Points should align along the y = x line.

Helps identify bias, underfitting, or systematic errors.

## 2. Residual Analysis:

Residuals ( y true -y pred ) should be randomly distributed.

Histogram or Kernel Density Estimate (KDE) compared to a normal distribution.

## 3. QQ-Plot:

Compares residual distribution with a theoretical normal distribution.

Deviations from the diagonal indicate non-normal residuals.

## 4. Additional Checks:

Homoscedasticity: Residuals should have constant variance.

Multicollinearity: Variance Inflation Factor (VIF) check.
