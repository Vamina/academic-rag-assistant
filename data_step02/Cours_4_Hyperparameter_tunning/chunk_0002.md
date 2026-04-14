---
auteur du cours: Alexis Bogroff
chunk_index: 2
document_dir: data_step01\Cours_4_Hyperparameter_tunning
source: data_step00/Cours_4_Hyperparameter_tunning.pdf
title: Cours_4_Hyperparameter_tunning
---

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
